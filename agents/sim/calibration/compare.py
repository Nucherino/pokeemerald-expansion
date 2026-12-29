"""Before and after a change, cell by cell:

    python3 agents/sim/calibration/compare.py BEFORE AFTER [--out DIR] [--before-config HASH] [--after-config HASH]

BEFORE and AFTER are sim.py CSVs: a file, a folder or a quoted glob. Each side is one configuration and one lever
setting (name the configuration if the files hold more); the two sides are set beside each other and never added.
AFTER may be a what-if run (levers.py reads such a run pair by pair, this reads two runs as two samples). A change
counts only when the 95% interval of the difference (Newcombe's) leaves out 0: then, for a cell with a band, "better"
is closer to the band and "worse" farther from it; without a band it is "up" or "down". Writes COMPARE.md and
compare.csv in --out, else prints.
"""
import argparse
import csv
import sys
from collections import Counter
from pathlib import Path

import cells as C
import data
import matchup
import stats
import targets
import writing

COLUMNS = ("boss", "type", "matchup", "advice", "level", "before_fights", "before_wins", "before_rate", "before_low", "before_high",
           "after_fights", "after_wins", "after_rate", "after_low", "after_high", "change", "change_low", "change_high",
           "band_low", "band_high", "verdict", "before_config", "after_config", "before_levers", "after_levers")
SHOWN = 30


def side(paths: str, config: str | None, rules) -> tuple[list, set]:
    """(the fights, the level steps no team can stand at) of one configuration and lever setting."""
    blocked = {}
    fights, left_out = data.read_fights([paths], rules.level_of, by_run=blocked)
    for why in (data.TWICE, data.DISAGREED):
        if left_out[why]:
            print(f"{paths}: {left_out[why]:,} rows dropped: {why}", file=sys.stderr)
    if config:
        fights = [f for f in fights if f.config == config]
    if not fights:
        raise ValueError(f"no fight to count in {paths}")
    runs = sorted({f.run for f in fights})
    if len(runs) > 1:
        named = ", ".join(" ".join(filter(None, run)) for run in runs)
        raise ValueError(f"{paths} holds {len(runs)} configurations or lever settings ({named}): name one")
    return fights, C.no_step(blocked.get(runs[0], set()), rules)


def cells_of(fights: list, matchups: dict, rules, gone: set) -> dict:
    return {c.key: c for c in C.measured(fights, matchups, rules, gone)}


def judge(old: C.Cell, new: C.Cell) -> dict:
    change, low, high = stats.difference(old.wins, old.fights, new.wins, new.fights)
    sure = low > 0 or high < 0
    if not sure:
        verdict = "no clear change"
    elif old.band is None:
        verdict = "up" if change > 0 else "down"
    else:
        was, now = abs(stats.distance(old.rate, old.band)), abs(stats.distance(new.rate, new.band))
        verdict = "better" if now < was else "worse" if now > was else "same, inside the band" if not now else "moved"
    return {"old": old, "new": new, "change": change, "low": low, "high": high, "verdict": verdict}


def compare(before: dict, after: dict) -> list:
    """The cells both sides measured. A pool that lacks a member on either side is left out, and so is one whose
    sides pool different numbers of types."""
    out = []
    for key in sorted(set(before) & set(after)):
        old, new = before[key], after[key]
        if C.INCOMPLETE not in (old.status, new.status) and old.types == new.types:
            out.append(judge(old, new))
    return out


def record(row: dict) -> list:
    old, new = row["old"], row["new"]
    two = lambda v: round(v, 2)
    return [old.boss, old.type, old.matchup, old.advice, old.level,
            old.fights, old.wins, two(old.rate), two(old.low), two(old.high), new.fights, new.wins, two(new.rate), two(new.low), two(new.high),
            two(row["change"]), two(row["low"]), two(row["high"]), *(old.band or ("", "")), row["verdict"], old.config, new.config,
            old.levers, new.levers]


def run_words(cell: C.Cell) -> str:
    what = f"with `{cell.setting}`" + (f" (`{cell.levers}`)" if cell.profile and cell.levers else "") if cell.setting else "the game as it is"
    return f"`{cell.config}`, {what}"


def words(rows: list, only: tuple, rules) -> str:
    def lines(found: list) -> list:
        return writing.table(["cell", "before", "after", "change", "band"],
                             [[writing.place(r["old"], rules), writing.measure(r["old"]), writing.measure(r["new"]), f"{r['change']:+.0f}",
                               writing.band_words(r["old"].band) if r["old"].band else "–"] for r in found[:SHOWN]]) + (
                                   ["", f"{len(found) - SHOWN} more in `compare.csv`."] if len(found) > SHOWN else [])

    def farther(row):  # how far the move took it from its band
        band = row["old"].band
        return abs(stats.distance(row["new"].rate, band)) - abs(stats.distance(row["old"].rate, band))

    count = Counter(r["verdict"] for r in rows)
    out = ["# Before and after", "", f"{len(rows):,} cells measured on both sides; {only[0]:,} only before, {only[1]:,} only after.",
           *(["", f"Before: {run_words(rows[0]['old'])}. After: {run_words(rows[0]['new'])}."] if rows else []), "", ", ".join(f"{n:,} {v}" for v, n in sorted(count.items())) + ".", ""]
    worse = sorted((r for r in rows if r["verdict"] == "worse"), key=farther, reverse=True)
    better = sorted((r for r in rows if r["verdict"] == "better"), key=farther)
    moved = sorted((r for r in rows if r["verdict"] in ("up", "down")), key=lambda r: -abs(r["change"]))
    out += ["## Got worse (farther from the band)", ""] + (lines(worse) if worse else ["None."])
    out += ["", "## Got better", ""] + (lines(better) if better else ["None."])
    if moved:
        out += ["", "## Moved, without a band to judge by", ""] + lines(moved)
    return "\n".join(out) + "\n"


def main(argv: list | None = None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("before")
    parser.add_argument("after")
    parser.add_argument("--before-config")
    parser.add_argument("--after-config")
    parser.add_argument("--out")
    args = parser.parse_args(argv)
    rules, matchups = targets.load(), matchup.from_baseline()
    try:
        before_fights, before_gone = side(args.before, args.before_config, rules)
        after_fights, after_gone = side(args.after, args.after_config, rules)
    except (ValueError, FileNotFoundError) as error:
        sys.exit(str(error))
    gone = before_gone | after_gone  # what one side cannot have (a switch may take it away) is left out of both sides' pools
    before, after = (cells_of(f, matchups, rules, gone) for f in (before_fights, after_fights))
    rows = compare(before, after)
    text = words(rows, (len(set(before) - set(after)), len(set(after) - set(before))), rules)
    if not args.out:
        print(text)
        return
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    (out / "COMPARE.md").write_text(text)
    with open(out / "compare.csv", "w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerows([COLUMNS, *map(record, rows)])
    print(f"{len(rows):,} cells compared -> {out}")


if __name__ == "__main__":
    main()
