"""Set the rival's, Wally's and the League's level shifts from sim results: python3 agents/sim/rival_shift.py CSV [CSV...]

It writes only with --owner-yes, after the owner's yes (agents/sim/owner_yes.py). It is from before the 27 bands: the
method in use is agents/sim/calibration/.

The CSVs must come from the shifts now in the source (app/src/monotype/data/rivals.h, and data/bosses.h for the League),
so run it once per sim. For every type x fight further from its target than the fight's tolerance, the shift moves
by (win rate - target) / points-per-level, a few levels a round at most, and the tables are rewritten. One rule for all
18 types, like the gyms' swap pairs. Every round is remembered in agents/results/shift_history.csv, so a cell
stops beside an evolution-level cliff instead of bouncing across it. Rebuild and sim again afterwards.
"""
import csv
import io
import os
import re
import sys
from collections import defaultdict

import owner_yes

yes = owner_yes.given()
SOURCES = {"RIVAL": "app/src/monotype/data/rivals.h", "WALLY": "app/src/monotype/data/rivals.h",
           "LEAGUE": "app/src/monotype/data/bosses.h"}
# Fight -> (table, row, target win rate, win-rate points one level is worth, how far under and over the target a
# cell may sit). Route 103 is a lesson: never shifted. A cell inside target +- 15 is left alone: at n = 30 one
# standard error is 9, so a tighter band chases noise (round 3 would have moved 63 cells; only 8 were outside 25-90%).
FIGHTS = {
    "BRENDAN_RUSTBORO_MUDKIP": ("RIVAL", 1, 62, 9, 15, 15), "BRENDAN_ROUTE_110_MUDKIP": ("RIVAL", 2, 40, 9, 10, 15),
    "BRENDAN_ROUTE_119_MUDKIP": ("RIVAL", 3, 40, 8, 10, 15), "BRENDAN_LILYCOVE_MUDKIP": ("RIVAL", 4, 40, 8, 10, 15),
    "BRENDAN_EVER_GRANDE": ("RIVAL", 5, 40, 7, 10, 15),  # user, 2026-12-14: the rival may go down to 30%, so 40 with a 30 floor "WALLY_MAUVILLE": ("WALLY", 0, 70, 9, 15, 15), "WALLY_VR_1": ("WALLY", 1, 55, 7, 15, 15),
    # The League is fought in a row, and the user set its floor at 40% (2026-12-13: the sim's player has no healing
    # items and never switches, so 50% was too soft for a person). Dec 16: read at level (OFFSETS), targets 62% and
    # 60% for Wallace; a cell moves under 52% or over 72%.
    "SIDNEY": ("LEAGUE", 0, 62, 7, 10, 10), "PHOEBE": ("LEAGUE", 1, 62, 7, 10, 10), "GLACIA": ("LEAGUE", 2, 62, 7, 10, 10),
    "DRAKE": ("LEAGUE", 3, 62, 7, 10, 10), "WALLACE": ("LEAGUE", 4, 60, 7, 10, 10),
}
ROWS = {"RIVAL": 6, "WALLY": 2, "LEAGUE": 7}  # the League's last two rows are the weather caves (agents/sim/floor.py moves them)
# A rival more than 4 levels ahead reads as unfair, however the sim scores it. And no boss is more than 4 behind
# (user, Dec 19; -8 until then): a cell that needs more gets a third swap Pokémon (sMonotypeSwaps in app/src/monotype/data/bosses.h).
LOWEST, HIGHEST = -4, 4
# The rival's and Wally's targets above are for the old read, 3 to 1 levels under; the user kept them as they are
# on Dec 16, so only the League is shifted now (their rows are skipped). Set new targets before shifting them again.
OFFSETS = (-1, 0, 1)  # the levels from the ace that are read, as in agents/sim/bands.py; average players only
HISTORY = "agents/results/shift_history_at_level.csv"  # fight, type, shift, win rate of every round so far (read at level)
# Levels a cell may move in one round. For the built teams an evolution level is a cliff (Fairy at Rustboro: 80% at
# +0, 20% at +2); the League's species are fixed, so it can move faster.
STEPS = {"RIVAL": 2, "WALLY": 2, "LEAGUE": 4}

texts = {path: open(path).read() for path in set(SOURCES.values())}
types = re.findall(r"^\s+TYPE_(\w+) = \d+,", open("app/include/constants/pokemon.h").read(), re.M)
shifts = {table: [defaultdict(int) for _ in range(rows)] for table, rows in ROWS.items()}
for table in ROWS:
    block = re.search(rf"// {table} SHIFTS BEGIN\n(.*?)\s*// {table} SHIFTS END", texts[SOURCES[table]], re.S).group(1)
    for row, line in enumerate(block.splitlines()):
        shifts[table][row].update({t: int(v) for t, v in re.findall(r"\[TYPE_(\w+)\] = (-?\d+)", line)})

seen = defaultdict(dict)
if os.path.exists(HISTORY):
    for boss, type_name, shift, rate in csv.reader(open(HISTORY, newline="")):
        seen[boss, type_name][int(shift)] = float(rate)
results = defaultdict(lambda: [0, 0])
for path in sys.argv[1:]:
    for row in csv.DictReader(open(path, newline="")):
        if (row["boss"] in FIGHTS and FIGHTS[row["boss"]][0] == "LEAGUE" and row["phase"] == "sample" and row["outcome"] in ("won", "lost", "drew")
                and int(row["level_offset"]) in OFFSETS and row.get("skill", "average") == "average"):
            results[row["boss"], row["type"]][0] += row["outcome"] == "won"
            results[row["boss"], row["type"]][1] += 1
for (boss, type_name), (wins, total) in sorted(results.items()):
    table, row, target, slope, under, over = FIGHTS[boss]
    rate = 100 * wins / total
    old = shifts[table][row][type_name]
    seen[boss, type_name][old] = rate
    if rate < target - under or rate > target + over:
        step = max(-STEPS[table], min(STEPS[table], round((rate - target) / slope)))
        new, direction = old, 1 if step > 0 else -1
        for _ in range(abs(step)):  # one level at a time, up to a level an earlier round put on the other side
            past = seen[boss, type_name].get(new + direction)
            if not LOWEST <= new + direction <= HIGHEST:
                break
            if past is not None and (past - target) * (rate - target) < 0:
                # A cliff lies between the two. Cross it if that side is inside the band, or is the nearer miss
                # (of two equal misses, the one the player wins more).
                # A miss is measured from the band, and counts double below it: a fight the player
                # almost never wins is worse than one that is too easy.
                miss = lambda r: max(2 * (target - under - r), r - target - over, 0)
                nearer = (miss(past), -past) < (miss(rate), -rate)
                if target - under <= past <= target + over or (new == old and nearer):
                    new += direction
                break
            new += direction
        shifts[table][row][type_name] = new
        print(f"{boss:26} {type_name:9} {rate:3.0f}% (target {target})  shift {old:+d} -> {shifts[table][row][type_name]:+d}")

for table, rows in shifts.items():
    lines = ["    {" + (", ".join(f"[TYPE_{t}] = {v}" for t in types if (v := row.get(t, 0))) or "0") + "}," for row in rows]
    texts[SOURCES[table]] = re.sub(rf"(// {table} SHIFTS BEGIN\n).*?\s*(// {table} SHIFTS END)",
                                   lambda m: m[1] + "\n".join(lines) + "\n    " + m[2], texts[SOURCES[table]], flags=re.S)
for path, text in texts.items():
    owner_yes.save(path, text, yes)
history = io.StringIO()
csv.writer(history).writerows((*cell, shift, f"{rate:.0f}") for cell, rounds in seen.items() for shift, rate in rounds.items())
owner_yes.save(HISTORY, history.getvalue(), yes, newline="")
owner_yes.done(yes)
