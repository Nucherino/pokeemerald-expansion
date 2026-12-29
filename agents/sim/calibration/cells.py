"""Cells: fights counted by boss, type (or a pool of types), advice and level step, and set against the bands.

Three rules hold here and nowhere else:
- a cell has one source (historical or measured; "predicted" is kept for a model, and nothing makes one yet), one
  configuration and one lever setting: cells of two are two cells, never a sum;
- a pool of types or bosses counts the same number of fights of each member (the first ones, as many as the member
  with fewest has), so that a cell topped up to 1,000 fights does not outweigh the others. `left_out` says how many
  were set aside;
- a pool that lacks a member is "incomplete" and gets no verdict.
"""
from collections import defaultdict
from dataclasses import dataclass

import data
import stats
import targets

MEASURED, HISTORICAL, PREDICTED = "measured", "historical", "predicted"
SOURCES = (HISTORICAL, MEASURED, PREDICTED)
BASELINE = "baseline_r5t"  # the config of the owner's own tables
ALL = "all"
NO_BAND, INCOMPLETE, NO_CELL, NO_TYPE = "no band", stats.INCOMPLETE, "does not exist", "no type in this class"


@dataclass
class Cell:
    source: str
    config: str
    boss: str  # or "all"
    type: str  # or "all": then `matchup` says which types are pooled
    matchup: str  # strong, neutral, weak, all, or "" where the owner's grid has none
    unsure: bool
    advice: str  # full, partial, none, as_played, real
    level: str
    fights: int | None = None
    wins: int | None = None  # None where the owner's table gives a rate only
    rate: float | None = None
    low: float | None = None
    high: float | None = None
    band: tuple | None = None
    status: str = stats.UNMEASURED
    distance: float | None = None
    deltas: str = ""
    ways: str = ""  # partial advice: fights each way
    types: str = ""  # a pool: members measured / members there are
    left_out: int = 0
    note: str = ""
    setting: str = ""  # a what-if run's profile or switches; "": the game as it is
    levers: str = ""  # the switches of its fights (a profile may have others for some boss: joined by " | ")
    profile: str = ""

    @property
    def losses(self):
        return None if self.wins is None else self.fights - self.wins

    @property
    def run(self) -> tuple:
        return self.config, self.setting

    @property
    def key(self) -> tuple:
        """What a cell is about, whatever its source and configuration."""
        return self.boss, self.type, self.matchup if self.type == ALL else "", self.advice, self.level


def judge(cell: Cell, rules: targets.Targets, complete: bool = True) -> Cell:
    """Fill in the rate, the interval, the band and the verdict from the fights and wins."""
    cell.band = rules.band(cell.matchup, cell.advice, cell.level, cell.boss)
    if not cell.fights:
        return cell
    if cell.wins is not None:
        cell.rate = stats.rate(cell.wins, cell.fights)
    cell.low, cell.high = stats.wilson(cell.wins if cell.wins is not None else cell.rate * cell.fights / 100, cell.fights)
    if not complete:
        cell.status = INCOMPLETE
    elif cell.band is None:
        cell.status = NO_BAND
    else:
        cell.status = stats.status(cell.low, cell.high, cell.band)
        cell.distance = stats.distance(cell.rate, cell.band)
    return cell


def exists(boss: str, advice: str) -> bool:
    return not (boss in data.NO_ADVICE_EXISTS and advice in ("full", "partial"))


def no_step(impossible: set, rules: targets.Targets) -> set:
    """(boss, type, advice, level step) where no team can stand at any level of the step."""
    out = set()
    for step in rules.steps:
        low, high = rules.deltas[step]
        out |= {(boss, t, advice, step) for boss, t, advice, _ in impossible
                if all((boss, t, advice, d) in impossible for d in range(low, high + 1))}
    return out


def members(boss: str, type_name: str, group: str, advice: str, matchups: dict, level: str = "", gone: set = frozenset()) -> list:
    """The (boss, type) cells a pool is made of. `gone` (no_step) are the ones that cannot exist."""
    bosses = data.STORY if boss == ALL else (boss,)
    types = data.TYPES if type_name == ALL else (type_name,)
    return [(b, t) for b in bosses for t in types
            if exists(b, advice) and (b, t, advice, level) not in gone and (group == ALL or matchups.get((b, t), ("",))[0] == group)]


def count(fights: list) -> dict:
    """deltas, ways and lever settings of a cell's fights."""
    deltas = sorted({f.delta for f in fights if f.delta is not None}, reverse=True)
    ways = defaultdict(int)
    for f in fights:
        if f.way:
            ways[f.way] += 1
    return {"deltas": " ".join(map(str, deltas)), "ways": " ".join(f"{w}:{n}" for w, n in sorted(ways.items())),
            "levers": " | ".join(sorted({f.levers for f in fights if f.levers})),
            "profile": " | ".join(sorted({f.profile for f in fights if f.profile}))}


def measured(fights: list, matchups: dict, rules: targets.Targets, gone: set = frozenset()) -> list[Cell]:
    """Every type's cell and every pool, for each configuration and lever setting."""
    groups = defaultdict(list)  # (config, setting, advice, level) -> fights
    for f in fights:
        groups[*f.run, f.advice, f.level].append(f)
    out = []
    for (config, setting, advice, level), own in sorted(groups.items()):
        by_member = defaultdict(list)
        for f in own:
            by_member[f.boss, f.type].append(f)
        common = dict(source=MEASURED, config=config, setting=setting, advice=advice, level=level)
        for (boss, type_name), found in by_member.items():
            kind, unsure = matchups.get((boss, type_name), ("", False))
            cell = Cell(boss=boss, type=type_name, matchup=kind, unsure=unsure, fights=len(found),
                        wins=sum(f.won for f in found), **count(found), **common)
            out.append(judge(cell, rules))
        bosses = data.story_order({b for b, _ in by_member})
        pools = [(boss, ALL, group) for boss in bosses for group in (ALL, *targets.MATCHUPS)]
        pools += [(ALL, t, ALL) for t in data.TYPES] + [(ALL, ALL, group) for group in (ALL, *targets.MATCHUPS)]
        for boss, type_name, group in pools:
            wanted = members(boss, type_name, group, advice, matchups, level, gone)
            present = [by_member[m] for m in wanted if m in by_member]
            if not present:
                continue
            each = min(map(len, present))
            used = [f for found in present for f in found[:each]]
            cell = Cell(boss=boss, type=type_name, matchup=group, unsure=False, fights=len(used), wins=sum(f.won for f in used),
                        types=f"{len(present)}/{len(wanted)}", left_out=sum(map(len, present)) - len(used), **count(used), **common)
            out.append(judge(cell, rules, complete=len(present) == len(wanted)))
    return out


def unmeasured(cells: list, matchups: dict, rules: targets.Targets, gone: set = frozenset()) -> list[Cell]:
    """A row for every one of the 27 cells, for each boss and for all of them, that no configuration has measured."""
    have = {c.key for c in cells if c.source == MEASURED}
    out = []
    for boss, type_name, advice, level in sorted(gone):
        kind, unsure = matchups.get((boss, type_name), ("", False))
        cell = Cell(MEASURED, "", boss, type_name, kind, unsure, advice, level, status=NO_CELL)
        if cell.key not in have:
            out.append(cell)
    for boss in (*data.STORY, ALL):
        for group in targets.MATCHUPS:
            for advice in targets.ADVICE:
                for level in rules.steps:
                    if (boss, ALL, group, advice, level) in have:
                        continue
                    status = (NO_CELL if not exists(boss, advice)
                              else NO_TYPE if not members(boss, ALL, group, advice, matchups)
                              else NO_CELL if not members(boss, ALL, group, advice, matchups, level, gone) else stats.UNMEASURED)
                    out.append(Cell(MEASURED, "", boss, ALL, group, False, advice, level,
                                    band=rules.band(group, advice, level, boss), status=status))
    return out


def historical(matchups: dict, rules: targets.Targets) -> list[Cell]:
    """The owner's own tables as cells. A blank there is no cell here."""
    fifty = rules.sample_sizes["historical"]
    grid, over_types, _ = data.read_grid()
    bosses, tries = data.read_bosses(), data.read_real_tries()
    common = dict(source=HISTORICAL, config=BASELINE, level=data.ARRIVED)
    out = []

    def add(cell, note=""):
        cell.note = note
        out.append(judge(cell, rules))

    wins = {}
    for (boss, t), value in grid.items():
        if value * fifty % 100:
            raise ValueError(f"baseline_r5t_grid.csv: {boss} {t}: {value}% of {fifty} fights is not a whole number of wins")
        wins[boss, t] = value * fifty // 100
        kind, unsure = matchups[boss, t]
        add(Cell(boss=boss, type=t, matchup=kind, unsure=unsure, advice="as_played", fights=fifty, wins=wins[boss, t], **common))
    pools = [(boss, ALL, group) for boss in data.STORY for group in (ALL, *targets.MATCHUPS)]
    pools += [(ALL, t, ALL) for t in data.TYPES] + [(ALL, ALL, group) for group in (ALL, *targets.MATCHUPS)]
    for boss, type_name, group in pools:
        used = members(boss, type_name, group, "as_played", matchups)
        if used:
            add(Cell(boss=boss, type=type_name, matchup=group, unsure=False, advice="as_played", fights=fifty * len(used),
                     wins=sum(wins[m] for m in used), types=f"{len(used)}/{len(used)}", **common))
    every = fifty * len(data.TYPES)
    for boss, given in bosses.items():
        for advice in ("full", "none"):
            if given[advice] is not None:
                add(Cell(boss=boss, type=ALL, matchup=ALL, unsure=False, advice=advice, fights=every, rate=given[advice], **common),
                    "the owner's table gives a rounded rate, not wins")
        if given["real"] is None:
            continue
        won, games = tries.get(boss, (0, 0))
        cell = Cell(boss=boss, type=ALL, matchup=ALL, unsure=False, advice="real", rate=given["real"], **common)
        if games and round(100 * won / games) == given["real"]:
            cell.fights, cell.wins, cell.rate = games, won, None
            add(cell, "real players' first tries (real_teams_r5b.csv)")
        else:
            cell.status, cell.note = NO_BAND, "the owner's table; the games behind it were not found"
            out.append(cell)
    return out


def index(cells: list, source: str) -> dict:
    """{key: [cells of this source, one a configuration and lever setting]}."""
    out = defaultdict(list)
    for c in cells:
        if c.source == source:
            out[c.key].append(c)
    return out


def build(fights: list, rules: targets.Targets, matchups: dict, impossible: set = frozenset()) -> list[Cell]:
    gone = no_step(impossible, rules)
    found = measured(fights, matchups, rules, gone)
    return historical(matchups, rules) + found + unmeasured(found, matchups, rules, gone)
