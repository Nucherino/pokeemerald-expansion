"""Check the calibration reports and the owner's tables: python3 agents/sim/calibration/check.py [DIR…]

DIR: report.py's output folders (default: every agents/results/calibration_*). Exit code 1 names what is wrong.
- the owner's tables: blanks are where they were, the grid's All Types is As Played;
- every row: rate is wins over fights, the interval is Wilson's, one configuration, no row twice;
- no historical row where the owner's table is blank;
- the report is what its own input files give now, so that no cell holds fights of two configurations.
"""
import csv
import json
import sys
from pathlib import Path

import cells as C
import data
import matchup
import stats
import targets
import writing

ROOT = data.HERE.parents[2]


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
        key = tuple(row[k] for k in ("source", "config", "boss", "type", "matchup", "advice", "level"))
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


def folder(path: Path) -> list[str]:
    saved = json.loads((path / "report.json").read_text())
    with open(path / "report.csv", newline="") as file:
        rows = list(csv.DictReader(file))
    wrong = row_faults(rows)
    inputs = [ROOT / p for p in saved["inputs"]]
    if missing := [str(p) for p in inputs if not p.exists()]:
        return wrong + [f"input files are gone, so the report cannot be made again: {', '.join(missing)}"]
    rules = targets.load()
    impossible = set()
    fights, _ = data.read_fights(inputs, rules.level_of, impossible)
    if saved.get("config"):
        fights = [f for f in fights if f.config == saved["config"]]
    classes, _ = matchup.choose(saved.get("matchups", "baseline"), fights, rules, saved.get("matchup_fights"))
    again = [[str(v) for v in writing.record(c)] for c in C.build(fights, rules, classes, impossible)]
    if again != [[row[k] for k in writing.COLUMNS] for row in rows]:
        wrong.append("report.csv is not what its input files give now: run report.py again")
    if [[str(v) for v in r] for r in saved["rows"]] != again:
        wrong.append("report.json is not what its input files give now: run report.py again")
    return wrong


def main(argv: list | None = None) -> None:
    words = sys.argv[1:] if argv is None else argv
    folders = [Path(w) for w in words] or sorted(p for p in data.RESULTS.glob("calibration_*") if p.is_dir())
    wrong = baseline()
    for path in folders:
        if not (path / "report.csv").exists() or not (path / "report.json").exists():
            wrong.append(f"{path}: no report.csv and report.json there")
            continue
        wrong += [f"{path.name}: {w}" for w in folder(path)]
    for line in wrong[:50]:
        print(line)
    print(f"{len(folders)} report folders checked, {len(wrong)} faults")
    sys.exit(1 if wrong else 0)


if __name__ == "__main__":
    main()
