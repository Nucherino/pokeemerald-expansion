"""Strong, neutral or weak for each boss and type: python3 agents/sim/calibration/matchup.py [CSV…]

The rule of targets.json, read from the owner's baseline grid (50 fights a cell): a type 10 points or more above that
boss's rate over all types is strong, 10 or more below is weak, the rest is neutral. A cell is unsure where its own
Wilson 95% interval reaches to both sides of one of the two lines: fifty other fights could class it differently. The
rate over all types (900 fights) is taken as the line it is.

The class from the owner's grid is preliminary, and it is the one the bands are read with unless `--matchups` says
otherwise. With CSVs, a boss and type with 250 or more as-played fights of one configuration is read again from them:
its rate against the mean of the 18 types' rates there (all 18 have to be measured). Both are shown.

**The owner's choice (Dec 29): the classes are read from the measured run's fights without advice.** They are saved in
`matchups_measured.csv` (`python3 agents/sim/calibration/matchup.py --save agents/results/sim_ctl_*.csv.gz`), and
`--matchups measured`, the default of report.py, plan.py and levers.py, reads them from there, so that a small run
(a lever run, a re-check) is read with the same classes as the measured one. `--matchups baseline` is the grid's.

`--matchups none` or `--matchups all` (report.py, plan.py, levers.py) reads the classes from the controlled fights given
instead, by the same rule: `none` from the fights without advice (the type's own standing, before the mentor helps),
`all` from every advice step together. A type's rate is the mean of its rates at the three level steps, the line is
the mean of the 18 types' rates. A boss is read that way only when every type has `--matchup-fights` fights or more
(250 unless said); a boss that is not keeps the grid's classes, and the report names it.
"""
import csv
import sys
from collections import Counter, defaultdict

import data
import stats
import targets


def classify(rate: float, fights: int, over_all: float, points: int) -> tuple[str, bool]:
    """(matchup, unsure)."""
    strong_from, weak_to = over_all + points, over_all - points
    low, high = stats.wilson(rate * fights / 100, fights)
    kind = "strong" if rate >= strong_from else "weak" if rate <= weak_to else "neutral"
    return kind, low < strong_from <= high or low <= weak_to < high


def from_baseline(fights: int | None = None) -> dict:
    """{(boss, type): (matchup, unsure)} of every cell of the owner's grid."""
    rules = targets.load()
    fights = fights or rules.sample_sizes["historical"]
    cells, over_types, _ = data.read_grid()
    return {(boss, t): classify(rate, fights, over_types[boss], rules.points) for (boss, t), rate in cells.items()}


def reread(fights: list, rules: targets.Targets | None = None) -> tuple[dict, int]:
    """({(boss, type): [{config, fights, rate, over_all, matchup, unsure}]}, cells with fights enough that could not be
    read because not every type of their boss was fought as played)."""
    rules = rules or targets.load()
    enough = rules.sample_sizes["exploratory"]
    found = defaultdict(lambda: defaultdict(list))  # (config, setting, boss) -> type -> wins
    for f in fights:
        if f.advice == "as_played" and f.level == data.ARRIVED:
            found[*f.run, f.boss][f.type].append(f.won)
    out, unread = defaultdict(list), 0
    for (config, setting, boss), types in sorted(found.items()):
        if setting:
            config = f"{config} ({setting})"
        if len(types) < len(data.TYPES):
            unread += sum(len(won) >= enough for won in types.values())
            continue
        over_all = sum(stats.rate(sum(won), len(won)) for won in types.values()) / len(types)
        for type_name, won in types.items():
            if len(won) >= enough:
                rate = stats.rate(sum(won), len(won))
                kind, unsure = classify(rate, len(won), over_all, rules.points)
                out[boss, type_name].append(dict(config=config, fights=len(won), rate=rate, over_all=over_all, matchup=kind, unsure=unsure))
    return dict(out), unread


HOW = ("measured", "baseline", "none", "all")
ADVICE_OF = {"none": ("none",), "all": ("full", "partial", "none")}
MEASURED = data.HERE / "matchups_measured.csv"  # the owner's choice (Dec 29): the classes of the measured run, without advice
SAVED_WITH = 150  # fights a boss and type: the measured run has 180 or more without advice (60 at the ace, 30 a level below)


def from_controlled(fights: list, rules: targets.Targets, how: str, enough: int | None = None) -> tuple[dict, list]:
    """({(boss, type): (matchup, unsure)} with the grid's class for a boss the controlled fights cannot class,
    [those bosses])."""
    enough = rules.sample_sizes["exploratory"] if enough is None else enough
    found = defaultdict(lambda: defaultdict(lambda: defaultdict(list)))  # boss -> type -> level -> wins
    runs = set()
    for f in fights:
        if f.delta is not None and f.advice in ADVICE_OF[how]:
            found[f.boss][f.type][f.level].append(f.won)
            runs.add(f.run)
    if len(runs) > 1:
        raise ValueError(f"matchups cannot be read from fights of {len(runs)} configurations or lever settings: give --config")
    out, kept = from_baseline(), []
    for boss in data.STORY:
        types = found.get(boss, {})
        if len(types) < len(data.TYPES) or any(sum(map(len, levels.values())) < enough for levels in types.values()):
            kept.append(boss)
            continue
        rates = {t: sum(stats.rate(sum(won), len(won)) for won in levels.values()) / len(levels) for t, levels in types.items()}
        over_all = sum(rates.values()) / len(rates)
        for t, rate in rates.items():
            out[boss, t] = classify(rate, sum(map(len, types[t].values())), over_all, rules.points)
    return out, kept


def save_measured(paths) -> tuple[int, list]:
    """Writes matchups_measured.csv from a measured run: (cells written, bosses left with the grid's class)."""
    rules = targets.load()
    fights, _ = data.read_fights(paths, rules.level_of)
    classes, kept = from_controlled([f for f in fights if not f.setting], rules, "none", SAVED_WITH)
    with open(MEASURED, "w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["boss", "type", "matchup", "unsure", "from"])
        for boss in data.STORY:
            for t in data.TYPES:
                kind, unsure = classes[boss, t]
                writer.writerow([boss, t, kind, "yes" if unsure else "", "historical grid" if boss in kept else "measured, no advice"])
    return len(classes), kept


def from_saved() -> dict:
    """{(boss, type): (matchup, unsure)} as matchups_measured.csv holds them."""
    with open(MEASURED, newline="") as file:
        return {(r["boss"], r["type"]): (r["matchup"], r["unsure"] == "yes") for r in csv.DictReader(file)}


def choose(how: str, fights: list, rules: targets.Targets, enough: int | None = None) -> tuple[dict, str]:
    """(the classes the bands are read with, words for the report saying where they come from)."""
    if how == "measured":
        return from_saved(), "From the measured run's fights without advice (the owner's choice, Dec 29; `matchups_measured.csv`)"
    if how == "baseline":
        return from_baseline(), "From the historical grid (50 fights a cell)"
    classes, kept = from_controlled(fights, rules, how, enough)
    words = ("From the controlled fights without advice" if how == "none" else "From the controlled fights at every advice step")
    words += f", {enough or rules.sample_sizes['exploratory']} or more a boss and type"
    if kept:
        words += f" (from the historical grid, for want of fights: {', '.join(data.label(b) for b in kept)})"
    return classes, words


def main() -> None:
    if sys.argv[1:2] == ["--save"]:
        cells, kept = save_measured(sys.argv[2:])
        print(f"{cells} classes -> {MEASURED}" + (f"; from the historical grid for want of fights: {', '.join(data.label(b) for b in kept)}" if kept else ""))
        return
    classes = from_baseline()
    print("boss                " + " ".join(f"{t[:4]:>5}" for t in data.TYPES))
    for boss in data.STORY:
        print(f"{data.label(boss):20}" + " ".join(f"{classes[boss, t][0][:1].upper() + ('?' if classes[boss, t][1] else ''):>5}"
                                                  for t in data.TYPES))
    count, unsure = Counter(k for k, _ in classes.values()), Counter(k for k, u in classes.values() if u)
    print(f"\n{len(classes)} cells (S strong, N neutral, W weak; ? unsure), preliminary: from the owner's 50 fights a cell")
    for kind in targets.MATCHUPS:
        print(f"{kind:8}{count[kind]:4}, of which unsure {unsure[kind]}")
    if sys.argv[1:]:
        fights, left_out = data.read_fights(sys.argv[1:])
        again, unread = reread(fights)
        for why in (data.TWICE, data.DISAGREED):
            if left_out[why]:
                print(f"{left_out[why]:,} rows dropped: {why}")
        print(f"\n{len(again)} cells read again from 250 or more as-played fights ({unread} more lack the other types). Changed:")
        for (boss, type_name), readings in again.items():
            for r in readings:
                if r["matchup"] != classes[boss, type_name][0]:
                    print(f"  {data.label(boss)} {type_name.capitalize()}: {classes[boss, type_name][0]} -> {r['matchup']}"
                          f"{' (unsure)' if r['unsure'] else ''}: {r['rate']:.0f}% of {r['fights']} against {r['over_all']:.0f}% ({r['config']})")


if __name__ == "__main__":
    main()
