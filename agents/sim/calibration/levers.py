# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow>=10.1"]
# ///
"""What each lever moves: what-if runs set beside the game as it is, cell by cell.

    uv run agents/sim/calibration/levers.py BASE… --variant CSV… --out DIR [--base-config HASH] [--few N]
                                             [--matchups baseline|none|all] [--matchup-fights N] [--no-pictures]

BASE is the controlled run of the game as it is, --variant the runs with the simulator's switches (rows with `levers`
and `profile`): files, folders or quoted globs. Every profile or set of switches is one variant, per configuration.
DIR gets levers.csv (a row a variant and cell), levers.json (what made it), and what effects.py makes of the rows:
sensitivity.csv, SENSITIVITY.md, ADJUSTMENTS.md and a picture a variant.

A cell is a pooled one (a boss or all bosses, a matchup class, an advice, a level step) or a boss x type cell, of
those the variant fought. Where both sides fought the same pairs (boss, type, advice, way, delta, pair, the same seeds
and shape) for at least half of the smaller side of every type in the cell, the row is read by pairs: both sides are
those pairs only, and the interval of the change is Tango's, from the pairs that differ (stats.paired). Else the two
sides are two samples: each as report.py counts it, with Newcombe's interval (stats.difference). The `read` column says
which. Members a switch or the game cannot have are left out of both sides (`do_not_exist`). Nothing is worked out
from other rates, and nothing here recommends anything.

The verdict: "into the band", "toward it", "away from it", "past it" (from one side of the band to the other) or
"moved inside the band", all by the measured rate, and only where the change's 95% interval leaves out 0; else "no
change that can be told". Under --few fights on a side (50 unless said, the owner's grid's size): "too few fights". A
pool that lacks a type on a side is "incomplete"; a cell one side did not fight is "not fought on both sides".
"""
import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from pathlib import Path

import cells as C
import data
import effects
import matchup
import report
import stats
import targets
import writing

PAIRS, SAMPLES = "pairs", "two samples"  # how a row was read

SIDE = ("fights", "wins", "rate", "low", "high")
COLUMNS = ("variant", "levers", "profile", "base_config", "config", "boss", "type", "matchup", "unsure", "advice", "level",
           "read", "pairs", "won_both", "lost_both", "only_before", "only_after",
           *(f"before_{n}" for n in SIDE), *(f"after_{n}" for n in SIDE),
           "change", "change_low", "change_high", "band_low", "band_high", "before_distance", "after_distance",
           "before_status", "after_status", "types", "do_not_exist", "left_out_before", "left_out_after", "verdict")


@dataclass
class Variant:
    name: str  # its setting, with the configuration where two runs have one setting
    setting: str
    config: str
    levers: str  # the switches its fights had (a profile's may differ between bosses: joined by " | ")
    profile: str
    fights: list
    blocked: set = field(default_factory=set)  # (boss, type, advice, delta) its fights say cannot be


# -- reading --

def read_base(paths: list, config: str | None, rules: targets.Targets) -> tuple[list, set, Counter]:
    """(the fights of the game as it is, of one configuration; what cannot be there; rows left out)."""
    blocked = {}
    fights, left_out = data.read_fights(paths, rules.level_of, by_run=blocked)
    switched = sum(bool(f.setting) for f in fights)
    if switched:
        left_out["in the base's files, with switches: not the game as it is"] = switched
    fights = [f for f in fights if not f.setting and (not config or f.config == config)]
    if not fights:
        raise ValueError("no fight of the game as it is in the base's files")
    configs = sorted({f.config for f in fights})
    if len(configs) > 1:
        raise ValueError(f"the base holds {len(configs)} configurations ({', '.join(configs)}): name one with --base-config")
    return fights, blocked.get((configs[0], ""), set()), left_out


def read_variants(paths: list, rules: targets.Targets) -> tuple[list, Counter]:
    blocked = {}
    fights, left_out = data.read_fights(paths, rules.level_of, by_run=blocked)
    runs = defaultdict(list)
    for f in fights:
        runs[f.run].append(f)
    for run in blocked:
        runs.setdefault(run, [])
    as_is = [run for run in runs if not run[1]]
    if as_is:
        left_out["in the variants' files, the game as it is: no variant"] = sum(len(runs.pop(run)) for run in as_is)
    if not runs:
        raise ValueError("no fight with a switch in the variants' files (the columns `levers` and `profile`)")
    named = Counter(setting for _, setting in runs)
    out = []
    for (config, setting), own in sorted(runs.items(), key=lambda item: (item[0][1], item[0][0])):
        levers = " | ".join(sorted({f.levers for f in own if f.levers}))
        profile = setting if any(f.profile for f in own) else ""
        name = f"{setting} [{config}]" if named[setting] > 1 else setting
        out.append(Variant(name, setting, config, levers or ("" if profile else setting), profile, own, blocked.get((config, setting), set())))
    return out, left_out


# -- comparing --

def by_member(fights: list) -> dict:
    """{(advice, level): {(boss, type): fights}}."""
    out = defaultdict(lambda: defaultdict(list))
    for f in fights:
        out[f.advice, f.level][f.boss, f.type].append(f)
    return out


def shared(before: list, after: list) -> list:
    """[(before, after)] for every fight both sides drew the same, by pair number."""
    draw = lambda f: (f.pair, f.delta, f.way)
    own = {draw(f): f for f in before if f.pair}
    found = [(own[draw(f)], f) for f in after if draw(f) in own]

    def order(two):
        number = two[0].pair[0].rsplit("-", 1)[-1]
        return int(number) if number.isdigit() else 0, two[0].pair, -two[0].delta

    return sorted(found, key=order)


def equal(lists: list) -> list:
    """The same number of fights from each list, the first ones, as cells.py pools."""
    each = min(map(len, lists), default=0)
    return [f for found in lists for f in found[:each]]


@dataclass
class Sides:
    read: str
    before: list
    after: list
    members: int  # fought on both sides
    pairs: list | None = None


def sides(before: dict, after: dict, matches: dict, wanted: list) -> Sides:
    """The fights of each side for a cell made of `wanted` members."""
    common = [m for m in wanted if before.get(m) and after.get(m)]
    if not common:
        return Sides("", equal([before[m] for m in wanted if before.get(m)]), equal([after[m] for m in wanted if after.get(m)]), 0)
    if all(matches[m] and 2 * len(matches[m]) >= min(len(before[m]), len(after[m])) for m in common):
        both = equal([matches[m] for m in common])
        return Sides(PAIRS, [b for b, _ in both], [a for _, a in both], len(common), both)
    return Sides(SAMPLES, equal([before[m] for m in common]), equal([after[m] for m in common]), len(common))


def side(row: dict, name: str, fights: list, band, complete: bool):
    """Fill in one side's numbers; no fights: blanks."""
    for n in (*SIDE, "distance", "status"):
        row[f"{name}_{n}"] = None
    if not fights:
        return
    wins = sum(f.won for f in fights)
    low, high = stats.wilson(wins, len(fights))
    row.update({f"{name}_fights": len(fights), f"{name}_wins": wins, f"{name}_rate": stats.rate(wins, len(fights)),
                f"{name}_low": low, f"{name}_high": high})
    if band is None:
        row[f"{name}_status"] = C.NO_BAND if complete else C.INCOMPLETE
    else:
        row[f"{name}_distance"] = stats.distance(row[f"{name}_rate"], band)
        row[f"{name}_status"] = stats.status(low, high, band) if complete else C.INCOMPLETE


def judge(row: dict, few: int, complete: bool) -> str:
    if row["change"] is None:
        return stats.ONE_SIDE
    if not complete:
        return stats.INCOMPLETE
    if min(row["before_fights"], row["after_fights"]) < few:
        return stats.FEW
    if row["change_low"] <= 0 <= row["change_high"]:
        return stats.UNTOLD
    was, now = row["before_distance"], row["after_distance"]
    if was is None:
        return stats.UP if row["change"] > 0 else stats.DOWN
    if not now:
        return stats.INSIDE if not was else stats.INTO
    if was * now < 0:
        return stats.PAST
    return stats.TOWARD if abs(now) < abs(was) else stats.AWAY


def make_row(found: Sides, band, complete: bool, few: int) -> dict:
    row = {"read": found.read, "band_low": band[0] if band else None, "band_high": band[1] if band else None}
    for name in ("pairs", "won_both", "lost_both", "only_before", "only_after", "change", "change_low", "change_high"):
        row[name] = None
    side(row, "before", found.before, band, complete)
    side(row, "after", found.after, band, complete)
    if found.read == PAIRS:
        outcomes = Counter((b.won, a.won) for b, a in found.pairs)
        row.update(pairs=len(found.pairs), won_both=outcomes[True, True], lost_both=outcomes[False, False],
                   only_before=outcomes[True, False], only_after=outcomes[False, True])
        row["change"], row["change_low"], row["change_high"] = stats.paired(row["only_before"], row["only_after"], row["pairs"])
    elif found.read == SAMPLES:
        row["change"], row["change_low"], row["change_high"] = stats.difference(
            row["before_wins"], row["before_fights"], row["after_wins"], row["after_fights"])
    row["verdict"] = judge(row, few, complete)
    return row


def compare(base: list, base_blocked: set, variant: Variant, matchups: dict, rules: targets.Targets, few: int) -> list[dict]:
    """A row for every pooled and boss x type cell the variant fought: the pooled ones first, in story order."""
    gone = C.no_step(base_blocked, rules) | C.no_step(variant.blocked, rules)
    before, after = by_member(base), by_member(variant.fights)
    steps = [s for s in rules.deltas if any(level == s for _, level in after)]
    steps += sorted({level for _, level in after} - set(steps))
    keys = [(advice, level) for advice in targets.ADVICE for level in steps if (advice, level) in after]
    fought = data.story_order({f.boss for f in variant.fights})
    pooled, typed = [], []
    for advice, level in keys:
        own_before, own_after = before.get((advice, level), {}), after[advice, level]
        matches = defaultdict(list, {m: shared(own_before.get(m, []), found) for m, found in own_after.items()})
        common = dict(variant=variant.name, profile=variant.profile, config=variant.config, base_config=base[0].config,
                      advice=advice, level=level)

        def add(rows, members, everyone, **what):
            found = sides(own_before, own_after, matches, members)
            row = make_row(found, rules.band(what["matchup"], advice, level, what["boss"]), found.members == len(members), few)
            switches = sorted({f.levers for f in found.after if f.levers})
            row.update(common, **what, levers=" | ".join(switches) if switches else "",
                       types=f"{found.members}/{len(members)}" if what["type"] == C.ALL else "",
                       do_not_exist=len(everyone) - len(members) if what["type"] == C.ALL else None,
                       left_out_before=sum(len(own_before.get(m, [])) for m in members) - len(found.before),
                       left_out_after=sum(len(own_after.get(m, [])) for m in members) - len(found.after))
            rows.append(row)

        for boss in (*fought, C.ALL):
            for group in targets.MATCHUPS:
                members = C.members(boss, C.ALL, group, advice, matchups, level, gone)
                if any(m in own_after for m in members):
                    everyone = C.members(boss, C.ALL, group, advice, matchups)
                    add(pooled, members, everyone, boss=boss, type=C.ALL, matchup=group, unsure=False)
        for boss, type_name in sorted(own_after, key=lambda m: (fought.index(m[0]), data.TYPES.index(m[1]))):
            if (boss, type_name, advice, level) in gone:
                continue
            kind, unsure = matchups.get((boss, type_name), ("", False))
            add(typed, [(boss, type_name)], [(boss, type_name)], boss=boss, type=type_name, matchup=kind, unsure=unsure)
    place = lambda r: data.STORY.index(r["boss"]) if r["boss"] in data.STORY else len(data.STORY)  # "all" bosses last
    when = lambda r: (targets.ADVICE.index(r["advice"]), steps.index(r["level"]))
    return (sorted(pooled, key=lambda r: (place(r), targets.MATCHUPS.index(r["matchup"]), when(r)))
            + sorted(typed, key=lambda r: (place(r), data.TYPES.index(r["type"]), when(r))))


# -- writing --

def record(row: dict) -> list:
    return [writing.cell_text(row[name]) for name in COLUMNS]


def make(out: Path, settings: dict, rules: targets.Targets, inputs: dict | None = None, save: bool = True) -> tuple[list, list]:
    """Everything in `out` but levers.json, from its settings: (variants, rows). `inputs` are the files to read where
    the names in the settings cannot find them (files outside the repository). save=False: draw no picture."""
    inputs = inputs or {side: data.expand([report.ROOT / name for name in settings[side]]) for side in ("base", "variants")}
    base, blocked, left_out = read_base(inputs["base"], settings["base_config"], rules)
    variants, variant_left_out = read_variants(inputs["variants"], rules)
    matchups, matchups_from = matchup.choose(settings["matchups"], base, rules, settings["matchup_fights"])
    rows = [row for v in variants if v.fights for row in compare(base, blocked, v, matchups, rules, settings["few"])]
    with open(out / "levers.csv", "w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerows([COLUMNS, *map(record, rows)])
    base_cells = C.measured(base, matchups, rules, C.no_step(blocked, rules))
    facts = dict(settings, base_config=base[0].config, matchups_from=matchups_from,
                 left_out={**{f"base: {why}": n for why, n in left_out.items()},
                           **{f"variants: {why}": n for why, n in variant_left_out.items()}})
    effects.write(out, rows, variants, base_cells, rules, facts, settings["pictures"], matchups, blocked, save)
    return variants, rows


def main(argv: list | None = None) -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("base", nargs="+", help="the controlled run of the game as it is")
    parser.add_argument("--variant", nargs="+", action="extend", required=True, help="the runs with switches")
    parser.add_argument("--out", required=True)
    parser.add_argument("--base-config", help="count only this configuration of the base")
    parser.add_argument("--few", type=int, help="fights a side under which a change is not judged (50)")
    parser.add_argument("--no-pictures", action="store_true")
    parser.add_argument("--matchups", choices=matchup.HOW, default="measured", help="where strong, neutral and weak are read from")
    parser.add_argument("--matchup-fights", type=int, help="fights a boss and type needs to be classed from the controlled fights")
    args = parser.parse_args(argv)
    rules = targets.load()
    out = Path(args.out)
    try:
        inputs = {side: data.expand(given) for side, given in (("base", args.base), ("variants", args.variant))}
        out.mkdir(parents=True, exist_ok=True)
        settings = {side: [report.relative(p) for p in found] for side, found in inputs.items()}
        settings.update(base_config=args.base_config, matchups=args.matchups, matchup_fights=args.matchup_fights,
                        few=rules.sample_sizes["historical"] if args.few is None else args.few, pictures=not args.no_pictures)
        variants, rows = make(out, settings, rules, inputs)
    except (ValueError, FileNotFoundError) as error:
        sys.exit(str(error))
    (out / "levers.json").write_text(json.dumps(settings, indent=1) + "\n")
    print(f"{len(variants)} variants, {len(rows):,} rows -> {out}")


if __name__ == "__main__":
    main()
