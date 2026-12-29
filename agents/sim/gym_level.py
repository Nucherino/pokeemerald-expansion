"""Move each Gym's whole team (its own Pokémon and its swap pairs) a level or two toward its target win rate:
python3 agents/sim/gym_level.py CSV [CSV...] [--owner-yes]   (user, Dec 16: "Raise team, pin player")
It writes only with --owner-yes, after the owner's yes (agents/sim/owner_yes.py). It is from before the 27 bands: the
method in use is agents/sim/calibration/.

Reads the all-type average at level as agents/sim/bands.py does (later files replace earlier cells). A Gym more than
10 points from its target moves by (win rate - target) / 7 levels, 2 a round at most, and stays within 4 levels over
and 3 under the level the sim pins the player at (sLeagueLevels in app/src/monotype/sim.c: where players arrive), so
the sim's player does not move with it. Run it once per sim; rebuild and sim again afterwards.
A Gym that a level moves past its target both ways (Tate and Liza, Dec 17: 53% at 43, 68% at 42) takes half steps
once it turns back: every other Pokémon moves. The last moves are kept in agents/results/gym_level.json.
"""
import json
import csv
import re
import sys
from collections import defaultdict

import owner_yes

yes = owner_yes.given()
TARGETS = {"ROXANNE_1": 75, "BRAWLY_1": 72, "WATTSON_1": 70, "FLANNERY_1": 67, "NORMAN_1": 65, "WINONA_1": 63,
           "TATE_AND_LIZA_1": 61, "JUAN_1": 59}  # as in agents/sim/bands.py
TOLERANCE, PER_LEVEL, STEP, OVER, UNDER = 10, 7, 2, 4, 3  # user, Dec 17: within 10 of the target is good

LAST = "agents/results/gym_level.json"
try:
    last = json.load(open(LAST))
except FileNotFoundError:
    last = {}
cells = {}
for path in sys.argv[1:]:
    fresh = defaultdict(lambda: [0, 0])
    for row in csv.DictReader(open(path, newline="")):
        if (row["boss"] in TARGETS and row["phase"] == "sample" and int(row["level_offset"]) in (-1, 0, 1)
                and row.get("advice", "-") in ("-", "on")  # tuned for a player who takes the mentor's advice
                and row.get("skill", "average") == "average" and row["outcome"] in ("won", "lost", "drew")):
            fresh[row["boss"], row["type"]][0] += row["outcome"] == "won"
            fresh[row["boss"], row["type"]][1] += 1
    cells.update(fresh)

party_path, sim_path = "app/src/data/trainers.party", "app/src/monotype/sim.c"
party, pins = open(party_path).read(), dict(re.findall(r"\{TRAINER_(\w+), (\d+)\}", open(sim_path).read()))
for boss, target in TARGETS.items():
    rates = [100 * won / fought for (b, _), (won, fought) in cells.items() if b == boss and fought]
    if not rates:
        continue
    rate = sum(rates) / len(rates)
    block = re.search(r"=== TRAINER_%s ===\n.*?(?=\n=== |\Z)" % boss, party, re.S)
    size = int(re.search(r"Party Size: (\d+)", block.group(0)).group(1))
    ace = max(int(level) for level in re.findall(r"^Level: (\d+)", "\n\n".join(block.group(0).split("\n\n")[1:size + 1]), re.M))
    pin = int(pins[boss])  # a Gym without a pin would take the sim's player along with it
    move = 0
    if abs(rate - target) > TOLERANCE:
        move = max(-STEP, min(STEP, round((rate - target) / PER_LEVEL) or (1 if rate > target else -1)))
        move = max(pin - UNDER, min(pin + OVER, ace + move)) - ace
    half = abs(move) == 1 and last.get(boss, 0) * move < 0  # turned back after a level: a whole one overshoots
    print(f"{boss:16} {rate:3.0f}% (target {target}): ace {ace}" + (f" -> {ace + move}" if move else " kept")
          + (" (every other Pokémon)" if half else "") + (" (at its limit)" if abs(rate - target) > TOLERANCE and not move else ""))
    last[boss] = move
    if move:
        # shortcut: a half step moves the 2nd, 4th... Pokémon of the block (team, then pairs), not chosen ones; fine at +-1
        parts = block.group(0).split("\n\n")
        parts = [parts[0]] + [re.sub(r"^Level: (\d+)", lambda m: f"Level: {int(m.group(1)) + move}", part, flags=re.M)
                              if not half or i % 2 else part for i, part in enumerate(parts[1:])]
        party = party[:block.start()] + "\n\n".join(parts) + party[block.end():]
owner_yes.save(party_path, party, yes)
owner_yes.save(LAST, json.dumps(last), yes)
owner_yes.done(yes)
