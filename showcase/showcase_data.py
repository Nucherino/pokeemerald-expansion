# /// script
# requires-python = ">=3.10"
# dependencies = ["pillow"]
# ///
"""Write the data file the showcase page loads: uv run showcase/showcase_data.py [SIM_CSV...] > data.js
(It also writes showcase/sprites.png: the front sprite of every Pokémon the page names.)

Read from the source tables, so the page never drifts from the game: starters, early and per-badge wild
picks, rares, the legendary and the other on-type Pokémon in Hoenn's regular encounters (app/src/monotype/data/,
wild_encounters.json), each gym's and League member's team with its swap pairs (trainers.party plus the lists
in data/bosses.h), the League's level shifts, the rival's and Wally's fights (data/rivals.h), Team Magma's
and Team Aqua's teams, Mr. Stone's Egg, the TMs, evolution items and battle items by badge (app/src/shop_criteria.c).
With sim CSVs, also each type's win rate against each of them, read at level as agents/sim/bands.py does.
"""
import csv
import datetime
import glob
import json
import re
import sys

TYPES = ["NORMAL", "FIGHTING", "FLYING", "POISON", "GROUND", "ROCK", "BUG", "GHOST", "STEEL", "FIRE", "WATER",
         "GRASS", "ELECTRIC", "PSYCHIC", "ICE", "DRAGON", "DARK", "FAIRY"]
GYMS = [("ROXANNE", "Roxanne", "Rock"), ("BRAWLY", "Brawly", "Fighting"), ("WATTSON", "Wattson", "Electric"),
        ("FLANNERY", "Flannery", "Fire"), ("NORMAN", "Norman", "Normal"), ("WINONA", "Winona", "Flying"),
        ("TATE_AND_LIZA", "Tate & Liza", "Psychic"), ("JUAN", "Juan", "Water")]
LEAGUE = [("SIDNEY", "Sidney", "Dark"), ("PHOEBE", "Phoebe", "Ghost"), ("GLACIA", "Glacia", "Ice"),
          ("DRAKE", "Drake", "Dragon"), ("WALLACE", "Wallace", "Water")]
# The rival's and Wally's fights in the order they are met: (sim trainer, who, where, table, row in that table).
FIGHTS = [("BRENDAN_ROUTE_103_MUDKIP", "Rival", "Route 103", "Rival", 0), ("BRENDAN_RUSTBORO_MUDKIP", "Rival", "Rustboro City", "Rival", 1),
          ("BRENDAN_ROUTE_110_MUDKIP", "Rival", "Route 110", "Rival", 2), ("WALLY_MAUVILLE", "Wally", "Mauville City", "Wally", 0),
          ("BRENDAN_ROUTE_119_MUDKIP", "Rival", "Route 119", "Rival", 3), ("BRENDAN_LILYCOVE_MUDKIP", "Rival", "Lilycove City", "Rival", 4),
          ("WALLY_VR_1", "Wally", "Victory Road", "Wally", 1), ("BRENDAN_EVER_GRANDE", "Rival", "Ever Grande City", "Rival", 5)]
# Team Magma and Team Aqua in the order they are met: (trainer, who, where). The Space Center fight is not simmed.
VILLAINS = [("TABITHA_MT_CHIMNEY", "Tabitha", "Mt. Chimney"), ("MAXIE_MT_CHIMNEY", "Maxie", "Mt. Chimney"),
            ("SHELLY_WEATHER_INSTITUTE", "Shelly", "Weather Institute"), ("TABITHA_MAGMA_HIDEOUT", "Tabitha", "Magma Hideout"),
            ("MAXIE_MAGMA_HIDEOUT", "Maxie", "Magma Hideout"), ("MATT", "Matt", "Aqua Hideout"),
            ("TABITHA_MOSSDEEP", "Tabitha", "Mossdeep Space Center"), ("MAXIE_MOSSDEEP", "Maxie", "Mossdeep Space Center"),
            ("SHELLY_SEAFLOOR_CAVERN", "Shelly", "Seafloor Cavern"), ("ARCHIE", "Archie", "Seafloor Cavern")]
FORMS = {"ALOLA": "Alolan", "GALAR": "Galarian", "HISUI": "Hisuian", "PALDEA": "Paldean"}
NAMES = {"NIDORAN_M": "Nidoran♂", "NIDORAN_F": "Nidoran♀", "FLABEBE": "Flabébé", "FARFETCHD": "Farfetch'd",
         "MR_MIME": "Mr. Mime", "HO_OH": "Ho-Oh", "JANGMO_O": "Jangmo-o", "LANDORUS_THERIAN": "Landorus-Therian",
         "TATSUGIRI_CURLY": "Tatsugiri", "GASTRODON_WEST": "Gastrodon", "PORYGON_Z": "Porygon-Z",
         "MINIOR_METEOR_RED": "Minior", "SCATTERBUG_ICY_SNOW": "Scatterbug", "INDEEDEE_M": "Indeedee", "BASCULEGION_M": "Basculegion",
         "DEERLING_SPRING": "Deerling", "SQUAWKABILLY_GREEN": "Squawkabilly", "BURMY_PLANT": "Burmy", "SHELLOS_WEST": "Shellos",
         "POLTCHAGEIST_COUNTERFEIT": "Poltchageist", "MORPEKO_FULL_BELLY": "Morpeko", "EISCUE_ICE": "Eiscue", "KOMMO_O": "Kommo-o",
         "WO_CHIEN": "Wo-Chien", "CHIEN_PAO": "Chien-Pao", "TING_LU": "Ting-Lu", "CHI_YU": "Chi-Yu", "MIME_JR": "Mime Jr.",
         "ORICORIO_POM_POM": "Oricorio Pom-Pom", "ORICORIO_PAU": "Oricorio Pa'u", "WORMADAM_SANDY": "Sandy Wormadam",
         "WORMADAM_TRASH": "Trash Wormadam", "TAUROS_PALDEA_COMBAT": "Paldean Tauros (Combat)", "TAUROS_PALDEA_BLAZE": "Paldean Tauros (Blaze)",
         "PUMPKABOO_AVERAGE": "Pumpkaboo", "GOURGEIST_AVERAGE": "Gourgeist", "GIMMIGHOUL_CHEST": "Gimmighoul", "CASTFORM_NORMAL": "Castform", "FURFROU_NATURAL": "Furfrou",
         "BASCULIN_RED_STRIPED": "Basculin", "WISHIWASHI_SOLO": "Wishiwashi", "SINISTEA_PHONY": "Sinistea", "MIMIKYU_DISGUISED": "Mimikyu",
         "HAKAMO_O": "Hakamo-o", "MOTHIM_PLANT": "Mothim", "WORMADAM_PLANT": "Plant Wormadam", "FLABEBE_RED": "Flabébé"}


def pretty(species: str) -> str:
    species = species.replace("SPECIES_", "")
    form = next((f for f in FORMS if species.endswith("_" + f)), None)
    if form:
        species = species[: -len(form) - 1]
    name = NAMES.get(species) or " ".join(word.capitalize() for word in species.split("_"))
    return f"{FORMS[form]} {name}" if form else name


source = "".join(open(f"app/src/monotype/data/{name}.h").read()
                 for name in ("starters", "wild_lists", "bosses", "legendary_spots"))


def table(name: str) -> dict:
    body = re.search(r"%s\[.*?=\n\{\n(.*?)\n\};" % name, source, re.S).group(1)
    rows = re.split(r"\n    \[TYPE_(\w+)\]\s*=", "\n" + body)
    return {rows[i]: rows[i + 1] for i in range(1, len(rows), 2)}


def species_in(text: str) -> list:
    return [("~" if water else "") + pretty(name) for water, name in re.findall(r"(WATER\()?SPECIES_(\w+)", text)]


starters, early = table("gMonotypeStarters"), table("gMonotypeEarlyWildMons")
eggs = dict(re.findall(r"\[TYPE_(\w+)\]\s*= SPECIES_(\w+),", re.search(r"gMonotypeEggMons\[.*?\};", source, re.S).group(0)))
segments, rares, legends = table("gMonotypeSegmentMons"), table("gMonotypeRareMons"), table("gMonotypeLegendaries")
spots = table("sSpotLegendaries")  # six a type: Terra Cave, Marine Cave, Desert Ruins, Island Cave, Ancient Tomb, Cave of Origin
bosses = re.findall(r"\{TRAINER_(\w+?)(?:_1)?, (?:TRAINER_\w+, )?\{(.*?)\}(?:, ([^{}]*?))?\},", source)
pairs = {gym: [re.findall(r"T\((\w+)\)", group) for group in lists.split(", ")] for gym, lists, _ in bosses}
level_up = {gym: [t.capitalize() for t in re.findall(r"T\((\w+)\)", up)] for gym, _, up in bosses}  # a level higher
own_pair = {gym for gym, _, rest in bosses if "rematchPairsOnly" in rest}
rematches = dict(re.findall(r"\{TRAINER_(\w+?)_1, TRAINER_(\w+), \{", source))  # after the League, with the same pairs
teams_source = open("app/src/monotype/data/rivals.h").read()


def shifts(text: str, name: str) -> list:
    """One {Type: levels} per row of a level-shift table (agents/sim/rival_shift.py writes them)."""
    block = re.search(r"// %s SHIFTS BEGIN\n(.*?)\s*// %s SHIFTS END" % (name, name), text, re.S).group(1)
    return [{t.capitalize(): int(v) for t, v in re.findall(r"\[TYPE_(\w+)\] = (-?\d+)", row)} for row in block.splitlines()]


def stages(name: str) -> list:
    """(level, size, badges, how far the others stand from `level`) of each fight in sRivalStages or sWallyStages."""
    body = re.search(r"%s\[\] =\n\{\n(.*?)\n\};" % name, teams_source, re.S).group(1)
    field = lambda rest, name: int(found[1]) if (found := re.search(r"\.%s = (-?\d+)" % name, rest)) else 0
    return [(int(level), int(size) - field(rest, "fewer"), int(badges), field(rest, "spread"))
            for badges, level, size, rest in re.findall(r"\{(\d+), (\d+), (\d+), \d+(.*?)\}", body)]

party_text = open("app/src/data/trainers.party").read()

# Each species' types, to list the other on-type Pokémon in Hoenn's regular encounters.
species_types, pics, before = {}, {}, {}  # before: what each species evolves from
for path in glob.glob("app/src/data/pokemon/species_info/*.h"):
    text, macros = open(path).read(), {}  # some families' types are macros: { TYPE_A, TYPE_B } or (GEN ? TYPE_NEW : TYPE_OLD)
    for name, pair, new in re.findall(r"#define (\w+_FAMILY_TYPE\w*) (?:\{ *(.*?) *\}|\([^?\n]*\? *(\w+))", text):
        macros.setdefault(name, f"MON_TYPES({pair})" if pair else new)  # the first definition is the modern one
    text = re.sub(r"(?<!#define )\b(\w+_FAMILY_TYPE\w*)\b", lambda m: macros.get(m.group(1), m.group(1)), text)
    for name, body in re.findall(r"\[SPECIES_(\w+)\]\s*=\s*\{(.*?)\n    \},", text, re.S):
        found = re.search(r"\.types\s*=\s*MON_TYPES\(([^)]*)\)", body)
        if found:
            species_types[name] = [t.strip().replace("TYPE_", "") for t in found.group(1).split(",")]
        for target in re.findall(r"\{EVO_\w+, *\w+, *SPECIES_(\w+)", body):
            before.setdefault(target, name)
        pic, palette = re.search(r"\.frontPic = gMonFrontPic_(\w+)", body), re.search(r"\.palette = gMonPalette_(\w+)", body)
        if pic and palette:
            pics[name] = (pic.group(1), palette.group(1))
for name, kind in {"ARCEUS": "NORMAL", "FURFROU": "NORMAL", "SILVALLY": "NORMAL", "GENESECT": "BUG STEEL", "OGERPON": "GRASS",
                   "FLABEBE": "FAIRY", "MINIOR_METEOR_RED": "ROCK FLYING", "SCATTERBUG_ICY_SNOW": "BUG"}.items():
    species_types.setdefault(name, kind.split())  # forms built by a macro
hoenn = {json.load(open(path))["id"] for path in glob.glob("app/data/maps/*/map.json")
         if json.load(open(path)).get("region") == "REGION_HOENN"}
wild = {"land": [], "water": []}
for area in json.load(open("app/src/data/wild_encounters.json"))["wild_encounter_groups"][0]["encounters"]:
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
    size = re.search(r"Party Size: (\d+)", blocks[0])
    size = int(size.group(1)) if size else len(blocks) - 1  # only bosses with swap pairs list a size
    mons = []
    for mon in blocks[1:]:
        lines = mon.split("\n")
        name, _, item = lines[0].partition(" @ ")
        level = next(line.split()[1] for line in lines if line.startswith("Level:"))
        ability = next((line.split(": ")[1] for line in lines if line.startswith("Ability:")), "")
        mons.append([name.strip(), int(level), item.strip(), ability, [line[2:] for line in lines if line.startswith("- ")]])
    return mons[:size], mons[size:]


out = {"types": {}, "gyms": [], "league": [], "fights": [], "updated": f"{datetime.date.today():%-d %B %Y}"}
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
                                    "legendary": species_in(legends[t])[0], "regular": regular, "egg": pretty(eggs[t]),
                                    "spots": species_in(spots[t])}  # the six before the League, in the table's order
def singles(trainer: str, spares: list) -> list:
    """Single swaps besides the pair (sMonotypeSwaps): [the slot traded, the Pokémon sent instead, the types it is for]."""
    return [[int(slot), spares[len(spares) - 1 - int(spare)], [t.capitalize() for t in re.findall(r"T\((\w+)\)", types)]]
            for slot, spare, types in re.findall(r"\{TRAINER_%s, (\d+), (\d+), (T\(.*?)\}," % trainer, source)]


for (key, name, gym_type), shift in zip(GYMS, shifts(source, "GYM")):
    own, swaps = team(key + "_1")
    again, again_swaps = team(rematches[key])
    if key in own_pair:  # its first fight trades no pair: the pairs are the rematch's
        swaps = []
    out["gyms"].append({"name": name, "type": gym_type, "team": own, "swaps": swaps, "rematch": again, "rematchSwaps": again_swaps,
                        "pairs": [[t.capitalize() for t in group] for group in pairs[key]], "singles": singles(key + "_1", swaps),
                        "shift": {t.capitalize(): v for t in TYPES if (v := shift.get(t.capitalize(), 0) + (t.capitalize() in level_up[key]))}})
for (key, name, boss_type), shift in zip(LEAGUE, shifts(source, "LEAGUE")):
    own, swaps = team(key)
    out["league"].append({"name": name, "type": boss_type, "team": own, "swaps": swaps, "shift": shift, "singles": singles(key, swaps),
                          "pairs": [[t.capitalize() for t in group] for group in pairs[key]]})
rival_types = dict(re.findall(r"\[TYPE_(\w+)\] = TYPE_(\w+),", re.search(r"sRivalTypes\[.*?\n\};", teams_source, re.S).group(0)))
for t in TYPES:
    out["types"][t.capitalize()]["rival"] = rival_types[t].capitalize()
levels = {"Rival": stages("sRivalStages"), "Wally": stages("sWallyStages")}
shift_rows = {"Rival": shifts(teams_source, "RIVAL"), "Wally": shifts(teams_source, "WALLY")}
for key, who, where, group, row in FIGHTS:  # the lead is 2 levels above `level`
    out["fights"].append({"who": who, "where": where, "level": levels[group][row][0], "size": levels[group][row][1],
                          "badges": levels[group][row][2], "shift": shift_rows[group][row]}
                         | ({"rest": levels[group][row][3]} if levels[group][row][3] else {}))
for key, who, where in VILLAINS:
    own, _ = team(key)
    out["villains"] = out.get("villains", []) + [{"who": who, "where": where, "team": own}]

# The TM counter: each TM's move by the badges that unlock it, the evolution items by the badge they arrive with, and
# the battle items, each with its badge count.
MOVES = {"U_TURN": "U-turn", "X_SCISSOR": "X-Scissor", "WILL_O_WISP": "Will-O-Wisp", "SOFT_BOILED": "Soft-Boiled", "DOUBLE_EDGE": "Double-Edge"}
tm_moves = re.findall(r"^\s+F\((\w+)\)", re.search(r"#define FOREACH_TM\(F\)(.*?)\n\n", open("app/include/constants/tms_hms.h").read(), re.S).group(1), re.M)
tiers = [int(n) for n in re.search(r"gTMsForSaleByBadges\[.*?\{(.*?)\}", open("app/src/shop_criteria.c").read()).group(1).split(",")]
out["tms"] = [[badges, [MOVES.get(m) or m.replace("_", " ").title() for m in tm_moves[(tiers[badges - 1] if badges else 0):tiers[badges]]]]
              for badges in range(len(tiers)) if tiers[badges] > (tiers[badges - 1] if badges else 0)]
shop = open("app/src/shop_criteria.c").read()


def shop_badges(function: str) -> dict:
    """{item: Badges} as a switch of shop_criteria.c names them; none where the file has no such function."""
    found, waiting = {}, []
    for line in shop.partition(f"u32 {function}(")[2].split("\n}\n", 1)[0].splitlines():
        if "case ITEM_" in line:
            waiting.append(line.split("ITEM_")[1].rstrip(":"))
        elif "return" in line:
            found.update(dict.fromkeys(waiting, int(line.split()[-1].rstrip(";")))); waiting = []
    return found


item_badges, battle_badges = shop_badges("GetEvoItemShopBadges"), shop_badges("GetBattleItemShopBadges")
# An evolution item that GetEvoItemShopBadges does not name is sold from the start; items.h says which items evolve.
evolving = {name for name, body in re.findall(r"\[ITEM_(\w+)\] =\n    \{(.*?)\n    \},", open("app/src/data/items.h").read(), re.S)
            if ".sortType = ITEM_TYPE_EVOLUTION_" in body}
evo_items, battle_items = [], []
for name in re.findall(r"ITEM_(\w+)", open("app/data/scripts/tm_shop.inc").read().split("ITEM_TM100", 1)[1]):
    if name in battle_badges:
        battle_items.append(name)
    elif name in item_badges or name in evolving:
        evo_items.append(name)
    else:
        sys.exit(f"showcase_data.py: the TM clerk sells ITEM_{name}, which neither GetEvoItemShopBadges nor "
                 "GetBattleItemShopBadges names and app/src/data/items.h does not sort as an evolution item")
shown = lambda name: name.replace("_", " ").title().replace("Kings ", "King's ")
out["evoItems"] = [[b, [shown(i) for i in evo_items if item_badges.get(i, 0) == b]] for b in sorted({item_badges.get(i, 0) for i in evo_items})]
if battle_items:  # one of each: IsShopItemSoldOut stops the sale once the player has one
    out["battleItems"] = [{"name": shown(i), "badges": battle_badges[i], "once": True} for i in battle_items]
out["trialLevels"] = [int(n) for n in re.search(r"sTrialLevels\[.*?\{(.*?)\}", open("app/src/monotype/trials.c").read()).group(1).split(",")]

# The story per type: the mentor and how they greet you, the three trials (place, guardian, relic), and what the
# rival, Wally and the Champion say about your type.
sys.path.insert(0, "app/dev_scripts")
import monotype_boss_text as boss_text
import monotype_mentor_text as mentor_text

PLACES = {"GRANITE_CAVE_1F": "Granite Cave", "METEOR_FALLS_1F_1R": "Meteor Falls", "MT_PYRE_SUMMIT": "Mt. Pyre's summit",
          "NEW_MAUVILLE_INSIDE": "New Mauville", "ABANDONED_SHIP_DECK": "the Abandoned Ship", "MT_CHIMNEY": "Mt. Chimney",
          "SEAFLOOR_CAVERN_ENTRANCE": "Seafloor Cavern", "SHOAL_CAVE_LOW_TIDE_ENTRANCE_ROOM": "Shoal Cave",
          "MAGMA_HIDEOUT_1F": "Magma Hideout"}
place = lambda name: PLACES.get(name) or re.sub(r"(?<=[a-z])(?=\d)", " ", name.replace("_", " ").title())
item = lambda name: name.replace("_", " ").title().replace(" Y", " Y")
said = lambda line: re.sub(r"^[^:]+: ", "", line).replace("|", " ").replace("\n", " ").replace("{PLAYER}", "you").replace(", you.", ".")
for t, m1, s1, r1, m2, s2, r2, m3, s3 in re.findall(
        r"\[TYPE_(\w+)\]\s*= TRIALS\((\w+), (\w+), (\w+), (\w+), (\w+), (\w+), (\w+), (\w+)\)", open("app/src/monotype/trials.c").read()):
    name, scenes = mentor_text.M[t]
    out["types"][t.capitalize()].update(
        mentor=name.title().replace("Lt. ", "Lt. "), greeting=" ".join(scenes[0][:3]).replace("{PLAYER}", "[name]"),
        trials=[[place(m1), pretty(s1), item(r1)],
                [place(m2), pretty(s2), item(r2)], [place(m3), pretty(s3), "Poké Flute"]],
        lines={who: said(boss_text.BY_TYPE[who][t]) for who in ("Rival", "Wally", "Champion")}
              | {"Mom": said(boss_text.STORY["MOM"][t]), "Goodbye": said(boss_text.STORY["MENTOR_GOODBYE"][t]).replace("{PLAYER}", "[name]")})
out["bosses"] = [[re.match(r"[^:]+", lines[0]).group(0).title().replace("Tate", "Tate & Liza").replace("Dad", "Norman"), boss_type.capitalize()]
                 + [(line if line.startswith("TATE") else said(line)).replace("|", " ").replace("\n", " ") for line in lines]
                 for _, boss_type, *lines in boss_text.BOSSES]  # {T} is the player's type

# Sim win rates per gym and type from the CSVs given (later files replace earlier cells), as agents/sim/bands.py reads them.
cells = {}
for path in sys.argv[1:]:
    fresh = {}
    for row in csv.DictReader(open(path, newline="")):
        if (row["phase"] == "sample" and -1 <= int(row["level_offset"]) <= 1 and row.get("skill", "average") == "average"
                and row["outcome"] in ("won", "lost", "drew")):
            won, fought = fresh.get((row["boss"], row["type"]), (0, 0))
            fresh[row["boss"], row["type"]] = (won + (row["outcome"] == "won"), fought + 1)
    cells.update(fresh)
for key, entry in ([(key + "_1", gym) for (key, _, _), gym in zip(GYMS, out["gyms"])]
                   + [(key, boss) for (key, _, _), boss in zip(LEAGUE, out["league"])]
                   + [(fight[0], entry) for fight, entry in zip(FIGHTS, out["fights"])]
                   + [(villain[0], entry) for villain, entry in zip(VILLAINS, out["villains"])]):
    entry["rates"] = {t.capitalize(): round(100 * cells[key, t][0] / cells[key, t][1]) for t in TYPES if (key, t) in cells}
if not sys.argv[1:]:  # no CSVs: no win rates and no test date (the user took them off the page, Dec 20)
    out.pop("updated")
# Front sprites of every Pokémon the page names, in one sheet of 64-pixel cells, and each one's cell and types:
# out["mons"] = {name: [cell, type, type?]}. The first frame of anim_front.png, with its normal palette in the game's richer colours.
import os
import unicodedata
from pathlib import Path

from PIL import Image

sys.path.insert(0, "app/dev_scripts")
import monotype_rich_palettes as rich

gfx = open("app/src/data/graphics/pokemon.h").read()
pic_paths = dict(re.findall(r"gMonFrontPic_(\w+)\[\] = INCGFX_U32\(\"([^\"]+)\"", gfx)[::-1])  # the first one listed wins
palette_paths = dict(re.findall(r"gMonPalette_(\w+)\[\] = INCGFX_U16\(\"([^\"]+)\"", gfx)[::-1])
norm = lambda name: re.sub(r"[^a-z0-9]", "", unicodedata.normalize("NFKD", name).encode("ascii", "ignore").decode().lower())
lookup = {}
for species in species_types:
    lookup.setdefault(norm(species), species)
    lookup.setdefault(norm(pretty(species)), species)
def family(species: str) -> str:
    """The first species of a Pokémon's line; a regional form that a common one evolves into starts its own line."""
    while species in before and not (any(f in species for f in FORMS) and not any(f in before[species] for f in FORMS)):
        species = before[species]
    return species


offers = {}  # what the exchange aides have for each type (app/dev_scripts/monotype_exchange.py writes the header)
for line in open("app/src/monotype/data/exchange.h"):
    if found := re.match(r"    // (\w+)$", line):
        offers[found.group(1)] = lines_of = []
    elif found := re.match(r'    \{SPECIES_(\w+), (\d)(?:, COMPOUND_STRING\("(.*?)"\))?\},', line):
        name = found.group(3) or pretty(found.group(1))
        lookup[norm(name)] = found.group(1)
        lines_of.append((name, found.group(1), int(found.group(2))))
aliases = dict(re.findall(r"SPECIES_(\w+)\s*=\s*SPECIES_(\w+)", open("app/include/constants/species.h").read()))
for t in TYPES:  # how many lines of its type a run can catch: starters, wild picks and Hoenn's own
    picks = re.findall(r"SPECIES_(\w+)", starters[t] + early[t] + segments[t] + rares.get(t, ""))
    own = [name for where in wild.values() for name in where if t in species_types.get(aliases.get(name, name), [])]
    wild_lines = {family(aliases.get(name, name)) for name in picks + own}
    out["types"][t.capitalize()]["families"] = len(wild_lines)
    out["types"][t.capitalize()]["aides"] = [name for name, species, _ in offers[t] if family(species) not in wild_lines]
    out["types"][t.capitalize()]["offered"] = len(offers[t])
names = []
for entry in out["types"].values():
    names += entry["starters"] + entry["early"] + sum(entry["badges"], []) + entry["rares"] + entry["regular"] + entry["aides"]
    names += [entry["egg"], entry["legendary"]] + [trial[1] for trial in entry.get("trials", [])] + entry["spots"]
for group in ("gyms", "league", "villains"):
    for boss in out[group]:
        names += [mon[0] for key in ("team", "swaps", "rematch", "rematchSwaps") for mon in boss.get(key, [])]
cells = []
for name in dict.fromkeys(name.lstrip("~") for name in names):
    species = lookup.get(norm(name)) or next((s for s in species_types if norm(s).startswith(norm(name))), None)
    folder = f"app/graphics/pokemon/{norm(name)}"  # a species whose forms are built by a macro: its own folder
    found = (("app/" + pic_paths[pics[species][0]], "app/" + palette_paths[pics[species][1]]) if species in pics else  # the game names its art from app/
             next(((f"{folder}/{f}", f"{folder}/normal.pal") for f in ("anim_front.png", "front.png") if os.path.exists(f"{folder}/{f}")), None))
    if found:  # (a species whose types a macro sets has none here: the page tints it with the run's type)
        cells.append((name, species, *found))
    else:
        print(f"no sprite for {name}", file=sys.stderr)
COLS = 20
sheet = Image.new("RGBA", (64 * COLS, 64 * -(-len(cells) // COLS)))
for i, (name, species, pic, palette) in enumerate(cells):
    picture = Image.open(pic).crop((0, 0, 64, 64))
    source = Path(palette).resolve()  # the game's richer colours, from the script the build runs
    colours = rich.read_pal(source)
    if rich.is_richened(source):
        colours = rich.richer(colours, *rich.usage(source))[0]
    picture.putpalette([c >> 3 << 3 | c >> 5 for colour in colours for c in colour])  # as the console shows them
    picture.info["transparency"] = 0
    sheet.paste(picture.convert("RGBA"), (64 * (i % COLS), 64 * (i // COLS)))
sheet.quantize(256, method=Image.Quantize.FASTOCTREE).save("showcase/sprites.png", optimize=True)
out["cols"] = COLS
out["mons"] = {name: [i] + [t.capitalize() for t in dict.fromkeys(species_types.get(species, []))] for i, (name, species, _, _) in enumerate(cells)}
print("window.MT=" + json.dumps(out, ensure_ascii=False, separators=(",", ":")) + ";")
