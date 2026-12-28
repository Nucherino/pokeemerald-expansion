"""Compare sim results with the balance bands (docs/DESIGN.md): python3 agents/sim/bands.py CSV [CSV...]

Later files replace earlier ones for the type x boss cells they hold, so a check run of two gyms can be read
on top of the last full run; the CSVs of several machines (one type each) are read by naming them all.
The advice column (sim.py --advice) is never mixed: a table for each way the Gyms were fought, and the other
bosses ("-", and CSVs from before the column) in each of them. Win rates are for sampled teams 1 below to 1 above the ace's level (user, Dec 16:
the bands are read at level; until then they were read 3 to 1 levels below, with targets 5 points lower).
After each rate: + your type counters the gym's, - the gym's counters yours, ! outside the hard limits.
"""
import csv
import sys
from collections import defaultdict

LOW, HIGH = 25, 90  # the bands' hard limits for one type against one boss
BANDS = {"+": (75, 90), " ": (60, 75), "-": (35, 50)}  # counters the boss, neutral, countered by it
OFFSETS = (-1, 0, 1)  # the levels from the ace that are read
# The all-type average drifts from 75% at the first gym to 60% at the Champion (user, Dec 16).
GYMS = {"ROXANNE_1": ("ROCK", 75), "BRAWLY_1": ("FIGHTING", 72), "WATTSON_1": ("ELECTRIC", 70),
        "FLANNERY_1": ("FIRE", 67), "NORMAN_1": ("NORMAL", 65), "WINONA_1": ("FLYING", 63),
        "TATE_AND_LIZA_1": ("PSYCHIC", 61), "JUAN_1": ("WATER", 59),
        # The rival always has the type that beats yours and Wally has your own: no matchup classes there.
        # The rival, Wally and the villains are kept as they are (user, Dec 16): their targets are what round 2
        # read at level, and their cells are not held to the hard limits. KEPT lists them.
        "BRENDAN_ROUTE_103_MUDKIP": (None, 98), "BRENDAN_RUSTBORO_MUDKIP": (None, 90), "BRENDAN_ROUTE_110_MUDKIP": (None, 77),
        "WALLY_MAUVILLE": (None, 87), "BRENDAN_ROUTE_119_MUDKIP": (None, 79), "BRENDAN_LILYCOVE_MUDKIP": (None, 76),
        "WALLY_VR_1": (None, 64), "BRENDAN_EVER_GRANDE": (None, 65),
        "TABITHA_MT_CHIMNEY": (None, 95), "MAXIE_MT_CHIMNEY": (None, 89), "SHELLY_WEATHER_INSTITUTE": (None, 95), "MATT": (None, 88),
        "TABITHA_MAGMA_HIDEOUT": (None, 84), "MAXIE_MAGMA_HIDEOUT": (None, 82), "SHELLY_SEAFLOOR_CAVERN": (None, 82), "ARCHIE": (None, 83),
        "SIDNEY": ("DARK", 62), "PHOEBE": ("GHOST", 62), "GLACIA": ("ICE", 62), "DRAKE": ("DRAGON", 62), "WALLACE": ("WATER", 60)}
KEPT = {boss for boss, (gym_type, _) in GYMS.items() if gym_type is None}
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


cells = {}  # (advice, boss, type) -> [won, fought]
for path in sys.argv[1:]:
    fresh = defaultdict(lambda: [0, 0])
    for row in csv.DictReader(open(path, newline="")):
        if (row["phase"] == "sample" and int(row["level_offset"]) in OFFSETS and row.get("skill", "average") == "average"
                and row["outcome"] in ("won", "lost", "drew")):  # the bands are for an average player
            key = row.get("advice") or "-", row["boss"], row["type"]
            fresh[key][0] += row["outcome"] == "won"
            fresh[key][1] += 1
    cells.update(fresh)


def report(cells: dict) -> None:
    """The table of (boss, type) -> [won, fought] against the targets and bands."""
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
            outside = boss not in KEPT and not FLOORS.get(boss, LOW) <= rates[t] <= HIGH
            bad += outside
            marks.append(f"{rates[t]:>3}{kind}{'!' if outside else ' '}")
        average = round(sum(rates.values()) / len(rates))
        print(f"{boss.replace('BRENDAN_', 'RIVAL_')[:9]:9} {average:>3} {target:>5} {min(cells[boss, t][1] for t in rates):>3}  {' '.join(marks)}")
    print(f"{bad} Gym and League cells outside {LOW}-{HIGH}% (the League: {FLOORS['SIDNEY']}-{HIGH}%)")
    for kind, name in (("+", "counters the gym"), (" ", "neutral"), ("-", "countered")):
        rates = by_class[kind]
        if rates:
            low, high = BANDS[kind]
            inside = sum(low <= r <= high for r in rates)
            print(f"{name:17} average {round(sum(rates) / len(rates))}% (band {low}-{high}), {inside}/{len(rates)} cells in band")


ways = sorted({advice for advice, _, _ in cells} - {"-"}, key=lambda a: (not a.startswith("on"), a))
for way in ways or ["-"]:
    if ways:
        print(f"\n== the Gyms with advice {way} ==")
    report({(boss, t): counts for (advice, boss, t), counts in cells.items() if advice in (way, "-")})
