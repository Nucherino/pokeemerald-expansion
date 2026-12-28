"""The team levels the players arrive with, for the simulator: python3 agents/sim/levels_from_games.py TAG... [--out FILE]

Reads agents/results/bosses_TAG.csv (made by agents/players/bosses.py TAG; every try at a boss) and writes
agents/results/levels_TAG.csv with the columns boss,type,level,games,source, for `sim.py --levels`.

A game's level for a boss is the team's average level at its first try. Per boss and type the file holds the median
over the games, rounded to a whole level (a half goes up). A type with fewer than two games against a boss gets the
boss's median over all types instead, marked "all types" in `source` (`games` is the type's own count). The "*" row
is that median. A boss no game reached is not in the file: the simulator keeps its built-in level and says so.
"""
import argparse
import csv
import os
import re
import statistics
import sys
from collections import defaultdict
from pathlib import Path

RESULTS = Path(__file__).resolve().parents[1] / "results"
LEADERS = ("ROXANNE", "BRAWLY", "WATTSON", "FLANNERY", "NORMAN", "WINONA", "TATE_AND_LIZA", "JUAN")
TYPES = ("NORMAL", "FIGHTING", "FLYING", "POISON", "GROUND", "ROCK", "BUG", "GHOST", "STEEL", "FIRE", "WATER", "GRASS",
         "ELECTRIC", "PSYCHIC", "ICE", "DRAGON", "DARK", "FAIRY")
ENOUGH = 2  # games of one type before its own median counts


def sim_name(boss: str) -> str:
    """bosses.py's name for a boss -> sim.py's."""
    if boss.endswith(" rematch"):
        return boss.removesuffix(" rematch") + "_5"
    if boss in LEADERS:
        return boss + "_1"
    rival = re.fullmatch(r"(?:MAY|BRENDAN)_(.+)", boss)
    if rival:  # the player's own gender picks the rival: the simulator has Brendan
        return "BRENDAN_EVER_GRANDE" if rival[1] == "EVER_GRANDE" else f"BRENDAN_{rival[1]}_MUDKIP"
    return "WALLY_VR_1" if boss == "WALLY_VR" else boss


def whole(level: float) -> int:
    return int(level + 0.5)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("tags", nargs="+", help="rounds: agents/results/bosses_TAG.csv")
    parser.add_argument("--out", help="default: agents/results/levels_TAG.csv")
    args = parser.parse_args()
    seen = defaultdict(lambda: defaultdict(list))  # boss -> type -> each game's level
    for tag in args.tags:
        path = RESULTS / f"bosses_{tag}.csv"
        if not path.exists():
            sys.exit(f"no {path}: make it with `python3 agents/players/bosses.py {tag}`")
        for row in csv.DictReader(open(path, newline="")):
            if row["try"] == "1":
                seen[sim_name(row["boss"])][row["type"]].append(float(row["average"]))
    out = args.out or str(RESULTS / f"levels_{'_'.join(args.tags)}.csv")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    print(f"{'boss':28}{'games':>6}{'all types':>10}{'by type':>10}{'types from all':>16}")
    with open(out, "w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(("boss", "type", "level", "games", "source"))
        for boss, by_type in sorted(seen.items(), key=lambda b: statistics.median(sum(b[1].values(), []))):
            every = sum(by_type.values(), [])
            all_types = whole(statistics.median(every))
            writer.writerow((boss, "*", all_types, len(every), "all types"))
            own = []
            for type_name in TYPES:
                games = by_type.get(type_name, [])
                if len(games) >= ENOUGH:
                    own.append(whole(statistics.median(games)))
                    writer.writerow((boss, type_name, own[-1], len(games), "type"))
                else:
                    writer.writerow((boss, type_name, all_types, len(games), "all types"))
            spread = f"{min(own)}-{max(own)}" if own else "-"
            print(f"{boss:28}{len(every):6}{all_types:10}{spread:>10}{len(TYPES) - len(own):16}")
    print(out)


if __name__ == "__main__":
    main()
