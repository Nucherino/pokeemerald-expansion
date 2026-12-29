"""The written reports: the long CSV and JSON, the dashboard table, TABLES.md and REPORT.md."""
import csv
import json
from collections import Counter

import cells as C
import data
import stats
import targets

COLUMNS = ("source", "config", "boss", "type", "matchup", "unsure", "advice", "level", "deltas", "ways", "fights", "wins", "losses",
           "rate", "low", "high", "band_low", "band_high", "status", "distance", "types", "left_out", "note")
LEVER_COLUMNS = ("levers", "profile")  # only where a what-if run is among the fights: a report without one is as it was
ADVICE_WORDS = {"full": "full advice", "partial": "partial advice", "none": "no advice", "as_played": "as played", "real": "real players"}
WORST = 40  # out-of-band cells REPORT.md lists; the CSV has all


def columns(cells: list) -> tuple:
    return COLUMNS + LEVER_COLUMNS if any(c.setting for c in cells) else COLUMNS


def record(cell: C.Cell, names: tuple = COLUMNS) -> list:
    short = lambda v: "" if v is None else round(v, 2)
    values = {name: getattr(cell, name) for name in names if name not in ("unsure", "band_low", "band_high")}
    values.update(unsure="yes" if cell.unsure else "", band_low=cell.band[0] if cell.band else "", band_high=cell.band[1] if cell.band else "",
                  fights="" if cell.fights is None else cell.fights, wins="" if cell.wins is None else cell.wins,
                  losses="" if cell.losses is None else cell.losses, rate=short(cell.rate), low=short(cell.low), high=short(cell.high),
                  distance=short(cell.distance))
    return [values[name] for name in names]


def long_tables(out, cells: list, inputs: list, config: str | None, matchups: str = "baseline", matchup_fights: int | None = None):
    names = columns(cells)
    records = [record(c, names) for c in cells]
    with open(out / "report.csv", "w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerows([names, *records])
    lines = ",\n".join(json.dumps(r, separators=(",", ":")) for r in records)
    (out / "report.json").write_text('{"inputs": %s,\n"config": %s,\n"matchups": %s,\n"matchup_fights": %s,\n"columns": %s,\n"rows": [\n%s\n]}\n'
                                     % (json.dumps(inputs), json.dumps(config), json.dumps(matchups), json.dumps(matchup_fights),
                                        json.dumps(names), lines))


def cell_text(value) -> str:
    """A value as a table's CSV writes it: nothing stays blank, two decimals."""
    if value is None:
        return ""
    if isinstance(value, bool):
        return "yes" if value else ""
    if isinstance(value, float):
        return str(round(value, 2) + 0.0)
    return str(value)


# -- words for a cell --

def whole(value: float) -> int:
    """As the owner's tables were rounded (Python's round: a half goes to the even number)."""
    return round(value)


def measure(cell: C.Cell) -> str:
    """The rate and its interval."""
    if cell.rate is None:
        return ""
    if cell.low is None:
        return f"{whole(cell.rate)}"
    return f"{whole(cell.rate)} ({whole(cell.low)}–{whole(cell.high)})"


def verdict(cell: C.Cell) -> str:
    if cell.status in (stats.BELOW, stats.ABOVE):
        return f"**{cell.status} {cell.distance:+.0f}**"
    if cell.status == C.INCOMPLETE:
        have, wanted = cell.types.split("/")
        return f"incomplete: {have} of {wanted} cells"
    return {stats.UNSURE: "too few fights", C.NO_BAND: ""}.get(cell.status, cell.status)


def shown(found: list) -> str:
    """A table cell for what was found at one key: nothing, one cell, or configurations that are not added."""
    if not found:
        return stats.UNMEASURED
    if len(found) > 1:
        return f"{len(found)} configurations: see report.csv"
    cell = found[0]
    return " ".join(w for w in (measure(cell), verdict(cell)) if w) or stats.UNMEASURED


def table(header: list, rows: list) -> list:
    return ["| " + " | ".join(header) + " |", "|" + "---|" * len(header), *("| " + " | ".join(map(str, r)) + " |" for r in rows)]


# -- the dashboard --

DASHBOARD_ADVICE = ("full", "partial", "none")


def dashboard(out, cells: list, rules: targets.Targets):
    """A row a boss, level and group of types: Real, As Played then and now, the three advice steps with their verdicts."""
    now, then = C.index(cells, C.MEASURED), C.index(cells, C.HISTORICAL)
    header = ["boss", "level", "types", "config", "real", "as_played_then", "as_played_now", "as_played_now_fights",
              "as_played_now_low", "as_played_now_high"]
    for advice in DASHBOARD_ADVICE:
        header += [f"{advice}{end}" for end in ("", "_fights", "_low", "_high", "_distance", "_status")]
    rows = []
    two = lambda v: "" if v is None else round(v, 2)
    levers = any(c.setting for c in cells)
    if levers:
        header.append("levers")
    for boss in (*data.STORY, C.ALL):
        for level in (data.ARRIVED, *rules.steps):
            for group in (C.ALL, *targets.MATCHUPS):
                key = lambda advice, at=level: (boss, C.ALL, group, advice, at)
                runs = sorted({c.run for advice in (*DASHBOARD_ADVICE, "as_played") for c in now.get(key(advice), []) if c.config})
                for config, setting in runs or [("", "")]:
                    mine = {advice: next((c for c in now.get(key(advice), []) if c.run == (config, setting)), None)
                            for advice in (*DASHBOARD_ADVICE, "as_played")}
                    if level == data.ARRIVED and not any(mine.values()) and group != C.ALL:
                        continue
                    before = lambda advice: next(iter(then.get(key(advice, data.ARRIVED), [])), None)
                    real, old = before("real"), before("as_played")
                    played = mine["as_played"]
                    row = [data.label(boss) if boss != C.ALL else "All bosses", rules.labels[level], group, config,
                           two(real.rate) if real else "", two(old.rate) if old else "",
                           *([two(played.rate), played.fights, two(played.low), two(played.high)] if played else [""] * 4)]
                    for advice in DASHBOARD_ADVICE:
                        cell = mine[advice]
                        if cell is None:
                            none = next((c.status for c in now.get(key(advice), []) if not c.config),
                                        stats.UNMEASURED if C.exists(boss, advice) else C.NO_CELL)
                            row += ["", "", "", "", "", none]
                        else:
                            row += [two(cell.rate), cell.fights, two(cell.low), two(cell.high), two(cell.distance), cell.status]
                    rows.append(row + [setting] * levers)
    with open(out / "dashboard.csv", "w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerows([header, *rows])


# -- matchups.csv: the class the bands are read with ("preliminary": the grid's, unless --matchups) beside the one read again --

def matchups_table(out, matchups: dict, reread: dict):
    header = ["boss", "type", "preliminary", "preliminary_unsure", "config", "as_played_fights", "rate", "all_types_rate",
              "reread", "reread_unsure", "differs"]
    rows = []
    for (boss, type_name), (kind, unsure) in matchups.items():
        first = [data.label(boss), type_name, kind, "yes" if unsure else ""]
        for r in reread.get((boss, type_name), [None]):
            rows.append(first + ([""] * 7 if r is None else [r["config"], r["fights"], round(r["rate"], 2), round(r["over_all"], 2), r["matchup"],
                                                             "yes" if r["unsure"] else "", "yes" if r["matchup"] != kind else ""]))
    with open(out / "matchups.csv", "w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerows([header, *rows])


def matchup_lines(matchups: dict, reread: dict, unread: int, points: int, where: str = "From the historical grid (50 fights a cell)",
                  how: str = "baseline") -> list:
    count, unsure = Counter(k for k, _ in matchups.values()), Counter(k for k, u in matchups.values() if u)
    out = ["", "## Matchups (preliminary)" if how == "baseline" else "## Matchups (measured)", "",
           f"{where}, the classes the bands are read with: of {len(matchups)} boss × type cells " + ", ".join(
               f"{count[g]} {g} ({unsure[g]} unsure)" for g in targets.MATCHUPS) +
           f". Unsure: the cell's own interval reaches across the {points}-point line.", ""]
    if how != "baseline":
        return out
    changed = [[f"{data.label(boss)} · {type_name.capitalize()}", matchups[boss, type_name][0],
                r["matchup"] + (" (unsure)" if r["unsure"] else ""), f"{whole(r['rate'])} of {r['fights']}", whole(r["over_all"])]
               for (boss, type_name), readings in reread.items() for r in readings if r["matchup"] != matchups[boss, type_name][0]]
    if not reread:
        out.append("No cell has been read again: that takes 250 or more as-played fights for the boss and type, and all 18 types "
                   "of the boss.")
    else:
        out.append(f"{len(reread)} cells were read again from 250 or more as-played fights; {len(changed)} readings differ. The bands "
                   "are still read with the preliminary class; both are in `matchups.csv`.")
        if changed:
            out += ["", *table(["cell", "preliminary", "read again", "rate", "all types"], changed)]
    if unread:
        out.append(f"{unread} cells have the fights but not every type of their boss.")
    return out


# -- TABLES.md: the 27-cell tables --

def band_words(band) -> str:
    return f"{band[0]}–{band[1]}"


def tables(out, cells: list, rules: targets.Targets):
    now = C.index(cells, C.MEASURED)
    steps = [rules.labels[s] for s in rules.steps]
    lines = ["# The 27 cells, for all bosses and for each", "",
             "Win rate in percent with its 95% interval, then the verdict against the band in [brackets]. The levels are the party's "
             "median against the boss's highest Pokémon. The last column is the fights at the levels players arrived with: they were "
             "not placed against the ace, so no band applies to it. A matchup pools its types with the same number of fights each.", ""]
    for boss in (C.ALL, *data.STORY):
        lines += [f"## {'All bosses' if boss == C.ALL else data.label(boss)}", ""]
        rows = []
        for group in targets.MATCHUPS:
            for advice in targets.ADVICE:
                row = [f"{group} · {advice}"]
                for level in rules.steps:
                    found = now.get((boss, C.ALL, group, advice, level), [])
                    row.append(f"{shown(found)} [{band_words(rules.band(group, advice, level, boss))}]")
                row.append(shown(now.get((boss, C.ALL, group, advice, data.ARRIVED), [])) if C.exists(boss, advice) else C.NO_CELL)
                rows.append(row)
        lines += table(["matchup · advice", *steps, "As players arrived (no band)"], rows)
        played = [f"{group} {shown(now.get((boss, C.ALL, group, 'as_played', data.ARRIVED), []))}" for group in (C.ALL, *targets.MATCHUPS)]
        lines += ["", "As played, as players arrived (no band): " + "; ".join(played) + ".", ""]
    (out / "TABLES.md").write_text("\n".join(lines))


# -- REPORT.md --

def place(cell: C.Cell, rules: targets.Targets) -> str:
    boss = "all bosses" if cell.boss == C.ALL else data.label(cell.boss)
    kind = cell.type.capitalize() if cell.type != C.ALL else f"all {cell.matchup} types" if cell.matchup != C.ALL else "all types"
    matchup = f" ({cell.matchup}{', unsure' if cell.unsure else ''})" if cell.type != C.ALL and cell.matchup else ""
    return f"{boss} · {kind}{matchup} · {ADVICE_WORDS[cell.advice]} · {rules.labels[cell.level].lower()}"


def out_of_band(banded: list, rules: targets.Targets) -> list:
    """The pooled cells first, which the bands are for; then the boss x type cells. Both furthest out first."""
    lines = []
    for title, kind, pooled in (("### Pooled cells (boss or all bosses, matchup class, advice, level)", "pooled cells", True),
                                ("### Boss x type cells, the breakdown", "boss x type cells", False)):
        own = [c for c in banded if (c.type == C.ALL) == pooled]
        status = Counter(c.status for c in own)
        out = sorted((c for c in own if c.status in (stats.BELOW, stats.ABOVE)),
                     key=lambda c: (-abs(c.distance), c.boss, c.type, c.matchup, c.advice, c.level, c.config))
        lines += [title, "", f"Of {len(own):,} measured {kind} with a band: {status[stats.WITHIN]} within, {status[stats.BELOW]} below, "
                             f"{status[stats.ABOVE]} above, {status[stats.UNSURE]} too few fights to say, {status[C.INCOMPLETE]} incomplete.", ""]
        if out:
            lines += table(["cell", "rate", "band", "points"],
                           [[place(c, rules), measure(c), band_words(c.band), f"{c.distance:+.0f}"] for c in out[:WORST]])
            if len(out) > WORST:
                lines += ["", f"{len(out) - WORST} more in `report.csv`."]
            lines.append("")
    return lines[:-1] if lines[-1] == "" else lines


def report(out, cells: list, rules: targets.Targets, facts: dict, pictures: list):
    now, then = C.index(cells, C.MEASURED), C.index(cells, C.HISTORICAL)
    found = [c for c in cells if c.source == C.MEASURED and c.fights]
    types_cells = [c for c in found if c.type != C.ALL and c.boss != C.ALL]
    banded = [c for c in found if c.band]
    lines = ["# Calibration: the simulator against the owner's bands", "",
             f"Made by `agents/sim/calibration/report.py` from {len(facts['inputs'])} CSV file{'s' * (len(facts['inputs']) > 1)}, {facts['fights']:,} fights counted. "
             f"Bands given by {rules.given} (`targets.json`). Rates are first-try wins in percent, brackets the 95% interval.", "",
             "## What these numbers are", "",
             "- **historical**: the owner's tables (`baseline_r5t_grid.csv`, `baseline_r5t_bosses.csv`), 50 fights a type and boss.",
             "- **measured**: fights in the files given to this run.",
             "- **predicted**: none. Nothing here is worked out from other rates."]
    if facts["same_as_baseline"]:
        lines.append(f"- **These files are the run the owner's tables were made from**: all {facts['same_as_baseline']} as-played cells are "
                     "equal. So \"now\" is the same measurement as \"then\", not a second one.")
    lines.append(f"- Configurations: {', '.join(f'`{c}`' for c in facts['configs']) or 'none'}. Cells of two are never added.")
    if facts.get("settings"):
        lines.append(f"- What-if runs, with the simulator's switches: {', '.join(f'`{s}`' for s in facts['settings'])}. Their cells are "
                     "never added to the game as it is, nor to each other's; `levers.py` sets them beside it.")
    if any(c.level != data.ARRIVED for c in found):
        lines.append("- Away from the Gyms the advice is carried: the one followed at the last Gym before the fight.")
    for why, n in sorted(facts["left_out"].items()):
        lines.append(f"- {n:,} rows left out: {why}.")
    lines += ["", "## Out of band, worst first", ""]
    status = Counter(c.status for c in banded)
    if not banded:
        lines.append("**Nothing has been measured against a band yet.** A band belongs to a level against the boss's ace, and these "
                     "fights were at the levels players arrived with. All the cells with a band are \"not measured\" (`TABLES.md`).")
    else:
        lines += out_of_band(banded, rules)
    lines += ["", "## Intended extremes", "",
              "The corners the owner meant to be extreme: a rate there is no fault while it is in its band.", ""]
    corners = [(group, advice, level) for level in rules.steps for group in targets.MATCHUPS for advice in targets.ADVICE
               if rules.extreme(rules.band(group, advice, level))]
    rows = []
    for group, advice, level in corners:
        pooled = now.get((C.ALL, C.ALL, group, advice, level), [])
        own = [c for c in types_cells if (c.matchup, c.advice, c.level) == (group, advice, level)]
        count = Counter(c.status for c in own)
        rows.append([f"{group} · {ADVICE_WORDS[advice]} · {rules.labels[level].lower()}", band_words(rules.band(group, advice, level)),
                     shown(pooled), ", ".join(f"{n} {s}" for s, n in sorted(count.items())) or stats.UNMEASURED])
    lines += table(["corner", "band", "all bosses", "boss × type cells"], rows)

    lines += matchup_lines(facts["matchups"], facts["reread"], facts["unread"], rules.points,
                           facts.get("matchups_from", "From the historical grid (50 fights a cell)"), facts.get("matchups_how", "baseline"))
    lines += ["", "## As players arrived, all types (no band applies)", "",
              "Real: the players' first tries. Then: the historical tables. Now, full and none: measured. "
              "No partial advice has been fought at these levels unless a number stands there.", ""]
    rows = []
    for boss in (*data.STORY, C.ALL):
        old = lambda advice: shown_old(then.get((boss, C.ALL, C.ALL, advice, data.ARRIVED), []))
        new = lambda advice: (C.NO_CELL if not C.exists(boss, advice) else shown(now.get((boss, C.ALL, C.ALL, advice, data.ARRIVED), [])))
        name = "All bosses" if boss == C.ALL else data.label(boss)
        rows.append([name, old("real"), old("as_played"), new("as_played"), new("full"), new("partial"), new("none")])
    lines += table(["boss", "real", "as played then", "as played now", "full", "partial", "none"], rows)

    lows = sorted((c for c in types_cells if c.level == data.ARRIVED and c.advice == "as_played"),
                  key=lambda c: (c.rate, data.STORY.index(c.boss) if c.boss in data.STORY else 99, c.type))[:10]
    if lows:
        fewest, most = min(c.fights for c in types_cells), max(c.fights for c in types_cells)
        size = f"{fewest}" if fewest == most else f"{fewest} to {most}"
        lines += ["", "## The hardest boss × type cells as players arrived (as played)", "",
                  f"Cells have {size} fights each: read the intervals.", "",
                  *table(["cell", "rate"], [[f"{data.label(c.boss)} · {c.type.capitalize()}", measure(c)] for c in lows])]
    if any(c.left_out for c in found):
        lines += ["", "A pool counts as many fights of each type as its least-fought one has; `left_out` in `report.csv` says how many "
                      "that sets aside."]
    lines += ["", "## Files", "", "`report.csv` and `report.json` (every cell), `dashboard.csv`, `matchups.csv`, `TABLES.md` (the 27 cells "
                                  "for each boss)."]
    for name, words in pictures:
        lines.append(f"- {words}: [PNG]({name}.png), [SVG]({name}.svg)")
    (out / "REPORT.md").write_text("\n".join(lines) + "\n")


def shown_old(found: list) -> str:
    """A historical cell; a blank in the owner's table stays blank."""
    return measure(found[0]) if found else ""
