# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow>=10.1"]
# ///
"""The simulator's results against the owner's bands:

    uv run agents/sim/calibration/report.py CSV… --out DIR [--config HASH] [--no-pictures]

CSV is sim.py's output: files, folders or quoted globs. DIR gets report.csv and report.json (a row a cell),
dashboard.csv, matchups.csv, TABLES.md (the 27-cell tables), REPORT.md and the pictures, PNG and SVG. --config reads only one
configuration's fights. A cell nothing measured says "not measured". The same input gives the same files.
"""
import argparse
import sys
from pathlib import Path

import cells as C
import data
import matchup
import targets
import writing


ROOT = data.HERE.parents[2]


def relative(path: Path) -> str:
    resolved = path.resolve()
    return str(resolved.relative_to(ROOT)) if resolved.is_relative_to(ROOT) else path.name


def same_as_baseline(found: list) -> int:
    """How many as-played cells were measured, if every one equals the owner's grid (0: not so)."""
    grid, _, _ = data.read_grid()
    own = [c for c in found if c.source == C.MEASURED and c.advice == "as_played" and c.level == data.ARRIVED
           and c.boss != C.ALL and c.type != C.ALL]
    return len(own) if len(own) == len(grid) and all(writing.whole(c.rate) == grid[c.boss, c.type] for c in own) else 0


def squares(now: dict, advice: str, level: str, bosses: list, few: int) -> tuple:
    """(row labels, column labels, {(row, column): Square}) of one heatmap."""
    from pictures import Square

    words = {"NORMAL": "Norm", "FIGHTING": "Fight", "FLYING": "Fly", "POISON": "Pois", "GROUND": "Grnd", "ROCK": "Rock", "BUG": "Bug",
             "GHOST": "Ghost", "STEEL": "Steel", "FIRE": "Fire", "WATER": "Water", "GRASS": "Grass", "ELECTRIC": "Elec",
             "PSYCHIC": "Psy", "ICE": "Ice", "DRAGON": "Drag", "DARK": "Dark", "FAIRY": "Fairy", C.ALL: "All"}
    columns = [*data.TYPES, C.ALL]
    rows, out = [], {}
    for boss in (*bosses, C.ALL):
        name = "All bosses" if boss == C.ALL else data.label(boss)
        rows.append(name)
        for type_name in columns:
            key = (boss, type_name, C.ALL if type_name == C.ALL else "", advice, level)
            found = now.get(key, [])
            if len(found) > 1:
                square = Square(word=f"x{len(found)}")
            elif (found and found[0].status == C.NO_CELL) or (not found and boss != C.ALL and not C.exists(boss, advice)):
                square = Square(word="n/a")
            elif not found or found[0].status == C.INCOMPLETE:
                square = Square()
            else:
                square = Square(found[0].rate, found[0].fights < few)
            out[name, words[type_name]] = square
    return rows, [words[t] for t in columns], out


def draw(out: Path, cells: list, rules: targets.Targets) -> list:
    """The pictures for everything that was measured; [(file stem, what it is)]."""
    import pictures

    now, then = C.index(cells, C.MEASURED), C.index(cells, C.HISTORICAL)
    measured = [c for c in cells if c.source == C.MEASURED and c.fights and c.boss != C.ALL and c.type != C.ALL]
    have = {(c.advice, c.level) for c in measured}
    bosses = data.story_order({*data.STORY, *(c.boss for c in measured)})
    few, made = rules.sample_sizes["exploratory"], []
    for level in (data.ARRIVED, *rules.deltas):
        for advice in ("as_played", *targets.ADVICE):
            if (advice, level) not in have:
                continue
            name = f"heatmap_{advice}_{level}"
            title = (writing.ADVICE_WORDS[advice].capitalize() + " · "
                     + ("levels players arrived with" if level == data.ARRIVED else rules.labels[level].lower()))
            subtitle = "Simulator, first-try wins, measured (%). " + (
                "Levels as real players arrived; not set against the ace." if level == data.ARRIVED else
                "Party's median level against the boss's ace.")
            rows, columns, shown = squares(now, advice, level, bosses, few)
            pictures.heatmap(title, subtitle, rows, columns, shown, f"dot: under {few} fights").save(out / name)
            made.append((name, title))

    for level in (data.ARRIVED, rules.steps[0]):
        series, rows = [], [data.label(b) for b in data.STORY]
        wanted = ([("real", "Real players", then), ("as_played", "As played", now)] if level == data.ARRIVED else []) + \
                 [("full", "Full advice", now), ("partial", "Partial advice", now), ("none", "No advice", now)]
        for advice, words, source in wanted:
            values = {}
            for boss in data.STORY:
                found = source.get((boss, C.ALL, C.ALL, advice, level), [])
                if len(found) == 1 and found[0].status != C.INCOMPLETE and found[0].rate is not None:
                    values[data.label(boss)] = (found[0].rate, found[0].low, found[0].high)
            if values:
                series.append((advice, words, values))
        if not any(name != "real" for name, _, _ in series):
            continue
        name = f"difficulty_{level}"
        title = "Through the story · " + ("levels players arrived with" if level == data.ARRIVED else rules.labels[level].lower())
        pictures.curve(title, "First-try wins over all types.", rows, series).save(out / name)
        made.append((name, title))
    return made


def main(argv: list | None = None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("csv", nargs="+")
    parser.add_argument("--out", required=True)
    parser.add_argument("--config", help="count only this configuration's fights")
    parser.add_argument("--no-pictures", action="store_true")
    parser.add_argument("--matchups", choices=matchup.HOW, default="measured", help="where strong, neutral and weak are read from")
    parser.add_argument("--matchup-fights", type=int, help="fights a boss and type needs to be classed from the controlled fights")
    args = parser.parse_args(argv)
    rules = targets.load()
    try:
        inputs = data.expand(args.csv)
        impossible = set()
        fights, left_out = data.read_fights(inputs, rules.level_of, impossible)
    except (ValueError, FileNotFoundError) as error:
        sys.exit(str(error))
    if args.config:
        fights = [f for f in fights if f.config == args.config]
    if not fights:
        sys.exit("no fight to count in these files")
    try:
        matchups, matchups_from = matchup.choose(args.matchups, fights, rules, args.matchup_fights)
    except ValueError as error:
        sys.exit(str(error))
    cells = C.build(fights, rules, matchups, impossible)
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    for old in [*out.glob("heatmap_*"), *out.glob("difficulty_*")]:  # a picture of an earlier run is not this run's
        old.unlink()
    reread, unread = matchup.reread(fights, rules)
    facts = {"inputs": [relative(p) for p in inputs], "fights": len(fights), "left_out": dict(left_out),
             "configs": sorted({f.config for f in fights}), "settings": sorted({f.setting for f in fights if f.setting}),
             "same_as_baseline": same_as_baseline(cells),
             "matchups": matchups, "reread": reread, "unread": unread, "matchups_from": matchups_from,
             "matchups_how": args.matchups, "matchup_fights": args.matchup_fights}
    pictures = [] if args.no_pictures else draw(out, cells, rules)
    writing.long_tables(out, cells, facts["inputs"], args.config, args.matchups, args.matchup_fights)
    writing.dashboard(out, cells, rules)
    writing.tables(out, cells, rules)
    writing.matchups_table(out, matchups, reread)
    writing.report(out, cells, rules, facts, pictures)
    print(f"{len(fights):,} fights, {len(cells):,} rows, {len(pictures)} pictures -> {out}")


if __name__ == "__main__":
    main()
