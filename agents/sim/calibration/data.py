"""Reads what the reports are made of: the owner's baseline tables, the simulator's CSVs and the real first tries.

A simulated fight keeps its row's `config` (a hash of what makes a fight, the same on every machine and top-up), and
fights of two configurations are never added together (cells.py). A file from before the column is one configuration
named by its file tag: sim_r5t_FIRE.csv is "r5t". A what-if run's rows also carry `levers` (the simulator's switches,
`name=value` by name, joined by a space) and `profile` (a name for a set of them); without the columns it is the game
as it is, and fights of two lever settings are never added together either. Nothing here computes a rate. A column a
file does not have is left unknown, never given a value.
"""
import csv
import glob
import gzip
import re
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

HERE = Path(__file__).resolve().parent
RESULTS = HERE.parents[1] / "results"

TYPES = ("NORMAL", "FIGHTING", "FLYING", "POISON", "GROUND", "ROCK", "BUG", "GHOST", "STEEL", "FIRE", "WATER", "GRASS",
         "ELECTRIC", "PSYCHIC", "ICE", "DRAGON", "DARK", "FAIRY")

# (the simulator's name, the baseline tables' name), in story order: the bosses of the owner's tables.
BOSSES = (
    ("BRENDAN_ROUTE_103_MUDKIP", "Rival Route 103"), ("ROXANNE_1", "Roxanne"), ("BRENDAN_RUSTBORO_MUDKIP", "Rival Rustboro"),
    ("BRAWLY_1", "Brawly"), ("BRENDAN_ROUTE_110_MUDKIP", "Rival Route 110"), ("WALLY_MAUVILLE", "Wally Mauville"),
    ("WATTSON_1", "Wattson"), ("FLANNERY_1", "Flannery"), ("NORMAN_1", "Norman"), ("BRENDAN_ROUTE_119_MUDKIP", "Rival Route 119"),
    ("WINONA_1", "Winona"), ("BRENDAN_LILYCOVE_MUDKIP", "Rival Lilycove"), ("TATE_AND_LIZA_1", "Tate and Liza"),
    ("JUAN_1", "Juan"), ("WALLY_VR_1", "Wally Victory Road"), ("BRENDAN_EVER_GRANDE", "Rival Ever Grande"),
    ("SIDNEY", "Sidney"), ("PHOEBE", "Phoebe"), ("GLACIA", "Glacia"), ("DRAKE", "Drake"), ("WALLACE", "Wallace"),
)
STORY = tuple(name for name, _ in BOSSES)
LABELS = dict(BOSSES)
GYMS = ("ROXANNE_1", "BRAWLY_1", "WATTSON_1", "FLANNERY_1", "NORMAN_1", "WINONA_1", "TATE_AND_LIZA_1", "JUAN_1")
# The mentor's first advice is before Roxanne: a fight before it has no advice to follow (BAL-026).
NO_ADVICE_EXISTS = ("BRENDAN_ROUTE_103_MUDKIP",)

# How a played run's advice column is named in the reports. "-" is a boss the advice does not touch.
PLAYED_ADVICE = {"on": "full", "off": "none", "played": "as_played", "-": "as_played",
                 "full": "full", "partial": "partial", "none": "none"}
ARRIVED = "arrived"  # the level of a fight that was not placed against the ace: the levels real players arrived with
TWICE, DISAGREED = "the same fight twice (kept once)", "the same fight twice with another outcome (the first kept)"
AS_IS = ("", "baseline")  # the profile names that, with no switch, are the game as it is


def label(boss: str) -> str:
    return LABELS.get(boss) or boss.replace("_", " ").title()


def story_order(bosses) -> list[str]:
    """These bosses in story order; one the owner's tables do not have comes after them, by name."""
    return sorted(bosses, key=lambda b: (STORY.index(b) if b in STORY else len(STORY), b))


# -- the owner's tables --

def number(text: str) -> int | None:
    """A blank stays blank."""
    return int(text) if text.strip() else None


def read_grid(path: Path = HERE / "baseline_r5t_grid.csv") -> tuple[dict, dict, dict]:
    """({(boss, type): rate}, {boss: rate over all types}, {type: rate over all bosses}), percent, 50 fights a cell."""
    names = {table: sim for sim, table in BOSSES}
    cells, over_types, over_bosses = {}, {}, {}
    with open(path, newline="") as file:
        for row in csv.DictReader(file):
            values = {t: number(row[t.capitalize()]) for t in TYPES}
            if row["Boss"] == "All Bosses":
                over_bosses = values
                continue
            boss = names[row["Boss"]]
            over_types[boss] = number(row["All Types"])
            cells.update({(boss, t): v for t, v in values.items() if v is not None})
    return cells, over_types, over_bosses


def read_bosses(path: Path = HERE / "baseline_r5t_bosses.csv") -> dict:
    """{boss: {"real", "as_played", "full", "none": percent or None}}."""
    names = {table: sim for sim, table in BOSSES}
    with open(path, newline="") as file:
        return {names[r["Boss"]]: {"real": number(r["Real"]), "as_played": number(r["As Played"]),
                                   "full": number(r["Full Advice"]), "none": number(r["No Advice"])}
                for r in csv.DictReader(file)}


def read_real_tries(path: Path = RESULTS / "real_teams_r5b.csv") -> dict:
    """{boss: (won, games)}: the real players' first tries, from real_teams.py's CSV. Empty if the file is missing."""
    out = {}
    if path.exists():
        with open(path, newline="") as file:
            for row in csv.DictReader(file):
                won, games = out.get(row["boss"], (0, 0))
                out[row["boss"]] = (won + int(row["won"]), games + 1)
    return out


# -- the simulator's CSVs --

@dataclass(frozen=True)
class Fight:
    boss: str
    type: str
    advice: str  # full, partial, none or as_played
    level: str  # a level step of targets.json, or "arrived"
    won: bool  # a draw is not a win
    config: str
    delta: int | None = None  # controlled runs: levels from the ace
    way: str = ""  # partial advice: mons, tms or one
    levers: str = ""  # the switches this fight had
    profile: str = ""
    pair: tuple = ()  # controlled: the team and dice it was drawn with (pair, seed, battle_seed, shape); the same in two runs: a matched pair
    offset: int = 0  # played: levels from the level players arrived with

    @property
    def setting(self) -> str:
        """The lever setting the fight belongs to, "" for the game as it is. A profile is one setting even where it has
        another switch for some boss, or none."""
        return self.levers if self.profile in AS_IS else self.profile

    @property
    def run(self) -> tuple:
        """What may be added up: one configuration, one lever setting."""
        return self.config, self.setting


def expand(paths) -> list[Path]:
    """Files, folders (their *.csv and *.csv.gz) and quoted globs -> files, each once."""
    out = []
    for word in paths:
        path = Path(word)
        if path.is_dir():
            found = sorted(path.glob("*.csv")) + sorted(path.glob("*.csv.gz"))
        elif path.exists():
            found = [path]
        else:
            found = sorted(map(Path, glob.glob(str(word))))
        if not found:
            raise FileNotFoundError(f"no CSV at {word}")
        out += [p for p in found if p not in out]
    return out


def file_tag(path: Path) -> str:
    """The configuration of a file without the column: the word after "sim_", else the whole name."""
    found = re.match(r"sim_([^_]+)", path.stem)
    return found[1] if found else "_".join(path.stem.split())


def open_rows(path):
    """A simulator CSV as text, packed (`.csv.gz`, how a large run is kept in the repository) or not."""
    if str(path).endswith(".gz"):
        return gzip.open(path, "rt", newline="")
    return open(path, newline="")


def read_fights(paths, level_of=None, impossible: set | None = None, by_run: dict | None = None,
                offsets: bool = False) -> tuple[list[Fight], Counter]:
    """(the fights the reports count, {why a row was left out: how many}).

    Counted: a sampled or controlled team's one fight, average hands, won, lost or drew. level_of(delta) names a
    controlled fight's level step (targets.py's, by default). A run without the `mode` column is a played one.
    A controlled row "impossible" (no team can stand that far below the ace, or the game has nothing for a switch to
    change) is no fight: (boss, type, advice, delta) goes into `impossible`, if given, and into by_run[(config, setting)].
    offsets: keep the played fights that were moved away from the arrival level (`Fight.offset` says how far)."""
    if level_of is None:
        import targets
        level_of = targets.load().level_of
    fights, left_out, seen = [], Counter(), {}  # seen: what makes a fight the same one -> its outcome
    profiles = {}  # (config, profile, boss) -> the switches it had there
    for path in expand(paths):
        with open_rows(path) as file:
            reader = csv.DictReader(file)
            needed = {"phase", "type", "boss", "advice", "outcome"}
            if not needed <= set(reader.fieldnames or ()):
                raise ValueError(f"{path}: not a simulator CSV (no column {', '.join(sorted(needed - set(reader.fieldnames or ())))})")
            for row in reader:
                if row["phase"] not in ("sample", "controlled"):  # best and worst teams fought again, replays of real teams
                    left_out["not a sampled team's first fight"] += 1
                    continue
                if row.get("skill", "average") not in ("", "average"):
                    left_out["not average hands"] += 1
                    continue
                if row["outcome"] not in ("won", "lost", "drew", "impossible"):
                    left_out["no result (a timeout or a fault)"] += 1
                    continue
                delta, offset = None, 0
                if row.get("mode") == "controlled":
                    advice = row["advice"] if row["advice"] in ("full", "partial", "none") else None
                    if not (row.get("delta") or "").strip():
                        left_out["controlled, without a delta"] += 1
                        continue
                    delta = int(row["delta"])
                    level = level_of(delta)
                else:
                    advice = PLAYED_ADVICE.get(row["advice"])
                    level = ARRIVED
                    offset = int(row.get("level_offset") or 0)
                    if offset and not offsets:
                        left_out["played, moved away from the arrival level (level_offset)"] += 1
                        continue
                if advice is None:
                    left_out["after a loss, or an unknown advice"] += 1
                    continue
                config = (row.get("config") or "").strip() or file_tag(path)
                fight = Fight(row["boss"], row["type"], advice, level, row["outcome"] == "won", config, delta,
                              (row.get("advice_way") or "") if advice == "partial" else "", (row.get("levers") or "").strip(),
                              (row.get("profile") or "").strip(),
                              tuple(row.get(k) or "" for k in ("pair", "seed", "battle_seed", "shape")) if delta is not None and row.get("pair") else (),
                              offset)
                if fight.profile and profiles.setdefault((config, fight.profile, fight.boss), fight.levers) != fight.levers:
                    raise ValueError(f"{path}: profile {fight.profile} has two lever settings for {fight.boss} in configuration {config}")
                if row["outcome"] == "impossible":
                    left_out["a level no team can stand at (impossible)"] += 1
                    if delta is not None:
                        for found in ([impossible] if impossible is not None else []) + (
                                [by_run.setdefault(fight.run, set())] if by_run is not None else []):
                            found.add((row["boss"], row["type"], advice, delta))
                    continue
                # A pair number is one team and seed, however many were asked for. Without it: the team, dice and level.
                same = (row.get("pair"),) if row.get("pair") else tuple(row.get(k) for k in ("seed", "battle_seed", "shape", "level"))
                key = (*fight.run, row["boss"], row["type"], advice, row.get("advice_way") or "", delta, offset, *same)
                if row.get("pair") or row.get("seed"):
                    if key in seen:
                        left_out[TWICE if seen[key] == row["outcome"] else DISAGREED] += 1
                        continue
                    seen[key] = row["outcome"]
                fights.append(fight)
    return fights, left_out
