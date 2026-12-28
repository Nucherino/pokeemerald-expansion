"""Which cells still need fights, and the sim.py lines that fight them:

    python3 agents/sim/calibration/plan.py [CSV…] [--machines M] [--limit 1000] [--bosses …] [--types …] [--config HASH]

A cell here is a boss, a type, an advice and a level step (those with a band). Without a verdict, a cell is first
brought to 250 fights (the exploratory size) and then, while its interval still crosses a band edge, to --limit
(1,000: calibration; 2,000 to 5,000: validation). A cell with a verdict gets no more. The cells are split evenly over
M machines. Nothing is run: the commands are printed.

The commands are written to BAL-026's ticket: -n is the teams for each boss, type, advice and delta, and a line run
again with a larger -n into the same --out fights only the new ones.
"""
import argparse
import sys
from collections import defaultdict
from math import ceil

import cells as C
import data
import matchup
import stats
import targets

PER_SECOND = 0.5  # battles a second on one machine of four cores (agents/sim/README.md)


def wanted(cell: C.Cell | None, limit: int, first: int, calibration: int) -> int:
    """How many fights this cell should have now; 0: no more."""
    if cell is None:
        return min(first, limit)
    if cell.status != stats.UNSURE or cell.fights >= limit:
        return 0
    if cell.fights < first:
        return min(first, limit)
    return min(calibration, limit) if cell.fights < calibration else limit


def needs(found: list, rules: targets.Targets, limit: int, bosses, types) -> tuple[list, int]:
    """([(type, boss, step, advice, teams for each delta, new fights)], cells still unsure at the limit)."""
    now = C.index(found, C.MEASURED)
    first, calibration = rules.sample_sizes["exploratory"], rules.sample_sizes["calibration"]
    out, stuck = [], 0
    for type_name in types:
        for boss in bosses:
            for step in rules.steps:
                for advice in targets.ADVICE:
                    if not C.exists(boss, advice):
                        continue
                    same = now.get((boss, type_name, "", advice, step), [])
                    if len(same) > 1:
                        raise ValueError(f"{boss} {type_name} {advice} {step} was fought in {len(same)} configurations: name one with --config")
                    cell = same[0] if same else None
                    target = wanted(cell, limit, first, calibration)
                    stuck += cell is not None and cell.status == stats.UNSURE and cell.fights >= limit
                    if target:
                        low, high = rules.deltas[step]
                        each = ceil(target / (high - low + 1))
                        out.append((type_name, boss, step, advice, each, target - (cell.fights if cell else 0)))
    return out, stuck


def split(units: list, machines: int) -> list[list]:
    """Cut the list, ordered by type, into `machines` runs of about as many fights: each machine's lines stay few."""
    total, out, done = sum(u[-1] for u in units), [[] for _ in range(machines)], 0
    for unit in units:
        out[min(machines - 1, int((done + unit[-1] / 2) * machines // total))].append(unit)
        done += unit[-1]
    return out


def command(rules: targets.Targets, step: str, teams: int, types: list, advice: list, bosses: list, number: int) -> str:
    """One sim.py line. The only place that knows its flags."""
    low, high = rules.deltas[step]
    deltas = " ".join(str(d) for d in range(high, low - 1, -1))
    return (f"uv run agents/sim/sim.py -j 4 --mode controlled --rerun 0 --weak 0 --bosses {' '.join(bosses)} --types {' '.join(types)} "
            f"--advice {' '.join(advice)} --delta {deltas} -n {teams} --out agents/results/calibration_m{number}.csv")


def commands(rules: targets.Targets, units: list, number: int) -> list[str]:
    """A machine's cells as few lines as sim.py's "every boss x every type x every advice" allows."""
    groups = defaultdict(set)  # (step, teams, type, boss) -> advice
    for type_name, boss, step, advice, teams, _ in units:
        groups[step, teams, type_name, boss].add(advice)
    by_bosses = defaultdict(set)  # (step, teams, type, advice) -> bosses
    for (step, teams, type_name, boss), advice in groups.items():
        by_bosses[step, teams, type_name, tuple(a for a in targets.ADVICE if a in advice)].add(boss)
    by_types = defaultdict(list)  # (step, teams, advice, bosses) -> types
    for (step, teams, type_name, advice), bosses in by_bosses.items():
        by_types[step, teams, advice, tuple(data.story_order(bosses))].append(type_name)
    order = lambda item: (rules.steps.index(item[0][0]), item[0][1], data.TYPES.index(item[1][0]), item[0][3])
    return [command(rules, step, teams, types, list(advice), list(bosses), number)
            for (step, teams, advice, bosses), types in sorted(by_types.items(), key=order)]


def main(argv: list | None = None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", nargs="*", help="what has been fought; none: nothing yet")
    parser.add_argument("--machines", type=int, default=1)
    parser.add_argument("--limit", type=int, default=1000, help="most fights a cell is brought to")
    parser.add_argument("--bosses", nargs="*", default=list(data.STORY))
    parser.add_argument("--types", nargs="*", default=list(data.TYPES))
    parser.add_argument("--config", help="count only this configuration's fights")
    args = parser.parse_args(argv)
    if unknown := [b for b in args.bosses if b not in data.STORY] + [t for t in args.types if t not in data.TYPES]:
        sys.exit(f"no band for: {' '.join(unknown)}")
    if args.machines < 1:
        sys.exit("--machines: at least 1")
    rules, matchups = targets.load(), matchup.from_baseline()
    try:
        fights, _ = data.read_fights(args.csv, rules.level_of) if args.csv else ([], None)
        if args.config:
            fights = [f for f in fights if f.config == args.config]
        units, stuck = needs(C.measured(fights, matchups, rules), rules, args.limit, args.bosses, args.types)
    except (ValueError, FileNotFoundError) as error:
        sys.exit(str(error))
    total = sum(u[-1] for u in units)
    print(f"# {len(units):,} cells need {total:,} fights; {stuck:,} are still unsure at the limit of {args.limit:,}.")
    if not units:
        return
    print("# Check the flags against `sim.py --help` before a long run. A line with another -n has to keep its --out, so")
    print("# that the fights already there are not fought again.")
    for number, own in enumerate(split(units, args.machines), 1):
        fights_here = sum(u[-1] for u in own)
        print(f"\n# machine {number}: {len(own):,} cells, {fights_here:,} fights, about {fights_here / PER_SECOND / 3600:.1f} hours")
        print("\n".join(commands(rules, own, number)))


if __name__ == "__main__":
    main()
