"""Hold every type at 65% or more against every Gym, Elite Four member and the Champion (user, Dec 19).

    python3 playtest/floor.py CSV [CSV...] [--out NEXT.csv]

Reads sim results (later files replace earlier ones cell by cell: list the newest reading of a cell last). For
every type x boss under FLOOR the boss's level shift against that type goes down by (AIM - win rate) / slope
levels, never under LOWEST: past four levels down a boss trades Pokémon or moves instead (the pairs and
sMonotypeSwaps in src/monotype.c, made by hand). Prints what it moved, the cells already at LOWEST (they need a
swap), and the sim commands that read the moved cells again into NEXT.csv. Rebuild, run those, call it again.
"""
import csv
import math
import re
import sys
from collections import defaultdict

FLOOR, AIM, LOWEST = 65, 70, -4  # aim past the floor: at 180 battles one standard error is 3.5 points
GYMS = ["ROXANNE_1", "BRAWLY_1", "WATTSON_1", "FLANNERY_1", "NORMAN_1", "WINONA_1", "TATE_AND_LIZA_1", "JUAN_1"]
LEAGUE = ["SIDNEY", "PHOEBE", "GLACIA", "DRAKE", "WALLACE"]
TABLES = {"GYM": (GYMS, 12), "LEAGUE": (LEAGUE, 9)}  # the bosses of each table, and the points one level was worth (Dec 19)
TYPES = ["NORMAL", "FIGHTING", "FLYING", "POISON", "GROUND", "ROCK", "BUG", "GHOST", "STEEL", "FIRE", "WATER", "GRASS",
         "ELECTRIC", "PSYCHIC", "ICE", "DRAGON", "DARK", "FAIRY"]
SOURCE = "src/monotype.c"


def cells(paths: list) -> dict:
    """(boss, type) -> (win rate, battles), from the last file that holds the cell."""
    found = {}
    for path in paths:
        won, total = defaultdict(int), defaultdict(int)
        for row in csv.DictReader(open(path, newline="")):
            if row["outcome"] in ("won", "lost", "drew"):
                total[row["boss"], row["type"]] += 1
                won[row["boss"], row["type"]] += row["outcome"] == "won"
        for key in total:
            found[key] = (100 * won[key] / total[key], total[key])
    return found


def main() -> None:
    args = [a for a in sys.argv[1:] if a != "--out"]
    out = "playtest/results/floor.csv"
    if "--out" in sys.argv:
        out = sys.argv[sys.argv.index("--out") + 1]
        args.remove(out)
    rates = cells(args)
    text = open(SOURCE).read()
    again, stuck = defaultdict(list), []
    for table, (bosses, slope) in TABLES.items():
        start = text.index(f"// {table} SHIFTS BEGIN\n") + len(f"// {table} SHIFTS BEGIN\n")
        end = text.index(f"    // {table} SHIFTS END")
        rows = [dict((t, int(v)) for t, v in re.findall(r"\[TYPE_(\w+)\] = (-?\d+)", line)) for line in text[start:end].rstrip("\n").split("\n")]
        assert len(rows) == len(bosses), (table, len(rows))
        for boss, row in zip(bosses, rows):
            for type_name in TYPES:
                rate, battles = rates.get((boss, type_name), (100, 0))
                if rate >= FLOOR:
                    continue
                old = row.get(type_name, 0)
                new = max(LOWEST, old - max(1, math.ceil((AIM - rate) / slope)))
                if new == old:
                    stuck.append(f"{boss} {type_name} {rate:.0f}% (n={battles}) at {old}: needs a swap")
                    continue
                row[type_name] = new
                again[boss].append(type_name)
                print(f"{boss:16} {type_name:9} {rate:3.0f}% (n={battles})  {old:+d} > {new:+d}")
        lines = ["    {" + ", ".join(f"[TYPE_{t}] = {row[t]}" for t in TYPES if row.get(t, 0)) + "}," for row in rows]
        lines = [line.replace("{},", "{0},") for line in lines]
        text = text[:start] + "\n".join(lines) + "\n" + text[end:]
    open(SOURCE, "w").write(text)
    print("\n".join(stuck))
    for boss, types in again.items():
        print(f"nice -n 10 uv run playtest/sim.py -j 13 -n 180 --rerun 0 --weak 0 --offsets -1 0 1 --bosses {boss} --types {' '.join(types)}"
              f" --out {out} --summary playtest/results/floor-summary.csv | tail -n 1")


if __name__ == "__main__":
    main()
