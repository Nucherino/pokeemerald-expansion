"""Compare sim results with the balance bands (IDEAS.md): python3 playtest/bands.py CSV [CSV...]

Later files replace earlier ones for the type x boss cells they hold, so a check run of two gyms can be read
on top of the last full run. Win rates are for sampled teams 3 to 1 levels below the ace (about ace - 2).
After each rate: + your type counters the gym's, - the gym's counters yours, ! outside the hard limits.
"""
import csv
import sys
from collections import defaultdict

LOW, HIGH = 25, 90  # the bands' hard limits for one type against one boss
BANDS = {"+": (70, 85), " ": (55, 70), "-": (30, 45)}  # counters the boss, neutral, countered by it
# The all-type average drifts from about 70% at the first gym to about 50% at the Champion.
GYMS = {"ROXANNE_1": ("ROCK", 70), "BRAWLY_1": ("FIGHTING", 67), "WATTSON_1": ("ELECTRIC", 65),
        "FLANNERY_1": ("FIRE", 62), "NORMAN_1": ("NORMAL", 60), "WINONA_1": ("FLYING", 58),
        "TATE_AND_LIZA_1": ("PSYCHIC", 56), "JUAN_1": ("WATER", 54),
        # The rival always has the type that beats yours and Wally has your own: no matchup classes there.
        # Route 103 is a friendly lesson, so its target is high; the rest match playtest/rival_shift.py.
        "BRENDAN_ROUTE_103_MUDKIP": (None, 90), "BRENDAN_RUSTBORO_MUDKIP": (None, 62), "BRENDAN_ROUTE_110_MUDKIP": (None, 40),
        "WALLY_MAUVILLE": (None, 70), "BRENDAN_ROUTE_119_MUDKIP": (None, 40), "BRENDAN_LILYCOVE_MUDKIP": (None, 40),
        "WALLY_VR_1": (None, 55), "BRENDAN_EVER_GRANDE": (None, 40),
        **dict.fromkeys(("TABITHA_MT_CHIMNEY", "MAXIE_MT_CHIMNEY", "SHELLY_WEATHER_INSTITUTE", "MATT", "TABITHA_MAGMA_HIDEOUT",
                         "MAXIE_MAGMA_HIDEOUT", "SHELLY_SEAFLOOR_CAVERN", "ARCHIE"), (None, 72)),  # story fights: easier than a gym
        "SIDNEY": ("DARK", 57), "PHOEBE": ("GHOST", 57), "GLACIA": ("ICE", 57), "DRAKE": ("DRAGON", 57), "WALLACE": ("WATER", 55)}
# The Elite Four and the Champion are fought in a row: no type may fall under 40% against any of them (the user's floor).
FLOORS = dict.fromkeys(("SIDNEY", "PHOEBE", "GLACIA", "DRAKE", "WALLACE"), 40)
# Attacker -> (super effective against, resisted by, no effect on).
CHART = {
    "NORMAL": ("", "ROCK STEEL", "GHOST"), "FIGHTING": ("NORMAL ROCK STEEL ICE DARK", "FLYING POISON BUG PSYCHIC FAIRY", "GHOST"),
    "FLYING": ("FIGHTING BUG GRASS", "ROCK STEEL ELECTRIC", ""), "POISON": ("GRASS FAIRY", "POISON GROUND ROCK GHOST", "STEEL"),
    "GROUND": ("POISON ROCK STEEL FIRE ELECTRIC", "BUG GRASS", "FLYING"), "ROCK": ("FLYING BUG FIRE ICE", "FIGHTING GROUND STEEL", ""),
    "BUG": ("GRASS PSYCHIC DARK", "FIGHTING FLYING POISON GHOST STEEL FIRE FAIRY", ""), "GHOST": ("GHOST PSYCHIC", "DARK", "NORMAL"),
    "STEEL": ("ROCK ICE FAIRY", "STEEL FIRE WATER ELECTRIC", ""), "FIRE": ("BUG STEEL GRASS ICE", "ROCK FIRE WATER DRAGON", ""),
    "WATER": ("GROUND ROCK FIRE", "WATER GRASS DRAGON", ""), "GRASS": ("GROUND ROCK WATER", "FLYING POISON BUG STEEL FIRE GRASS DRAGON", ""),
    "ELECTRIC": ("FLYING WATER", "GRASS ELECTRIC DRAGON", "GROUND"), "PSYCHIC": ("FIGHTING POISON", "STEEL PSYCHIC", "DARK"),
    "ICE": ("FLYING GROUND GRASS DRAGON", "STEEL FIRE WATER ICE", ""), "DRAGON": ("DRAGON", "STEEL", "FAIRY"),
    "DARK": ("GHOST PSYCHIC", "FIGHTING DARK FAIRY", ""), "FAIRY": ("FIGHTING DRAGON DARK", "POISON STEEL FIRE", ""),
}


def effect(attacker: str, defender: str) -> float:
    strong, weak, none = (group.split() for group in CHART[attacker])
    return 2 if defender in strong else 0.5 if defender in weak else 0 if defender in none else 1


def matchup(mine: str, gym: str) -> str:
    """+ if my type has the better of the gym's type, - if the worse, else a space."""
    if gym is None:
        return " "
    attack, defence = effect(mine, gym), effect(gym, mine)
    if (attack > 1 and defence <= 1) or (defence < 1 and attack >= 1):
        return "+"
    if (defence > 1 and attack <= 1) or (attack < 1 and defence >= 1):
        return "-"
    return " "


cells = {}
for path in sys.argv[1:]:
    fresh = defaultdict(lambda: [0, 0])
    for row in csv.DictReader(open(path, newline="")):
        if row["phase"] == "sample" and -3 <= int(row["level_offset"]) <= -1 and row["outcome"] in ("won", "lost", "drew"):
            fresh[row["boss"], row["type"]][0] += row["outcome"] == "won"
            fresh[row["boss"], row["type"]][1] += 1
    cells.update(fresh)

types = sorted({t for _, t in cells})
bad = 0
by_class = defaultdict(list)
print("boss      avg target  n  " + "  ".join(f"{t[:4]:>4}" for t in types))
for boss in dict.fromkeys(b for b, _ in cells):
    gym_type, target = GYMS.get(boss, ("NORMAL", 50))
    rates = {t: round(100 * cells[boss, t][0] / cells[boss, t][1]) for t in types if (boss, t) in cells}
    marks = []
    for t in types:
        if t not in rates:
            marks.append("     ")
            continue
        kind = matchup(t, gym_type)
        if gym_type:
            by_class[kind].append(rates[t])
        outside = not FLOORS.get(boss, LOW) <= rates[t] <= HIGH
        bad += outside
        marks.append(f"{rates[t]:>3}{kind}{'!' if outside else ' '}")
    average = round(sum(rates.values()) / len(rates))
    print(f"{boss.replace('BRENDAN_', 'RIVAL_')[:9]:9} {average:>3} {target:>5} {min(cells[boss, t][1] for t in rates):>3}  {' '.join(marks)}")
print(f"{bad} cells outside {LOW}-{HIGH}% (the League: {FLOORS['SIDNEY']}-{HIGH}%)")
for kind, name in (("+", "counters the gym"), (" ", "neutral"), ("-", "countered")):
    rates = by_class[kind]
    if rates:
        low, high = BANDS[kind]
        inside = sum(low <= r <= high for r in rates)
        print(f"{name:17} average {round(sum(rates) / len(rates))}% (band {low}-{high}), {inside}/{len(rates)} cells in band")
