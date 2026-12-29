"""Hold every type at 65% or more against every Gym, Elite Four member and the Champion, and at 60% or more
against the rival and Wally (user, Dec 19).

    python3 agents/sim/floor.py CSV [CSV...] [--out NEXT.csv] [--owner-yes]

It writes only with --owner-yes, after the owner's yes (agents/sim/owner_yes.py). It is from before the 27 bands: the
method in use is agents/sim/calibration/.

Reads sim results (later files replace earlier ones cell by cell: list the newest reading of a cell last). For
every type x boss under FLOOR the boss's level shift against that type goes down by (AIM - win rate) / slope
levels, never under the table's lowest: past four levels down a Gym or League boss trades Pokémon or moves
instead (the pairs and sMonotypeSwaps in app/src/monotype/data/bosses.h, made by hand). The rival's and Wally's teams are built
from the type tables, so they have no swaps and may go further down. Prints what it moved, the cells already at
the lowest (they need a swap), and the sim commands that read the moved cells again into NEXT.csv. Rebuild, run
those, call it again.
"""
import csv
import math
import re
import sys
from collections import defaultdict

import owner_yes

AIM = 5  # aim this far past the floor: at 180 battles one standard error is 3.5 points
GYMS = ["ROXANNE_1", "BRAWLY_1", "WATTSON_1", "FLANNERY_1", "NORMAN_1", "WINONA_1", "TATE_AND_LIZA_1", "JUAN_1"]
LEAGUE = ["SIDNEY", "PHOEBE", "GLACIA", "DRAKE", "WALLACE", "MAXIE_TERRA_CAVE", "ARCHIE_MARINE_CAVE"]  # the table's rows
RIVAL = [None, "BRENDAN_RUSTBORO_MUDKIP", "BRENDAN_ROUTE_110_MUDKIP", "BRENDAN_ROUTE_119_MUDKIP", "BRENDAN_LILYCOVE_MUDKIP",
         "BRENDAN_EVER_GRANDE"]  # Route 103 is a lesson: never shifted
WALLY = ["WALLY_MAUVILLE", "WALLY_VR_1"]
# Table -> (source, its bosses row by row, points of win rate one level was worth (Dec 19), floor, lowest shift)
BOSSES, RIVALS = "app/src/monotype/data/bosses.h", "app/src/monotype/data/rivals.h"
TABLES = {"GYM": (BOSSES, GYMS, 12, 65, -4), "LEAGUE": (BOSSES, LEAGUE, 9, 65, -4),
          "RIVAL": (RIVALS, RIVAL, 9, 60, -12), "WALLY": (RIVALS, WALLY, 9, 60, -12)}
TYPES = ["NORMAL", "FIGHTING", "FLYING", "POISON", "GROUND", "ROCK", "BUG", "GHOST", "STEEL", "FIRE", "WATER", "GRASS",
         "ELECTRIC", "PSYCHIC", "ICE", "DRAGON", "DARK", "FAIRY"]


def cells(paths: list) -> dict:
    """(boss, type) -> (win rate, battles), from the last file that holds the cell."""
    found = {}
    for path in paths:
        won, total = defaultdict(int), defaultdict(int)
        for row in csv.DictReader(open(path, newline="")):
            # tuned for a player who takes the mentor's advice (sim.py --advice)
            if row["outcome"] in ("won", "lost", "drew") and row.get("advice", "-") in ("-", "on"):
                total[row["boss"], row["type"]] += 1
                won[row["boss"], row["type"]] += row["outcome"] == "won"
        for key in total:
            found[key] = (100 * won[key] / total[key], total[key])
    return found


def main() -> None:
    yes = owner_yes.given()
    args = [a for a in sys.argv[1:] if a != "--out"]
    out = "agents/results/floor.csv"
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
        args.remove(out)
    rates = cells(args)
    again, stuck = defaultdict(list), []
    texts = {}  # two tables share a file: the second is worked into what the first left
    for table, (source, bosses, slope, floor, lowest) in TABLES.items():
        text = texts.get(source) or open(source).read()
        start = text.index(f"// {table} SHIFTS BEGIN\n") + len(f"// {table} SHIFTS BEGIN\n")
        end = text.index(f"    // {table} SHIFTS END")
        rows = [dict((t, int(v)) for t, v in re.findall(r"\[TYPE_(\w+)\] = (-?\d+)", line)) for line in text[start:end].rstrip("\n").split("\n")]
        assert len(rows) == len(bosses), (table, len(rows))
        for boss, row in zip(bosses, rows):
            for type_name in TYPES if boss else ():
                rate, battles = rates.get((boss, type_name), (100, 0))
                if rate >= floor:
                    continue
                old = row.get(type_name, 0)
                new = max(lowest, old - max(1, math.ceil((floor + AIM - rate) / slope)))
                if new == old:
                    stuck.append(f"{boss} {type_name} {rate:.0f}% (n={battles}) at {old}: needs a swap")
                    continue
                row[type_name] = new
                again[boss].append(type_name)
                print(f"{boss:16} {type_name:9} {rate:3.0f}% (n={battles})  {old:+d} > {new:+d}")
        lines = ["    {" + ", ".join(f"[TYPE_{t}] = {row[t]}" for t in TYPES if row.get(t, 0)) + "}," for row in rows]
        lines = [line.replace("{},", "{0},") for line in lines]
        texts[source] = text[:start] + "\n".join(lines) + "\n" + text[end:]
    print("\n".join(stuck))
    for source, text in texts.items():
        owner_yes.save(source, text, yes)
    owner_yes.done(yes)
    for boss, types in again.items():
        print(f"nice -n 10 uv run agents/sim/sim.py -j 13 -n 180 --rerun 0 --weak 0 --offsets -1 0 1 --bosses {boss} --types {' '.join(types)}"
              f" --out {out} --summary agents/results/floor-summary.csv | tail -n 1")


if __name__ == "__main__":
    main()
