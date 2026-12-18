# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
"""T2 balance simulator: random legal teams of each type against boss trainers, AI-vs-AI.

Run from the repo root after a build:
    uv run playtest/sim.py [-j 6] [-n 120] [--rerun 5] [--fights 10] [--bosses ROXANNE_1 ...] [--types FIRE ...]

The ROM does the work (src/monotype_sim.c): this script writes a request into gMonotypeSim
(type, badges, level offset, party size, moveset style, held items, seeds, trainer), lets the
game run until the battle is over, and reads the team and the result back.

Two passes for each type and boss:
  sample      -n random teams, one battle each. They vary the level (3 below to 2 above the
              boss's highest), the party size (one fewer to one more than the boss's), the
              moveset style and held items or none.
  best/worst  the --rerun best and worst teams of the sample fight --fights more battles each,
              with new dice, so "strong" and "weak" aren't just one lucky or unlucky fight.

One CSV row per battle is appended to playtest/results/sim.csv as it finishes. At the end it
prints, and writes to playtest/results/summary.csv, each type's weak, average and strong win
rate against each boss. The same seed builds the same team, but a battle's dice still differ
from run to run. About 3 battles a second with -j 12.
"""

import argparse
import csv
import itertools
import os
import queue
import random
import struct
import threading
import time
from collections import defaultdict

import mcp_server as gba

SAVE = gba.PLAYTEST / "saves" / "route101-bag.sav"
RESULTS = gba.PLAYTEST / "results"
# struct MonotypeSim (include/monotype_sim.h): the request, the result, then six party slots.
# The game's compiler settings (-mabi=apcs-gnu) pad every struct to a multiple of 4 bytes: hence the x's.
HEADER = struct.Struct("<BBBbBBHIIBBBBBBBx")
SLOT = struct.Struct("<H4HBxH2x")
REQUEST, DONE = 1, 3
BATTLE_TIMEOUT_FRAMES = 200000
# mGBA's memory grows by about 1 MB a battle (270 MB to over 1 GB in 600 battles), so each emulator is
# replaced after this many. And if the PC still runs short of memory, the run stops instead of freezing it.
BATTLES_PER_EMULATOR = 150
MIN_FREE_MB = 3000
LEVEL_OFFSETS = (-3, -2, -1, 0, 1, 2)  # from the boss's highest level: grinding past the ace is an option
STYLES = ("stab", "coverage", "mixed", "random")
SHAPES = ("even", "carry")  # carry: one Pokémon 5 levels over, the rest at two thirds (what the agent playthroughs did)
SKILLS = ("weak", "average", "strong")  # MONOTYPE_SIM_SKILL_*: move choice, switching, and 2, 3 or 4 healing items
OUTCOMES = {1: "won", 2: "lost", 3: "drew"}
# Boss -> badges the player has when they meet. The gyms are tailored (2026-12-12); the League is still
# vanilla, and S8 adds the rival, Wally and admins.
REMATCHES = ("ROXANNE_5", "BRAWLY_5", "WATTSON_5", "FLANNERY_5", "NORMAN_5", "WINONA_5", "TATE_AND_LIZA_5", "JUAN_5")
BOSSES = {
    "ROXANNE_1": 0, "BRAWLY_1": 1, "WATTSON_1": 2, "FLANNERY_1": 3, "NORMAN_1": 4, "WINONA_1": 5,
    "TATE_AND_LIZA_1": 6, "JUAN_1": 7, "SIDNEY": 8, "PHOEBE": 8, "GLACIA": 8, "DRAKE": 8, "WALLACE": 8,
    # The rival and Wally: their teams are built from the player's type (src/monotype_teams.c).
    "BRENDAN_ROUTE_103_MUDKIP": 0, "BRENDAN_RUSTBORO_MUDKIP": 1, "BRENDAN_ROUTE_110_MUDKIP": 2, "WALLY_MAUVILLE": 2,
    "BRENDAN_ROUTE_119_MUDKIP": 5, "BRENDAN_LILYCOVE_MUDKIP": 6, "WALLY_VR_1": 8, "BRENDAN_EVER_GRANDE": 8,
    # Team Magma and Team Aqua. Not simulated: the Mossdeep tag battle beside Steven (shortcut: add it if it worries).
    "TABITHA_MT_CHIMNEY": 3, "MAXIE_MT_CHIMNEY": 3, "SHELLY_WEATHER_INSTITUTE": 5, "MATT": 6,
    "TABITHA_MAGMA_HIDEOUT": 6, "MAXIE_MAGMA_HIDEOUT": 6, "SHELLY_SEAFLOOR_CAVERN": 7, "ARCHIE": 7,
    "MAXIE_TERRA_CAVE": 8, "ARCHIE_MARINE_CAVE": 8,  # in the weather caves, before the League (Dec 18)
    # The Leaders' rematches: four are required before the League (Dec 18). Not in the long run's default list.
    **dict.fromkeys(REMATCHES, 8),
}
# Boss -> its team size. The player's party is sampled from one fewer to one more than this.
BOSS_SIZES = {
    "ROXANNE_1": 3, "BRAWLY_1": 4, "WATTSON_1": 4, "FLANNERY_1": 5, "NORMAN_1": 5, "WINONA_1": 6,
    "TATE_AND_LIZA_1": 6, "JUAN_1": 6, "SIDNEY": 5, "PHOEBE": 5, "GLACIA": 5, "DRAKE": 5, "WALLACE": 6,
    "BRENDAN_ROUTE_103_MUDKIP": 1, "BRENDAN_RUSTBORO_MUDKIP": 2, "BRENDAN_ROUTE_110_MUDKIP": 3, "WALLY_MAUVILLE": 3,
    "BRENDAN_ROUTE_119_MUDKIP": 4, "BRENDAN_LILYCOVE_MUDKIP": 5, "WALLY_VR_1": 6, "BRENDAN_EVER_GRANDE": 6,
    "TABITHA_MT_CHIMNEY": 4, "MAXIE_MT_CHIMNEY": 4, "SHELLY_WEATHER_INSTITUTE": 4, "MATT": 4,
    "TABITHA_MAGMA_HIDEOUT": 4, "MAXIE_MAGMA_HIDEOUT": 4, "SHELLY_SEAFLOOR_CAVERN": 4, "ARCHIE": 4,
    "MAXIE_TERRA_CAVE": 6, "ARCHIE_MARINE_CAVE": 6, **dict.fromkeys(REMATCHES, 6),
}
# Where the boss's size says little about the player's: (fewest, most) Pokémon the player brings.
# The League is met with a full team or nearly, and the villains' teams of 4 stay smaller than a late party.
# Against the rival and Wally the player brings what the gym sims assume at that point of the game.
PLAYER_SIZES = {**dict.fromkeys(("SIDNEY", "PHOEBE", "GLACIA", "DRAKE", "WALLACE", "MAXIE_TERRA_CAVE", "ARCHIE_MARINE_CAVE", *REMATCHES), (5, 6)),
                "BRENDAN_RUSTBORO_MUDKIP": (2, 4), "BRENDAN_ROUTE_110_MUDKIP": (3, 5), "WALLY_MAUVILLE": (3, 5),
                "BRENDAN_ROUTE_119_MUDKIP": (4, 6), "BRENDAN_LILYCOVE_MUDKIP": (5, 6),
                **dict.fromkeys(("TABITHA_MT_CHIMNEY", "MAXIE_MT_CHIMNEY"), (4, 5)),
                **dict.fromkeys(("SHELLY_WEATHER_INSTITUTE", "MATT", "TABITHA_MAGMA_HIDEOUT", "MAXIE_MAGMA_HIDEOUT",
                                 "SHELLY_SEAFLOOR_CAVERN", "ARCHIE"), (5, 6))}
STARTER_ONLY = {"BRENDAN_ROUTE_103_MUDKIP"}  # fought before the first Poké Ball
MOVE_NAMES = gba.parse_names("include/constants/moves.h", r"^\s+MOVE_(\w+) = (\d+),")
ITEM_NAMES = gba.parse_names("include/constants/items.h", r"^\s+ITEM_(\w+) = (\d+),")
TRAINER_IDS = {name: number for number, name in
               gba.parse_names("include/constants/opponents.h", r"^#define TRAINER_(\w+)\s+(\d+)$").items()}
TYPE_IDS = {name: number for number, name in gba.TYPE_NAMES.items()}
TYPES = [t for t in TYPE_IDS if t not in ("NONE", "MYSTERY", "STELLAR")]
FIELDS = ["phase", "type", "boss", "badges", "level_offset", "style", "items", "skill", "shape", "seed", "battle_seed", "outcome",
          "turns", "player_hp", "foe_hp", "size", "frames", "team"]


def free_mb() -> int:
    for line in open("/proc/meminfo"):
        if line.startswith("MemAvailable"):
            return int(line.split()[1]) // 1024
    return MIN_FREE_MB


def worker(index: int, jobs: queue.Queue, rows: list, lock: threading.Lock, writer, file) -> None:
    while not jobs.empty():
        try:
            if not one_emulator(index, jobs, rows, lock, writer, file):
                break
        except gba.ToolError as error:  # mGBA died (this PC's RAM): a fresh emulator goes on; the lost battle is fought on the next start
            print(f"sim-{index}: {error}; starting again", flush=True)
            time.sleep(5)


def one_emulator(index: int, jobs: queue.Queue, rows: list, lock: threading.Lock, writer, file) -> bool:
    """Fights up to BATTLES_PER_EMULATOR jobs on a fresh emulator. False if this worker should stop."""
    emu = gba.launch(f"sim-{index}", str(SAVE))
    sim = emu.symbols["gMonotypeSim"]
    main = emu.symbols["gMain"] + 4
    overworld = emu.symbols["CB2_Overworld"]

    def screen() -> int:
        return struct.unpack("<I", emu.read(main, 4))[0] & ~1

    try:
        while screen() != overworld:
            emu.command("press A 4 30")  # through the title screen, then CONTINUE
        emu.command("wait 60")
        for _ in range(BATTLES_PER_EMULATOR):
            if free_mb() < MIN_FREE_MB:
                print(f"sim-{index}: under {MIN_FREE_MB} MB of memory free, stopping", flush=True)
                return False
            try:
                phase, type_name, boss, level_offset, size, style, items, seed, battle_seed, skill, carry = jobs.get_nowait()
            except queue.Empty:
                return False
            start = int(emu.command("frame"))
            request = HEADER.pack(REQUEST, TYPE_IDS[type_name], BOSSES[boss], level_offset, size, style,
                                  TRAINER_IDS[boss], seed, battle_seed, items, 0, 0, 0, 0, skill, carry)
            emu.write(sim + 1, request[1:])
            emu.write(sim, request[:1])  # the state byte last: it starts the battle
            frames = int(emu.command(f"until {sim:x} {DONE} {BATTLE_TIMEOUT_FRAMES} B")) - start
            data = emu.read(sim, HEADER.size + 6 * SLOT.size)
            state, *_, outcome, turns, player_hp, foe_hp, _, _ = HEADER.unpack_from(data)
            if state == DONE and outcome not in OUTCOMES:
                emu.command(f"screenshot {emu.folder / 'shots' / f'outcome-{seed}.png'}")
            team = []
            for i in range(6):
                species, *moves, level, item = SLOT.unpack_from(data, HEADER.size + i * SLOT.size)
                if species:
                    names = "/".join(MOVE_NAMES.get(m, str(m)) for m in moves if m)
                    held = f" @{ITEM_NAMES.get(item, item)}" if item else ""
                    team.append(f"{gba.SPECIES_NAMES.get(species, species)} L{level}{held} {names}")
            row = dict(phase=phase, type=type_name, boss=boss, badges=BOSSES[boss], level_offset=level_offset,
                       style=STYLES[style], items=items, skill=SKILLS[skill], shape=SHAPES[carry], seed=seed, battle_seed=battle_seed, job_size=size, turns=turns, player_hp=player_hp, foe_hp=foe_hp,
                       size=len(team), frames=frames, team="; ".join(team),
                       outcome=OUTCOMES.get(outcome, f"outcome {outcome}") if state == DONE else "timeout")
            with lock:
                rows.append(row)
                writer.writerow(row)  # as it happens, so a long run can be watched and loses nothing if stopped
                file.flush()
            if state != DONE:  # stuck battle: this emulator can't take another request
                emu.command(f"screenshot {emu.folder / 'shots' / 'timeout.png'}")
                return True
            emu.command("wait 30")  # back on the map, ready for the next request
        return True
    finally:
        emu.close()


def run(job_list: list, workers: int, writer, file, done: dict) -> list:
    """Fight every job on up to `workers` emulators; returns the rows. Jobs already in the CSV
    (`done`, from a run that was stopped) are not fought again."""
    jobs: queue.Queue = queue.Queue()
    rows, lock = [], threading.Lock()
    for job in job_list:
        key = (job[0], job[1], job[2], job[7], job[8], job[9], job[10])  # phase, type, boss, seed, battle seed, skill, shape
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
    return rows


def rate(rows: list) -> str:
    return f"{100 * sum(r['outcome'] == 'won' for r in rows) // len(rows)}" if rows else ""


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("-j", type=int, default=6, help="emulators at once")
    parser.add_argument("-n", type=int, default=120, help="sampled teams per type and boss")
    parser.add_argument("--rerun", type=int, default=5, help="how many of the best, and of the worst, teams fight again")
    parser.add_argument("--fights", type=int, default=10, help="battles for each of those teams")
    parser.add_argument("--bosses", nargs="*", default=[b for b in BOSSES if b not in REMATCHES])
    parser.add_argument("--types", nargs="*", default=TYPES)
    parser.add_argument("--offsets", nargs="*", type=int, default=list(LEVEL_OFFSETS), help="levels from the ace")
    parser.add_argument("--weak", type=int, default=3, help="every Nth team also fights in weak hands (0: none)")
    parser.add_argument("--out", default=str(RESULTS / "sim.csv"))
    parser.add_argument("--summary", default=str(RESULTS / "summary.csv"))
    args = parser.parse_args()
    cells = list(itertools.product(args.bosses, args.types))

    sample = []
    for boss, type_name in cells:
        rng = random.Random(f"{type_name} {boss}")  # the same command line samples the same teams
        for i in range(args.n):
            seed = rng.getrandbits(32)
            low, high = PLAYER_SIZES.get(boss, (max(BOSS_SIZES[boss] - 1, 1), min(BOSS_SIZES[boss] + 1, 6)))
            size = 1 if boss in STARTER_ONLY else rng.randint(low, high)
            style, items = rng.randrange(len(STYLES)), rng.randrange(2)
            # The same team and dice at each skill: the difference is the play. Cut after the first long run (Dec 2026):
            # strong (within 1.4 points of average in every cell), carry teams (the Exp. Share is on from the start)
            # and two thirds of the weak sample.
            for skill in (1, 0) if args.weak and i % args.weak == 0 else (1,):
                sample.append(("sample", type_name, boss, args.offsets[i % len(args.offsets)], size, style, items, seed, seed, skill, 0))

    RESULTS.mkdir(exist_ok=True)
    new_file = not gba.Path(args.out).exists()
    done = {}
    if not new_file:
        for row in csv.DictReader(open(args.out, newline="")):
            for field in ("level_offset", "items", "seed", "battle_seed", "turns", "player_hp", "foe_hp", "size"):
                row[field] = int(row[field])
            row["job_size"] = row["size"]  # shortcut: the built size, which builds the same team unless the pool ran out
            if row["outcome"] in OUTCOMES.values():
                done[row["phase"], row["type"], row["boss"], row["seed"], row["battle_seed"], SKILLS.index(row["skill"]), SHAPES.index(row["shape"])] = row
    start = time.monotonic()
    os.makedirs(os.path.dirname(args.out) or ".", exist_ok=True)
    with open(args.out, "a", newline="") as file:
        writer = csv.DictWriter(file, FIELDS, extrasaction="ignore")
        if new_file:
            writer.writeheader()
        rows = run(sample, args.j, writer, file, done)

        # The best and worst teams of each cell, by one battle: a win beats a loss, then the HP margin.
        by_cell = defaultdict(list)
        for row in rows:
            if row["outcome"] in ("won", "lost") and row["skill"] == "average":  # best and worst teams: in average hands
                by_cell[row["boss"], row["type"]].append(row)
        again = []
        for (boss, type_name), cell in by_cell.items():
            cell.sort(key=lambda r: (r["outcome"] == "won", r["player_hp"] - r["foe_hp"]))
            picks = [("worst", r) for r in cell[:args.rerun]] + [("best", r) for r in cell[-args.rerun:]] if args.rerun else []
            rng = random.Random(f"again {type_name} {boss}")
            for phase, r in picks:
                for _ in range(args.fights):
                    again.append((phase, type_name, boss, r["level_offset"], r["job_size"], STYLES.index(r["style"]),
                                  r["items"], r["seed"], rng.getrandbits(32), SKILLS.index(r["skill"]), SHAPES.index(r["shape"])))
        rows += run(again, args.j, writer, file, done)
    seconds = time.monotonic() - start

    # Weak = the worst teams' win rate over their extra fights, strong = the best teams', average = the sample.
    # Then the sample split by level offset, held items and moveset style, and the best and worst team.
    columns = (["boss", "type", "weak", "average", "strong"] + [f"skill_{s}" for s in SKILLS] + list(SHAPES) + [f"lv{o}" for o in args.offsets]
               + ["no_items", "items", *STYLES, "best_team", "worst_team"])
    table = []
    for boss, type_name in cells:
        cell = [r for r in rows if (r["boss"], r["type"]) == (boss, type_name)]
        of = lambda **want: [r for r in cell if all(r[k] == v for k, v in want.items())]
        teams = defaultdict(list)  # seed -> that team's extra fights
        for r in cell:
            if r["phase"] != "sample":
                teams[r["phase"], r["seed"]].append(r)
        ranked = sorted(teams.items(), key=lambda t: int(rate(t[1])))
        line = dict(boss=boss, type=type_name, weak=rate(of(phase="worst")), average=rate(of(phase="sample")),
                    strong=rate(of(phase="best")), no_items=rate(of(phase="sample", items=0)),
                    items=rate(of(phase="sample", items=1)),
                    best_team=ranked[-1][1][0]["team"] if ranked else "",
                    worst_team=ranked[0][1][0]["team"] if ranked else "")
        line.update({f"lv{o}": rate(of(phase="sample", level_offset=o)) for o in args.offsets})
        line.update({f"skill_{s}": rate(of(phase="sample", skill=s)) for s in SKILLS})
        line.update({shape: rate(of(phase="sample", shape=shape)) for shape in SHAPES})
        line.update({style: rate(of(phase="sample", style=style)) for style in STYLES})
        table.append(line)
    with open(args.summary, "w", newline="") as file:
        writer = csv.DictWriter(file, columns)
        writer.writeheader()
        writer.writerows(table)

    print("win %           type       weak   avg strong |" + "".join(f"{f'lv{o}':>5}" for o in args.offsets)
          + " | bare items |" + "".join(f"{style[:5]:>6}" for style in STYLES))
    for line in table:
        print(f"{line['boss']:16}{line['type']:10}{line['weak']:>5}{line['average']:>6}{line['strong']:>7} |"
              + "".join(f"{line[f'lv{o}']:>5}" for o in args.offsets)
              + f" |{line['no_items']:>5}{line['items']:>6} |" + "".join(f"{line[style]:>6}" for style in STYLES))
    for row in rows:
        if row["outcome"] not in ("won", "lost"):
            print("CHECK", row["phase"], row["type"], row["boss"], row["seed"], row["battle_seed"], row["outcome"])
    total = len(sample) + len(again)
    print(f"\n{len(rows)}/{total} battles ({len(done)} from earlier runs) in {seconds:.0f}s; "
          f"rows added to {args.out}, summary in {args.summary}")


main()
