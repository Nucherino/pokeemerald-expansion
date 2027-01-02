#!/usr/bin/env python3
"""Monotype: what the mentor advises before each Gym (the owner, Dec 28; TXT-032): two or three Pokémon of the player's type
to catch, and for each a TM the Mart sells by then. One rule for every type and Gym:

  - The Pokémon: the type's own wild kinds whose first places are open by then (gMonotypeEarlyWildMons, then a row of
    gMonotypeSegmentMons per Badge); before the first Gym, where only two to four are wild, the three starters too. Not
    counted: the Egg, guardians, exchanges and in-game trades (nobody catches them), Emerald's own encounters, the rares
    from Badge 5 (where they live depends on the starter). One of a family.
  - None that takes double damage or more from the Gym's type, as the form it has by then, where the type has another
    pick (TXT-048). One of those is named only where fewer than two others can be.
  - The TM: an attack, on sale at that Badge count, at least 85% accurate, that every form the Pokémon takes by level up
    to the player's level at that Gym can learn. Not one the player holds by then (the mentor's gifts, the Leaders' TMs,
    Steven's first), not one the Pokémon learns by itself by then or below the Leader's ace level (TXT-048), and one that
    beats its own attacks against this Leader.
  - "Does well" is reckoned with the game's damage formula at the level players arrive with, against the team the Leader
    really sends against this type: the share of a foe the Pokémon takes with its best attack a turn, the TM among them,
    over the share it loses to the foe's best attack. The TM's own share counts for as much as the best attack's.
  - A TM that is super effective against the Gym's type, worth its money (a tenth more damage than the Pokémon does without
    it) and at least half as good as the best answer comes first; two or three of those are the rule. Where only one or none
    is that good, the second is, in this order: a super effective one that helps less, then the best of the others. The
    mentor says so when a TM isn't super effective.
  - A TM named already counts a fifth less (three answers beat one), and a third Pokémon is named only if its TM is super
    effective and worth its money and it is at least half as good as the first.
  - Before the first Gym one Pokémon is enough where the second would be one that learns the first one's TM move by itself
    by then and whose own TM adds nothing (TXT-048: Ground, where Sandshrew learns Metal Claw).
  - The table holds the kind as the wild lists write it (nearly always the base form). In the game the mentor says the form
    the grass shows by then: the wild Pokémon evolve with the team's level, and every such form can learn the TM.

Writes src/monotype/data/gym_advice.h and prints the table; `--markdown` prints it with the prices. Run from the repo root
after a change to the wild tables, the shops' TMs, moves, learnsets or a Leader's team:
    python3 app/dev_scripts/monotype_gym_advice.py
The mentor's words are made from the table (src/monotype/mentor.c); Oldale's box about ROXANNE is written by hand, in each
mentor's voice, and monotype_mentor_text.py stops if it names another Pokémon or TM than the table."""
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))  # paths are from app/
import functools
import json
import re
import subprocess
import sys

from monotype_gym_tms import AWKWARD, GYMS, STRONG, TYPES, WEAK

IMMUNE = {"NORMAL": ["GHOST"], "FIGHTING": ["GHOST"], "POISON": ["STEEL"], "GROUND": ["FLYING"], "GHOST": ["NORMAL"],
          "ELECTRIC": ["GROUND"], "PSYCHIC": ["DARK"], "DRAGON": ["FAIRY"]}
ABSORBS = {"LEVITATE": "GROUND", "WATER_ABSORB": "WATER", "VOLT_ABSORB": "ELECTRIC", "FLASH_FIRE": "FIRE", "SAP_SIPPER": "GRASS",
           "STORM_DRAIN": "WATER", "LIGHTNING_ROD": "ELECTRIC", "MOTOR_DRIVE": "ELECTRIC", "DRY_SKIN": "WATER"}
HITS = {"DUAL_WINGBEAT": 2, "BULLET_SEED": 3, "ROCK_BLAST": 3, "DIG": 0.7, "PHANTOM_FORCE": 0.7, "OVERHEAT": 0.7, "DRACO_METEOR": 0.7}
LEADERS = ["ROXANNE", "BRAWLY", "WATTSON", "FLANNERY", "NORMAN", "WINONA", "TATE_AND_LIZA", "JUAN"]
ARRIVE = [12, 17, 24, 30, 32, 40, 48, 53]  # the team's average level at the first try in the played games (sim.c)
SHUT = ["CAVE_OF_ORIGIN_ENTRANCE", "CAVE_OF_ORIGIN_1F"]  # its door is barred from the Sky Pillar to Badge 8
HABITATS = {}
for group in json.load(open("src/data/wild_encounters.json"))["wild_encounter_groups"]:
    for entry in group["encounters"]:
        if "map" in entry:
            HABITATS.setdefault(entry["map"][4:], set()).update(entry)
PICKS = 3
WORTH = 1.1  # a TM worth its money: a tenth more damage than the Pokémon does without it
HELPS = 1.02  # less than this adds nothing


def compiled(path: str) -> str:
    """A source file as the compiler sees it."""
    return subprocess.run(["arm-none-eabi-cpp", "-iquote", "include", "-Wno-trigraphs", "-DMODERN=1", "-DTESTING=0", "-DEMERALD",
                           "-std=gnu17", "-P", path], check=True, capture_output=True, text=True).stdout


def value(text: str) -> int:
    """The number of a field: "85", or "8 >= 6 ? 85 : 75"."""
    text = text.strip().rstrip(",").strip("() ")
    m = re.fullmatch(r"(\d+) >= (\d+)\)? \? (\d+) : (.*)", text)
    if m:
        return int(m[3]) if int(m[1]) >= int(m[2]) else value(m[4])
    return int(re.match(r"\d+", text)[0])


def entries(text: str, prefix: str):
    parts = re.split(r"\n    \[%s_(\w+)\] =\s*\{" % prefix, text)
    return zip(parts[1::2], parts[2::2])


def field(body: str, name: str, default: str = "0") -> str:
    m = re.search(r"\.%s = ([^\n]*?),(?:\n| \.)" % name, body)
    return m[1] if m else default


POKEMON, SOURCE = compiled("src/pokemon.c"), {name: open(f"src/monotype/data/{name}.h").read() for name in ("starters", "wild_lists", "bosses", "places", "gym_tms")}
MOVES = {}
for name, body in entries(compiled("src/move.c"), "MOVE"):
    if name not in MOVES:
        kind = re.search(r"TYPE_(\w+)", field(body, "type"))
        MOVES[name] = {"power": value(field(body, "power")), "type": kind[1] if kind else "NORMAL", "accuracy": value(field(body, "accuracy")) or 100,
                       "category": field(body, "category").rsplit("_", 1)[-1], "hits": HITS.get(name, 1)}
LEVELS = {name: [(m, int(level)) for m, level in re.findall(r"\.move = MOVE_(\w+), \.level = (\d+)", body)]
          for name, body in re.findall(r"LevelUpMove (\w+)\[\] = \{(.*?)\};", POKEMON, re.S)}
TEACH = {name: set(re.findall(r"MOVE_(\w+)", body)) for name, body in re.findall(r"static const u16 (\w+TeachableLearnset)\[\] = \{(.*?)\};", POKEMON, re.S)}
ALIAS = dict(re.findall(r"SPECIES_(\w+)\s*=\s*SPECIES_(\w+)", open("include/constants/species.h").read()))
DEX = {}
for name, body in entries(POKEMON, "SPECIES"):
    types = re.search(r"\.types = \{(.*?)\}", body)
    if not types or name in DEX:
        continue
    kinds = re.findall(r"TYPE_(\w+)", re.sub(r"\((\d+ >= \d+) \? (TYPE_\w+) : TYPE_\w+\)", r"\2", types[1]))  # the modern typing
    evolutions = re.search(r"\.evolutions = (.*?)(?=\n        \.|\n    \})", body, re.S)
    ability = re.search(r"\.abilities = \{ ?ABILITY_(\w+)", body)
    DEX[name] = {"types": kinds, "stats": {stat: value(field(body, "base" + stat)) for stat in ("HP", "Attack", "Defense", "SpAttack", "SpDefense")},
                 "ability": ability[1] if ability else "", "levels": LEVELS.get(field(body, "levelUpLearnset"), []), "teach": TEACH.get(field(body, "teachableLearnset"), set()),
                 "evolves": [(int(level), target) for level, target in re.findall(r"\{ ?EVO_LEVEL, (\d+), SPECIES_(\w+)", evolutions[1] if evolutions else "")]}
FAMILY = {}
for name, body in entries(POKEMON, "SPECIES"):
    evolutions = re.search(r"\.evolutions = (.*?)(?=\n        \.|\n    \})", body, re.S)
    for target in re.findall(r"\{ ?EVO_\w+, [^,]+, SPECIES_(\w+)", evolutions[1] if evolutions else ""):
        FAMILY.setdefault(target, name)


def real(name: str) -> str:
    while name not in DEX:
        name = ALIAS[name]
    return name


def root(name: str) -> str:
    seen = set()
    while name in FAMILY and name not in seen:
        seen.add(name)
        name = FAMILY[name]
    return name


def table(source: str, name: str) -> dict:
    body = re.search(r"%s\[.*?=\n\{\n(.*?)\n\};" % name, SOURCE[source], re.S)[1]
    rows = re.split(r"\n    \[TYPE_(\w+)\]\s*=", "\n" + body)
    return {rows[i]: rows[i + 1] for i in range(1, len(rows), 2)}


def pool(kind: str, badges: int) -> list:
    """The Pokémon the mentor may name, as the game's lists write them."""
    text = table("starters", "gMonotypeEarlyWildMons")[kind] + (table("starters", "gMonotypeStarters")[kind] if badges == 0 else "")
    text += "".join(re.findall(r"\n        \{(.*)\},", table("wild_lists", "gMonotypeSegmentMons")[kind])[:badges])
    return [name for name in dict.fromkeys(re.findall(r"SPECIES_(\w+)", text)) if badges == 0 or place(name, kind, badges)]


def place(name: str, kind: str, badges: int):
    """(map, in the water) where one of the pool is caught: the front row of GetPlacePicks (src/monotype/monotype.c), at one of
    its stretch's first places, which need no field move the player lacks. None if no such place stands open."""
    shows = [[int(n) for n in pair] for pair in re.findall(r"\{(\d+), (\d+)\}", re.search(r"sStretchPlaces.*?= \{(.*)\};", SOURCE["places"])[1])]
    rows = [table("wild_lists", "gMonotypeSegmentMons")[kind]]
    rows = [table("starters", "gMonotypeEarlyWildMons")[kind]] + re.findall(r"\n        \{(.*)\},", rows[0])
    for stretch in range(badges, -1, -1):
        for water in (False, True):
            picks = [s for s in re.findall(r"SPECIES_\w+", re.sub(r"WATER\((\w+)\)" if not water else r"(?<!WATER\()\{?(SPECIES_\w+)\}", "", rows[stretch]))]
            if "SPECIES_" + name not in picks or water and stretch == 0:
                continue
            count, places = len(picks), shows[stretch][water]
            each = max((count + places - 1) // places, min(count, 1) if count <= 2 else 2)
            for spot, at_stretch, land, sea in re.findall(r"\{MAP_(\w+), (\d), (\d+), (\d+)\}", SOURCE["places"])[::-1 if stretch == 0 else 1]:
                at = int(sea if water else land)
                if int(at_stretch) != stretch or at >= places or spot in SHUT or not HABITATS.get(spot, set()) & ({"water_mons", "fishing_mons"} if water else {"land_mons"}):
                    continue
                start = at * each + (at * each // count if count % each == 0 else 0)
                if "SPECIES_" + name in [picks[(start + i) % count] for i in range(each)]:
                    return spot, water
    return None


def forms(name: str, kind: str, level: int) -> list:
    """The Pokémon and what it becomes by level up to `level`, inside the type."""
    out = [real(name)]
    for form in out:
        out += [real(target) for needs, target in DEX[form]["evolves"] if needs <= level and kind in DEX[real(target)]["types"] and real(target) not in out]
    return out


@functools.cache
def team(gym: int, kind: str) -> list:
    """What the Leader sends against this type (PickBossParty, src/monotype/monotype.c): [{species, level, moves}]."""
    leader = LEADERS[gym]
    text = re.search(r"=== TRAINER_%s_1 ===\n(.*?)(?=\n===|\Z)" % leader, open("src/data/trainers.party").read(), re.S)[1]
    head, *mons = text.strip().split("\n\n")
    found = []
    for mon in mons:
        name = re.split(r" @ | \(", mon.split("\n")[0])[0].strip()
        found.append({"species": real(re.sub(r"\W+", "_", name.upper())), "level": int(re.search(r"Level: (\d+)", mon)[1]),
                      "moves": [re.sub(r"\W+", "_", m.strip().upper()) for m in re.findall(r"^- (.*)$", mon, re.M)]})
    size = int(re.search(r"Party Size: (\d+)", head)[1])
    picked = list(range(size))
    row, rest = re.search(r"\{TRAINER_%s_1, \w+, \{(.*?)\}(.*)" % leader, SOURCE["bosses"]).groups()
    for pair, types in enumerate(row.split(",")):
        if f"T({kind})" in types and "rematchPairsOnly" not in rest:
            picked[0], picked[1] = size + 2 * pair, size + 2 * pair + 1
            break
    for slot, spare, types in re.findall(r"\{TRAINER_%s_1, (\d), (\d), (T.*?)\}" % leader, SOURCE["bosses"]):
        if f"T({kind})" in types:
            picked[int(slot)] = len(found) - 1 - int(spare)
    return [found[i] for i in picked]


def effect(attack: str, types: list) -> float:
    """What an attack of type `attack` does to a Pokémon of these types: 0, 0.25, 0.5, 1, 2 or 4 times."""
    factor = 1
    for kind in set(types):
        factor *= 0 if kind in IMMUNE.get(attack, []) else 2 if kind in STRONG[attack] else 0.5 if kind in WEAK[attack] else 1
    return factor


def learnt_by(line: list, level: int) -> set:
    """The moves any of these forms learns by level up to `level`."""
    return {m for form in line for m, at in DEX[form]["levels"] if at <= level and m in MOVES}


def share(move: str, by: str, by_level: int, on: str, on_level: int) -> float:
    """The part of `on`'s HP one use of the move takes, on average."""
    m, user, foe = MOVES[move], DEX[by], DEX[on]
    if m["category"] == "STATUS" or m["power"] < 2 or ABSORBS.get(foe["ability"]) == m["type"]:
        return 0.0
    factor = m["hits"] * m["accuracy"] / 100 * (1.5 if m["type"] in user["types"] else 1)
    factor *= effect(m["type"], foe["types"])
    stat = lambda mon, name, level: (2 * mon["stats"][name] + 15) * level // 100 + 5
    attack, defense = ("Attack", "Defense") if m["category"] == "PHYSICAL" else ("SpAttack", "SpDefense")
    damage = ((2 * by_level // 5 + 2) * m["power"] * stat(user, attack, by_level) / stat(foe, defense, on_level) / 50 + 2) * factor * 0.92
    return min(1.0, damage / (stat(foe, "HP", on_level) + on_level + 5))


def rate(name: str, kind: str, gym: int, sold: list, foes: list) -> list:
    """[(super effective, score, name, TM, what it adds)] for each TM the Pokémon can learn that the Gym's type doesn't resist."""
    level, line = ARRIVE[gym], forms(name, kind, ARRIVE[gym])
    now = line[-1]
    learnt = learnt_by(line, level)
    own = {m for m in learnt | {tm for tm in held(kind, gym) if tm in DEX[now]["teach"]} if m not in AWKWARD and MOVES[m]["hits"] == 1}
    best = [max([share(m, now, level, foe["species"], foe["level"]) for m in own] or [0]) for foe in foes]
    lost = sum(max(share(m, foe["species"], foe["level"], now, level) for m in foe["moves"]) for foe in foes) / len(foes)
    out = []
    for tm in sold:
        if tm in learnt or not all(tm in DEX[form]["teach"] for form in line) or GYMS[gym] in WEAK[MOVES[tm]["type"]]:
            continue
        taught = [share(tm, now, level, foe["species"], foe["level"]) for foe in foes]
        together = [max(pair) for pair in zip(taught, best)]
        strong = GYMS[gym] in STRONG[MOVES[tm]["type"]]
        out.append((strong, (sum(together) + sum(taught)) / 2 / len(foes) / (lost + 0.1), name, tm, sum(together) / (sum(best) or 0.01)))
    return out


def advise(kind: str, gym: int, sold: list) -> list:
    foes = team(gym, kind)
    own = re.findall(r"SPECIES_(\w+)", table("starters", "gMonotypeStarters")[kind]) if gym == 0 else []
    rated = [entry for name in pool(kind, gym) for entry in rate(name, kind, gym, sold, foes)]
    top = max(entry[1] for entry in rated)
    grown = {name: forms(name, kind, ARRIVE[gym]) for name in pool(kind, gym)}  # its forms by then, the last one it has
    weak = {name for name, line in grown.items() if effect(GYMS[gym], DEX[line[-1]]["types"]) >= 2}
    ace = max(foe["level"] for foe in foes)

    def choose(picks: list, left_out: set, most: int) -> list:
        """`picks` filled up to `most`, best first, without those of `left_out`."""
        while len(picks) < most:
            left = [(entry[1] * (0.8 if entry[3] in [p[3] for p in picks] else 1), entry) for entry in rated
                    if root(real(entry[2])) not in [root(real(p[2])) for p in picks] and entry[2] not in left_out
                    and entry[3] not in learnt_by(grown[entry[2]], ace - 1)
                    and not (entry[2] in own and [p for p in picks if p[2] in own])]  # one starter: nobody has two
            tiers = [lambda e: e[0] and e[4] >= WORTH and e[1] >= top / 2]
            if len(picks) < 2:
                tiers += [lambda e: e[0] and e[4] >= HELPS and e[1] >= top / 2, lambda e: e[0] and e[1] >= top / 2 and e[3] in [p[3] for p in picks],
                          lambda e: e[0] and e[1] >= top / 2, lambda e: e[4] >= WORTH and e[1] >= top / 2,
                          lambda e: e[4] >= HELPS and e[1] >= top / 2, lambda e: e[0], lambda e: True]
            best = next((max(good, key=lambda item: item[0]) for tier in tiers if (good := [item for item in left if tier(item[1])])), None)
            if best is None or len(picks) == 2 and best[1][1] < picks[0][1] / 2:
                break
            if gym == 0 and len(picks) == 1 and best[1][4] < HELPS and picks[0][3] in learnt_by(grown[best[1][2]], ARRIVE[gym]):
                break  # it has the first one's move already, and its TM adds nothing: nothing to buy for it
            picks.append(best[1])
        return picks

    picks = choose([], weak, PICKS)
    if len(picks) < 2:  # the type has no other pick: one that takes double is named too, in the place it had among all
        before = [p[2] for p in choose([], set(), PICKS)]
        picks = sorted(choose(picks, set(), 2 if picks else PICKS), key=lambda p: before.index(p[2]) if p[2] in before else PICKS)
    return sorted(picks, key=lambda p: not p[0])


@functools.cache
def held(kind: str, gym: int) -> set:
    """The TMs in the Bag of anyone who took what they were handed on the way to this Gym."""
    code = open("src/monotype/mentor.c").read()
    needs = [int(n) for n in re.search(r"sSceneBadges\[MENTOR_SCENES\] = \{([\d, ]+)\}", code)[1].split(",")]
    gifts = re.findall(r"ITEM_\w+", re.search(r"MENTOR\(%s, \w+,\s*(.*?)\)," % kind, code, re.S)[1])
    leaders = ["ROCK_TOMB", "BULK_UP", "VOLT_SWITCH", "OVERHEAT", "FACADE", "BRAVE_BIRD", "CALM_MIND"]
    found = {gift[8:] for gift, badges in zip(gifts, needs) if badges <= gym and gift.startswith("ITEM_TM_")} | set(leaders[:gym + 1])
    if gym >= 2:  # the letter
        found.add(re.search(r"\[TYPE_%s\] = \{ITEM_TM_(\w+)" % kind, SOURCE["gym_tms"].split("sStevenTms")[1])[1])
    return found


def cell(pick: tuple, kind: str, gym: int) -> str:
    at = place(pick[2], kind, gym)
    return "{SPECIES_%s, ITEM_TM_%s, %s, %s}" % (pick[2], pick[3], "MAP_" + at[0] if at else "0", "TRUE" if at and at[1] else "FALSE")


def main() -> None:
    tms = re.findall(r"F\((\w+)\)", open("include/constants/tms_hms.h").read().split("FOREACH_HM")[0])
    counts = [int(n) for n in re.search(r"gTMsForSaleByBadges\[NUM_BADGES \+ 1\] = \{(.*?)\}", open("src/shop_criteria.c").read())[1].split(",")]
    rows = {}
    for kind in TYPES:
        for gym in range(8):
            sold = [tm for tm in tms[:counts[gym]] if MOVES[tm]["category"] != "STATUS" and MOVES[tm]["power"] > 1 and MOVES[tm]["accuracy"] >= 85
                    and tm not in AWKWARD and tm not in held(kind, gym)]
            rows[kind, gym] = advise(kind, gym, sold)
    out = ["    [TYPE_%s] =\n    {\n%s\n    }," % (kind, "\n".join("        {%s}," % ", ".join(cell(p, kind, gym) for p in rows[kind, gym]) for gym in range(8))) for kind in TYPES]
    with open("src/monotype/data/gym_advice.h", "w") as f:
        f.write("// Generated by dev_scripts/monotype_gym_advice.py: what the mentor advises before each Gym, by the player's type:\n"
                "// {the Pokémon, a TM on sale by then, where it is caught (0: a starter), whether in the water}. A cell has two or three,\n"
                "// or before the first Gym one, where the next one learns its move by itself and has nothing to buy.\n"
                "static const struct MonotypeGymAdvice sGymAdvice[NUMBER_OF_MON_TYPES][NUM_BADGES][MONOTYPE_ADVICE_PICKS] =\n{\n" + "\n".join(out) + "\n};\n")
    if "--markdown" in sys.argv:
        prices = {tm: value(price) for tm, price in re.findall(r"\[ITEM_TM_(\w+)\] =\s*\{.*?\.price = ([^\n]*),", compiled("src/item.c"), re.S)}
        title = lambda name: name.replace("_", " ").title()
        print("| Type | " + " | ".join("%d %s" % (i + 1, title(LEADERS[i])) for i in range(8)) + " |\n|" + "---|" * 9)
        for kind in TYPES:
            print("| **%s** | " % title(kind) + " | ".join("<br>".join("%s: %s%s, %d" % (title(name), title(tm), "" if strong else " (not super effective)", prices[tm])
                                                                         for strong, _, name, tm, _ in rows[kind, gym]) for gym in range(8)) + " |")
        print("\nThe advised TMs together (each once):\n\n| Type | " + " | ".join(LEADERS[i].title() for i in range(3)) + " |\n|---|---|---|---|")
        for kind in TYPES:
            print("| %s | " % title(kind) + " | ".join(str(sum(prices[tm] for tm in {p[3] for p in rows[kind, gym]})) for gym in range(3)) + " |")
        return
    for kind in TYPES:
        print("\n" + kind)
        for gym in range(8):
            print("  %-8s" % GYMS[gym], "; ".join("%s%s %s %.2f x%.1f %s" % ("" if strong else "~", name, tm, score, min(adds, 9), place(name, kind, gym)) for strong, score, name, tm, adds in rows[kind, gym]))


if __name__ == "__main__":
    main()
