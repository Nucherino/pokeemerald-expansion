#!/usr/bin/env python3
"""Monotype: the TM the mentor hands over after a lost Gym fight (loss.c; until TXT-032 before each Gym). One per type and
Gym, picked by rule, the same rule for every type: a damaging TM move that is not weak against the Gym's type,
between the floor and the cap for that Gym (power grows with the Badges), at least 85% accurate, scored by
power x effectiveness against the Gym's type x 1.5 if it is the player's own type x the square root of the
share of the type's Pokémon caught so far (starters, early catches, each Badge's pair) that can learn it. A move
under a quarter of them is out (a sixth, then any, if nothing is left). No TM twice for a type, and none the mentor already gives before the rival fights.
Each Gym also gets four spares (power 40 up to the cap), each the TM that most of the Pokémon still without one can
learn: the game hands over the first of the five that someone in the party can learn and that is not in the Bag yet (agents, Dec 18: a team that could not learn the one TM).
A spare may repeat another Gym's TM.
Steven's thanks for the letter (user, Dec 24: Smart Strike was of no use to most types) come from the same table: three
TMs of the player's own type that the mentor's scenes don't bring, power 50 to 80 (to 90 if none is left, a status move if
none at all), the best by power x square root of the share of the team so far that can learn it, a later Gym's pick last.
Writes src/monotype/data/gym_tms.h and prints the table. Run from the repo root:
    python3 app/dev_scripts/monotype_gym_tms.py"""
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))  # paths are from app/
import glob, re

TYPES = ["NORMAL", "FIGHTING", "FLYING", "POISON", "GROUND", "ROCK", "BUG", "GHOST", "STEEL", "FIRE", "WATER",
         "GRASS", "ELECTRIC", "PSYCHIC", "ICE", "DRAGON", "DARK", "FAIRY"]
GYMS = ["ROCK", "FIGHTING", "ELECTRIC", "FIRE", "NORMAL", "FLYING", "PSYCHIC", "WATER"]
CAPS = [60, 70, 75, 80, 90, 90, 95, 120]
FLOORS = [40, 50, 55, 60, 65, 70, 75, 80]
STRONG = {"NORMAL": [], "FIGHTING": ["NORMAL", "ROCK", "STEEL", "ICE", "DARK"], "FLYING": ["FIGHTING", "BUG", "GRASS"],
          "POISON": ["GRASS", "FAIRY"], "GROUND": ["POISON", "ROCK", "STEEL", "FIRE", "ELECTRIC"],
          "ROCK": ["FLYING", "BUG", "FIRE", "ICE"], "BUG": ["GRASS", "PSYCHIC", "DARK"], "GHOST": ["GHOST", "PSYCHIC"],
          "STEEL": ["ROCK", "ICE", "FAIRY"], "FIRE": ["BUG", "STEEL", "GRASS", "ICE"], "WATER": ["GROUND", "ROCK", "FIRE"],
          "GRASS": ["GROUND", "ROCK", "WATER"], "ELECTRIC": ["FLYING", "WATER"], "PSYCHIC": ["FIGHTING", "POISON"],
          "ICE": ["FLYING", "GROUND", "GRASS", "DRAGON"], "DRAGON": ["DRAGON"], "DARK": ["GHOST", "PSYCHIC"],
          "FAIRY": ["FIGHTING", "DRAGON", "DARK"]}
WEAK = {"NORMAL": ["ROCK", "STEEL", "GHOST"], "FIGHTING": ["FLYING", "POISON", "BUG", "PSYCHIC", "FAIRY", "GHOST"],
        "FLYING": ["ROCK", "STEEL", "ELECTRIC"], "POISON": ["POISON", "GROUND", "ROCK", "GHOST", "STEEL"],
        "GROUND": ["BUG", "GRASS", "FLYING"], "ROCK": ["FIGHTING", "GROUND", "STEEL"],
        "BUG": ["FIGHTING", "FLYING", "POISON", "GHOST", "STEEL", "FIRE", "FAIRY"], "GHOST": ["DARK", "NORMAL"],
        "STEEL": ["STEEL", "FIRE", "WATER", "ELECTRIC"], "FIRE": ["ROCK", "FIRE", "WATER", "DRAGON"],
        "WATER": ["WATER", "GRASS", "DRAGON"], "GRASS": ["FLYING", "POISON", "BUG", "STEEL", "FIRE", "GRASS", "DRAGON"],
        "ELECTRIC": ["GRASS", "ELECTRIC", "DRAGON", "GROUND"], "PSYCHIC": ["STEEL", "PSYCHIC", "DARK"],
        "ICE": ["STEEL", "FIRE", "WATER", "ICE"], "DRAGON": ["STEEL", "FAIRY"], "DARK": ["FIGHTING", "DARK", "FAIRY"],
        "FAIRY": ["POISON", "STEEL", "FIRE"]}
AWKWARD = {"SOLAR_BEAM", "HYPER_BEAM", "GIGA_IMPACT", "FLING", "NATURAL_GIFT", "SKY_ATTACK", "FOCUS_PUNCH", "DREAM_EATER", "SELF_DESTRUCT", "EXPLOSION", "FALSE_SWIPE"}


# The early wild kinds added on Dec 26 (BAL-015): the Badges from which the picks below count each one, None: never. Their
# place in the tables would change the TMs of Fire, Dragon and Fairy (Fire would lose Metal Claw against Roxanne), and the
# owner has not said yes to that. Druddigon, Sentret and Vanillite count from where they were wild before. So does Snover,
# which changed places with Vanillite: from the start, not from the first Badge (STILL). Empty both after a yes.
NOT_YET = {"DRUDDIGON": 1, "SENTRET": 1, "VANILLITE": 1, "SWABLU": None, "NUMEL": None, "TORKOAL": None}
STILL = {"ICE": ["SNOVER"]}


def number(text):
    m = re.search(r"\?\s*(\d+)", text) or re.search(r"(\d+)", text)
    return int(m.group(1)) if m else 0


def main():
    tms = re.findall(r"F\((\w+)\)", open("include/constants/tms_hms.h").read().split("FOREACH_HM")[0])
    moves = {}
    for name, body in re.findall(r"\[MOVE_(\w+)\] =\s*\{(.*?)\n    \},", open("src/data/moves_info.h").read(), re.S):
        get = lambda field: (re.search(r"\.%s = ([^\n]*)" % field, body) or [None, ""])[1]
        moves[name] = (number(get("power")), get("type").strip(" ,").replace("TYPE_", ""), number(get("accuracy")) or 100, "STATUS" in get("category"))
    learnsets = {name: set(re.findall(r"MOVE_(\w+)", body)) for name, body in
                 re.findall(r"static const u16 (\w+)\[\] = \{(.*?)\};", open("src/data/pokemon/teachable_learnsets.h").read(), re.S)}
    teach = {}
    for path in glob.glob("src/data/pokemon/species_info/*.h"):
        for species, body in re.findall(r"\[SPECIES_(\w+)\]\s*=\s*\{(.*?)(?=\n    \[SPECIES_|\Z)", open(path).read(), re.S):
            m = re.search(r"\.teachableLearnset = (\w+)", body)
            if m:
                teach[species] = learnsets.get(m.group(1), set())
    source = "".join(open(f"src/monotype/data/{name}.h").read() for name in ("starters", "wild_lists"))

    def table(name):
        body = re.search(r"%s\[.*?=\n\{\n(.*?)\n\};" % name, source, re.S).group(1)
        rows = re.split(r"\n    \[TYPE_(\w+)\]\s*=", "\n" + body)
        return {rows[i]: rows[i + 1] for i in range(1, len(rows), 2)}
    starters, early, segments = table("gMonotypeStarters"), table("gMonotypeEarlyWildMons"), table("gMonotypeSegmentMons")
    gifts = {t: re.findall(r"ITEM_TM_(\w+)", row) for t, row in
             re.findall(r"\[TYPE_(\w+)\] = MENTOR\((.*?)\),\n", open("src/monotype/mentor.c").read(), re.S)}
    out, report, bare, steven = [], [], {}, {}
    for t in TYPES:
        base = re.findall(r"SPECIES_(\w+)", starters[t] + early[t])
        waiting = [s for s in base if s in NOT_YET]
        base = [s for s in base if s not in NOT_YET] + STILL.get(t, [])
        rows = [re.findall(r"SPECIES_(\w+)", row) for row in re.findall(r"\n        \{(.*)\},", segments[t])]
        rows = [[s for s in row if s not in STILL.get(t, [])] for row in rows]
        assert len(rows) == 8, (t, len(rows))
        for s in waiting:
            if NOT_YET[s]:
                rows[NOT_YET[s] - 1].append(s)
        used, picks = set(gifts[t]), []
        for g, gym in enumerate(GYMS):
            pool = [s for s in base + sum(rows[:g], []) if s in teach]
            best = None
            # A TM that is super effective against the Gym comes first, if a sixth of the team so far can learn it (user, Dec 24).
            for least, strong in ((1 / 4, True), (1 / 6, True), (1 / 4, False), (1 / 6, False), (0.01, False)):
                for tm in tms if best is None else ():
                    power, mtype, accuracy, status = moves[tm]
                    if status or not FLOORS[g] <= power <= CAPS[g] or accuracy < 85 or tm in used or tm in AWKWARD or gym in WEAK.get(mtype, []) or (strong and gym not in STRONG[mtype]):
                        continue
                    share = sum(tm in teach[s] for s in pool) / len(pool)
                    if share < least:
                        continue
                    score = power * (2 if gym in STRONG[mtype] else 1) * (1.5 if mtype == t else 1) * share ** 0.5
                    if best is None or score > best[0]:
                        best = (score, tm, share, power, mtype)
            assert best, (t, gym)
            used.add(best[1])
            spares, left = [], [s for s in pool if best[1] not in teach[s]]
            for _ in range(4):  # each spare: a super effective one if anybody can learn it, the TM most of those still without one can learn, then the stronger
                rated = []
                for tm in tms:
                    power, mtype, accuracy, status = moves[tm]
                    if status or not 40 <= power <= CAPS[g] or accuracy < 85 or tm in used or tm in spares or tm in AWKWARD or gym in WEAK.get(mtype, []):
                        continue
                    rated.append((gym in STRONG[mtype] and any(tm in teach[s] for s in left or pool), sum(tm in teach[s] for s in left or pool), power * (2 if gym in STRONG[mtype] else 1) * (1.5 if mtype == t else 1), tm))
                spares.append(max(rated)[3])
                left = [s for s in left if spares[-1] not in teach[s]]
            bare[t] = bare.get(t, []) + ["%s/%s" % (GYMS[g][:3], s) for s in left]
            assert len(spares) == 4, (t, gym)
            picks.append(best + (spares,))
        pool = [s for s in base + sum(rows[:2], []) if s in teach]
        # Not what the mentor's scenes bring. A later Gym's pick may be brought forward: that Gym then hands over a spare.
        gone = set(gifts[t]) | {p[1] for p in picks[:2]}
        power = lambda tm: moves[tm][0]
        for cap in (80, 90):  # over 80 only if nothing else is left
            own = [tm for tm in tms if moves[tm][1] == t and not moves[tm][3] and 50 <= power(tm) <= cap and moves[tm][2] >= 85 and tm not in AWKWARD and tm not in gone]
            if own:
                break
        own = own or [tm for tm in tms if moves[tm][1] == t and moves[tm][3]]  # Electric: Thunder Wave
        steven[t] = sorted(own, key=lambda tm: (tm in used, -power(tm) * (sum(tm in teach[s] for s in pool) / len(pool)) ** 0.5))[:3]
        assert steven[t], t
        out.append("    [TYPE_%s] = {%s}," % (t, ", ".join("{%s}" % ", ".join("ITEM_TM_" + tm for tm in [p[1]] + p[5]) for p in picks)))
        report.append("%-9s" % t + "  ".join("%s %d %s%s %d%% (%s)" % (p[1].title().replace("_", " "), p[3], p[4][:3].title(), "*" if GYMS[i] in STRONG[p[4]] else "", p[2] * 100, ", ".join(x.title().replace("_", " ") for x in p[5]))
                                              for i, p in enumerate(picks)))
    with open("src/monotype/data/gym_tms.h", "w") as f:
        f.write("// Generated by dev_scripts/monotype_gym_tms.py: the mentor's TM after a lost Gym fight, by the player's type.\n"
                "static const u16 sGymTms[NUMBER_OF_MON_TYPES][NUM_BADGES][MONOTYPE_TM_CHOICES] =\n{\n" + "\n".join(out) + "\n};\n\n"
                "// Steven's TM for the letter: one of the player's own type.\nstatic const u16 sStevenTms[NUMBER_OF_MON_TYPES][MONOTYPE_TM_CHOICES] =\n{\n" +
                "".join("    [TYPE_%s] = {%s},\n" % (t, ", ".join("ITEM_TM_" + tm for tm in (picks * 5)[:5])) for t, picks in steven.items()) + "};\n")
    print("type     " + "  |  ".join(GYMS) + "   (move, power, type, * super effective, share that learns it)")
    print("\n".join(report))
    print("Steven:", "; ".join("%s %s" % (t, ", ".join("%s %d" % (x.title().replace("_", " "), moves[x][0]) for x in picks)) for t, picks in steven.items()))
    print("Can learn none of a Gym's five:", "; ".join("%s %s" % (t, " ".join(sorted(set(v)))) for t, v in bare.items() if v) or "nobody")


if __name__ == "__main__":
    main()
