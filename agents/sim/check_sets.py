"""List boss moves their Pokémon cannot learn: python3 agents/sim/check_sets.py [TRAINER...]

Checks every Pokémon of the tailored bosses in trainers.party (or of the trainers named) against
all_learnables.json (every move the species learns in any official game), this hack's level-up, egg and
teachable tables, and the same for its earlier evolution stages. Also checks that every move and held item in
trainers.party has a name in the tables the simulator prints with, and fails if one has none. Prints nothing
when every set is fair; ends with 1 when it printed a fault. Without a build, a table it reads is not there: it then
checks nothing, prints one line that begins "not run:" and names the file, and ends with 3.
"""
import glob
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mcp"))
from play.common import ITEM_NAMES, MOVE_NAMES  # what sim.py and boss_teams.py print a number's name with

DEFAULT = ["ROXANNE_1", "BRAWLY_1", "WATTSON_1", "FLANNERY_1", "NORMAN_1", "WINONA_1", "TATE_AND_LIZA_1", "JUAN_1", "BRANDON_1",
           "SIDNEY", "PHOEBE", "GLACIA", "DRAKE", "WALLACE"]
TEACHABLE = "app/src/data/pokemon/teachable_learnsets.h"  # the build writes it; git does not hold it


def key(name: str) -> str:
    return re.sub(r"[^A-Z0-9]+", "_", name.upper()).strip("_")


if not Path(TEACHABLE).is_file():
    print(f"not run: {TEACHABLE} is missing; the build writes it (make -j4)")
    sys.exit(3)

learnable = {species: set(moves) for species, moves in json.load(open("app/src/data/pokemon/all_learnables.json")).items()}
for path in glob.glob("app/src/data/pokemon/level_up_learnsets/gen_9.h") + [TEACHABLE, "app/src/data/pokemon/egg_moves.h"]:
    for name, body in re.findall(r"s(\w+?)(?:LevelUp|Teachable|EggMove)Learnset\[\] = \{(.*?)\};", open(path).read(), re.S):
        learnable.setdefault(key(re.sub(r"(?<=[a-z])(?=[A-Z])", "_", name)), set()).update(re.findall(r"MOVE_\w+", body))
for moves in learnable.values():
    if "MOVE_FAINT_ATTACK" in moves:
        moves.add("MOVE_FEINT_ATTACK")  # its name before Gen 6
before = {}  # species -> the stage it evolves from
for path in glob.glob("app/src/data/pokemon/species_info/*.h"):
    for name, body in re.findall(r"\[SPECIES_(\w+)\]\s*=\s*\{(.*?)\n    \},", open(path).read(), re.S):
        for target in re.findall(r"SPECIES_(\w+)\}", "".join(re.findall(r"\.evolutions = EVOLUTION\((.*?)\),\n", body + "\n", re.S))):
            before.setdefault(target, name)

text = open("app/src/data/trainers.party").read()
for written, names in ((r"^- (.+?)[ \t]*$", MOVE_NAMES), (r"^[^\n:=]+ @ (.+?)[ \t]*$", ITEM_NAMES)):
    unnamed = {re.sub(r"^(MOVE|ITEM)_", "", key(re.sub("['’]", "", name))) for name in re.findall(written, text, re.M)} - set(names.values())
    assert not unnamed, f"no name to print these with: {sorted(unnamed)}"
faults = 0
for trainer in sys.argv[1:] or DEFAULT:
    block = re.search(r"=== TRAINER_%s ===\n(.*?)(?=\n=== |\Z)" % trainer, text, re.S).group(1)
    for mon in block.strip().split("\n\n")[1:]:
        lines = mon.split("\n")
        species = key(lines[0].split(" @ ")[0])
        moves, stage = set(), species
        while stage:
            moves |= learnable.get(stage, set())
            stage = before.get(stage)
        if not moves:
            print(f"{trainer}: no learnset found for {species}")
            faults += 1
        for line in lines:
            if line.startswith("- ") and "MOVE_" + key(line[2:]) not in moves:
                print(f"{trainer}: {lines[0]} cannot learn {line[2:]}")
                faults += 1
sys.exit(1 if faults else 0)
