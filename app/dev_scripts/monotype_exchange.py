#!/usr/bin/env python3
"""Monotype: what the exchange aides offer (user, Dec 23): every line of the player's type, legendaries excepted, each
from the earliest member that has the type (Dragon's first Charmander is Charizard). Writes
src/monotype/data/exchange.h and prints the table. Run it from the repo root after a change to types, evolutions or
the wild tables in src/monotype/data/:
    python3 app/dev_scripts/monotype_exchange.py
The Badge each one opens at:
  - 0, from the start, for one that exists at Lv5;
  - 5, as the wild rares, for starter lines, pseudo-legendaries and the type's own three starters (sooner if the
    line is wild sooner);
  - for one that only has the type evolved, the stretch it is wild in, or else the first whose wild levels reach its
    evolution level; by strength if it evolves without one.
The level is not in the table: Lv5, or the evolution level (GetMonotypeWildMinLevel). test/monotype/exchange.c checks the table."""
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))  # paths are from app/
import collections
import json
import re
import subprocess

SKIP = re.compile(r"_(MEGA|GMAX|TOTEM|ETERNAMAX|STARTER|EGG|PRIMAL|ASH|BATTLE_BOND|ZEN|BUSTED|NOICE|HANGRY|BLADE|SUNNY|RAINY"
                  r"|SNOWY|SUNSHINE|ROAMING|SPIKY_EARED|ANTIQUE|ARTISAN|HERO|SCHOOL|GULPING|GORGING|BLOODMOON|ETERNAL)\b|_MEGA_|^PIKACHU_"
                  r"|^(SPEWPA|VIVILLON)_")  # battle forms, event forms, and the copies of Scatterbug's line
STARTERS = {"BULBASAUR", "CHARMANDER", "SQUIRTLE", "CHIKORITA", "CYNDAQUIL", "TOTODILE", "TREECKO", "TORCHIC", "MUDKIP",
            "TURTWIG", "CHIMCHAR", "PIPLUP", "SNIVY", "TEPIG", "OSHAWOTT", "CHESPIN", "FENNEKIN", "FROAKIE", "ROWLET",
            "LITTEN", "POPPLIO", "GROOKEY", "SCORBUNNY", "SOBBLE", "SPRIGATITO", "FUECOCO", "QUAXLY"}
PSEUDOS = {"DRATINI", "LARVITAR", "BAGON", "BELDUM", "GIBLE", "DEINO", "GOOMY", "JANGMO_O", "DREEPY", "FRIGIBAX"}
FORMS = {"ALOLA": "Alolan", "GALAR": "Galarian", "HISUI": "Hisuian", "PALDEA": "Paldean"}
NAMES = {"ROTOM_HEAT": "Heat Rotom", "ROTOM_WASH": "Wash Rotom", "ROTOM_FROST": "Frost Rotom", "ROTOM_FAN": "Fan Rotom",
         "ROTOM_MOW": "Mow Rotom", "TAUROS_PALDEA_COMBAT": "Combat Tauros", "TAUROS_PALDEA_BLAZE": "Blaze Tauros",
         "TAUROS_PALDEA_AQUA": "Aqua Tauros", "BASCULIN_WHITE_STRIPED": "White Basculin", "ORICORIO_POM_POM": "Pom-Pom Oricorio",
         "ORICORIO_PAU": "Pa'u Oricorio", "ORICORIO_SENSU": "Sensu Oricorio", "ORICORIO_BAILE": "Baile Oricorio"}
OWN_LINES = {"BASCULIN_WHITE_STRIPED"}  # same types as another form, but it evolves
# (type, species) listed although the one before it has the type: Hoenn cannot evolve Cubone into Alolan Marowak (BAL-045)
KEPT = {("FIRE", "MAROWAK_ALOLA")}
CAPS = [13, 18, 23, 29, 30, 34, 41, 45, 59]  # GetTeamWildLevel's, by Badge

# the type tables, and monotype.c for the late finals
source = "".join(open(f"src/monotype/{name}").read() for name in ("data/starters.h", "data/wild_lists.h", "monotype.c"))


def read_species() -> dict:
    """Types, stats and evolutions as the compiler sees them."""
    text = subprocess.run(["arm-none-eabi-cpp", "-iquote", "include", "-Wno-trigraphs", "-DMODERN=1", "-DTESTING=0", "-DEMERALD",
                           "-std=gnu17", "-P", "src/pokemon.c"], check=True, capture_output=True, text=True).stdout
    text = re.sub(r"\(\d+ >= \d+ \? (TYPE_\w+) : TYPE_\w+\)", r"\1", text)  # the modern typing
    parts, dex = re.split(r"\n    \[SPECIES_(\w+)\] =\s*\{", text), {}
    for name, body in zip(parts[1::2], parts[2::2]):
        types = re.search(r"\.types = \{(.*?)\}", body)
        if not types or name in dex:
            continue
        evolutions = re.search(r"\.evolutions = (.*?)(?=\n        \.|\n    \})", body, re.S)
        bst = 0
        for stat in ("HP", "Attack", "Defense", "Speed", "SpAttack", "SpDefense"):
            value = re.search(r"\.base%s = ([^\n]+),\n" % stat, body)
            numbers = [int(n) for n in re.findall(r"\b\d+\b", value.group(1))] if value else [0]
            bst += numbers[0] if len(numbers) == 1 else max(numbers[-2:])  # "(GEN >= n) ? new : old"
        dex[name] = {
            "types": re.findall(r"TYPE_(\w+)", types.group(1)), "bst": bst,
            "nat": re.search(r"\.natDexNum = (\w+)", body).group(1),
            "special": bool(re.search(r"\.is(RestrictedLegendary|SubLegendary|Mythical|UltraBeast|Paradox|MegaEvolution|PrimalReversion"
                                      r"|UltraBurst|Gigantamax|Totem|TeraForm)\w* = (1|TRUE)", body)),
            "evo": re.findall(r"\{ ?(EVO_\w+), ([^,]+), SPECIES_(\w+)", evolutions.group(1)) if evolutions else []}
    return dex


DEX = read_species()
ALIAS = dict(re.findall(r"SPECIES_(\w+)\s*=\s*SPECIES_(\w+)", open("include/constants/species.h").read()))
before = {}
for name, mon in DEX.items():
    for method, param, target in mon["evo"]:
        if method != "EVO_NONE":
            before.setdefault(target, (name, method, param))


def real(name: str) -> str:
    while name not in DEX:
        name = ALIAS[name]
    return name


def root(name: str) -> str:
    seen = set()
    while name in before and name not in seen:
        seen.add(name)
        name = before[name][0]
    return name


def min_level(name: str) -> int:
    level = 1
    while name in before:
        name, method, param = before[name]
        if method == "EVO_LEVEL" and param.isdigit():
            level = max(level, int(param))
    return level


def table(name: str) -> dict:
    body = re.search(r"%s\[.*?=\n\{\n(.*?)\n\};" % name, source, re.S).group(1)
    rows = re.split(r"\n    \[TYPE_(\w+)\]\s*=", "\n" + body)
    return {rows[i]: rows[i + 1] for i in range(1, len(rows), 2)}


def species_in(text: str) -> list:
    return [real(name) for name in re.findall(r"SPECIES_(\w+)", text)]


starters, early, segments = table("gMonotypeStarters"), table("gMonotypeEarlyWildMons"), table("gMonotypeSegmentMons")
late = {(t, real(s)) for t, s in re.findall(r"\{TYPE_(\w+), SPECIES_(\w+)\}", re.search(r"sLateFinals\[\]\[2\] =\n\{.*?\n\};", source, re.S).group(0))}


def wild_stretches(kind: str) -> dict:
    """The stretch each of the type's own picks first appears in."""
    found = {name: 0 for name in species_in(early[kind])}
    for stretch, row in enumerate(re.findall(r"\n        \{(.*)\},", segments[kind]), 1):
        for name in species_in(row):
            found.setdefault(name, stretch)
    return found


def badge(kind: str, name: str, wild: dict) -> int:
    line = min((stretch for pick, stretch in wild.items() if root(pick) == root(name)), default=9)
    rare = root(name) in STARTERS | PSEUDOS or root(name) in {root(s) for s in species_in(starters[kind])}
    level = min_level(name)
    if (kind, name) in late:
        return 8
    if name in wild and name in before:
        return wild[name]
    if level > 5:
        opens = next(i for i, cap in enumerate(CAPS) if cap >= level)
    elif name in before and DEX[name]["bst"] >= 450:  # by a stone, friendship or trade
        opens = 7 if DEX[name]["bst"] >= 500 else 5
    else:
        opens = 0
    return max(opens, min(5, line)) if rare else opens


def label(name: str) -> str:
    """How the list tells a form from the usual one; None for the species' own name."""
    form = next((f for f in FORMS if name.endswith("_" + f)), None)
    if name in NAMES:
        return NAMES[name]
    return f"{FORMS[form]} " + " ".join(w.capitalize() for w in name[: -len(form) - 1].split("_")).replace("Mr Mime", "Mr. Mime").replace("Farfetchd", "Farfetch'd") if form else None


def lines(kind: str) -> list:
    """(badge, species) of every line of the type, soonest first and in the Pokédex's order."""
    wild, seen, found = wild_stretches(kind), set(), []
    for name, mon in DEX.items():
        later = name in before and kind in DEX[before[name][0]]["types"] and (kind, name) not in KEPT
        if mon["special"] or SKIP.search(name) or kind not in mon["types"] or later:
            continue
        key = name if name in OWN_LINES else (mon["nat"], tuple(sorted(set(mon["types"]))))
        if key not in seen:
            seen.add(key)
            found.append((badge(kind, name, wild), name))
    return sorted(found, key=lambda line: line[0])


def main() -> None:
    out = ["// What the exchange aides offer, by type: written by dev_scripts/monotype_exchange.py. {species, Badges, name if a form}",
           "static const struct MonotypeExchangeLine sExchangeLines[] =", "{"]
    starts, total = [], 0
    for kind in table("gMonotypeStarters"):
        found = lines(kind)
        starts.append(f"    [TYPE_{kind}] = {{{total}, {len(found)}}},")
        total += len(found)
        out.append(f"    // {kind}")
        for opens, name in found:
            text = label(name)
            out.append(f"    {{SPECIES_{name}, {opens}" + (f', COMPOUND_STRING("{text}")' if text else "") + "},")
        by_badge = collections.defaultdict(list)
        for opens, name in found:
            by_badge[opens].append((label(name) or name) + (f"({min_level(name)})" if min_level(name) > 5 else ""))
        print(f"\n{kind}: {len(found)}", *(f"  {opens}: {', '.join(names)}" for opens, names in by_badge.items()), sep="\n")
    out += ["};", "", "// {first, count} in the list above", "static const u16 sExchangeRanges[NUMBER_OF_MON_TYPES][2] =", "{", *starts, "};", ""]
    open("src/monotype/data/exchange.h", "w").write("\n".join(out))


if __name__ == "__main__":
    main()
