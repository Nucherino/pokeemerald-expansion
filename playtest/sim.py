# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
"""T2 balance simulator: random legal teams of each type against boss trainers, AI-vs-AI.

Run from the repo root after a build:
    uv run playtest/sim.py [-j 6] [-n 200] [--bosses ROXANNE_1 ...] [--types FIRE ...] [--out FILE]

The ROM does the work (src/monotype_sim.c): this script writes a request into gMonotypeSim
(type, badges, level offset, party size, moveset style, seed, trainer), lets the game run until
the battle is over, and reads the team and the result back. One CSV row per battle, appended
to playtest/results/sim.csv, then a win-rate table. The same seed builds the same team, but the
battle's dice differ from run to run. About 3 battles a second with -j 12.
"""

import argparse
import csv
import itertools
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
HEADER = struct.Struct("<BBBbBBHIBBBB")
SLOT = struct.Struct("<H4HBx")
REQUEST, DONE = 1, 3
BATTLE_TIMEOUT_FRAMES = 200000
LEVEL_OFFSETS = (-3, -2, -1, 0)  # from the boss's highest level (decided 2026-12-12)
STYLES = ("stab", "coverage", "mixed")
OUTCOMES = {1: "won", 2: "lost", 3: "drew"}
# Boss -> badges the player has when they meet. Vanilla trainers for now; S8 adds the rival, Wally and admins.
BOSSES = {
    "ROXANNE_1": 0, "BRAWLY_1": 1, "WATTSON_1": 2, "FLANNERY_1": 3, "NORMAN_1": 4, "WINONA_1": 5,
    "TATE_AND_LIZA_1": 6, "JUAN_1": 7, "SIDNEY": 8, "PHOEBE": 8, "GLACIA": 8, "DRAKE": 8, "WALLACE": 8,
}
MOVE_NAMES = gba.parse_names("include/constants/moves.h", r"^\s+MOVE_(\w+) = (\d+),")
TRAINER_IDS = {name: number for number, name in
               gba.parse_names("include/constants/opponents.h", r"^#define TRAINER_(\w+)\s+(\d+)$").items()}
TYPE_IDS = {name: number for number, name in gba.TYPE_NAMES.items()}
TYPES = [t for t in TYPE_IDS if t not in ("NONE", "MYSTERY", "STELLAR")]
FIELDS = ["type", "boss", "badges", "level_offset", "style", "seed", "outcome", "turns",
          "player_hp", "foe_hp", "size", "frames", "team"]


def worker(index: int, jobs: queue.Queue, rows: list, lock: threading.Lock, writer, file) -> None:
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
        while True:
            try:
                type_name, boss, level_offset, size, style, seed = jobs.get_nowait()
            except queue.Empty:
                return
            start = int(emu.command("frame"))
            request = HEADER.pack(REQUEST, TYPE_IDS[type_name], BOSSES[boss], level_offset, size, style,
                                  TRAINER_IDS[boss], seed, 0, 0, 0, 0)
            emu.write(sim + 1, request[1:])
            emu.write(sim, request[:1])  # the state byte last: it starts the battle
            frames = int(emu.command(f"until {sim:x} {DONE} {BATTLE_TIMEOUT_FRAMES} B")) - start
            data = emu.read(sim, HEADER.size + 6 * SLOT.size)
            state, *_, outcome, turns, player_hp, foe_hp = HEADER.unpack_from(data)
            team = []
            for i in range(6):
                species, *moves, level = SLOT.unpack_from(data, HEADER.size + i * SLOT.size)
                if species:
                    names = "/".join(MOVE_NAMES.get(m, str(m)) for m in moves if m)
                    team.append(f"{gba.SPECIES_NAMES.get(species, species)} L{level} {names}")
            row = dict(type=type_name, boss=boss, badges=BOSSES[boss], level_offset=level_offset,
                       style=STYLES[style], seed=seed, turns=turns, player_hp=player_hp, foe_hp=foe_hp,
                       size=len(team), frames=frames, team="; ".join(team),
                       outcome=OUTCOMES.get(outcome, f"outcome {outcome}") if state == DONE else "timeout")
            with lock:
                rows.append(row)
                writer.writerow(row)  # as it happens, so a long run can be watched and loses nothing if stopped
                file.flush()
            if state != DONE:  # stuck battle: this emulator can't take another request
                emu.command(f"screenshot {emu.folder / 'shots' / 'timeout.png'}")
                return
            emu.command("wait 30")  # back on the map, ready for the next request
    finally:
        emu.close()


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("-j", type=int, default=6, help="emulators at once")
    parser.add_argument("-n", type=int, default=200, help="teams per type and boss")
    parser.add_argument("--bosses", nargs="*", default=list(BOSSES))
    parser.add_argument("--types", nargs="*", default=TYPES)
    parser.add_argument("--out", default=str(RESULTS / "sim.csv"))
    args = parser.parse_args()

    jobs: queue.Queue = queue.Queue()
    for type_name, boss in itertools.product(args.types, args.bosses):
        rng = random.Random(f"{type_name} {boss}")  # the same command line runs the same battles
        for i in range(args.n):
            jobs.put((type_name, boss, LEVEL_OFFSETS[i % 4], rng.randint(3, 6), rng.randrange(len(STYLES)),
                      rng.getrandbits(32)))
    total, rows, lock = jobs.qsize(), [], threading.Lock()
    RESULTS.mkdir(exist_ok=True)
    new_file = not gba.Path(args.out).exists()
    start = time.monotonic()
    with open(args.out, "a", newline="") as file:
        writer = csv.DictWriter(file, FIELDS)
        if new_file:
            writer.writeheader()
        threads = [threading.Thread(target=worker, args=(i, jobs, rows, lock, writer, file))
                   for i in range(min(args.j, total))]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()
    seconds = time.monotonic() - start

    # Win rate by boss and type at each level offset; "all" is what the targets read at -2.
    wins = defaultdict(lambda: [0, 0])
    for row in rows:
        for key in (row["level_offset"], "all"):
            wins[row["boss"], row["type"], key][0] += row["outcome"] == "won"
            wins[row["boss"], row["type"], key][1] += 1
    print(f"{'boss':16}{'type':10}" + "".join(f"{o:>6}" for o in LEVEL_OFFSETS) + "   all")
    for boss, type_name in itertools.product(args.bosses, args.types):
        cells = [wins[boss, type_name, key] for key in (*LEVEL_OFFSETS, "all")]
        print(f"{boss:16}{type_name:10}" + "".join(f"{100 * w // n if n else 0:5}%" for w, n in cells))
    bad = [row for row in rows if row["outcome"] not in ("won", "lost")]
    for row in bad:
        print("CHECK", row["type"], row["boss"], row["seed"], row["outcome"])
    print(f"\n{len(rows)}/{total} battles in {seconds:.0f}s ({len(rows) / seconds:.1f}/s), "
          f"{sum(r['frames'] for r in rows) // max(len(rows), 1)} frames each; rows added to {args.out}")


main()
