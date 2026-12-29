# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
"""T2 balance simulator: teams like the real players' against boss trainers, AI-vs-AI.

Run from the repo root after a build:
    uv run agents/sim/sim.py [-j 6] [-n 120] [--rerun 5] [--fights 10] [--bosses ROXANNE_1 ...] [--types FIRE ...]
                             [--advice on|off|played|both|all] [--after-loss] [--levels FILE] [--shapes FILE] [--replay]
                             [--teams real|sampled] [--healed]

The ROM does the work (app/src/monotype/sim.c, teams.c): this script writes a request into gMonotypeSim (type, badges,
level, the team's places, seeds, trainer, the mentor's advice), lets the game run until the battle is over, and reads
the team and the result back.

The team. Each one takes the shape of one real game's team at that boss, drawn from --shapes (made by
agents/sim/real_teams.py from a round of players): how many Pokémon in what order, each one's level against its team's
level, whether it is the starter, a trial's guardian, a legendary or another catch, its effort values and friendship, the HP
it begins with (all of it where the game heals the party first: the rival, Wally, the League after Sidney; --healed: against everyone), how many moves it has from TMs, what it holds, and the healing items the player used in that fight. Which Pokémon of the
type fill the places is drawn anew. They know what they learned by level under the players' own rule, and evolve by
item or friendship as often as the real ones had by then.
--teams sampled is the simulator as it was before that (BAL-024): a random legal team, all at one level, with one of
four kinds of movesets, held items or none, no effort values or friendship, and three healing items.

Passes for each type and boss:
  sample      -n teams, one battle each, spread over --offsets around the team level.
  best/worst  the --rerun best and worst teams of the sample fight --fights more battles each,
              with new dice, so "strong" and "weak" aren't just one lucky or unlucky fight.
  replay      with --replay, instead: the real games' own teams, move for move, -n times each. What is left between
              its wins and the games' is the player's skill and the dice, not the team.

The mentor (the eight Gyms' first fights only; every other boss has one team rule and is marked "-"):
  --advice on    (default) the advised Pokémon, in the form of that level, each knowing its advised TM: in a free
                 slot, else in place of its weakest move (a status move first). They take other catches' places.
  --advice off   none of them, unless the type has nothing else to catch by then.
  --advice played  as many of them as the real team of that shape had, without the TMs: what players did.
  --advice both  on and off for every sampled team, the same shape, seed and dice; all: the three ways.
  (With --teams sampled, off is a team that may have one of them by chance, and there is no played.)
  --after-loss   the Gym TM on top, which the mentor hands over after a loss ("+gymtm" in the advice column).

The team level is the median of the type's games in --shapes (of all games for a type with fewer than two), or the one
--levels FILE gives: a CSV with the columns boss,type,level, type "*" for every type the file does not name
(agents/sim/levels_from_games.py). --offsets shifts around whichever is used. A boss no real game met gets the shapes
of the boss met nearest to it, and the level built in (sLeagueLevels in sim.c, else its own highest).

--mode controlled (BAL-026) measures instead of imitating: for each boss, type, advice and level step it fights -n teams.
  --delta 0 -1 -2 ...  the median level of the team's Pokémon that can fight is the level of the boss's strongest
                 Pokémon plus this. The game reads that level from the team it builds against the type; this script checks
                 the team that came back. A step no team can stand at (a starter below Lv5) gets a row "impossible".
  --advice full partial none   (all three without the option) the advised Pokémon, each with its advised TM; a part of
                 the advice, in equal thirds: only the Pokémon ("mons"), only the TMs, on Pokémon of the player's own
                 ("tms"), or one Pokémon with its TM ("one"); nothing of it. Away from the Gyms: the last Gym's advice.
  One `pair` is one shape, one seed for the draws and one for the battle's dice, under every advice and level step.
  A controlled fight starts from a snapshot of the game: the same request always gives the same fight.
  --lever NAME=VALUE ...  a what-if (BAL-029): the same fights with one thing of the game changed, such as catch=1 or
                 boss_items=0. The list is LEVERS below; agents/sim/README.md says what each stands for. A fight the game
                 has no such thing for gets a row "impossible".
  --profile NAME  the switches of agents/sim/calibration/profiles/NAME.json. Read a variant against the same line without
                 switches on the same ROM and emulator, never against fights of another build.

Beside the CSV a JSON of the same name keeps the settings of each run into it; --config FILE.json fights those runs again.

One CSV row per battle is appended to agents/results/sim.csv as it finishes. At the end it
prints, and writes to agents/results/summary.csv, each type's weak, average and strong win
rate against each boss. The same seed builds the same team, but a battle's dice still differ
from run to run (not in the controlled mode).
"""

import argparse
import csv
import hashlib
import itertools
import json
import os
import queue
import random
import statistics
import struct
import subprocess
import threading
import time
from collections import defaultdict

import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "mcp"))  # the emulator server
import mcp_server as gba
from play.common import ITEM_IDS, ITEM_NAMES, MOVE_NAMES  # counted: names given by another's name too (check_sets.py)

SAVE = gba.SAVES / "route101-bag.sav"
RESULTS = gba.RESULTS
SHAPES = RESULTS / "real_teams_r5b.csv"  # the last round of players
# struct MonotypeSim (include/monotype_sim.h): the request and the result, the six party slots, the request for a team that is not sampled.
# The game's compiler settings (-mabi=apcs-gnu) pad every struct to a multiple of 4 bytes: hence the x's.
HEADER = struct.Struct("<BBBbBBHIIBBBBBBBBB3x")
SLOT = struct.Struct("<H4HBBH2x")
SHAPED = struct.Struct("<BBBx4H")
PLACE = struct.Struct("<BbBBBBHB3x")
CONTROLLED = struct.Struct("<BbBBBBBx")
STEPS_A_FRAME = 8  # of a controlled battle: at 2 (what the game's own FAST option does) it took a third longer, at 16 no less than at 8
SWITCHES = struct.Struct("<bBBbbbBBBBBx")  # struct MonotypeSimLevers
RESULTS_AT = HEADER.size + 6 * SLOT.size + SHAPED.size + 6 * PLACE.size  # CONTROLLED, whose last three are results
SIZE = RESULTS_AT + CONTROLLED.size + SWITCHES.size
# The what-if switches in the order of SWITCHES: the game as it is, the other values, and the byte the game wants for one.
AI_SETS = ("as_is", "plain", "sharp")  # MONOTYPE_SIM_AI_*
LEVERS = {
    "catch": (0, range(-8, 9), int),
    "advised": (3, range(1, 4), lambda most: most % 3),  # MONOTYPE_ADVICE_PICKS: all he names
    "advised_tm": (1, (0, 1), lambda told: 1 - told),
    "tms": (0, range(-8, 9), int),
    "tm_moves": (0, range(-4, 5), int),
    "boss_spread": (0, range(-20, 21), int),
    "boss_size": (0, range(-5, 1), abs),
    "boss_items": (1, (0, 1), lambda held: 1 - held),
    "boss_relief": (1, (0, 1), lambda eased: 1 - eased),
    "boss_pair": ("as_is", ("as_is", 0, 1, 2, 3, 4), lambda pair: 0 if pair == "as_is" else pair + 1),
    "boss_ai": ("as_is", AI_SETS, AI_SETS.index),
}
PROFILES = gba.AGENTS / "sim" / "calibration" / "profiles"
TEAMS = {"sampled": 0, "real": 1, "replay": 2}  # MONOTYPE_SIM_TEAM_*
# The game heals the party before these fights (the League after each member of it; the rival and Wally on the owner's
# word, Dec 28), whatever the measured games began them with.
HEALED = ("BRENDAN_", "WALLY_", "PHOEBE", "GLACIA", "DRAKE", "WALLACE")
KINDS = {"S": 1, "O": 2, "L": 3, "G1": 4, "G2": 5, "G3": 6}  # MONOTYPE_SIM_SLOT_*
TYPE_ITEM, MEGA_STONE = 0xFFFF, 0xFFFE  # MONOTYPE_SIM_TYPE_ITEM, MONOTYPE_SIM_MEGA_STONE
REQUEST, DONE = 1, 3
BATTLE_TIMEOUT_FRAMES = 200000
# mGBA's memory grows by about 1 MB a battle (270 MB to over 1 GB in 600 battles), so each emulator is
# replaced after this many. And if the PC still runs short of memory, the run stops instead of freezing it.
BATTLES_PER_EMULATOR = 150
MIN_FREE_MB = 3000
LEVEL_OFFSETS = {"real": (0,), "sampled": (-3, -2, -1, 0, 1, 2)}  # from the team level; real shapes already hold the games that came stronger or weaker
STYLES = ("stab", "coverage", "mixed", "random")  # of sampled teams
SKILLS = ("weak", "average", "strong")  # MONOTYPE_SIM_SKILL_*: move choice and switching
IMPOSSIBLE = 255  # MONOTYPE_SIM_NO_SUCH_STEP
OUTCOMES = {1: "won", 2: "lost", 3: "drew", IMPOSSIBLE: "impossible"}
WAYS = {"on": 1, "off": 0, "played": 4, "-": 0}  # MONOTYPE_SIM_ADVISED, MONOTYPE_SIM_AS_PLAYED
GYM_TM = 2  # MONOTYPE_SIM_GYM_TM
STEPS = ("full", "partial", "none")  # the advice in the controlled mode
PARTIAL = ("mons", "tms", "one")
STEP_WAYS = {"full": 1, "none": 0, "mons": 8, "tms": 16, "one": 32}  # MONOTYPE_SIM_ADVISED, MONOTYPE_SIM_ADVICE_*
# Boss -> badges the player has when they meet. The gyms are tailored (2026-12-12); the League is still
# vanilla, and S8 adds the rival, Wally and admins.
# The fights the mentor advises for: the eight Gyms, the first time.
GYMS = ("ROXANNE_1", "BRAWLY_1", "WATTSON_1", "FLANNERY_1", "NORMAN_1", "WINONA_1", "TATE_AND_LIZA_1", "JUAN_1")
REMATCHES = ("ROXANNE_5", "BRAWLY_5", "WATTSON_5", "FLANNERY_5", "NORMAN_5", "WINONA_5", "TATE_AND_LIZA_5", "JUAN_5")
BOSSES = {
    "ROXANNE_1": 0, "BRAWLY_1": 1, "WATTSON_1": 2, "FLANNERY_1": 3, "NORMAN_1": 4, "WINONA_1": 5,
    "TATE_AND_LIZA_1": 6, "JUAN_1": 7, "SIDNEY": 8, "PHOEBE": 8, "GLACIA": 8, "DRAKE": 8, "WALLACE": 8,
    # The rival and Wally: their teams are built from the player's type (src/monotype/teams.c).
    "BRENDAN_ROUTE_103_MUDKIP": 0, "BRENDAN_RUSTBORO_MUDKIP": 1, "BRENDAN_ROUTE_110_MUDKIP": 2, "WALLY_MAUVILLE": 2,
    "BRENDAN_ROUTE_119_MUDKIP": 5, "BRENDAN_LILYCOVE_MUDKIP": 6, "WALLY_VR_1": 8, "BRENDAN_EVER_GRANDE": 8,
    # Team Magma and Team Aqua. MAXIE_MOSSDEEP is the tag battle beside Steven, against Maxie and Tabitha.
    "TABITHA_MT_CHIMNEY": 3, "MAXIE_MT_CHIMNEY": 3, "SHELLY_WEATHER_INSTITUTE": 5, "MATT": 6,
    "TABITHA_MAGMA_HIDEOUT": 6, "MAXIE_MAGMA_HIDEOUT": 6, "MAXIE_MOSSDEEP": 7, "SHELLY_SEAFLOOR_CAVERN": 7, "ARCHIE": 7,
    "MAXIE_TERRA_CAVE": 8, "ARCHIE_MARINE_CAVE": 8,  # in the weather caves, before the League (Dec 18)
    # The Leaders' rematches: four are required before the League (Dec 18). Not in the long run's default list.
    **dict.fromkeys(REMATCHES, 8),
}
# Boss -> its team size, which is a sampled team's too up to the fourth Gym (after it the player has six).
BOSS_SIZES = {
    "ROXANNE_1": 3, "BRAWLY_1": 4, "WATTSON_1": 4, "FLANNERY_1": 5, "NORMAN_1": 5, "WINONA_1": 6,
    "TATE_AND_LIZA_1": 6, "JUAN_1": 6, "SIDNEY": 6, "PHOEBE": 6, "GLACIA": 6, "DRAKE": 6, "WALLACE": 6,
    "BRENDAN_ROUTE_103_MUDKIP": 1, "BRENDAN_RUSTBORO_MUDKIP": 2, "BRENDAN_ROUTE_110_MUDKIP": 3, "WALLY_MAUVILLE": 3,
    "BRENDAN_ROUTE_119_MUDKIP": 4, "BRENDAN_LILYCOVE_MUDKIP": 5, "WALLY_VR_1": 6, "BRENDAN_EVER_GRANDE": 6,
    "TABITHA_MT_CHIMNEY": 4, "MAXIE_MT_CHIMNEY": 4, "SHELLY_WEATHER_INSTITUTE": 4, "MATT": 4,
    "TABITHA_MAGMA_HIDEOUT": 4, "MAXIE_MAGMA_HIDEOUT": 4, "MAXIE_MOSSDEEP": 3, "SHELLY_SEAFLOOR_CAVERN": 4, "ARCHIE": 4,
    "MAXIE_TERRA_CAVE": 6, "ARCHIE_MARINE_CAVE": 6, **dict.fromkeys(REMATCHES, 6),
}
TRAINER_IDS = {name: number for number, name in
               gba.parse_names("include/constants/opponents.h", r"^#define TRAINER_(\w+)\s+(\d+)$").items()}
TYPE_IDS = {name: number for number, name in gba.TYPE_NAMES.items()}
SPECIES_IDS = {name: number for number, name in gba.SPECIES_NAMES.items()}
MOVE_IDS = {name: number for number, name in MOVE_NAMES.items()}
TYPES = [t for t in TYPE_IDS if t not in ("NONE", "MYSTERY", "STELLAR")]
FIELDS = ["phase", "type", "boss", "advice", "badges", "level", "level_offset", "style", "items", "skill", "shape", "seed", "battle_seed", "outcome",
          "turns", "player_hp", "foe_hp", "size", "frames", "team"]
OLD_FIELDS = list(FIELDS)  # before BAL-026: a file that begins with these goes on with them
FIELDS += ["mode", "advice_way", "advice_gym", "advised_mons", "advised_tms", "ace_level", "delta", "median_level", "mean_level", "max_level",
           "min_level", "pair", "config"]
BAL026_FIELDS = list(FIELDS)  # before BAL-029: the same for a file of the usual mode
FIELDS[-1:] = ["levers", "profile", "config"]
CONTROLLED_KEY = ("mode", "config", "type", "boss", "pair", "advice", "advice_way", "delta", "skill", "shape", "seed", "battle_seed")


KEY = ("phase", "type", "boss", "seed", "battle_seed", "skill", "shape", "advice", "level", "level_offset")  # what makes a battle the same one


def key_of(row: dict) -> tuple:
    return tuple(str(row[k]) for k in CONTROLLED_KEY) if row.get("mode") == "controlled" else tuple(row[k] for k in KEY)


def advice_gym(boss: str) -> str:
    """The Gym whose advice a player has when they meet this boss: its own, else the last one before; "" before Roxanne."""
    return boss if boss in GYMS else GYMS[BOSSES[boss] - 1] if BOSSES[boss] else ""


def read_levers(asked: dict, where: str) -> dict:
    """{switch: value} with the values as LEVERS has them. Stops on a name or value that is not there."""
    out = {}
    for name, value in asked.items():
        value = int(value) if str(value).lstrip("+-").isdigit() else value
        if name not in LEVERS or value not in LEVERS[name][1]:
            known = LEVERS[name][1] if name in LEVERS else LEVERS
            sys.exit(f"{where}: no switch {name}={value} (there is: {' '.join(map(str, known))})")
        out[name] = value
    return out


def levers_of(levers: dict, boss: str) -> dict:
    """The switches of a fight against this boss, without those that leave the game as it is."""
    asked = {**levers.get("all", {}), **levers.get("per_boss", {}).get(boss, {})}
    return {name: asked[name] for name in sorted(asked) if asked[name] != LEVERS[name][0]}


def read_profile(name: str) -> dict:
    path = PROFILES / f"{name}.json"
    if not path.exists():
        sys.exit(f"no profile {name}; there is: {' '.join(sorted(p.stem for p in PROFILES.glob('*.json')))}")
    profile = json.load(open(path))
    if set(profile) - {"per_boss"} != {"name", "about", "levers"} or profile["name"] != name:
        sys.exit(f"{path}: it takes the name {name}, about, levers and per_boss")
    if unknown := set(profile.get("per_boss", {})) - set(BOSSES):
        sys.exit(f"{path}: no such boss: {' '.join(sorted(unknown))}")
    return {"all": read_levers(profile["levers"], str(path)), "per_boss": {boss: read_levers(own, str(path)) for boss, own in profile.get("per_boss", {}).items()}}


def number(value: float) -> str:
    return f"{value:.2f}".rstrip("0").rstrip(".")


def free_mb() -> int:
    for line in open("/proc/meminfo"):
        if line.startswith("MemAvailable"):
            return int(line.split()[1]) // 1024
    return MIN_FREE_MB


wrong: list = []  # what a check of a fight's team found; the run ends with it


def worker(index: int, jobs: queue.Queue, rows: list, lock: threading.Lock, writer, file) -> None:
    while not jobs.empty():
        try:
            if not one_emulator(index, jobs, rows, lock, writer, file):
                break
        except (gba.ToolError, OSError) as error:  # mGBA died (this PC's RAM, a full disk): a fresh emulator goes on, and fights the lost battle
            print(f"sim-{index}: {error}; starting again", flush=True)
            time.sleep(5)
        except AssertionError as error:  # a row would not say what was fought: nobody goes on
            wrong.append(str(error))
            while not jobs.empty():
                jobs.get_nowait()


def request_of(job: dict) -> bytes:
    """struct MonotypeSim for this fight."""
    advice, controlled = job["advice"], job["mode"] == "controlled"
    way, _, after = advice.partition("+")
    mentor = STEP_WAYS[job["advice_way"] or advice] if controlled else WAYS[way] | (GYM_TM if after else 0)
    gym = GYMS.index(job["advice_gym"]) + 1 if controlled and job["advice_gym"] else 0
    return (HEADER.pack(REQUEST, TYPE_IDS[job["type"]], BOSSES[job["boss"]], job["level_offset"], job["size"], STYLES.index(job["style"]) if job["style"] in STYLES else 0,
                        TRAINER_IDS[job["boss"]], job["seed"], job["battle_seed"], job["items"], 0, 0, 0, 0, SKILLS.index(job["skill"]), 0, mentor, job["level"])
            + job["party"].ljust(6 * SLOT.size, b"\0") + SHAPED.pack(TEAMS[job["team"]], *job["evolved"], *job["bag"]) + job["places"].ljust(6 * PLACE.size, b"\0")
            + CONTROLLED.pack(controlled, job["delta"] if controlled else 0, STEPS_A_FRAME, gym, 0, 0, 0)
            + SWITCHES.pack(*(byte(job["levers"].get(name, neutral)) for name, (neutral, _, byte) in LEVERS.items())))


def one_emulator(index: int, jobs: queue.Queue, rows: list, lock: threading.Lock, writer, file) -> bool:
    """Fights up to BATTLES_PER_EMULATOR jobs on a fresh emulator. False if this worker should stop."""
    emu = gba.launch(f"sim-{index}", str(SAVE), unseen=True)
    sim = emu.symbols["gMonotypeSim"]
    main = emu.symbols["gMain"] + 4
    overworld = emu.symbols["CB2_Overworld"]

    def screen() -> int:
        return struct.unpack("<I", emu.read(main, 4))[0] & ~1

    fighting = None  # the fight that is on and has no row yet
    controlled = any(job["mode"] == "controlled" for job in list(jobs.queue)[:1])
    try:
        if controlled:  # from here every frame is ours, and so are the dice: every emulator's snapshot is the same game
            emu.command("reset")
        while screen() != overworld:
            if controlled:
                emu.write(emu.symbols["gRngValue"], bytes(range(16)))
            emu.command("press A 4 30")  # through the title screen, then CONTINUE
        emu.command("wait 60")
        start_state = emu.folder / "states" / "start.ss"  # a controlled fight begins here, whatever was fought before it
        if controlled:
            emu.command(f"savestate {start_state}")
        for _ in range(BATTLES_PER_EMULATOR):
            if free_mb() < MIN_FREE_MB:
                print(f"sim-{index}: under {MIN_FREE_MB} MB of memory free, stopping", flush=True)
                return False
            try:
                job = jobs.get_nowait()
            except queue.Empty:
                return False
            fighting, type_name, boss, advice = job, job["type"], job["boss"], job["advice"]
            if controlled:
                emu.command(f"loadstate {start_state}")
            start = int(emu.command("frame"))
            request = request_of(job)
            emu.write(sim + 1, request[1:])
            emu.write(sim, request[:1])  # the state byte last: it starts the battle
            frames = int(emu.command(f"until {sim:x} {DONE} {BATTLE_TIMEOUT_FRAMES} B")) - start
            data = emu.read(sim, SIZE)
            state, *_, outcome, turns, player_hp, foe_hp, _, _, _, _ = HEADER.unpack_from(data)
            if state == DONE and outcome not in OUTCOMES:
                emu.command(f"screenshot {emu.folder / 'shots' / f'outcome-{job["seed"]}.png'}")
            *_, ace, advised_mons, advised_tms = CONTROLLED.unpack_from(data, RESULTS_AT)
            team, levels, able = [], [], []
            for i in range(6):
                species, *moves, level, hp, item = SLOT.unpack_from(data, HEADER.size + i * SLOT.size)
                if species:
                    levels.append(level)
                    able += [level] if hp else []
                    names = "/".join(MOVE_NAMES.get(m, str(m)) for m in moves if m)
                    held = f" @{ITEM_NAMES.get(item, item)}" if item else ""
                    team.append(f"{gba.SPECIES_NAMES.get(species, species)} L{level}{held} {names}")
            median = statistics.median(able)
            if controlled and state == DONE and outcome != IMPOSSIBLE and median != ace + job["delta"]:
                raise AssertionError(f"{job['pair']} {advice} {job['delta']}: the median level is {median} against an ace of {ace}: {team}")
            advised = controlled and job["advice_gym"] or not controlled and advice != "-"
            row = dict({key: job[key] for key in (*KEY, "style", "items", "mode", "advice_way", "advice_gym", "pair", "config")}, badges=BOSSES[boss], turns=turns, player_hp=player_hp, foe_hp=foe_hp,
                       size=len(team), frames=frames, team="; ".join(team),
                       advised_mons=advised_mons if advised else "", advised_tms=advised_tms if advised else "", ace_level=ace,
                       delta=job["delta"] if controlled else number(median - ace), median_level=number(median), mean_level=number(statistics.mean(levels)),
                       max_level=max(levels), min_level=min(levels),
                       outcome=OUTCOMES.get(outcome, f"outcome {outcome}") if state == DONE else "timeout",
                       levers=" ".join(f"{k}={v}" for k, v in job["levers"].items()), profile=job["profile"])
            with lock:
                rows.append(row)
                writer.writerow(row)  # as it happens, so a long run can be watched and loses nothing if stopped
                file.flush()
            fighting = None
            if controlled:
                if state != DONE:
                    emu.command(f"screenshot {emu.folder / 'shots' / 'timeout.png'}")
                continue  # the next one starts from the snapshot
            if state != DONE:  # stuck battle: this emulator can't take another request
                emu.command(f"screenshot {emu.folder / 'shots' / 'timeout.png'}")
                return True
            emu.command("wait 30")  # back on the map, ready for the next request
        return True
    except (gba.ToolError, OSError):  # the emulator died in the middle of a fight: another one fights it, or it would be missing from the run
        if fighting and fighting.setdefault("tries", 0) < 2:
            fighting["tries"] += 1
            jobs.put(fighting)
        raise
    finally:
        emu.close()


def run(job_list: list, workers: int, writer, file, done: dict) -> list:
    """Fight every job on up to `workers` emulators; returns the rows. Jobs already in the CSV
    (`done`, from a run that was stopped) are not fought again."""
    jobs: queue.Queue = queue.Queue()
    rows, lock = [], threading.Lock()
    for job in job_list:
        key = key_of(job)
        if key in done:
            rows.append(done[key])
        else:
            jobs.put(job)
    job_list = [None] * jobs.qsize()
    threads = [threading.Thread(target=worker, args=(i, jobs, rows, lock, writer, file))
               for i in range(min(workers, len(job_list)))]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    if wrong:
        sys.exit("STOPPED, a team is not what was asked for: " + "; ".join(wrong))
    return rows


def rate(rows: list) -> str:
    return f"{100 * sum(r['outcome'] == 'won' for r in rows) // len(rows)}" if rows else ""


def read_levels(path: str) -> dict:
    """{(boss, type or "*"): team level} from a CSV with the columns boss,type,level (more columns are ignored)."""
    reader = csv.DictReader(open(path, newline=""))
    if not {"boss", "type", "level"} <= set(reader.fieldnames or ()):
        sys.exit(f"{path}: the columns boss,type,level are needed")
    levels, unknown = {}, set()
    for row in reader:
        if row["boss"] not in BOSSES or row["type"] not in (*TYPES, "*"):
            unknown.add(f"{row['boss']},{row['type']}" if row["boss"] in BOSSES else row["boss"])
            continue
        levels[row["boss"], row["type"]] = int(row["level"])
        if not 1 <= levels[row["boss"], row["type"]] <= 100:
            sys.exit(f"{path}: level {row['level']} for {row['boss']},{row['type']}")
    if unknown:
        print(f"{path}: not known here, ignored: {' '.join(sorted(unknown))}")
    return levels


def read_shapes(path: str, healed: bool = False) -> tuple[dict, dict]:
    """{boss: [the games' teams there]} from real_teams.py's CSV, each {"run", "type", "places", "bag", "evolved", "party"}
    ready for a request, and {(boss, type or "*"): median team level}. healed: every Pokémon at full HP."""
    from real_teams import useful  # (here: it reads the game's sources, which takes a second)

    rows = [r for r in csv.DictReader(open(path, newline="")) if r["boss"] in BOSSES]
    averages, chances = defaultdict(list), defaultdict(lambda: [0, 0, 0, 0])
    for r in rows:
        averages[r["boss"], "*"].append(float(r["average"]))
        averages[r["boss"], r["type"]].append(float(r["average"]))
        for i, column in enumerate(("item_evolved", "item_could", "other_evolved", "other_could")):
            chances[r["boss"]][i] += int(r[column])
    levels = {cell: int(statistics.median(own) + 0.5) for cell, own in averages.items() if cell[1] == "*" or len(own) > 1}
    shapes = defaultdict(list)
    for r in rows:
        level, places, party = level_of(levels, r["boss"], r["type"]), b"", b""
        for word, text in zip(r["slots"].split(), r["team"].split("; ")):
            kind, own, effort, friendship, tms, advised, hp = word.split("/")
            name, _, *rest = text.split(" ")
            item = rest.pop(0)[1:] if rest[0].startswith("@") else ""
            worth = useful(item)
            held = MEGA_STONE if worth == "mega" else TYPE_ITEM if worth == "type" else ITEM_IDS[item] if worth else 0
            places += PLACE.pack(KINDS[kind], int(own) - level, int(effort) // 6, int(friendship), int(tms), int(advised), held, 100 if healed or r["boss"].startswith(HEALED) else int(hp))
            moves = [MOVE_IDS[m] for m in rest[0].split("/") if m] if rest else []
            party += SLOT.pack(SPECIES_IDS[name], *(moves + [0] * 4)[:4], int(own), 0, ITEM_IDS.get(item, 0))
        done, could, met, had = chances[r["boss"]]
        shapes[r["boss"]].append({"run": r["run"], "type": r["type"], "places": places, "party": party,
                                  "listed": r["listed"] == r["size"], "evolved": (100 * done // max(1, could), 100 * met // max(1, had)),
                                  "bag": ([ITEM_IDS[i] for i in r["used"].split()] + [0] * 4)[:4], "won": int(r["won"])})
    return dict(shapes), levels


def level_of(levels: dict, boss: str, type_name: str) -> int:
    """The file's level for this cell, or 0: the built-in one."""
    return levels.get((boss, type_name), levels.get((boss, "*"), 0))


def report_missing(levels: dict, path: str, bosses: list, types: list) -> None:
    missing = {boss: [t for t in types if not level_of(levels, boss, t)] for boss in bosses}
    for boss, without in missing.items():
        if without:
            print(f"built-in level, not in {path}: {boss} ({'every type' if len(without) == len(types) else ' '.join(without)})")
    if not any(missing.values()):
        print(f"every boss and type fought here has its level from {path}")


def skills_of(args, i: int) -> tuple:
    """The hands the i-th team fights in: the same team and dice at each, so the difference is the play."""
    return (args.skill, "weak") if args.weak and i % args.weak == 0 else (args.skill,)


def sha1(path) -> str:
    return hashlib.sha1(open(path, "rb").read()).hexdigest()


def git(*words: str) -> str:
    return subprocess.run(["git", *words], cwd=gba.REPO, capture_output=True, text=True).stdout.strip()


HERE = os.path.dirname(os.path.abspath(__file__))
NOT_SAVED = ("j", "out", "summary", "config")  # how and where a run was fought, not what


def settings_of(args) -> dict:
    """All that decides how one fight goes. Its hash is the `config` column: equal hashes, equal fights. Which cells were
    fought and how often is not in it, so that more fights of a cell can be added to those it has."""
    settings = {k: getattr(args, k) for k in ("mode", "seed", "skill", "healed")}
    if args.mode != "controlled":
        settings.update({k: getattr(args, k) for k in ("teams", "replay", "after_loss")}, levels=sha1(args.levels) if args.levels else "")
    else:  # what the switches come to, by boss where it is another than for all: a profile's name decides nothing
        levers = getattr(args, "levers", {})
        plain = levers_of(levers, "")
        settings["levers"] = {"all": plain, **{boss: own for boss in levers.get("per_boss", {}) if (own := levers_of(levers, boss)) != plain}}
    settings.update(rom=sha1(gba.APP / "pokeemerald.gba"), save=sha1(SAVE), shapes=sha1(args.shapes) if args.teams == "real" else "", emulator=sha1(gba.MGBA.resolve()),
                    scripts=[sha1(os.path.join(HERE, name)) for name in ("sim.py", "real_teams.py")])
    return settings


def hash_of(what) -> str:
    return hashlib.sha1(json.dumps(what, sort_keys=True).encode()).hexdigest()[:12]


def save_run(args, settings: dict, config: str, jobs: list) -> None:
    """Adds this run to the JSON beside the CSV: its options, what it was fought with, and a hash of its seeds and shapes."""
    path = os.path.splitext(args.out)[0] + ".json"
    saved = json.load(open(path)) if os.path.exists(path) else {"runs": []}
    others = {run["config"] for run in saved["runs"]} - {config}
    if others and args.mode == "controlled":
        sys.exit(f"{path}: the fights of {args.out} had other settings ({' '.join(others)}, now {config}). Name another --out")
    options = {k: v for k, v in vars(args).items() if k not in NOT_SAVED}
    options.update({k: os.path.relpath(options[k], gba.REPO) for k in ("shapes", "levels") if options[k]})  # (run from the repo root)
    seeds = hash_of([[job["type"], job["boss"], job["shape"], job["seed"], job["battle_seed"]] for job in jobs])
    run = {"config": config, "settings": settings, "options": options, "commit": git("rev-parse", "HEAD"),
           "uncommitted": bool(git("status", "--porcelain", "-uno")), "fights": len(jobs), "seeds": seeds}
    run["run"] = hash_of(run)
    if run["run"] not in [r["run"] for r in saved["runs"]]:
        saved["runs"].append(run)
        with open(path, "w") as file:
            json.dump(saved, file, indent=1)
    print(f"config {config}, saved in {path}", flush=True)


def controlled_jobs(args, shapes: dict, config: str) -> list:
    """The fights of --mode controlled. A pair is one shape, one team seed and one battle seed under every advice and level."""
    jobs = []
    for boss, type_name in itertools.product(args.bosses, args.types):
        rng = random.Random(cell_seed(args, type_name, boss))
        near = nearest(shapes, boss, type_name == args.types[0])
        gym = advice_gym(boss)
        steps = [step for step in args.advice if gym or step == "none"]
        if type_name == args.types[0] and len(steps) < len(args.advice):
            print(f"{boss}: nobody has advised the player yet, so only `none` is fought" if steps else f"{boss}: nobody has advised the player yet: not fought")
        for i in range(args.n):
            seed, shape = rng.getrandbits(32), rng.choice(shapes[near])
            pair = dict(type=type_name, boss=boss, level=0, level_offset=0, size=0, style="real", items=1, party=b"", phase="controlled", team="real", seed=seed,
                        battle_seed=seed, skill=args.skill, shape=shape["run"], mode="controlled", config=config, levers=levers_of(args.levers, boss), profile=args.profile, pair=f"{type_name}-{boss}-{i}",
                        advice_gym=gym, **{k: shape[k] for k in ("places", "bag", "evolved")})
            jobs += [dict(pair, advice=step, advice_way=PARTIAL[i % 3] if step == "partial" else "", delta=delta) for step in steps for delta in args.delta]
    return jobs


def controlled_table(args, rows: list) -> None:
    """Win rates by advice and level, printed and written to --summary. (The reports with intervals: agents/sim/calibration/.)"""
    cells = defaultdict(list)
    for row in rows:
        cells[row["boss"], row["type"], row["advice"], int(row["delta"])].append(row)
    table = []
    for boss, type_name, step in itertools.product(args.bosses, args.types, args.advice):
        line = dict(boss=boss, type=type_name, advice=step)
        for delta in args.delta:
            cell = cells[boss, type_name, step, delta]
            fought = [r for r in cell if r["outcome"] in ("won", "lost", "drew")]
            line.update({f"d{delta}": rate(fought) or ("-" if cell else ""), f"fights{delta}": len(fought)})
        if any(line[f"d{delta}"] for delta in args.delta):
            table.append(line)
    with open(args.summary, "w", newline="") as file:
        writer = csv.DictWriter(file, ["boss", "type", "advice", *(f"{k}{d}" for k in ("d", "fights") for d in args.delta)])
        writer.writeheader()
        writer.writerows(table)
    print("win % (- : no team can stand there)  " + "".join(f"{f'ace{d:+d}' if d else 'ace':>7}" for d in args.delta))
    for line in table:
        print(f"{line['boss']:25}{line['type']:9}{line['advice']:8}" + "".join(f"{line[f'd{d}']:>7}" for d in args.delta))


def cell_seed(args, type_name: str, boss: str) -> str:
    return f"{type_name} {boss}" + (f" {args.seed}" if args.seed else "")  # the same command line samples the same teams


def nearest(shapes: dict, boss: str, say: bool) -> str:
    near = boss if boss in shapes else min(shapes, key=lambda b: (abs(BOSSES[b] - BOSSES[boss]), b))
    if near != boss and say:
        print(f"no real game met {boss}: the teams of {near}")
    return near


def played_jobs(args, shapes: dict, levels: dict, config: str) -> tuple[list, list, dict]:
    """The fights of the usual mode, the cells its table has a line for, and the team levels."""
    if args.levels:
        levels = read_levels(args.levels)
    if args.levels:
        report_missing(levels, args.levels, args.bosses, args.types)
    ways = {"both": ["on", "off"], "all": ["played", "on", "off"]}.get(args.advice, [args.advice])
    ways = {boss: ["-"] if args.replay else [w + ("+gymtm" if args.after_loss else "") for w in ways] if boss in GYMS else ["-"] for boss in args.bosses}
    cells = [(boss, type_name, advice) for boss, type_name in itertools.product(args.bosses, args.types) for advice in ways[boss]]

    sample = []
    for boss, type_name in itertools.product(args.bosses, args.types):
        rng = random.Random(cell_seed(args, type_name, boss))
        cell = dict(type=type_name, boss=boss, level=level_of(levels, boss, type_name), size=0, style="real", items=1, party=b"", evolved=(0, 0), bag=[0] * 4, places=b"",
                    mode="played", advice_way="", advice_gym=boss if boss in GYMS and not args.replay else "", pair="", config=config, levers={}, profile="")
        if args.teams == "sampled":
            for i in range(args.n):
                seed = rng.getrandbits(32)
                # As many Pokémon as the boss has, and a full party in every battle after the fourth Gym
                # (user, Dec 19; until then one fewer to one more than the boss).
                size = 6 if BOSSES[boss] >= 4 and boss != "MAXIE_MOSSDEEP" else BOSS_SIZES[boss]  # beside Steven: three
                style, items = rng.randrange(len(STYLES)), rng.randrange(2)
                sample += [dict(cell, phase="sample", team="sampled", level_offset=args.offsets[i % len(args.offsets)], size=size, style=STYLES[style], items=items,
                                seed=seed, battle_seed=seed, skill=skill, shape="even", advice=advice) for skill in skills_of(args, i) for advice in ways[boss]]
            continue
        near = nearest(shapes, boss, type_name == args.types[0])
        if args.replay:
            for shape in (s for s in shapes[near] if s["type"] == type_name and s["listed"]):
                for _ in range(args.n):
                    seed = rng.getrandbits(32)
                    sample.append(dict(cell, phase="replay", team="replay", level_offset=0, seed=seed, battle_seed=seed, skill=args.skill, advice="-", shape=shape["run"],
                                       **{k: shape[k] for k in ("places", "party", "bag")}))
            continue
        for i in range(args.n):
            seed, shape = rng.getrandbits(32), rng.choice(shapes[near])
            sample += [dict(cell, phase="sample", team="real", level_offset=args.offsets[i % len(args.offsets)], seed=seed, battle_seed=seed, skill=skill, advice=advice,
                            shape=shape["run"], **{k: shape[k] for k in ("places", "bag", "evolved")}) for skill in skills_of(args, i) for advice in ways[boss]]
    return sample, cells, levels


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("played", "controlled"), default="played", help="teams at the levels players had, or at a chosen level against the ace")
    parser.add_argument("--delta", nargs="+", type=int, help="controlled: the team's median level against the ace's (0 -1 -2 -3 -4)")
    parser.add_argument("--lever", nargs="+", metavar="NAME=VALUE", default=[], help=f"controlled: what if ({', '.join(LEVERS)}); agents/sim/README.md")
    parser.add_argument("--profile", default="", help="controlled: the switches of agents/sim/calibration/profiles/NAME.json")
    parser.add_argument("--seed", type=int, default=0, help="another number: other teams and dice")
    parser.add_argument("--config", help="the JSON beside a CSV: fight its runs again (with another --out)")
    parser.add_argument("-j", type=int, default=6, help="emulators at once")
    parser.add_argument("-n", type=int, default=120, help="sampled teams per type and boss")
    parser.add_argument("--rerun", type=int, default=5, help="how many of the best, and of the worst, teams fight again")
    parser.add_argument("--fights", type=int, default=10, help="battles for each of those teams")
    parser.add_argument("--bosses", nargs="*", default=[b for b in BOSSES if b not in REMATCHES])
    parser.add_argument("--types", nargs="*", default=TYPES)
    parser.add_argument("--offsets", nargs="*", type=int, help="levels from the team level")
    parser.add_argument("--advice", nargs="+", choices=("on", "off", "played", "both", "all", *STEPS), help="the mentor's Pokémon and TMs at the Gyms (on); controlled: full, partial, none")
    parser.add_argument("--teams", choices=("real", "sampled"), default="real", help="shaped like the real games' teams, or random ones as before BAL-024")
    parser.add_argument("--after-loss", action="store_true", help="at the Gyms the team also has the Gym TM")
    parser.add_argument("--levels", help="CSV with boss,type,level: the team levels to fight at")
    parser.add_argument("--shapes", default=str(SHAPES), help="the real teams the samples are shaped like (real_teams.py)")
    parser.add_argument("--healed", action="store_true", help="every team at full HP: the boss without the road before it (use another --out)")
    parser.add_argument("--replay", action="store_true", help="fight with the real games' own teams, -n times each")
    parser.add_argument("--skill", choices=SKILLS, default="average", help="how well the player picks moves and switches")
    parser.add_argument("--weak", type=int, default=3, help="every Nth team also fights in weak hands (0: none)")
    parser.add_argument("--out", default=str(RESULTS / "sim.csv"))
    parser.add_argument("--summary", default=str(RESULTS / "summary.csv"))
    args = parser.parse_args()
    if (args.lever or args.profile) and (args.mode != "controlled" or args.lever and args.profile) and not args.config:
        parser.error("--lever or --profile, one of them, with --mode controlled")
    if wrong_words := [word for word in args.lever if "=" not in word]:
        parser.error(f"--lever takes NAME=VALUE: {' '.join(wrong_words)}")
    args.levers = read_profile(args.profile) if args.profile else {"all": read_levers(dict(word.split("=", 1) for word in args.lever), "--lever"), "per_boss": {}}
    del args.lever  # (in `levers` now: a saved run keeps the switches themselves, whatever becomes of the profile)
    if args.config:
        runs = json.load(open(args.config))["runs"]
        if os.path.abspath(args.config) == os.path.abspath(os.path.splitext(args.out)[0] + ".json"):
            parser.error("--config fights the runs again: name another --out")
        for run in runs:
            again = argparse.Namespace(**run["options"], **{k: getattr(args, k) for k in NOT_SAVED})
            if (now := settings_of(again)) != run["settings"]:
                sys.exit(f"{args.config}: not the same any more: {' '.join(k for k in now if now[k] != run['settings'].get(k))}. Check out commit {run['commit'][:10]} and build it")
            fight(again)
        return
    if args.mode == "controlled":
        args.advice = [step for step in STEPS if step in (args.advice or STEPS) or "all" in (args.advice or ())]
        args.delta = args.delta or [0, -1, -2, -3, -4]
        if not args.advice or args.replay or args.teams != "real" or args.levels or args.offsets or args.after_loss:
            parser.error("--mode controlled takes --advice full, partial, none and --delta, and no --replay, --teams, --levels, --offsets or --after-loss")
    else:
        args.advice = args.advice[0] if args.advice else "on"
        if args.advice in STEPS or args.delta:
            parser.error("--advice full, partial, none and --delta need --mode controlled")
    args.offsets = args.offsets or list(LEVEL_OFFSETS[args.teams])
    if args.teams == "sampled" and (args.replay or args.advice in ("played", "all")):
        parser.error("--replay and the advice as played need --teams real")
    fight(args)


def fight(args) -> None:
    settings = settings_of(args)
    config = hash_of(settings)
    shapes, levels = read_shapes(args.shapes, args.healed) if args.teams == "real" else ({}, {})
    if args.mode == "controlled":
        sample = controlled_jobs(args, shapes, config)
    else:
        sample, cells, levels = played_jobs(args, shapes, levels, config)
    RESULTS.mkdir(exist_ok=True)
    new_file = not gba.Path(args.out).exists()
    done, fields = {}, FIELDS
    if not new_file:
        reader = csv.DictReader(open(args.out, newline=""))
        if args.mode == "played" and reader.fieldnames in (OLD_FIELDS, BAL026_FIELDS):
            fields = reader.fieldnames
        elif reader.fieldnames != FIELDS:
            sys.exit(f"{args.out} has other columns (an older sim.py): delete it or name another --out")
        for row in reader:
            row["level"] = int(row["level"] or 0)
            for field in ("level_offset", "items", "seed", "battle_seed", "turns", "player_hp", "foe_hp", "size"):
                row[field] = int(row[field] or 0)
            if row["outcome"] in OUTCOMES.values():
                done[key_of(row)] = row
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    save_run(args, settings, config, sample)
    start = time.monotonic()
    with open(args.out, "a", newline="") as file:
        writer = csv.DictWriter(file, fields, extrasaction="ignore")
        if new_file:
            writer.writeheader()
        rows = run(sample, args.j, writer, file, done)
        again = []
        if args.mode == "controlled":
            controlled_table(args, rows)
            finish(args, rows, sample, done, start)
            return

        # The best and worst teams of each cell, by one battle: a win beats a loss, then the HP margin.
        by_cell = defaultdict(list)
        for row in rows:
            if row["outcome"] in ("won", "lost") and row["skill"] == args.skill and not args.replay:
                by_cell[row["boss"], row["type"], row["advice"]].append(row)
        asked = {tuple(job[k] for k in KEY): job for job in sample}
        for (boss, type_name, advice), cell in by_cell.items():
            cell.sort(key=lambda r: (r["outcome"] == "won", r["player_hp"] - r["foe_hp"]))
            picks = [("worst", r) for r in cell[:args.rerun]] + [("best", r) for r in cell[-args.rerun:]] if args.rerun else []
            rng = random.Random(f"again {type_name} {boss}")
            for phase, r in picks:
                for _ in range(args.fights):
                    again.append(dict(asked[tuple(r[k] for k in KEY)], phase=phase, battle_seed=rng.getrandbits(32)))
        rows += run(again, args.j, writer, file, done)

    # Weak = the worst teams' win rate over their extra fights, strong = the best teams', average = the sample.
    # Then the sample split by skill and level offset, and the best and worst team.
    columns = (["boss", "type", "advice", "level", "weak", "average", "strong"] + [f"skill_{s}" for s in SKILLS] + [f"lv{o}" for o in args.offsets]
               + ["best_team", "worst_team"])
    table = []
    for boss, type_name, advice in cells:
        cell = [r for r in rows if (r["boss"], r["type"], r["advice"]) == (boss, type_name, advice)]
        of = lambda **want: [r for r in cell if all(r[k] == v for k, v in want.items())]
        teams = defaultdict(list)  # seed -> that team's extra fights
        for r in cell:
            if r["phase"] != "sample":
                teams[r["phase"], r["seed"]].append(r)
        ranked = sorted(teams.items(), key=lambda t: int(rate(t[1])))
        line = dict(boss=boss, type=type_name, advice=advice, level=level_of(levels, boss, type_name) or "", weak=rate(of(phase="worst")),
                    average=rate(of(phase="replay" if args.replay else "sample")), strong=rate(of(phase="best")),
                    best_team=ranked[-1][1][0]["team"] if ranked else "",
                    worst_team=ranked[0][1][0]["team"] if ranked else "")
        line.update({f"lv{o}": rate(of(phase="sample", level_offset=o)) for o in args.offsets})
        line.update({f"skill_{s}": rate(of(phase="sample", skill=s)) for s in SKILLS})
        table.append(line)
    with open(args.summary, "w", newline="") as file:
        writer = csv.DictWriter(file, columns)
        writer.writeheader()
        writer.writerows(table)

    print("win %           type     advice        weak   avg strong |" + "".join(f"{f'lv{o}':>5}" for o in args.offsets))
    for line in table:
        print(f"{line['boss']:16}{line['type']:9}{line['advice']:12}{line['weak']:>5}{line['average']:>6}{line['strong']:>7} |"
              + "".join(f"{line[f'lv{o}']:>5}" for o in args.offsets))
    finish(args, rows, sample + again, done, start)


def finish(args, rows: list, jobs: list, done: dict, start: float) -> None:
    seconds, new = time.monotonic() - start, len(rows) - sum(key_of(job) in done for job in jobs)
    for row in rows:
        if row["outcome"] not in ("won", "lost", "impossible"):
            print("CHECK", row["phase"], row["type"], row["boss"], row["seed"], row["battle_seed"], row["outcome"])
    print(f"\n{len(rows)}/{len(jobs)} battles ({len(rows) - new} from earlier runs) in {seconds:.0f}s, {60 * new / max(1, seconds):.0f} a minute; "
          f"rows added to {args.out}, summary in {args.summary}")
    if len(rows) < len(jobs):
        sys.exit(f"MISSING: {len(jobs) - len(rows)} fights have no row (see above why). The same line again fights them")


main()
