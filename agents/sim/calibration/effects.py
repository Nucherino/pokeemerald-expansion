"""What levers.py writes from its rows: sensitivity.csv and SENSITIVITY.md (how far each switch moves the cells),
ADJUSTMENTS.md (each boss's cells outside the bands and what was measured against it) and a picture a variant.

The sums here are over the pooled cells of each boss (boss x matchup class x advice x level step), never over the
"all bosses" ones, and only over changes that could be looked at (enough fights a side, every type). A mean, a distance
to the bands and the share of it closed are calculated from those cells' measured rates, and say so. Nothing here
recommends anything.
"""
import csv

import cells as C
import data
import plan
import stats
import targets
import writing

SUMS = ("cells", "not_judged", "told", "mean_change_calculated", "most_change", "most_cell", "brought_in", "jumped_past",
        "thrown_out", "distance_before_calculated", "distance_after_calculated", "closed_calculated", "closed_share_calculated")
COLUMNS = ("variant", "levers", "profile", "base_config", "config", "by", "which", *SUMS)
SHOWN = 40  # cells a list in SENSITIVITY.md names; levers.csv has all
ACROSS = 4  # switches side by side in one table of ADJUSTMENTS.md


def told(row: dict) -> bool:
    return row["change"] is not None and (row["change_low"] > 0 or row["change_high"] < 0)


def judged(row: dict) -> bool:
    return row["verdict"] in stats.JUDGED


def thrown(row: dict) -> bool:
    """In its band without the switch, outside with it."""
    return row["verdict"] == stats.AWAY and not row["before_distance"]


def place(row: dict, rules: targets.Targets, boss: bool = True) -> str:
    name = ("All bosses" if row["boss"] == C.ALL else data.label(row["boss"])) + " · " if boss else ""
    return f"{name}{row['matchup']} types · {writing.ADVICE_WORDS[row['advice']]} · {rules.labels[row['level']].lower()}"


def signed(value: float | None) -> str:
    return "" if value is None else f"{round(value):+d}" if round(value) else "0"


def summarize(rows: list, rules: targets.Targets) -> dict:
    own = [r for r in rows if judged(r)]
    banded = [r for r in own if r["before_distance"] is not None]
    most = max(own, key=lambda r: abs(r["change"]), default=None)
    before = sum(abs(r["before_distance"]) for r in banded)
    after = sum(abs(r["after_distance"]) for r in banded)
    return dict(cells=len(own), not_judged=len(rows) - len(own), told=sum(map(told, own)),
                mean_change_calculated=sum(r["change"] for r in own) / len(own) if own else None,
                most_change=most["change"] if most else None, most_cell=place(most, rules) if most else None,
                brought_in=sum(r["verdict"] == stats.INTO for r in own), jumped_past=sum(r["verdict"] == stats.PAST for r in own),
                thrown_out=sum(map(thrown, own)),
                distance_before_calculated=before if banded else None, distance_after_calculated=after if banded else None,
                closed_calculated=before - after if banded else None,
                closed_share_calculated=100 * (before - after) / before if before else None)


def pooled(rows: list, variant) -> list:
    return [r for r in rows if r["variant"] == variant.name and r["type"] == C.ALL and r["boss"] != C.ALL]


def parts(own: list, rules: targets.Targets) -> list:
    """[(by, which, its rows)]: a variant's pooled cells cut every way."""
    out = [("all", "", own)]
    for by, field, values in (("boss", "boss", data.story_order({r["boss"] for r in own})), ("advice", "advice", targets.ADVICE),
                              ("level", "level", tuple(rules.deltas)), ("matchup", "matchup", targets.MATCHUPS)):
        out += [(by, value, found) for value in values if (found := [r for r in own if r[field] == value])]
    return out


def sensitivity(rows: list, variants: list, base_config: str, rules: targets.Targets) -> list[dict]:
    return [dict(variant=v.name, levers=v.levers, profile=v.profile, base_config=base_config, config=v.config, by=by, which=which,
                 **summarize(found, rules))
            for v in variants for by, which, found in parts(pooled(rows, v), rules)]


def best_first(sums: list) -> list:
    """By the share of the distance to the bands closed; where there is none to close, by the distance opened."""
    def order(s):
        share, closed = s["closed_share_calculated"], s["closed_calculated"]
        return share is None, -(share or 0), -(closed or 0), s["variant"]
    return sorted(sums, key=order)


# -- words --

def distances(s: dict) -> str:
    if s["distance_before_calculated"] is None:
        return ""
    return f"{s['distance_before_calculated']:.0f} → {s['distance_after_calculated']:.0f}"


def share(s: dict) -> str:
    value = s["closed_share_calculated"]
    if value is None:
        return "" if s["closed_calculated"] is None else "nothing to close"
    return f"{value:.0f}%"


def rate_words(row: dict, side: str) -> str:
    if row[f"{side}_rate"] is None:
        return ""
    low, high = writing.whole(row[f"{side}_low"]), writing.whole(row[f"{side}_high"])
    return f"{writing.whole(row[f'{side}_rate'])} ({low}–{high})"


def cell_list(found: list, rules: targets.Targets) -> list:
    if not found:
        return ["None."]
    out = writing.table(["cell", "before", "after", "change (95%)", "band"],
                        [[place(r, rules), rate_words(r, "before"), rate_words(r, "after"),
                          f"{signed(r['change'])} ({signed(r['change_low'])} to {signed(r['change_high'])})",
                          writing.band_words((r["band_low"], r["band_high"]))] for r in found[:SHOWN]])
    return out + (["", f"{len(found) - SHOWN} more in `levers.csv`."] if len(found) > SHOWN else [])


def sensitivity_words(sums: list, rows: list, variants: list, rules: targets.Targets, facts: dict, pictures: dict) -> str:
    how = "runs" if len(variants) > 1 else "run"
    out = ["# What each switch moved", "",
           f"Made by `agents/sim/calibration/levers.py`: {len(variants)} what-if {how} beside the game as it is (configuration "
           f"`{facts['base_config']}`). Matchup classes: {facts['matchups_from'][0].lower() + facts['matchups_from'][1:]}. Rates are "
           "first-try wins in percent; a change is the rate with the switch minus without, in points.", "",
           "- Every rate and change is measured. **Calculated**: a mean (of the changes of the cells counted), the distance to the "
           "bands (the sum, over those cells, of how many points each measured rate is outside its band) and the share of it closed.",
           "- Counted: each boss's pooled cells (boss × matchup class × advice × level step) fought on both sides with "
           f"{facts['few']} fights or more and every type. \"All bosses\" cells are in `levers.csv` only.",
           "- \"In the band\" is the measured rate; `before_status` and `after_status` in `levers.csv` say whether its interval "
           "settles that. A change can be told when its 95% interval leaves out 0.",
           "- Two switches may have been fought on different cells: compare the counts before the shares."]
    for why, n in sorted(facts["left_out"].items()):
        out.append(f"- {n:,} rows left out: {why}.")
    out += ["", "## The runs", ""]
    table = []
    for v in variants:
        read = [r["read"] for r in rows if r["variant"] == v.name]
        table.append([v.name, f"`{v.levers}`" if v.levers else "none", f"`{v.config}`", f"{len(v.fights):,}",
                      f"{read.count("pairs"):,}", f"{read.count('two samples'):,}"])
    out += writing.table(["switch", "levers", "configuration", "fights", "cells read by pairs", "as two samples"], table)

    header = ["cells", "can be told", "mean change (calculated)", "most", "brought in", "jumped past", "thrown out",
              "distance to the bands (calculated)", "closed (calculated)"]
    numbers = lambda s: [s["cells"], s["told"], signed(s["mean_change_calculated"]), signed(s["most_change"]), s["brought_in"],
                         s["jumped_past"], s["thrown_out"], distances(s), share(s)]
    out += ["", "## Every switch, all its cells", ""]
    out += writing.table(["switch", *header], [[s["variant"], *numbers(s)] for s in sums if s["by"] == "all"])

    for v in variants:
        own = pooled(rows, v)
        out += ["", f"## {v.name}", ""]
        if v.name in pictures:
            out += [f"Picture: [PNG]({pictures[v.name]}.png), [SVG]({pictures[v.name]}.svg)", ""]
        if not own:
            out.append("No fight: every one it asked for does not exist (the simulator's \"impossible\").")
            continue
        for by, title, name in (("boss", "By boss", data.label), ("advice", "By advice", writing.ADVICE_WORDS.get),
                                ("level", "By level step", rules.labels.get), ("matchup", "By matchup class", str)):
            found = [s for s in sums if s["variant"] == v.name and s["by"] == by]
            out += [f"### {title}", "",
                    *writing.table([title[3:], "cells", "can be told", "mean change (calculated)", "most", "where"],
                                   [[name(s["which"]), s["cells"], s["told"], signed(s["mean_change_calculated"]),
                                     signed(s["most_change"]), s["most_cell"] or ""] for s in found]), ""]
        furthest = sorted(own, key=lambda r: -abs(r["change"] or 0))
        for title, chosen in (("Out-of-band cells brought into the band", [r for r in furthest if r["verdict"] == stats.INTO]),
                              ("Cells that jumped past their band", [r for r in furthest if r["verdict"] == stats.PAST]),
                              ("In-band cells thrown out", [r for r in furthest if thrown(r)])):
            out += [f"### {title}", "", *cell_list(chosen, rules), ""]
        out.pop()

    out += ["", "## For each boss, by the share of its distance to the bands closed (calculated)", ""]
    for boss in data.story_order({s["which"] for s in sums if s["by"] == "boss"}):
        found = best_first([s for s in sums if s["by"] == "boss" and s["which"] == boss])
        out += [f"### {data.label(boss)}", "",
                *writing.table(["switch", "cells", "distance (calculated)", "closed (calculated)"],
                               [[s["variant"], s["cells"], distances(s), share(s)] for s in found]), ""]
    return "\n".join(out).rstrip() + "\n"


def under(row: dict | None) -> str:
    """One out-of-band cell under one switch: before → after and the change, in bold where it can be told."""
    if row is None:
        return ""
    if row["verdict"] in (stats.FEW, C.INCOMPLETE):
        return "too few" if row["verdict"] == stats.FEW else "a type missing"
    if row["change"] is None:
        return ""
    words = f"{writing.whole(row['before_rate'])} → {writing.whole(row['after_rate'])}, {signed(row['change'])}"
    return f"**{words}**" if told(row) else words


def adjustments_words(sums: list, rows: list, variants: list, base_cells: list, rules: targets.Targets, facts: dict,
                      blocked: set) -> str:
    out = ["# Each boss: what is outside the bands, and what was measured against it", "",
           f"Made by `agents/sim/calibration/levers.py`. The game as it is: configuration `{facts['base_config']}`, measured, "
           "first-try wins in percent with the 95% interval. A pooled cell is outside its band when the whole interval is. "
           "Switches are listed by the share of the boss's distance to the bands each closed (**calculated** from the measured "
           "rates of the cells counted; under 0: it ended farther out), best first; that is an order, not advice.", "",
           "Under a switch a cell reads \"without → with, change\", in points; bold where the change can be told. \"Without\" is "
           "of the same fights the switch is read against, so it may differ a little from the rate beside the cell. Blank: not "
           "fought."]
    bosses = data.story_order({c.boss for c in base_cells if c.boss != C.ALL} | {r["boss"] for r in rows if r["boss"] != C.ALL}
                              | {b for v in variants for b, *_ in v.blocked})
    for boss in bosses:
        own = [c for c in base_cells if c.boss == boss and c.type == C.ALL and c.matchup in targets.MATCHUPS
               and c.level in rules.steps and c.advice in targets.ADVICE]
        outside = sorted((c for c in own if c.status in (stats.BELOW, stats.ABOVE)),
                         key=lambda c: (targets.MATCHUPS.index(c.matchup), targets.ADVICE.index(c.advice), rules.steps.index(c.level)))
        unsure = sum(c.status == stats.UNSURE for c in own)
        partly = sum(c.status == C.INCOMPLETE for c in own)
        breakdown = sum(c.boss == boss and c.type != C.ALL and c.status in (stats.BELOW, stats.ABOVE) for c in base_cells)
        out += ["", f"## {data.label(boss)}", "",
                f"Measured pooled cells: {len(own)}. Outside the band: {len(outside)}. Too few fights to say: {unsure}."
                + (f" Lacking a type: {partly}." if partly else "") + f" Boss × type cells outside: {breakdown}.", ""]
        name = lambda c: f"{c.matchup} · {c.advice} · {rules.labels[c.level].lower()}"
        if outside:
            out += writing.table(["cell", "rate", "band", "points"],
                                 [[name(c), writing.measure(c), writing.band_words(c.band), f"{c.distance:+.0f}"] for c in outside]) + [""]
        found = best_first([s for s in sums if s["by"] == "boss" and s["which"] == boss])
        cannot = [v.name for v in variants if any(b == boss for b, *_ in v.blocked - blocked)]  # the switch's own
        if cannot:
            out += [f"The simulator said \"impossible\" (no such fight), where the game as it is has one, for some or all of this "
                    f"boss's fights under: {', '.join(cannot)}.", ""]
        if not found:
            out.append("No switch was fought against this boss.")
            continue
        out += writing.table(["switch", "cells counted", "can be told", "distance (calculated)", "closed (calculated)", "brought in",
                              "jumped past", "thrown out"],
                             [[s["variant"], s["cells"], s["told"], distances(s), share(s), s["brought_in"], s["jumped_past"],
                               s["thrown_out"]] for s in found])
        if not outside:
            continue
        by_cell = {(r["variant"], r["matchup"], r["advice"], r["level"]): r for r in rows if r["boss"] == boss and r["type"] == C.ALL}
        for start in range(0, len(found), ACROSS):
            names = [s["variant"] for s in found[start:start + ACROSS]]
            out += ["", *writing.table(["cell", *names], [[name(c), *(under(by_cell.get((v, c.matchup, c.advice, c.level))) for v in names)]
                                                          for c in outside])]
    return "\n".join(out).rstrip() + "\n"


# -- the pictures --

def squares(own: list, rows: list, group: str, rules: targets.Targets, matchups: dict, gone: set) -> dict:
    from pictures import Square

    out = {}
    for boss in rows:
        for a, advice in enumerate(targets.ADVICE):
            for b, level in enumerate(rules.steps):
                row = next((r for r in own if (r["boss"], r["matchup"], r["advice"], r["level"]) == (boss, group, advice, level)), None)
                if row is None:
                    square = Square(word="-" if C.members(boss, C.ALL, group, advice, matchups, level, gone) else "n/a")
                elif judged(row):
                    square = Square(row["change"], told(row))
                else:
                    square = Square(word={stats.FEW: "few", C.INCOMPLETE: "part"}.get(row["verdict"], "-"))
                out["All bosses" if boss == C.ALL else data.label(boss), (a, b)] = square
    return out


def draw(out, rows: list, variants: list, rules: targets.Targets, few: int, matchups: dict, blocked: set, save: bool) -> dict:
    """A picture for every variant that fought a cell with a band; {variant's name: the file's stem}."""
    import pictures

    made = {}
    levels = ["at ace" if s == "at" else f"{-rules.deltas[s][1]}-{-rules.deltas[s][0]} lv" for s in rules.steps]
    for v in variants:
        own = [r for r in rows if r["variant"] == v.name and r["type"] == C.ALL and r["level"] in rules.steps]
        if not own:
            continue
        bosses = data.story_order({r["boss"] for r in own if r["boss"] != C.ALL})
        if any(r["boss"] == C.ALL for r in own):
            bosses.append(C.ALL)
        names = ["All bosses" if b == C.ALL else data.label(b) for b in bosses]
        gone = C.no_step(blocked, rules) | C.no_step(v.blocked, rules)
        blocks = [(f"{group.capitalize()} types", squares(own, bosses, group, rules, matchups, gone)) for group in targets.MATCHUPS]
        stem = f"lever_{plan.slug(v.name)}"
        while stem in made.values():
            stem += "_"
        made[v.name] = stem
        if save:
            pictures.changes(f"What changes: {v.name}", "Points of first-try wins, with the switch minus without. Level: below the ace.",
                             names, [writing.ADVICE_WORDS[a] for a in targets.ADVICE], levels, blocks, few).save(out / stem)
    return made


def write(out, rows: list, variants: list, base_cells: list, rules: targets.Targets, facts: dict, with_pictures: bool,
          matchups: dict, blocked: set, save: bool):
    """`blocked`: the fights the game as it is cannot have (data.read_fights' by_run). save=False: the pictures are
    named in the words but not drawn (check.py)."""
    for old in out.glob("lever_*"):  # a picture of an earlier run is not this run's
        old.unlink()
    pictures = draw(out, rows, variants, rules, facts["few"], matchups, blocked, save) if with_pictures else {}
    sums = sensitivity(rows, variants, facts["base_config"], rules)
    with open(out / "sensitivity.csv", "w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerows([COLUMNS, *([writing.cell_text(s[name]) for name in COLUMNS] for s in sums)])
    (out / "SENSITIVITY.md").write_text(sensitivity_words(sums, rows, variants, rules, facts, pictures))
    (out / "ADJUSTMENTS.md").write_text(adjustments_words(sums, rows, variants, base_cells, rules, facts, blocked))
