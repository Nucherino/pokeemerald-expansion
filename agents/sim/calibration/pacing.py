"""Where players stand when they first meet each boss, beside what was measured there (lever 5, how levels come):

    python3 agents/sim/calibration/pacing.py [CSV…] [--real PATH] [--out DIR]

From real_levels.py's real_levels.csv (round 5's first tries): for each boss the share that began above the boss's ace,
at it, 1-2 below, 3-4 below and further, the median level step, and the mentor's advice they had. CSVs add what the
simulator measured there:
- a controlled run: the rate of each of those steps over all 18 types, at each advice step. A step the run did not
  fight is blank and named;
- runs fought at the levels players arrived with and `--offsets`: the rate at each offset from those levels.
No rate is made by weighting others by how often players stood somewhere: the shares and the rates stand side by side.
What-if fights (with switches) are left out. Writes PACING.md, pacing.csv and pacing.json in --out, else prints.
"""
import argparse
import csv
import json
import statistics
import sys
from collections import Counter
from dataclasses import replace
from pathlib import Path

import cells as C
import data
import report
import stats
import targets
import writing

REAL = data.RESULTS / "calibration_r5t" / "real_levels.csv"
STEPS = ("over", "at", "below_1_2", "below_3_4", "far_below")  # targets.json's level steps, from above the ace down
ADVICE = ("full", "partial", "none")  # as a controlled run fights them
PLAYED = ("as_played", "full", "none", "partial")  # as a played run names them
COLUMNS = ("boss", "source", "step", "advice", "config", "games", "of", "share", "won", "median_delta",
           "fights", "wins", "rate", "low", "high", "types")


# -- the real players --

def read_real(path: Path, rules: targets.Targets) -> dict:
    """{boss: [(delta, advice or "", games, won)]}."""
    out = {}
    with open(path, newline="") as file:
        for row in csv.DictReader(file):
            out.setdefault(row["boss"], []).append((int(row["delta"]), row["advice"], int(row["games"]), int(row["won"])))
    return out


def real_rows(boss: str, found: list, rules: targets.Targets) -> list[dict]:
    games = sum(n for *_, n, _ in found)
    share = lambda n, of: 100 * n / of if of else None
    median = statistics.median(delta for delta, _, n, _ in found for _ in range(n))
    out = [dict(boss=boss, source="real", step="", advice="", games=games, won=sum(won for *_, won in found), median_delta=median)]
    for step in STEPS:
        own = [f for f in found if rules.level_of(f[0]) == step]
        n = sum(f[2] for f in own)
        out.append(dict(boss=boss, source="real", step=step, advice="", games=n, of=games, share=share(n, games), won=sum(f[3] for f in own)))
    advised = sum(n for _, advice, n, _ in found if advice)
    if advised:  # away from the Gyms the advice the player had is not known
        for advice in ADVICE:
            own = [f for f in found if f[1] == advice]
            n = sum(f[2] for f in own)
            out.append(dict(boss=boss, source="real", step="", advice=advice, games=n, of=advised, share=share(n, advised),
                            won=sum(f[3] for f in own)))
    return out


# -- what was measured --

def measured_rows(fights: list, blocked: dict, rules: targets.Targets) -> list[dict]:
    """A boss's cells over all types: from controlled fights by level step, from played ones by offset."""
    controlled = [f for f in fights if f.delta is not None]
    played = [replace(f, level=f"{f.offset:+d}") for f in fights if f.delta is None]
    out = []
    for source, own in (("controlled", controlled), ("offset", played)):
        gone = set().union(*(C.no_step(found, rules) for (_, setting), found in blocked.items() if not setting))
        for cell in C.measured(own, {}, rules, gone if source == "controlled" else frozenset()):
            if cell.boss != C.ALL and cell.type == C.ALL and cell.matchup == C.ALL:
                out.append(dict(boss=cell.boss, source=source, step=cell.level, advice=cell.advice, config=cell.config,
                                fights=cell.fights, wins=cell.wins, rate=cell.rate, low=cell.low, high=cell.high, types=cell.types))
    return out


def signed(delta: float) -> str:
    return f"{delta:+g}" if delta else "0"


def measure(row: dict) -> str:
    words = f"{writing.whole(row['rate'])} ({writing.whole(row['low'])}–{writing.whole(row['high'])})"
    have, wanted = row["types"].split("/")
    return words if have == wanted else f"{words}, {have} of {wanted} types"


def rate_of(rows: list, **want) -> str:
    """The measured cell for one boss, step and advice; two configurations stand side by side, never added."""
    found = [r for r in rows if all(r[k] == v for k, v in want.items())]
    if len(found) < 2:
        return measure(found[0]) if found else ""
    return "; ".join(f"{measure(r)} [{r['config']}]" for r in found)


# -- words --

def words(real: dict, rows: list, rules: targets.Targets, source: str, inputs: list, left_out: dict) -> str:
    bosses = data.story_order({*real, *(r["boss"] for r in rows)})
    titles = [rules.labels[s] for s in STEPS]
    share = lambda r: "" if r is None else f"{r['share']:.0f}%"
    out = ["# Where players stand, and what was measured there", "",
           f"Made by `agents/sim/calibration/pacing.py`. Real players: the first tries in `{source}`, the median level of the "
           "Pokémon that could fight against the boss's highest. "
           + (f"Measured: {len(inputs)} simulator CSV file{'s' * (len(inputs) > 1)}, all 18 types counted equally (not in the "
              "shares players chose them), first-try wins in percent with the 95% interval." if inputs else "No simulator CSV given.")
           + " Nothing is weighted or worked out from other rates."]
    for why, n in sorted(left_out.items()):
        out.append(f"- {n:,} rows left out: {why}.")
    out += ["", "## Where they stood", "",
            "Shares of the boss's first tries. Median step: levels from the ace. Advice: of the mentor's, at the Gyms only.", ""]
    table = []
    for boss in bosses:
        own = real.get(boss)
        if not own:
            table.append([data.label(boss), 0, *[""] * (len(STEPS) + 1 + len(ADVICE))])
            continue
        found = real_rows(boss, own, rules)
        by = {(r["step"], r["advice"]): r for r in found}
        table.append([data.label(boss), by["", ""]["games"], *(share(by[s, ""]) for s in STEPS), signed(by["", ""]["median_delta"]),
                      *(share(by.get(("", a))) for a in ADVICE)])
    out += writing.table(["boss", "first tries", *titles, "median step", *(writing.ADVICE_WORDS[a] for a in ADVICE)], table)

    controlled = [r for r in rows if r["source"] == "controlled"]
    if controlled:
        out += ["", "## The measured rate at those steps", "",
                "Real: the share of first tries at the step, and how many of them were won. The three rates are the controlled "
                "run's at that step; blank where it did not fight it.", ""]
        table = []
        for boss in bosses:
            found = {r["step"]: r for r in real_rows(boss, real[boss], rules) if r["step"]} if boss in real else {}
            fought = [s for s in STEPS if any(r["boss"] == boss and r["step"] == s for r in controlled)]
            for step in STEPS:
                stood = found.get(step)
                if step not in fought and not (stood and stood["games"]):
                    continue
                table.append([data.label(boss), rules.labels[step].lower(), share(stood),
                              f"{stood['won']}/{stood['games']}" if stood and stood["games"] else "",
                              *(rate_of(controlled, boss=boss, step=step, advice=a) for a in ADVICE)])
        out += writing.table(["boss", "step", "real share", "real won", *(writing.ADVICE_WORDS[a] for a in ADVICE)], table)
        never = [rules.labels[s].lower() for s in STEPS if not any(r["step"] == s for r in controlled)]
        some = [f"{data.label(b)} ({', '.join(rules.labels[s].lower() for s in missing)})" for b in bosses
                if (missing := [s for s in STEPS if rules.labels[s].lower() not in never
                                and any(r["boss"] == b for r in controlled)
                                and not any(r["boss"] == b and r["step"] == s for r in controlled)])]
        if never:
            out += ["", f"Not fought by the controlled run, at any boss: {', '.join(never)}."]
        if some:
            out += ["", f"Not fought at some bosses: {'; '.join(some)}."]

    offsets = [r for r in rows if r["source"] == "offset"]
    if offsets:
        out += ["", "## At the levels players arrived with, moved by an offset", "",
                "Offset: levels added to the level players arrived with (not against the ace).", ""]
        advice = [a for a in PLAYED if any(r["advice"] == a for r in offsets)]
        keys = sorted({(r["boss"], int(r["step"])) for r in offsets}, key=lambda k: (bosses.index(k[0]), -k[1]))
        out += writing.table(["boss", "offset", *(writing.ADVICE_WORDS[a] for a in advice)],
                             [[data.label(boss), f"{offset:+d}" if offset else "0",
                               *(rate_of(offsets, boss=boss, step=f"{offset:+d}", advice=a) for a in advice)] for boss, offset in keys])
    return "\n".join(out) + "\n"


def make(settings: dict, inputs: list | None = None, real_path: Path | None = None) -> tuple[str, list]:
    """(PACING.md's text, pacing.csv's rows) from pacing.json's settings; `inputs` and `real_path` are the files to
    read where the names in the settings cannot find them (files outside the repository)."""
    rules = targets.load()
    inputs = data.expand([report.ROOT / name for name in settings["inputs"]]) if inputs is None else inputs
    real = read_real(real_path or report.ROOT / settings["real"], rules)
    blocked = {}
    fights, left_out = data.read_fights(inputs, rules.level_of, by_run=blocked, offsets=True) if inputs else ([], Counter())
    if switched := sum(bool(f.setting) for f in fights):
        left_out["with switches: not the game as it is"] = switched
    fights = [f for f in fights if not f.setting]
    measured = measured_rows(fights, blocked, rules)
    rows = [r for boss in data.story_order(real) for r in real_rows(boss, real[boss], rules)] + measured
    records = [[writing.cell_text(r.get(name)) for name in COLUMNS] for r in rows]
    return words(real, measured, rules, settings["real"], inputs, left_out), records


def write(out: Path, text: str, records: list):
    (out / "PACING.md").write_text(text)
    with open(out / "pacing.csv", "w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerows([COLUMNS, *records])


def main(argv: list | None = None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", nargs="*", help="simulator CSVs: controlled, or played with --offsets")
    parser.add_argument("--real", default=str(REAL), help="real_levels.py's real_levels.csv")
    parser.add_argument("--out")
    args = parser.parse_args(argv)
    try:
        inputs = data.expand(args.csv)
        settings = {"inputs": [report.relative(p) for p in inputs], "real": report.relative(Path(args.real))}
        text, records = make(settings, inputs, Path(args.real))
    except (ValueError, FileNotFoundError) as error:
        sys.exit(str(error))
    if not args.out:
        print(text)
        return
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    write(out, text, records)
    (out / "pacing.json").write_text(json.dumps(settings, indent=1) + "\n")
    print(f"{len(records):,} rows -> {out}")


if __name__ == "__main__":
    main()
