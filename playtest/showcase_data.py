"""Write the data file the showcase page loads: python3 playtest/showcase_data.py [SIM_CSV...] > data.js

Read from the source tables, so the page never drifts from the game: starters, early and per-badge wild
picks, rares, the legendary and the other on-type Pokémon in Hoenn's regular encounters (src/monotype.c,
wild_encounters.json), and each gym's team with its swap pairs (trainers.party plus the lists in
src/monotype.c). With sim CSVs, also each type's win rate against each gym, read as playtest/bands.py does.
"""
import csv
import glob
import json
import re
import sys

TYPES = ["NORMAL", "FIGHTING", "FLYING", "POISON", "GROUND", "ROCK", "BUG", "GHOST", "STEEL", "FIRE", "WATER",
         "GRASS", "ELECTRIC", "PSYCHIC", "ICE", "DRAGON", "DARK", "FAIRY"]
GYMS = [("ROXANNE", "Roxanne", "Rock"), ("BRAWLY", "Brawly", "Fighting"), ("WATTSON", "Wattson", "Electric"),
        ("FLANNERY", "Flannery", "Fire"), ("NORMAN", "Norman", "Normal"), ("WINONA", "Winona", "Flying"),
        ("TATE_AND_LIZA", "Tate & Liza", "Psychic"), ("JUAN", "Juan", "Water")]
FORMS = {"ALOLA": "Alolan", "GALAR": "Galarian", "HISUI": "Hisuian", "PALDEA": "Paldean"}
NAMES = {"NIDORAN_M": "Nidoran♂", "NIDORAN_F": "Nidoran♀", "FLABEBE": "Flabébé", "FARFETCHD": "Farfetch'd",
         "MR_MIME": "Mr. Mime", "HO_OH": "Ho-Oh", "JANGMO_O": "Jangmo-o", "LANDORUS_THERIAN": "Landorus-Therian",
         "TATSUGIRI_CURLY": "Tatsugiri", "GASTRODON_WEST": "Gastrodon", "PORYGON_Z": "Porygon-Z",
         "PUMPKABOO_AVERAGE": "Pumpkaboo", "GOURGEIST_AVERAGE": "Gourgeist", "GIMMIGHOUL_CHEST": "Gimmighoul"}


def pretty(species: str) -> str:
    species = species.replace("SPECIES_", "")
    form = next((f for f in FORMS if species.endswith("_" + f)), None)
    if form:
        species = species[: -len(form) - 1]
    name = NAMES.get(species) or " ".join(word.capitalize() for word in species.split("_"))
    return f"{FORMS[form]} {name}" if form else name


source = open("src/monotype.c").read()


def table(name: str) -> dict:
    body = re.search(r"%s\[.*?=\n\{\n(.*?)\n\};" % name, source, re.S).group(1)
    rows = re.split(r"\n    \[TYPE_(\w+)\]\s*=", "\n" + body)
    return {rows[i]: rows[i + 1] for i in range(1, len(rows), 2)}


def species_in(text: str) -> list:
    return [("~" if water else "") + pretty(name) for water, name in re.findall(r"(WATER\()?SPECIES_(\w+)", text)]


starters, early = table("gMonotypeStarters"), table("gMonotypeEarlyWildMons")
segments, rares, legends = table("gMonotypeSegmentMons"), table("gMonotypeRareMons"), table("gMonotypeLegendaries")
pairs = {gym: [re.findall(r"T\((\w+)\)", group) for group in lists.split(", ")]
         for gym, lists in re.findall(r"\{TRAINER_(\w+)_1, \{(.*?)\}\},", source)}

party_text = open("src/data/trainers.party").read()

# Each species' types, to list the other on-type Pokémon in Hoenn's regular encounters.
species_types = {}
for path in glob.glob("src/data/pokemon/species_info/*.h"):
    for name, body in re.findall(r"\[SPECIES_(\w+)\]\s*=\s*\{(.*?)\n    \},", open(path).read(), re.S):
        found = re.search(r"\.types\s*=\s*MON_TYPES\(([^)]*)\)", body)
        if found:
            species_types[name] = [t.strip().replace("TYPE_", "") for t in found.group(1).split(",")]
hoenn = {json.load(open(path))["id"] for path in glob.glob("data/maps/*/map.json")
         if json.load(open(path)).get("region") == "REGION_HOENN"}
wild = {"land": [], "water": []}
for area in json.load(open("src/data/wild_encounters.json"))["wild_encounter_groups"][0]["encounters"]:
    if area["map"] not in hoenn or area["map"].startswith(("MAP_ALTERING", "MAP_ARTISAN")):
        continue
    for field, where in (("land_mons", "land"), ("rock_smash_mons", "land"), ("water_mons", "water"), ("fishing_mons", "water")):
        for mon in area.get(field, {}).get("mons", []):
            name = mon["species"].replace("SPECIES_", "")
            if name not in wild[where]:
                wild[where].append(name)


def team(trainer: str) -> tuple:
    """A boss's own team, then the pairs listed after it."""
    block = re.search(r"=== TRAINER_%s ===\n(.*?)(?=\n=== |\Z)" % trainer, party_text, re.S).group(1)
    blocks = block.strip().split("\n\n")
    size = int(re.search(r"Party Size: (\d+)", blocks[0]).group(1))
    mons = []
    for mon in blocks[1:]:
        lines = mon.split("\n")
        name, _, item = lines[0].partition(" @ ")
        level = next(line.split()[1] for line in lines if line.startswith("Level:"))
        ability = next((line.split(": ")[1] for line in lines if line.startswith("Ability:")), "")
        mons.append([name.strip(), int(level), item.strip(), ability, [line[2:] for line in lines if line.startswith("- ")]])
    return mons[:size], mons[size:]


out = {"types": {}, "gyms": []}
for t in TYPES:
    rows = [species_in(row) for row in segments.get(t, "").split("\n") if "SPECIES_" in row]  # one stretch a line
    listed = {name.lstrip("~") for row in rows for name in row} | set(species_in(starters[t]) + species_in(early[t]))
    regular = []
    for where, mark in (("land", ""), ("water", "~")):
        for name in wild[where]:
            shown = pretty(name)
            if t in species_types.get(name, []) and shown not in listed and shown not in [r.lstrip("~") for r in regular]:
                regular.append(mark + shown)
    out["types"][t.capitalize()] = {"starters": species_in(starters[t]), "early": species_in(early[t]),
                                    "badges": rows, "rares": species_in(rares.get(t, "")),
                                    "legendary": species_in(legends[t])[0], "regular": regular}
for key, name, gym_type in GYMS:
    own, swaps = team(key + "_1")
    out["gyms"].append({"name": name, "type": gym_type, "team": own, "swaps": swaps,
                        "pairs": [[t.capitalize() for t in group] for group in pairs[key]]})

# Sim win rates per gym and type from the CSVs given (later files replace earlier cells), as playtest/bands.py reads them.
cells = {}
for path in sys.argv[1:]:
    fresh = {}
    for row in csv.DictReader(open(path, newline="")):
        if row["phase"] == "sample" and -3 <= int(row["level_offset"]) <= -1 and row["outcome"] in ("won", "lost", "drew"):
            won, fought = fresh.get((row["boss"], row["type"]), (0, 0))
            fresh[row["boss"], row["type"]] = (won + (row["outcome"] == "won"), fought + 1)
    cells.update(fresh)
for (key, _, _), gym in zip(GYMS, out["gyms"]):
    gym["rates"] = {t.capitalize(): round(100 * cells[key + "_1", t][0] / cells[key + "_1", t][1])
                    for t in TYPES if (key + "_1", t) in cells}
print("window.MT=" + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + ";")
