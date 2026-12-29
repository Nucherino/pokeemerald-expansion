"""Which fights are still needed, and the sim.py lines that fight them:

    python3 agents/sim/calibration/plan.py [CSV…] [--machines M] [--by pool|type | --first N] [--limit 1000]
                                           [--bosses …] [--types …] [--config HASH] [--out PATTERN]
                                           [--profile NAME | --lever NAME=VALUE …]

--by pool (the default): the cell the bands are for is a boss, a matchup class, an advice and a level step. It is
brought to 250 fights (the exploratory size) and then, while its interval still crosses a band edge, to --limit (1,000:
calibration; 2,000 to 5,000: validation). Its fights are counted as cells.py counts a pool, the same number of each
type, so each type is asked for its share: the target over the types in the pool.
--by type: the same for each boss, type, advice and level step on its own.
--first N: a flat first pass, N fights for every boss, type, advice and level step, whatever has been fought.

A cell with a verdict gets no more. The fights are split evenly over M machines. Nothing is run: the lines are printed.
They are sim.py's controlled mode (BAL-026): -n is the teams for each boss, type, advice and delta, and a line run
again with a larger -n into the same --out fights only the new ones. A level no team can stand at (a row "impossible")
is not asked for again.

--profile and --lever write the lines of a what-if run (sim.py's switches), into CSVs of its own. Only that run's
fights in the files given count as fought: the game as it is does not, nor does another switch. A run's fight `pair`
is matched to the same pair of the game as it is, so --first with the first pass's N (and its --seed) is what
levers.py reads pair by pair.

--out names the lines' CSVs, with {machine} and {type}. sim.py skips only what its own --out already holds, so a top-up
has to write into the file that has the cell's earlier fights: for a second pass, name the files by type in both passes
(--out 'agents/results/calibration_{type}.csv') and have the first one's files in place.
"""
import argparse
import re
import sys
from collections import defaultdict
from math import ceil
from pathlib import Path

import cells as C
import data
import matchup
import stats
import targets

PER_SECOND = 2.5  # battles a second on one machine of four cores in the controlled mode (BAL-026: 130 to 220 a minute)
OUT = "agents/results/calibration_m{machine}.csv"
VARIANT_OUT = "agents/results/lever_%s_m{machine}.csv"


def wanted(cell: C.Cell | None, limit: int, first: int, calibration: int) -> int:
    """How many fights this cell should have now; 0: no more."""
    if cell is None:
        return min(first, limit)
    if cell.status != stats.UNSURE or cell.fights >= limit:
        return 0
    if cell.fights < first:
        return min(first, limit)
    return min(calibration, limit) if cell.fights < calibration else limit


def one(now: dict, key: tuple) -> C.Cell | None:
    """The cell at a key, which must not have been fought in two configurations."""
    same = now.get(key, [])
    if len(same) > 1:
        boss, type_name, group, advice, step = key
        raise ValueError(f"{boss} {type_name if type_name != C.ALL else group} {advice} {step} was fought in {len(same)} "
                         "configurations: name one with --config")
    return same[0] if same else None


def unit(rules: targets.Targets, type_name: str, boss: str, step: str, advice: str, target: int, have: int, impossible: set):
    """(type, boss, step, advice, teams for each delta, deltas, new fights) to bring one type's cell to `target`, or None."""
    low, high = rules.deltas[step]
    deltas = tuple(d for d in range(high, low - 1, -1) if (boss, type_name, advice, d) not in impossible)
    if not deltas or not target:
        return None
    each = ceil(target / len(deltas))
    new = each * len(deltas) - have
    return (type_name, boss, step, advice, each, deltas, new) if new > 0 else None


def every(rules: targets.Targets, bosses, types):
    for type_name in types:
        for boss in bosses:
            for step in rules.steps:
                for advice in targets.ADVICE:
                    if C.exists(boss, advice):
                        yield type_name, boss, step, advice


def by_type(found: list, rules: targets.Targets, limit: int, bosses, types, impossible: set = frozenset()) -> tuple[list, int]:
    """(units, type cells still unsure at the limit)."""
    now = C.index(found, C.MEASURED)
    first, calibration = rules.sample_sizes["exploratory"], rules.sample_sizes["calibration"]
    out, stuck = [], 0
    for type_name, boss, step, advice in every(rules, bosses, types):
        cell = one(now, (boss, type_name, "", advice, step))
        stuck += cell is not None and cell.status == stats.UNSURE and cell.fights >= limit
        if found_unit := unit(rules, type_name, boss, step, advice, wanted(cell, limit, first, calibration),
                              cell.fights if cell else 0, impossible):
            out.append(found_unit)
    return out, stuck


def by_pool(found: list, matchups: dict, rules: targets.Targets, limit: int, bosses, types,
            impossible: set = frozenset()) -> tuple[list, int, int]:
    """(units, pooled cells that need fights, pooled cells still unsure at the limit). `types` keeps only those types'
    share of each pool: the others' is for another run."""
    now = C.index(found, C.MEASURED)
    first, calibration = rules.sample_sizes["exploratory"], rules.sample_sizes["calibration"]
    gone = C.no_step(impossible, rules)
    out, pools, stuck = [], 0, 0
    for boss in bosses:
        for group in targets.MATCHUPS:
            for advice in targets.ADVICE:
                for step in rules.steps:
                    wanted_types = [t for _, t in C.members(boss, C.ALL, group, advice, matchups, step, gone)] if C.exists(boss, advice) else []
                    if not wanted_types:
                        continue
                    cell = one(now, (boss, C.ALL, group, advice, step))
                    if cell is not None and cell.status == C.INCOMPLETE:
                        cell = None  # a type is missing: it is not measured yet
                    stuck += cell is not None and cell.status == stats.UNSURE and cell.fights >= limit
                    target = wanted(cell, limit, first, calibration)
                    share = ceil(target / len(wanted_types))
                    own = []
                    for type_name in wanted_types:
                        fought = one(now, (boss, type_name, "", advice, step))
                        if found_unit := unit(rules, type_name, boss, step, advice, share, fought.fights if fought else 0, impossible):
                            own.append(found_unit)
                    pools += bool(own)
                    out += [u for u in own if u[0] in types]
    out.sort(key=lambda u: (data.TYPES.index(u[0]), data.STORY.index(u[1]), rules.steps.index(u[2]), targets.ADVICE.index(u[3])))
    return out, pools, stuck


def first_pass(rules: targets.Targets, fights: int, bosses, types, impossible: set = frozenset()) -> list:
    """`fights` for every boss, type, advice and level step, shared by the step's deltas, whatever has been fought."""
    return [u for cell in every(rules, bosses, types) if (u := unit(rules, *cell, fights, 0, impossible))]


def split(units: list, machines: int) -> list[list]:
    """Cut the list, ordered by type, into `machines` runs of about as many fights: each machine's lines stay few."""
    total, out, done = sum(u[-1] for u in units), [[] for _ in range(machines)], 0
    for unit in units:
        out[min(machines - 1, int((done + unit[-1] / 2) * machines // total))].append(unit)
        done += unit[-1]
    return out


def switches(profile: str | None, levers: list | None) -> tuple[str, str]:
    """(the setting as data.py names it, "" for the game as it is, and sim.py's flags for it)."""
    if profile and profile not in data.AS_IS:
        return profile, f" --profile {profile}"
    if not levers:  # the game as it is, also under the name "baseline"
        return "", ""
    if wrong := [w for w in levers if not re.fullmatch(r"[a-z_]+=[-+A-Za-z0-9_]+", w)]:
        raise ValueError(f"--lever takes NAME=VALUE, not {' '.join(wrong)}")
    if len({w.split("=")[0] for w in levers}) < len(levers):
        raise ValueError("--lever: a switch is named twice")
    setting = " ".join(sorted(levers, key=lambda w: w.split("=")[0]))
    return setting, f" --lever {setting}"


def slug(setting: str) -> str:
    """A lever setting as part of a file name; "=-1" and "=1" stay apart."""
    return re.sub(r"[^A-Za-z0-9_]+", "_", setting.replace("=-", "_minus").replace("=", "_")).strip("_")


def command(deltas: tuple, teams: int, types: list, advice: list, bosses: list, out: str, flags: str = "") -> str:
    """One sim.py line. The only place that knows its flags."""
    summary = Path(out).with_name("summary_" + Path(out).name)
    return (f"uv run agents/sim/sim.py -j 4 --mode controlled{flags} --bosses {' '.join(bosses)} --types {' '.join(types)} "
            f"--advice {' '.join(advice)} --delta {' '.join(map(str, deltas))} -n {teams} --out {out} --summary {summary.as_posix()}")


def commands(rules: targets.Targets, units: list, number: int, out: str = OUT, flags: str = "") -> list[str]:
    """A machine's cells as few lines as sim.py's "every boss x every type x every advice" allows."""
    groups = defaultdict(set)  # (step, teams, deltas, type, boss) -> advice
    for type_name, boss, step, advice, teams, deltas, _ in units:
        groups[step, teams, deltas, type_name, boss].add(advice)
    by_bosses = defaultdict(set)  # (step, teams, deltas, type, advice) -> bosses
    for (step, teams, deltas, type_name, boss), advice in groups.items():
        by_bosses[step, teams, deltas, type_name, tuple(a for a in targets.ADVICE if a in advice)].add(boss)
    by_types = defaultdict(list)  # (step, teams, deltas, advice, bosses) -> types
    for (step, teams, deltas, type_name, advice), bosses in by_bosses.items():
        by_types[step, teams, deltas, advice, tuple(data.story_order(bosses))].append(type_name)
    order = lambda item: (rules.steps.index(item[0][0]), item[0][1], data.TYPES.index(item[1][0]), item[0][4])
    lines = []
    for (step, teams, deltas, advice, bosses), types in sorted(by_types.items(), key=order):
        for own in ([t] for t in types) if "{type}" in out else (types,):  # a file a type: a line a type
            lines.append(command(deltas, teams, own, list(advice), list(bosses), out.format(machine=number, type=own[0]), flags))
    return lines


def main(argv: list | None = None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", nargs="*", help="what has been fought; none: nothing yet")
    parser.add_argument("--machines", type=int, default=1)
    how = parser.add_mutually_exclusive_group()
    how.add_argument("--by", choices=("pool", "type"), default="pool", help="the cell to bring to a verdict")
    how.add_argument("--first", type=int, metavar="N", help="a flat first pass: N fights for every boss, type, advice and step")
    parser.add_argument("--limit", type=int, default=1000, help="most fights a cell is brought to")
    parser.add_argument("--bosses", nargs="*", default=list(data.STORY))
    parser.add_argument("--types", nargs="*", default=list(data.TYPES))
    parser.add_argument("--config", help="count only this configuration's fights")
    parser.add_argument("--out", metavar="PATTERN", help="the lines' CSVs, with {machine} and {type}")
    what_if = parser.add_mutually_exclusive_group()
    what_if.add_argument("--profile", help="plan a what-if run of this profile")
    what_if.add_argument("--lever", nargs="+", action="extend", metavar="NAME=VALUE", help="plan a what-if run with these switches")
    parser.add_argument("--matchups", choices=matchup.HOW, default="measured", help="where strong, neutral and weak are read from")
    parser.add_argument("--matchup-fights", type=int, help="fights a boss and type needs to be classed from the controlled fights")
    args = parser.parse_args(argv)
    args.bosses, args.types = [b.upper() for b in args.bosses], [t.upper() for t in args.types]
    if unknown := [b for b in args.bosses if b not in data.STORY] + [t for t in args.types if t not in data.TYPES]:
        sys.exit(f"no band for: {' '.join(unknown)}")
    if args.machines < 1 or (args.first is not None and args.first < 1):
        sys.exit("--machines and --first: at least 1")
    rules = targets.load()
    try:
        setting, flags = switches(args.profile, args.lever)
        out = args.out or (VARIANT_OUT % slug(setting) if setting else OUT)
        blocked = {}
        fights, left_out = data.read_fights(args.csv, rules.level_of, by_run=blocked) if args.csv else ([], {})
        if args.config:
            fights = [f for f in fights if f.config == args.config]
        # the classes are the game's as it is; what counts as fought is this run's own
        matchups, _ = matchup.choose(args.matchups, [f for f in fights if not f.setting], rules, args.matchup_fights)
        fights = [f for f in fights if f.setting == setting]
        impossible = set().union(*(found for (_, own), found in blocked.items() if own == setting))
        if args.first:
            units = first_pass(rules, args.first, args.bosses, args.types, impossible)
            head = f"a flat first pass of {args.first} fights a cell: {len(units):,} boss x type cells"
        else:
            found = C.measured(fights, matchups, rules, C.no_step(impossible, rules))
            if args.by == "pool":
                units, pools, stuck = by_pool(found, matchups, rules, args.limit, args.bosses, args.types, impossible)
                head = f"{pools:,} pooled cells need fights ({stuck:,} are still unsure at the limit of {args.limit:,})"
            else:
                units, stuck = by_type(found, rules, args.limit, args.bosses, args.types, impossible)
                head = f"{len(units):,} boss x type cells need fights ({stuck:,} are still unsure at the limit of {args.limit:,})"
    except (ValueError, FileNotFoundError) as error:
        sys.exit(str(error))
    total = sum(u[-1] for u in units)
    hours = lambda n: n / PER_SECOND / 3600
    for why in (data.TWICE, data.DISAGREED):
        if left_out.get(why):
            print(f"# {left_out[why]:,} rows dropped: {why}")
    print(f"# {head}: {total:,} fights, {hours(total):,.0f} machine-hours, about {hours(total) / args.machines:.1f} hours on "
          f"{args.machines} machine{'s' * (args.machines > 1)} at {PER_SECOND} fights a second.")
    if not units:
        return
    print("# A line skips only the fights its own --out holds: a top-up has to write where the earlier fights are (see --out).")
    for number, own in enumerate(split(units, args.machines), 1):
        if not own:
            continue
        fights_here = sum(u[-1] for u in own)
        print(f"\n# machine {number}: {len(own):,} boss x type cells, {fights_here:,} fights, about {hours(fights_here):.1f} hours")
        print("\n".join(commands(rules, own, number, out, flags)))


if __name__ == "__main__":
    main()
