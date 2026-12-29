"""Apply one tuning round to the gyms: python3 agents/sim/gym_round.py ROUND.py [--owner-yes]

It writes only with --owner-yes, after the owner's yes (agents/sim/owner_yes.py). It is from before the 27 bands: the
method in use is agents/sim/calibration/.

ROUND.py defines TEAMS and SETS (either may be empty):
  TEAMS = {"ROXANNE_1": ("Potion", [("Geodude", 12, "Tackle/Rock Throw"), ("Vulpix @ Heat Rock", 26, "Ember", "Drought")]),
           "SIDNEY_1": (None, [("Absol @ Absolite", 50, "Night Slash", None, "EVs: 252 Atk / 252 Spe; Nature: Jolly")]),
           "ROXANNE_SWAPS": (None, [...up to three pairs...])}
  SETS = {"ROXANNE": ("FIGHTING STEEL", "FLYING", "WATER")}   # the types that face the 1st, 2nd and 3rd pair
X_1 replaces the boss's own team (and its items), X_SWAPS the pairs listed after it in trainers.party; SETS
rewrites the boss's row of sMonotypeBosses in app/src/monotype/data/bosses.h. IVs are uniform per boss (31 unless the gym table
below or the round's own IVS = {"MATT": 20} says otherwise). Any trainer can be rewritten this way; only
those with a row in sMonotypeBosses can have pairs. Rebuild afterwards, and run agents/sim/check_sets.py.
"""
import importlib.util
import re
import sys

import owner_yes

yes = owner_yes.given()
IVS = dict(ROXANNE=10, BRAWLY=12, WATTSON=15, FLANNERY=18, NORMAN=20, WINONA=25, TATE_AND_LIZA=25, JUAN=28)
spec = importlib.util.spec_from_file_location("round", sys.argv[1])
round_file = importlib.util.module_from_spec(spec)
spec.loader.exec_module(round_file)

path = "app/src/data/trainers.party"
text = open(path).read()
for name, (items, mons) in getattr(round_file, "TEAMS", {}).items():
    boss, part = name.rsplit("_", 1)
    match = re.search(r"(=== TRAINER_%s(?:_1)? ===\n)(.*?)(?=\n=== |\Z)" % boss, text, re.S)
    blocks = match.group(2).strip().split("\n\n")
    header = blocks[0].split("\n")
    size = int(next((line for line in header if line.startswith("Party Size:")), f": {len(blocks) - 1}").split(": ")[1])
    team, swaps = blocks[1:1 + size], blocks[1 + size:]
    iv = {**IVS, **getattr(round_file, "IVS", {})}.get(boss, 31)
    fresh = []
    for mon in mons:
        lines = [mon[0]] + ([f"Ability: {mon[3]}"] if len(mon) > 3 and mon[3] else []) + [f"Level: {mon[1]}",
                 "IVs: " + " / ".join(f"{iv} {stat}" for stat in ("HP", "Atk", "Def", "SpA", "SpD", "Spe"))]
        lines += mon[4].split("; ") if len(mon) > 4 else []  # "EVs: 252 Atk / 252 Spe; Nature: Jolly"
        fresh.append("\n".join(lines + ["- " + move for move in mon[2].split("/")]))
    if part == "SWAPS":
        swaps = fresh
    else:
        team = fresh
        header = [line for line in header if not line.startswith("Items:")]
        if items:
            header.insert(next(i for i, line in enumerate(header) if line.startswith("Double Battle")), "Items: " + items)
    header = [line for line in header if not line.startswith("Party Size:")]
    if swaps:  # without spare pairs the size is the team's, and the game must not treat it as a pool
        header.append(f"Party Size: {len(team)}")
    text = text[:match.start()] + match.group(1) + "\n\n".join(["\n".join(header)] + team + swaps) + "\n" + text[match.end():]
owner_yes.save(path, text, yes)
if not yes:
    for name, (items, mons) in getattr(round_file, "TEAMS", {}).items():
        print(f"  {name}: {', '.join(f'{mon[0]} Lv{mon[1]}' for mon in mons)}" + (f" (Items: {items})" if items else ""))

path = "app/src/monotype/data/bosses.h"
text = open(path).read()
for boss, sets in getattr(round_file, "SETS", {}).items():
    row = "{" + ", ".join(" | ".join(f"T({t})" for t in group.split()) if group else "0" for group in sets) + "}"
    # A row is {TRAINER_X_1, its rematch id, {the pairs' types}, the level-up types if any}: only the pairs change.
    text, count = re.subn(r"(\{TRAINER_%s(?:_1)?, TRAINER_\w+, )\{[^{}]*\}" % boss, lambda m: m.group(1) + row, text)
    assert count == 1, boss
owner_yes.save(path, text, yes)
if not yes:
    for boss, sets in getattr(round_file, "SETS", {}).items():
        print(f"  {boss}: pair types {' / '.join(group or 'none' for group in sets)}")
owner_yes.done(yes)
