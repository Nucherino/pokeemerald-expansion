"""Check the calibration reports and the owner's tables: python3 agents/sim/calibration/check.py [DIR…]

DIR: output folders of report.py, levers.py or pacing.py (default: every agents/results/calibration_*). Exit code 1
names what is wrong.
- the owner's tables: blanks are where they were, the grid's All Types is As Played;
- every row: rate is wins over fights, the interval is Wilson's, one configuration and lever setting, no row twice;
- no historical row where the owner's table is blank;
- levers.csv: every change is what its two sides give (the pairs that differ, or the two samples), a variant is one
  configuration set beside one base;
- the report is what its own input files give now, so that no cell holds fights of two configurations or two lever
  settings.
"""
import csv
import json
import sys
import tempfile
from pathlib import Path

import cells as C
import data
import levers
import matchup
import pacing
import report
import stats
import targets
import writing

KINDS = ("report", "levers", "pacing")  # each leaves KIND.csv and KIND.json


def baseline() -> list[str]:
    wrong = []
    grid, over_types, _ = data.read_grid()
    bosses = data.read_bosses()
    if len(grid) != len(data.STORY) * len(data.TYPES) or set(bosses) != set(data.STORY):
        wrong.append("the owner's tables: a boss or a cell is missing")
    for boss, given in bosses.items():
        blank = {name for name, value in given.items() if value is None}
        if blank != (set() if boss in data.GYMS else {"full", "none"}):
            wrong.append(f"baseline_r5t_bosses.csv: {boss}: blank are {sorted(blank) or 'none'} (Full and No Advice: blank away from the Gyms)")
        if given["as_played"] != over_types.get(boss):
            wrong.append(f"the owner's tables: {boss}: As Played {given['as_played']}, the grid's All Types {over_types.get(boss)}")
    return wrong


def close(text: str, value: float) -> bool:
    return text != "" and abs(float(text) - value) <= 0.006  # the CSV has two decimals


def row_faults(rows: list[dict]) -> list[str]:
    wrong, seen = [], set()
    names = {table: sim for sim, table in data.BOSSES}
    blanks = set()
    with open(data.HERE / "baseline_r5t_bosses.csv", newline="") as file:
        for row in csv.DictReader(file):
            blanks |= {(names[row["Boss"]], advice) for column, advice in
                       (("Real", "real"), ("As Played", "as_played"), ("Full Advice", "full"), ("No Advice", "none")) if not row[column].strip()}
    for n, row in enumerate(rows, 2):
        where = f"line {n} ({row['source']} {row['boss']} {row['type']} {row['matchup']} {row['advice']} {row['level']})"
        key = tuple(row.get(k, "") for k in ("source", "config", "levers", "profile", "boss", "type", "matchup", "advice", "level"))
        if key in seen:
            wrong.append(f"{where}: the row is there twice")
        seen.add(key)
        if row["source"] not in C.SOURCES:
            wrong.append(f"{where}: unknown source")
        if row["source"] == C.HISTORICAL and row["type"] == C.ALL and row["rate"] and (row["boss"], row["advice"]) in blanks:
            wrong.append(f"{where}: the owner's table is blank there")
        if not row["fights"]:
            if row["wins"] or (row["rate"] and row["source"] != C.HISTORICAL):
                wrong.append(f"{where}: wins or a rate without fights")
            continue
        fights = int(row["fights"])
        if not row["config"] or len(row["config"].split()) != 1:
            wrong.append(f"{where}: not exactly one configuration")
        if row["wins"]:
            wins = int(row["wins"])
            if int(row["losses"]) != fights - wins:
                wrong.append(f"{where}: wins and losses are not the fights")
            if not close(row["rate"], 100 * wins / fights):
                wrong.append(f"{where}: rate {row['rate']} is not {wins} of {fights}")
        elif row["source"] != C.HISTORICAL:
            wrong.append(f"{where}: fights without wins")
            continue
        else:
            wins = float(row["rate"]) * fights / 100
        low, high = stats.wilson(wins, fights)
        if not (close(row["low"], low) and close(row["high"], high)):
            wrong.append(f"{where}: the interval is not Wilson's ({low:.2f} to {high:.2f})")
    return wrong


def side_faults(row: dict, side: str) -> list[str]:
    """One side of a levers.csv row."""
    if not row[f"{side}_fights"]:
        return [f"{side}: numbers without fights"] if row[f"{side}_wins"] or row[f"{side}_rate"] else []
    fights, wins = int(row[f"{side}_fights"]), int(row[f"{side}_wins"])
    wrong = [] if close(row[f"{side}_rate"], 100 * wins / fights) else [f"{side}: rate {row[f'{side}_rate']} is not {wins} of {fights}"]
    low, high = stats.wilson(wins, fights)
    if not (close(row[f"{side}_low"], low) and close(row[f"{side}_high"], high)):
        wrong.append(f"{side}: the interval is not Wilson's ({low:.2f} to {high:.2f})")
    if row["band_low"]:
        away = stats.distance(100 * wins / fights, (float(row["band_low"]), float(row["band_high"])))
        if not close(row[f"{side}_distance"], away):
            wrong.append(f"{side}: distance {row[f'{side}_distance']} is not {away:.2f}")
    return wrong


def change_faults(row: dict) -> list[str]:
    """The change of a levers.csv row against its two sides."""
    if not row["read"]:
        return ["a change without both sides"] if row["change"] else []
    before, after = (int(row[f"{s}_fights"]) for s in ("before", "after"))
    won_before, won_after = int(row["before_wins"]), int(row["after_wins"])
    if row["read"] == levers.PAIRS:
        both, neither, only_before, only_after = (int(row[n]) for n in ("won_both", "lost_both", "only_before", "only_after"))
        pairs = int(row["pairs"])
        wrong = [] if pairs == both + neither + only_before + only_after == before == after and \
            (won_before, won_after) == (both + only_before, both + only_after) else ["the pairs are not what the two sides count"]
        change, low, high = stats.paired(only_before, only_after, pairs)
    else:
        wrong = []
        change, low, high = stats.difference(won_before, before, won_after, after)
    if not close(row["change"], 100 * won_after / after - 100 * won_before / before):
        wrong.append(f"change {row['change']} is not after less before")
    if not (close(row["change"], change) and close(row["change_low"], low) and close(row["change_high"], high)):
        wrong.append(f"the change is not what its {row['read']} give ({change:.2f}, {low:.2f} to {high:.2f})")
    return wrong


def lever_faults(rows: list[dict]) -> list[str]:
    wrong, seen, configs, bases = [], set(), {}, set()
    for n, row in enumerate(rows, 2):
        where = f"levers.csv line {n} ({row['variant']} {row['boss']} {row['type']} {row['matchup']} {row['advice']} {row['level']})"
        key = tuple(row[k] for k in ("variant", "boss", "type", "matchup", "advice", "level"))
        if key in seen:
            wrong.append(f"{where}: the row is there twice")
        seen.add(key)
        bases.add(row["base_config"])
        if configs.setdefault(row["variant"], row["config"]) != row["config"]:
            wrong.append(f"{where}: the variant has two configurations")
        if not row["variant"] or any(len(row[k].split()) != 1 for k in ("config", "base_config")):
            wrong.append(f"{where}: not one variant, configuration and base")
        wrong += [f"{where}: {w}" for w in side_faults(row, "before") + side_faults(row, "after") + change_faults(row)]
    if len(bases) > 1:
        wrong.append(f"levers.csv: {len(bases)} base configurations")
    return wrong


def pacing_faults(rows: list[dict]) -> list[str]:
    wrong = []
    for n, row in enumerate(rows, 2):
        where = f"pacing.csv line {n} ({row['source']} {row['boss']} {row['step']} {row['advice']})"
        if row["source"] == "real":
            if row["share"] and not close(row["share"], 100 * int(row["games"]) / int(row["of"])):
                wrong.append(f"{where}: share {row['share']} is not {row['games']} of {row['of']}")
            continue
        fights, wins = int(row["fights"]), int(row["wins"])
        low, high = stats.wilson(wins, fights)
        if not (close(row["rate"], 100 * wins / fights) and close(row["low"], low) and close(row["high"], high)):
            wrong.append(f"{where}: rate and interval are not {wins} of {fights}")
        if not row["config"] or len(row["config"].split()) != 1:
            wrong.append(f"{where}: not exactly one configuration")
    return wrong


def read_csv(path: Path) -> list[dict]:
    with open(path, newline="") as file:
        return list(csv.DictReader(file))


def gone(names: list) -> list[str]:
    missing = [name for name in names if not (report.ROOT / name).exists()]
    return [f"input files are gone, so it cannot be made again: {', '.join(missing)}"] if missing else []


def report_faults(path: Path) -> list[str]:
    saved = json.loads((path / "report.json").read_text())
    rows = read_csv(path / "report.csv")
    wrong = row_faults(rows)
    if missing := gone(saved["inputs"]):
        return wrong + missing
    rules = targets.load()
    impossible = set()
    fights, _ = data.read_fights([report.ROOT / p for p in saved["inputs"]], rules.level_of, impossible)
    if saved.get("config"):
        fights = [f for f in fights if f.config == saved["config"]]
    classes, _ = matchup.choose(saved.get("matchups", "baseline"), fights, rules, saved.get("matchup_fights"))
    cells = C.build(fights, rules, classes, impossible)
    names = writing.columns(cells)
    again = [[str(v) for v in writing.record(c, names)] for c in cells]
    if again != [[row.get(k, "") for k in names] for row in rows]:
        wrong.append("report.csv is not what its input files give now: run report.py again")
    if [[str(v) for v in r] for r in saved["rows"]] != again:
        wrong.append("report.json is not what its input files give now: run report.py again")
    return wrong


def differs(path: Path, again: Path, names: tuple, script: str) -> list[str]:
    return [f"{name} is not what its input files give now: run {script} again" for name in names
            if not (path / name).exists() or (path / name).read_bytes() != (again / name).read_bytes()]


def levers_faults(path: Path) -> list[str]:
    saved = json.loads((path / "levers.json").read_text())
    wrong = lever_faults(read_csv(path / "levers.csv"))
    if missing := gone(saved["base"] + saved["variants"]):
        return wrong + missing
    with tempfile.TemporaryDirectory() as folder_:
        levers.make(Path(folder_), saved, targets.load(), save=False)
        return wrong + differs(path, Path(folder_), ("levers.csv", "sensitivity.csv", "SENSITIVITY.md", "ADJUSTMENTS.md"), "levers.py")


def pacing_report_faults(path: Path) -> list[str]:
    saved = json.loads((path / "pacing.json").read_text())
    wrong = pacing_faults(read_csv(path / "pacing.csv"))
    if missing := gone([*saved["inputs"], saved["real"]]):
        return wrong + missing
    with tempfile.TemporaryDirectory() as folder_:
        pacing.write(Path(folder_), *pacing.make(saved))
        return wrong + differs(path, Path(folder_), ("pacing.csv", "PACING.md"), "pacing.py")


def folder(path: Path) -> list[str]:
    """Every kind of report the folder holds."""
    checks = dict(zip(KINDS, (report_faults, levers_faults, pacing_report_faults)))
    found = [k for k in KINDS if (path / f"{k}.csv").exists() or (path / f"{k}.json").exists()]
    wrong = []
    for kind in found or KINDS[:1]:
        if not (path / f"{kind}.csv").exists() or not (path / f"{kind}.json").exists():
            wrong.append(f"no {kind}.csv and {kind}.json there")
            continue
        wrong += checks[kind](path)
    return wrong


def saved_matchups() -> list[str]:
    """matchups_measured.csv is what the measured run's fights without advice give (where the run is in the checkout)."""
    run = sorted(data.RESULTS.glob("sim_ctl_*.csv.gz"))
    if not run:
        return []
    rules = targets.load()
    fights, _ = data.read_fights(run, rules.level_of)
    classes, _ = matchup.from_controlled([f for f in fights if not f.setting], rules, "none", matchup.SAVED_WITH)
    return [] if classes == matchup.from_saved() else ["matchups_measured.csv is not what agents/results/sim_ctl_*.csv.gz give: matchup.py --save"]


def main(argv: list | None = None) -> None:
    words = sys.argv[1:] if argv is None else argv
    folders = [Path(w) for w in words] or sorted(p for p in data.RESULTS.glob("calibration_*") if p.is_dir())
    wrong = baseline() + saved_matchups()
    for path in folders:
        wrong += [f"{path}: {w}" if w.startswith("no ") else f"{path.name}: {w}" for w in folder(path)]
    for line in wrong[:50]:
        print(line)
    print(f"{len(folders)} report folders checked, {len(wrong)} faults")
    sys.exit(1 if wrong else 0)


if __name__ == "__main__":
    main()
