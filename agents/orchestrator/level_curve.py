#!/usr/bin/env python3
"""The level a party reaches, stretch by stretch, from the game's own files: python3 agents/orchestrator/level_curve.py

    (nothing)                the campaign as it is today: the level at each boss of a team of six and of a roster
    --plan FILE              the same with stretches added; one a line, `#` starts a comment:
                             name, after Badge (0-8), trainers, Pokemon each, their level, share that is required (0-1)
                             e.g.  Sky stair, 8, 12, 3, 70, 1.0     (8 is between Juan and the League)
    --need LEVEL             how many more trainers before the League put the party at LEVEL, in the shapes of --shape
    --shape 3x70             Pokemon a trainer x their level; `par` is the member's own level. Given more than once it
                             adds rows; without it 3xpar, 3xpar-10 and 3x62 (the Gym Leaders' rematches)
    --gives WHO --at LEVEL   what WHO gives a member at LEVEL, sent out or not; WHO is a trainer of trainers.party
                             (ROXANNE_1) or made up: 10x3x70 is 10 trainers, 3 Pokemon each, level 70
    --levels FROM TO         the experience from one level to another, for each growth rate

    --share S    the part of the optional trainers that is fought, 0 to 1; if not given 1, and --need shows 0.75 too
    --sent S     the part of the foes a member is sent out against (the rest give it half); one in six if not given
    --roster N   how many Pokemon share the party's six places (the second column)
    --growth G   the growth rate of the members (medium-fast, medium-slow, fast, slow, erratic, fluctuating)
    --boost M    a multiplier on all experience, e.g. 1.2 for friendship of 220 and up
    --yield N    the experience yield of a made-up Pokemon; else the average of today's trainers from level 45 up

It is a model, not a measurement: no wild battles, every member there from the start and fighting all of a stretch, the
party Exp. Share on (the hack sets it at the start), no trading or Lucky Egg. The rival's and Wally's Pokemon are built
in play, so each counts with the average yield of trainers' Pokemon near its level, before the per-type level shifts.

Not counted: Gabby and Ty, Vs. Seeker rematches, the Trick House from its second round on, wild battles, and the bonus for
a Pokemon past its evolution level (--boost can stand in); at share 1 all six villain spots and all eight Gym rematches
count, although the gate asks for 3 and 4.

It reads only, starts nothing and costs nothing.
"""
import argparse
import re
import sys
from bisect import bisect_right
from pathlib import Path

from digest import No

REPO = Path(__file__).resolve().parents[2]
TRAINERS = "app/src/data/trainers.party"
RIVALS = "app/src/monotype/data/rivals.h"
BOSSES = "app/src/monotype/data/bosses.h"
QUESTS = "app/include/constants/monotype_quests.h"
BATTLE = "app/src/battle_script_commands.c"
TABLES = "app/src/data/pokemon/experience_tables.h"
SPECIES = "app/src/data/pokemon/species_info"
GROWTH = ("medium-fast", "medium-slow", "fast", "slow", "erratic", "fluctuating")

# The campaign, in one place: each stretch ends before its boss. `maps` are the beginnings of map names whose trainers
# are fought there (the first stretch that names one takes it; `=` means that map alone), `required` the ids a story step
# or a door asks for (without TRAINER_; the boss is required too and counts at the start of the next stretch). `rival`
# and `wally` are (fight of rivals.h, required). Maps not named here (among them the Trick House from its second round on)
# are not counted.
STRETCHES = (
    dict(boss="ROXANNE_1", maps="Route101 Route102 Route103 Route104 PetalburgWoods RustboroCity",
         required="GRUNT_PETALBURG_WOODS", rival=[(0, True)]),
    dict(boss="BRAWLY_1", maps="Route116 RusturfTunnel GraniteCave Route106 DewfordTown",
         required="GRUNT_RUSTURF_TUNNEL", rival=[(1, False)]),
    dict(boss="WATTSON_1", maps="Route109 SlateportCity =Route110 =Route110_TrickHousePuzzle1 Route117 MauvilleCity",
         required="GRUNT_MUSEUM_1 GRUNT_MUSEUM_2", rival=[(2, True)], wally=[(0, True)]),
    dict(boss="FLANNERY_1", maps="Route111 Route112 Route113 Route114 FieryPath MtChimney JaggedPass LavaridgeTown",
         required="GRUNT_MT_CHIMNEY_1 GRUNT_MT_CHIMNEY_2 GRUNT_JAGGED_PASS TABITHA_MT_CHIMNEY MAXIE_MT_CHIMNEY"),
    dict(boss="NORMAN_1", maps="PetalburgCity", required=""),
    dict(boss="WINONA_1", maps="Route105 Route115 =MeteorFalls_1F_2R Route107 Route108 AbandonedShip Route118 Route119 Route120 FortreeCity",
         required="GRUNT_WEATHER_INST_1 GRUNT_WEATHER_INST_2 GRUNT_WEATHER_INST_3 GRUNT_WEATHER_INST_4 "
                  "GRUNT_WEATHER_INST_5 SHELLY_WEATHER_INSTITUTE", rival=[(3, True)]),
    dict(boss="TATE_AND_LIZA_1", maps="Route121 Route123 MtPyre MagmaHideout AquaHideout LilycoveCity Route124 Route125 MossdeepCity_Gym",
         required="GRUNT_MT_PYRE_1 GRUNT_MT_PYRE_2 GRUNT_MT_PYRE_3 GRUNT_MT_PYRE_4 TABITHA_MAGMA_HIDEOUT "
                  "MAXIE_MAGMA_HIDEOUT MATT", rival=[(4, False)]),
    dict(boss="JUAN_1", maps="MossdeepCity_SpaceCenter Route126 Route127 Route128 Route129 Route130 Route131 Route132 "
                             "Route133 Route134 SeafloorCavern SootopolisCity",
         required="GRUNT_SPACE_CENTER_1 GRUNT_SPACE_CENTER_2 GRUNT_SPACE_CENTER_3 GRUNT_SPACE_CENTER_4 GRUNT_SPACE_CENTER_5 "
                  "GRUNT_SPACE_CENTER_6 GRUNT_SPACE_CENTER_7 GRUNT_SEAFLOOR_CAVERN_1 GRUNT_SEAFLOOR_CAVERN_2 "
                  "GRUNT_SEAFLOOR_CAVERN_3 GRUNT_SEAFLOOR_CAVERN_4 GRUNT_SEAFLOOR_CAVERN_5 SHELLY_SEAFLOOR_CAVERN ARCHIE "
                  "MAXIE_MOSSDEEP TABITHA_MOSSDEEP"),
    dict(boss="SIDNEY", maps="AncientTomb DesertRuins IslandCave TerraCave MarineCave =CaveOfOrigin_1F VictoryRoad =EverGrandeCity",
         required="", rival=[(5, True)], wally=[(1, True)]),
)
# Round 4 (126 games by agents, before the boss changes of Dec 29) at the first try: the median highest level of a party,
# and its average level (story-2-shape.md of the round ideas-1).
ROUND4 = (14, 19, 26, 32, 35, 42, 51, 58, 71)
ROUND4_AVERAGE = (13, 17, 25, 30.5, 33, 39, 47, 54, 67)
# The part of the optional trainers that comes nearest each of the two, of 0, 0.25, 0.5, 0.75 and 1. A fit, not a finding.
SHARE = 1.0
SHARE_AVERAGE = 0.75
ROSTER = 48  # the roster a run can catch or be given, on average (audit of the round ideas-1)
START_LEVEL = 5


def read(root: Path, file: str) -> str:
    try:
        return (root / file).read_text(encoding="utf-8")
    except (OSError, ValueError) as why:
        raise No(f"{file} cannot be read: {why}") from None


def find(pattern: str, text: str, file: str, flags: int = 0) -> str:
    if not (found := re.search(pattern, text, flags)):
        raise No(f"{file} does not hold what this script reads there: {pattern}")
    return found[1]


def growth_table(root: Path, growth: str) -> list:
    """The experience of each level 0 to 100, from the game's own formula macros."""
    text = read(root, TABLES).replace("\\\n", " ")
    name = "EXP_" + growth.upper().replace("-", "_")
    body = find(rf"#define {name}\(n\) *([^\n]*)", text, TABLES).split("//")[0].replace("/", "//")
    body = body.replace("SQUARE(n)", "(n*n)").replace("CUBE(n)", "(n*n*n)")
    parts = body.split(":")  # a chain of `(test) ? value :` and a last value
    code = "".join("({1} if {0} else ".format(*part.split("?")) for part in parts[:-1]) + parts[-1].strip() + ")" * (len(parts) - 1)
    formula = compile(code.strip(), TABLES, "eval")
    return [0, 1] + [eval(formula, {"__builtins__": {}}, {"n": n}) for n in range(2, 101)]


def key(name: str) -> str:
    return re.sub(r"[^A-Z0-9]", "", name.upper().replace("♀", "F").replace("♂", "M").replace("É", "E"))


def yields(root: Path) -> dict:
    files = sorted((root / SPECIES).glob("*.h"))
    texts = [read(root, f"{SPECIES}/{file.name}") for file in files]
    defines = {}
    for text in texts:  # an #if chain defines a macro once a generation, the newest first; the game builds the newest
        for macro, expression in re.findall(r"#define (\w*EXP_?YIELD\w*)\s+(.+)", text, re.I):
            defines.setdefault(macro, expression)

    def value(expression: str):
        expression = expression.strip()
        if "?" in expression:  # the newest generation's number is the first one
            expression = expression.split("?")[1].split(":")[0].strip(" ()")
        if expression in defines:
            return value(defines[expression])
        return int(expression) if expression.isdigit() else None

    found = {}
    for text in texts:
        blocks = re.split(r"\[SPECIES_(\w+)\]\s*=", text)
        for name, block in zip(blocks[1::2], blocks[2::2]):
            if (line := re.search(r"\.expYield\s*=\s*([^,\n]+)", block)) and (number := value(line[1])) is not None:
                found[key(name)] = number
    for new, old in re.findall(r"SPECIES_(\w+)\s*(?:=\s*|\s)SPECIES_(\w+)", read(root, "app/include/constants/species.h")):
        if key(old) in found:
            found.setdefault(key(new), found[key(old)])
    return found


def parties(root: Path) -> dict:
    """For each trainer id (without TRAINER_) its team as (species key, level): the first `Party Size` of its Pokemon."""
    text = re.sub(r"/\*.*?\*/", "", read(root, TRAINERS), flags=re.S)
    blocks = re.split(r"^=== TRAINER_(\w+) ===$", text, flags=re.M)
    made = {}
    for name, block in zip(blocks[1::2], blocks[2::2]):
        head, *mons = [part for part in re.split(r"\n\s*\n", block.strip("\n")) if part.strip()]
        team = []
        for mon in mons:
            first = mon.strip().splitlines()[0].split("@")[0]
            first = re.sub(r"\((M|F)\)", "", first).strip()
            if inner := re.search(r"\(([^)]*)\)", first):
                first = inner[1]
            level = re.search(r"^Level: *(\d+)", mon, re.M)
            team.append((key(first.removeprefix("SPECIES_")), int(level[1]) if level else 100))
        size = re.search(r"^Party Size: *(\d+)", head, re.M)
        made[name] = team[:int(size[1])] if size else team
    return made


def rival_fights(root: Path, name: str) -> list:
    """The levels of the Pokemon of each fight of the rival's (name Rival) or Wally's, before the per-type shifts."""
    body = find(rf"s{name}Stages\[\] =\s*\{{(.*?)\n\}};", read(root, RIVALS), RIVALS, re.S)
    fights = []
    for row in re.findall(r"^\s*\{(.*)\},", body, re.M):
        badges, level, size = (int(n) for n in row.split(",")[:3])
        spread = int(m[1]) if (m := re.search(r"\.spread = (-?\d+)", row)) else 0
        fewer = int(m[1]) if (m := re.search(r"\.fewer = (\d+)", row)) else 0
        lead = level if badges == 0 else level + 2
        rest = max(min(level + spread, lead), 2) if spread else level
        fights.append([lead] + [rest] * (size - fewer - 1))
    return fights


class Game:
    """What the game's files say, read once."""

    def __init__(self, root: Path = REPO):
        self.teams = parties(root)
        known = yields(root)
        factors = find(r"sExperienceScalingFactors\[\] =\s*\{(.*?)\};", read(root, BATTLE), BATTLE, re.S)
        self.factors = [int(n) for n in re.findall(r"\d+", factors)]
        self.root = root
        self.foes = {}
        for name, team in self.teams.items():
            if all(species in known for species, _ in team):  # else refused by name, if the campaign or --gives asks
                self.foes[name] = [(known[species], level) for species, level in team]

    def average_yield(self, low: int, high: int = 100) -> int:
        found = [y for team in self.foes.values() for y, level in team if low <= level <= high]
        return round(sum(found) / len(found)) if found else self.average_yield(1)

    def team(self, name: str) -> list:
        if name not in self.foes:
            raise No(f"TRAINER_{name} has no party that could be read in {TRAINERS}")
        return self.foes[name]


def trainers_of(game: Game) -> list:
    """For each stretch its trainers: (name, team, required part 0 to 1). Each trainer stands in one stretch."""
    where = {}
    for scripts in sorted((game.root / "app/data/maps").glob("*/scripts.inc")):
        text = read(game.root, f"app/data/maps/{scripts.parent.name}/scripts.inc")
        for line in re.findall(r"^\s*(?:trainerbattle(?!_rematch)\w*|multi_2_vs_\d)\s+([^@\n]*)", text, re.M):
            for name in re.findall(r"\bTRAINER_(\w+)", line):
                if not re.match(r"BATTLE|BRENDAN_|MAY_|WALLY_", name):
                    where.setdefault(name, scripts.parent.name)
    fights = {"rival": rival_fights(game.root, "Rival"), "wally": rival_fights(game.root, "Wally")}
    made, taken = [], {stretch["boss"] for stretch in STRETCHES}
    for stretch in STRETCHES:
        required = stretch["required"].split()
        names = [n for n, m in where.items() if n not in taken
                 and any(m == p[1:] if p.startswith("=") else m.startswith(p) for p in stretch["maps"].split())]
        names += [n for n in required if n not in names and n not in taken]
        taken.update(names)
        rows = [(n, game.team(n), 1.0 if n in required else 0.0) for n in names]
        for who, list_ in fights.items():
            for fight, must in stretch.get(who, []):
                team = [(game.average_yield(level - 5, level + 5), level) for level in list_[fight]]
                rows.append((f"{who} {fight + 1}", team, float(must)))
        made.append(rows)
    # Before the gate: so many of the spots (two grunts each) and of the Gym Leaders' rematches, whichever they are.
    quests = read(game.root, QUESTS)
    spots, rematches = (int(find(rf"#define MONOTYPE_LEAGUE_{n}\s+(\d+)", quests, QUESTS)) for n in ("SPOTS", "REMATCHES"))
    gyms = [n for _, n in re.findall(r"\{TRAINER_(\w+_1), TRAINER_(\w+_5),", read(game.root, BOSSES))]
    grunts = [n for n, _, _ in made[-1] if n.startswith("GRUNT_SPOT_")]
    part = {n: min(2 * spots / max(len(grunts), 1), 1.0) for n in grunts}
    made[-1] = [(n, team, part.get(n, need)) for n, team, need in made[-1]]
    made[-1] += [(n, game.team(n), min(rematches / max(len(gyms), 1), 1.0)) for n in gyms]
    return made


class Member:
    """One Pokemon's experience as the foes fall: Cmd_getexp and ApplyExperienceMultipliers of battle_script_commands.c."""

    def __init__(self, game: Game, table: list, level: int = START_LEVEL, boost: float = 1.0):
        self.factors, self.table, self.boost = game.factors, table, boost
        self.exp, self.level = float(table[level]), level

    def gain(self, foe_yield: int, foe_level: int, sent: bool) -> int:
        exp = foe_yield * foe_level // 5  # no trainer bonus, and in full to each one sent out
        if not sent:
            exp = max(exp // 2, 1)  # the Exp. Share's half
        exp = int(exp * self.boost)
        return exp * self.factors[2 * foe_level + 10] // self.factors[foe_level + self.level + 10] + 1

    def fight(self, foe_yield: int, foe_level: int, sent: float, weight: float = 1.0):
        """The expected experience of one foe: sent out against it `sent` of the times, in the party `weight` of them."""
        if self.level >= 100:
            return
        self.exp += weight * (sent * self.gain(foe_yield, foe_level, True) + (1 - sent) * self.gain(foe_yield, foe_level, False))
        self.level = min(bisect_right(self.table, self.exp) - 1, 100)


def read_plan(path: str) -> list:
    try:
        lines = Path(path).read_text(encoding="utf-8").splitlines()
    except (OSError, ValueError) as why:
        raise No(f"{path} cannot be read: {why}") from None
    plan = []
    for number, line in enumerate(lines, 1):
        if not (line := line.split("#")[0].strip()):
            continue
        try:
            name, after, count, each, level, required = (part.strip() for part in line.split(","))
            row = (name, int(after), int(count), int(each), int(level), float(required))
        except ValueError:
            raise No(f"{path} line {number}: it takes `name, after Badge, trainers, Pokemon each, level, required share`") from None
        if not (0 <= row[1] <= 8 and row[2] >= 0 and 1 <= row[3] <= 6 and 1 <= row[4] <= 100 and 0 <= row[5] <= 1):
            raise No(f"{path} line {number}: Badge 0-8, trainers 0 or more, 1-6 each, level 1-100, share 0-1")
        plan.append(row)
    return plan


def curve(game: Game, table: list, share: float = SHARE, sent: float | None = None, size: int = 6, plan: list = (),
          boost: float = 1.0, foe_yield: int | None = None) -> tuple:
    """The campaign for one member of a roster of `size`: a row a stretch, and the member as it stands at the League."""
    member = Member(game, table, boost=boost)
    weight, sent = min(6, size) / size, 1 / min(6, size) if sent is None else sent
    foe_yield = foe_yield or game.average_yield(45)
    rows, leader = [], None

    def stretch(name, boss, trainers):
        foes = 0.0
        for team, need in sorted(trainers, key=lambda t: sum(level for _, level in t[0]) / len(t[0])):
            fought = need + (1 - need) * share
            foes += fought * len(team)
            for y, level in team:
                member.fight(y, level, sent, weight * fought)
        rows.append({"name": name, "boss": boss, "trainers": sum(n + (1 - n) * share for _, n in trainers), "foes": foes,
                     "level": member.level})

    for badge, (part, trainers) in enumerate(zip(STRETCHES, trainers_of(game))):
        for y, level in leader or []:
            member.fight(y, level, sent, weight)
        for name, after, count, each, level, required in plan:
            if after == badge:
                stretch(name, part["boss"], [([(foe_yield, level)] * each, required)] * count)
        stretch(f"to {part['boss']}", part["boss"], [(team, need) for _, team, need in trainers])
        leader = game.team(part["boss"])
    return rows, member


def shape(text: str) -> tuple:
    """`3x70`, `3xpar` or `3xpar-10` as (Pokemon each, level or None, levels under par)."""
    if not (found := re.fullmatch(r"([1-6])x(?:(\d+)|par(?:-(\d+))?)", text)) or (found[2] and not 1 <= int(found[2]) <= 100):
        raise No(f"not a shape: {text} (Pokemon a trainer x level: 3x70, 3xpar, 3xpar-10)")
    return int(found[1]), int(found[2]) if found[2] else None, int(found[3] or 0)


def need(member: Member, target: int, form: tuple, foe_yield: int, sent: float, weight: float) -> int | None:
    """How many trainers of the shape take a copy of the member to the target level; None if 20,000 do not."""
    other = Member.__new__(Member)
    other.__dict__.update(member.__dict__)
    each, level, under = form
    for count in range(20001):
        if other.level >= target:
            return count
        foe = level or max(other.level - under, 1)
        for _ in range(each):
            other.fight(foe_yield, foe, sent, weight)
    return None


def main(arguments: list | None = None, root: Path = REPO) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--plan")
    parser.add_argument("--need", type=int, metavar="LEVEL")
    parser.add_argument("--shape", action="append")
    parser.add_argument("--gives", metavar="WHO")
    parser.add_argument("--at", type=int, metavar="LEVEL")
    parser.add_argument("--levels", type=int, nargs=2, metavar=("FROM", "TO"))
    parser.add_argument("--share", type=float)
    parser.add_argument("--sent", type=float)
    parser.add_argument("--roster", type=int, default=ROSTER)
    parser.add_argument("--growth", choices=GROWTH, default=GROWTH[0])
    parser.add_argument("--boost", type=float, default=1.0)
    parser.add_argument("--yield", dest="foe_yield", type=int)
    args = parser.parse_args(arguments)
    share = SHARE if args.share is None else args.share
    try:  # every refusal comes before the first line of output
        if not (0 <= share <= 1 and 0 <= (args.sent or 0) <= 1 and args.roster >= 1 and 0 < args.boost <= 10):
            raise No("--share and --sent are 0 to 1, --roster 1 or more, --boost above 0 and at most 10")
        if args.foe_yield is not None and not 1 <= args.foe_yield <= 65535:
            raise No(f"--yield is 1 to 65535, not {args.foe_yield}")
        for level in [args.need, args.at, *(args.levels or [])]:
            if level is not None and not 1 <= level <= 100:
                raise No(f"a level is 1 to 100, not {level}")
        if args.levels and args.levels[0] > args.levels[1]:
            raise No(f"--levels goes from the lower level to the higher, not {args.levels[0]} to {args.levels[1]}")
        forms = [(text, shape(text)) for text in args.shape or ("3xpar", "3xpar-10", "3x62")]
        if args.levels:
            low, high = args.levels
            print(f"experience from level {low} to {high}")
            for growth in GROWTH:
                table = growth_table(root, growth)
                print(f"  {growth:13}{table[high] - table[low]:>12,}")
            return 0
        game, table = Game(root), growth_table(root, args.growth)
        foe_yield = args.foe_yield or game.average_yield(45)
        if args.gives:
            if args.at is None:
                raise No("--gives takes --at LEVEL, the level of the member")
            if made := re.fullmatch(r"(\d+)x([1-6])x(\d+)", args.gives):
                count, each, level = (int(n) for n in made.groups())
                if not 1 <= level <= 100:
                    raise No(f"a level is 1 to 100, not {level}")
                foes = [(foe_yield, level)] * (count * each)
            else:
                foes = game.team(args.gives.removeprefix("TRAINER_"))
            print(f"{args.gives} to a {args.growth} member at level {args.at}:")
            for label, sent in (("sent out against each", 1.0), ("never sent out", 0.0)):
                member = Member(game, table, args.at, args.boost)
                for y, level in foes:
                    member.fight(y, level, sent)
                print(f"  {label:22}{round(member.exp) - table[args.at]:>10,} experience, to level {member.level}")
            return 0
        plan = read_plan(args.plan) if args.plan else []
        sizes = (6, args.roster)

        def runs(part: float) -> list:
            return [curve(game, table, part, args.sent, size, plan, args.boost, foe_yield) for size in sizes]

        ours = runs(share)
        print(f"A model, not a measurement. {share:g} of the optional trainers fought, "
              f"a member sent out against {'1 foe in 6' if args.sent is None else f'{args.sent:g} of the foes'}, {args.growth}.")
        print(f"{'stretch':24}{'trainers':>9}{'Pokemon':>9}{'boss top':>9}{'six':>5}{f'roster {args.roster}':>11}"
              f"{'r4 top':>8}{'r4 avg':>8}")
        medians = dict(zip((s["boss"] for s in STRETCHES), zip(ROUND4, ROUND4_AVERAGE)))
        for six, many in zip(ours[0][0], ours[1][0]):
            top, average = medians[six["boss"]] if six["name"] == f"to {six['boss']}" else ("", "")
            print(f"{six['name'][:23]:24}{six['trainers']:>9.0f}{six['foes']:>9.0f}{max(lv for _, lv in game.team(six['boss'])):>9}"
                  f"{six['level']:>5}{many['level']:>11}{top:>8}{average:>8}")
        print("six: the level of an even team of six when the boss is reached.\n"
              f"roster {args.roster}: the same for {args.roster} Pokemon that take turns in the six places.\n"
              "r4: median party levels at the first try in 126 games by agents before the boss changes of Dec 29, highest and average.\n"
              f"Share {SHARE:g} is a fit to round 4's highest levels, no validation; share {SHARE_AVERAGE:g} comes nearest its averages.\n"
              "Wild battles are not counted.")
        if args.need is not None:
            sent = [1 / min(6, size) if args.sent is None else args.sent for size in sizes]
            for part in (SHARE, SHARE_AVERAGE) if args.share is None else (share,):
                members = [member for _, member in (ours if part == share else runs(part))]
                print(f"\nMore trainers between Juan and the League for level {args.need}, at share {part:g}, from level "
                      f"{members[0].level} (six) and {members[1].level} (roster), yield {foe_yield} a Pokemon:")
                print(f"  {'shape':12}{'six':>8}{f'roster {args.roster}':>12}")
                for text, form in forms:
                    counts = [need(member, args.need, form, foe_yield, s, min(6, size) / size)
                              for member, s, size in zip(members, sent, sizes)]
                    six, many = ("never" if c is None else f"{c:,}" for c in counts)
                    print(f"  {text:12}{six:>8}{many:>12}")
    except No as why:
        print(why, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
