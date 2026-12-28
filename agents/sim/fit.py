"""How close the simulator is to the real games: python3 agents/sim/fit.py TAG NEW.csv... --before OLD.csv...

Compares each boss's win rate in the simulator's CSVs (average hands, at the team level) with the first tries in
agents/results/real_teams_TAG.csv, and the rates of an earlier simulation with both. A Gym has up to three columns:
as played (as many of the mentor's Pokémon as the real teams had, no TM of his), with his advice in full, and without
any. The gap that counts is from the real rate to the one as played; a boss without advice has one rate. An earlier
simulation without that column is measured to the nearer of its two, and at 0 between them; the new one is measured
that way too, to compare.
Writes agents/results/sim_fit_TAG.md and prints it. Replayed teams (`sim.py --replay`) are a column of their own:
--replay FILE."""
import argparse
import csv
import statistics as st
from collections import defaultdict
from pathlib import Path

RESULTS = Path(__file__).resolve().parents[1] / "results"
HEALED = ("BRENDAN_", "WALLY_")  # as in sim.py
PARTS = {"early (Gyms 1 to 3)": (0, 1, 2), "middle (Gyms 4 to 7)": (3, 4, 5, 6), "late (Juan on)": (7, 8)}


def rates(paths: list[str], types: set, by=lambda r: (r["boss"], r["advice"])) -> dict:
    """{cell: (wins, fights)} of these types' samples and replays."""
    out = defaultdict(lambda: [0, 0])
    for path in paths:
        for r in csv.DictReader(open(path, newline="")):
            if r["type"] in types and r["phase"] in ("sample", "replay") and r["skill"] != "weak" and r["outcome"] in ("won", "lost", "drew"):
                cell = out[by(r)]
                cell[0] += r["outcome"] == "won"
                cell[1] += 1
    return out


def percent(cell) -> float | None:
    return 100 * cell[0] / cell[1] if cell and cell[1] else None


def gap(real: float, columns: list) -> float | None:
    known = [c for c in columns if c is not None]
    if not known:
        return None
    return 0.0 if min(known) <= real <= max(known) else min(abs(real - c) for c in known)


def ranks(values: list[float]) -> list[float]:
    return [sum(o < v for o in values) + (sum(o == v for o in values) - 1) / 2 for v in values]


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("tag")
    parser.add_argument("csv", nargs="+")
    parser.add_argument("--before", nargs="*", default=[])
    parser.add_argument("--replay", nargs="*", default=[])
    parser.add_argument("--out", help="default: agents/results/sim_fit_TAG.md")
    args = parser.parse_args()
    games = list(csv.DictReader(open(RESULTS / f"real_teams_{args.tag}.csv", newline="")))
    fought = {r["type"] for path in args.csv for r in csv.DictReader(open(path, newline=""))}
    games = [g for g in games if g["type"] in fought]  # (a simulation of some types is set beside the games of those)
    met = defaultdict(list)
    for g in games:
        met[g["boss"]].append(g)
    new, old, replay = (rates(paths, fought) for paths in (args.csv, args.before, args.replay))
    badges = {r["boss"]: int(r["badges"]) for path in args.csv for r in csv.DictReader(open(path, newline=""))}
    bosses = sorted({boss for boss, _ in new if boss in met}, key=lambda b: st.median(int(g["at"]) for g in met[b]))
    fights = sum(n for _, n in new.values())
    show = lambda value: "-" if value is None else f"{value:.0f}"
    lines = [f"# The simulator against the real games of round `{args.tag}`", "",
             f"Made by `python3 agents/sim/fit.py {args.tag} ...` from {fights:,} simulated fights and the first tries of "
             f"{len({g['run'] for g in games})} real games ({len(fought)} types). Win rates in percent. **As played**: the team has as many of the mentor's Pokémon as the real ones had, without "
             "his TMs, and begins the fight with the HP the real ones had; this is the column that should match. **Full advice**: all his Pokémon with their TMs. **None**: none of them. The three differ in nothing else. "
             "**Gap**: points between the real rate and the one as played (for a boss without advice, the only one)."
             + " The game heals the party before every fight with the rival or Wally since these games were played, and the simulator fights those at full HP. Where the games came to one worn out, "
             "the row is marked * with the HP they had: the real rate there is too low to compare, and it is left out of the means."
             + (" **Replay**: the simulator fights with the real games' own teams." if replay else "")
             + (" **Before**: an earlier simulation, and the points to the nearer of its two columns (0 between them)." if old else ""), "",
             "| Boss | real | games | as played | full advice | none | gap |" + (" replay |" if replay else "") + (" before: with | without | gap |" if old else ""),
             "|" + "---|" * (7 + bool(replay) + 3 * bool(old))]
    gaps = defaultdict(list)
    for boss in bosses:
        real = 100 * sum(int(g["won"]) for g in met[boss]) / len(met[boss])
        played, on, off, only = (percent(new.get((boss, way))) for way in ("played", "on", "off", "-"))
        main = only if only is not None else played
        was = [percent(old.get((boss, way))) for way in ("on", "off", "-")]
        found = (gap(real, [main]), gap(real, [on, off, only]), gap(real, was), gap(real, [percent(replay.get((boss, "-")))]))
        part = next(name for name, stages in PARTS.items() if badges[boss] in stages)
        began = st.mean(int(word.split("/")[6]) for g in met[boss] for word in g["slots"].split())  # percent of HP
        healed = boss.startswith(HEALED) and began < 98
        if not healed:
            gaps[part].append(found)
        lines.append(f"| {boss}{f' * ({began:.0f}% HP)' if healed else ''} | {real:.0f} | {len(met[boss])} | {show(main)} | {show(on)} | {show(off)} | {show(found[0])} |"
                     + (f" {show(percent(replay.get((boss, '-'))))} |" if replay else "")
                     + (f" {show(was[2] if was[2] is not None else was[0])} | {show(was[1])} | {show(found[2])} |" if old else ""))
    lines += ["", "| Mean gap | bosses | as played | to the nearer column |" + (" before, the same way |" if old else "") + (" replay |" if replay else ""),
              "|" + "---|" * (4 + bool(old) + bool(replay))]
    mean = lambda values: f"{st.mean(v for v in values if v is not None):.0f}" if any(v is not None for v in values) else "-"
    for part, found in [*gaps.items(), ("all", [g for part in gaps.values() for g in part])]:
        lines.append(f"| {part} | {len(found)} | " + " | ".join(mean([g[k] for g in found]) for k in (0, 1, *([2] if old else []), *([3] if replay else []))) + " |")

    # The types: each one's mean over the bosses, as played where that was fought, else the middle of the two columns.
    def by_type(source: dict) -> dict:
        out = {}
        for t in types:
            means = []
            for boss in bosses:
                played = percent(source.get((boss, "played", t)))
                known = [played] if played is not None else [p for p in (percent(source.get((boss, way, t))) for way in ("on", "off", "-")) if p is not None]
                if known:
                    means.append(st.mean(known))
            out[t] = st.mean(means) if means else None
        return out

    types = sorted({g["type"] for g in games})
    wins = {t: [int(g["won"]) for g in games if g["type"] == t and g["boss"] in bosses] for t in types}
    cell = lambda r: (r["boss"], r["advice"], r["type"])
    real, now = {t: 100 * st.mean(w) for t, w in wins.items()}, by_type(rates(args.csv, fought, cell))
    was = by_type(rates(args.before, fought, cell)) if args.before else {}
    shared = [t for t in types if now[t] is not None]
    lines += ["", "## The types", "",
              f"Each type's rate over the same bosses, best first in the real games ({min(map(len, wins.values()))} to {max(map(len, wins.values()))} first tries a type, so a real rate "
              f"is good to about {50 / st.mean(map(len, wins.values())) ** 0.5:.0f} points).", ""]
    spread = st.pstdev(real[t] for t in shared)
    chance = st.mean((real[t] * (100 - real[t]) / len(wins[t])) ** 0.5 for t in shared)
    if spread < 1.5 * chance:
        lines += [f"**The real games cannot rank the types**: their rates are {spread:.0f} points apart (standard deviation) and chance alone would put them {chance:.0f} apart, so the "
                  "agreement below says little about the simulator.", ""]
    if len(shared) > 2:
        order = [real[t] for t in shared]
        lines += [f"The two orders agree at {st.correlation(ranks(order), ranks([now[t] for t in shared])):.2f} (rank correlation; 1 is the same order, 0 none)"
                  + (f", before {st.correlation(ranks(order), ranks([was[t] for t in shared])):.2f}" if was and all(was[t] is not None for t in shared) else "") + ".", ""]
    lines += ["| Type | real | simulator | before |", "|---|---|---|---|"]
    lines += [f"| {t.capitalize()} | {real[t]:.0f} | {show(now[t])} | {show(was.get(t))} |" for t in sorted(shared, key=lambda t: -real[t])]
    out = Path(args.out) if args.out else RESULTS / f"sim_fit_{args.tag}.md"
    out.write_text("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
