"""The teams the players of a round really brought to each boss, measured: python3 agents/sim/real_teams.py TAG [--no-fetch]

The simulator's player (app/src/monotype/teams.c) is to look like them; this is where its numbers come from. It reads
the round's saved games from the machines' branches (origin/claude/TAG-*, the way agents/players/bosses.py finds them):

  battles.csv     the party and its levels at every fight
  sessions/*.json the players' own calls: `state` lists the moves, the held items and the bag, and the calls of `battle`
                  say how a fight was played (one "auto", or by hand: attacks, switches, items)
  game.sav        every save the backups committed, about ten a game: effort values, friendship, IVs. A boss between two
                  saves of its game gets the value on the line between them, by play time.

Only a game's first try at a boss counts. Writes, in agents/results/:
  real_teams_TAG.csv  a line for each game and boss: the team as the simulator prints one, its `slots` and the numbers
                      below. `sim.py --shapes` gives its players the shapes in this file.
  real_teams_TAG.md   the same by boss, to read.

`slots` has a word for each Pokémon in party order, KIND/LEVEL/EFFORT/FRIENDSHIP/TMS/ADVISED/HP: S the starter's line, G1 to G3
a trial's guardian, L a legendary of the type, O any other catch; its level; its effort values, all six together; its
friendship; how many of its moves can only have come from a TM; 1 if the mentor names it for this Gym; the percent of its HP it began the fight with.
"""
import argparse
import collections
import csv
import io
import json
import re
import statistics as st
import struct
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "agents" / "players"), str(ROOT / "agents" / "mcp"), str(ROOT / "agents" / "sim")]
import bosses  # noqa: E402
from levels_from_games import sim_name  # noqa: E402
from play.common import EVOLVES_FROM, ITEM_NAMES, MEGA_STONES, MOVE_NAMES, is_mega  # noqa: E402

RESULTS = ROOT / "agents" / "results"
SOURCE = ROOT / "app" / "src" / "monotype"
BADGES = {"ROXANNE_1": 0, "BRAWLY_1": 1, "WATTSON_1": 2, "FLANNERY_1": 3, "NORMAN_1": 4, "WINONA_1": 5, "TATE_AND_LIZA_1": 6, "JUAN_1": 7}
HEALING = ("POTION", "SUPER_POTION", "HYPER_POTION", "MAX_POTION", "FULL_RESTORE", "FRESH_WATER", "SODA_POP", "LEMONADE",
           "MOOMOO_MILK", "ENERGY_POWDER", "ENERGY_ROOT")
REVIVING = ("REVIVE", "MAX_REVIVE", "REVIVAL_HERB")
TYPE_ITEMS = set("""SILK_SCARF BLACK_BELT SHARP_BEAK POISON_BARB SOFT_SAND HARD_STONE SILVER_POWDER SPELL_TAG METAL_COAT CHARCOAL
                 MYSTIC_WATER MIRACLE_SEED MAGNET TWISTED_SPOON NEVER_MELT_ICE DRAGON_FANG BLACK_GLASSES FAIRY_FEATHER""".split())
FIGHTING = set("""LEFTOVERS FOCUS_BAND FOCUS_SASH QUICK_CLAW KINGS_ROCK SCOPE_LENS SHELL_BELL WHITE_HERB MENTAL_HERB POWER_HERB CHOICE_BAND
               CHOICE_SPECS CHOICE_SCARF LIFE_ORB EXPERT_BELT MUSCLE_BAND WISE_GLASSES ASSAULT_VEST EVIOLITE ROCKY_HELMET BRIGHT_POWDER
               AIR_BALLOON BLACK_SLUDGE RAZOR_CLAW RAZOR_FANG WIDE_LENS ZOOM_LENS METRONOME LIGHT_BALL THICK_CLUB""".split())
# Where the moves, effort and other blocks of a Pokémon sit, by personality % 24 (struct BoxPokémon).
BLOCK_ORDERS = "GAEM GAME GEAM GEMA GMAE GMEA AGEM AGME AEGM AEMG AMGE AMEG EGAM EGMA EAGM EAMG EMGA EMAG MGAE MGEA MAGE MAEG MEGA MEAG".split()
SPECIES = {}
for _name, _number in re.findall(r"^\s+SPECIES_(\w+) = (\d+),", (ROOT / "app/include/constants/species.h").read_text(), re.M):
    SPECIES.setdefault(int(_number), _name)


# -- the game's tables --

def move_facts() -> dict:
    """{move: (type, category, power)}"""
    text = (ROOT / "app/src/data/moves_info.h").read_text()
    facts = {}
    for name, body in re.findall(r"^    \[MOVE_(\w+)\] =\s*\{(.*?)^    \},", text, re.M | re.S):
        power = re.search(r"\.power = (.*?),\n", body)
        numbers = [int(n) for n in re.findall(r"\b\d+\b", power[1])] if power else [0]
        kind = re.search(r"\.type = (?:.*\? )?TYPE_(\w+)", body)
        facts[name] = (kind[1] if kind else "", "STATUS" if "DAMAGE_CATEGORY_STATUS" in body else "DAMAGE", numbers[0] if len(numbers) == 1 else max(numbers[-2:]))
    return facts


def by_type(path: str, table: str) -> dict:
    """{type: [species, ...]} of one of the hack's tables indexed by the player's type."""
    body = re.search(r"\b%s\[.*?=\n\{\n(.*?)\n\};" % table, (SOURCE / path).read_text(), re.S)[1]
    rows = re.split(r"\n?    \[TYPE_(\w+)\]\s*=", "\n" + body)
    return {rows[i]: rows[i + 1] for i in range(1, len(rows), 2)}


def load_tables() -> tuple[dict, dict, dict]:
    """(guardians by type, legendaries by type, {(type, gym): [(species, tm's move)]})"""
    guardians = {t: re.search(r"TRIALS\((.*)\)", row)[1].split(", ")[1::3] for t, row in by_type("trials.c", "sTrials").items()}
    legends = {t: re.findall(r"SPECIES_(\w+)", row) for t, row in by_type("data/legendary_spots.h", "sSpotLegendaries").items()}
    for t, row in by_type("data/starters.h", "gMonotypeLegendaries").items():
        legends[t] += re.findall(r"SPECIES_(\w+)", row)
    advice = {}
    for t, row in by_type("data/gym_advice.h", "sGymAdvice").items():
        gyms = re.findall(r"^        \{(\{.*\})\},", row, re.M)
        for gym, cell in enumerate(gyms):
            advice[t, gym] = re.findall(r"\{SPECIES_(\w+), ITEM_TM_(\w+)", cell)
    return guardians, legends, advice


def starters() -> dict:
    """{type: its three starters}"""
    body = re.search(r"gMonotypeStarters\[.*?=\n\{\n(.*?)\n\};", (SOURCE / "data/starters.h").read_text(), re.S)[1]
    return {t: re.findall(r"SPECIES_(\w+)", row) for t, row in re.findall(r"\[TYPE_(\w+)\]\s*=\s*\{(.*?)\}", body)}


def species_facts() -> tuple[dict, dict, dict]:
    """({species: [(method, value, into)]}, {species: its types}, {species: [(level, move)]}) from the sources."""
    folder = ROOT / "app/src/data/pokemon"
    lists = {name: [(int(level), move) for level, move in re.findall(r"LEVEL_UP_MOVE\(\s*(\d+), MOVE_(\w+)", body)]
             for name, body in re.findall(r"LevelUpMove (s\w+)\[\] = \{(.*?)\};", (folder / "level_up_learnsets/gen_9.h").read_text(), re.S)}
    evolutions, types, learnsets = {}, {}, {}
    for path in sorted((folder / "species_info").glob("gen_*_families.h")):
        for name, body in re.findall(r"^    \[SPECIES_(\w+)\] =(.*?)(?=^    \[SPECIES_|\Z)", path.read_text(), re.M | re.S):
            evolutions[name] = re.findall(r"\{(EVO_\w+), (\w+), SPECIES_(\w+)", body)
            kinds, learnset = re.search(r"\.types = MON_TYPES\((.*)\)", body), re.search(r"\.levelUpLearnset = (s\w+)", body)
            types[name] = re.findall(r"TYPE_(\w+)", kinds[1]) if kinds else []
            learnsets[name] = lists.get(learnset[1], []) if learnset else []
    return evolutions, types, learnsets


def shop_badges() -> dict:
    """{evolution item: the Badges from which the shops sell it}; an item not named there is sold from the start."""
    body, out, waiting = re.search(r"GetEvoItemShopBadges\(enum Item itemId\)\n\{(.*?)\n\}", (ROOT / "app/src/shop_criteria.c").read_text(), re.S)[1], {}, []
    for item, badges in re.findall(r"case ITEM_(\w+):|return (\d+);", body):
        if item:
            waiting.append(item)
        else:
            out.update(dict.fromkeys(waiting, int(badges)))
            waiting = []
    return out


GUARDIANS, LEGENDS, ADVICE = load_tables()
STARTERS = starters()
MOVES = move_facts()
EVOLUTIONS, TYPES, LEARNSETS = species_facts()
SHOP = shop_badges()
TMS = set(re.findall(r"F\((\w+)\)", (ROOT / "app/include/constants/tms_hms.h").read_text()))
EVOLVES = {a for a, _ in EVOLVES_FROM.values()}  # they can still evolve


def useful(item: str) -> str:
    """What a held item is worth in a fight: "mega", "type" (it strengthens a type), "other" or "" (a Nugget, a Potion)."""
    if item in MEGA_STONES:
        return "mega"
    if item in TYPE_ITEMS or item.endswith("_PLATE"):
        return "type"
    return "other" if item.endswith("_BERRY") or item in FIGHTING else ""


def plain(name: str) -> str:
    return re.sub(r"_MEGA(_[XYZ])?$", "", name) if is_mega(name) else name


def stage(name: str) -> str:
    """first: can evolve and has not yet; middle; final: evolves no more; single: never did."""
    name = plain(name)
    return ("middle" if name in EVOLVES else "final") if name in EVOLVES_FROM else ("first" if name in EVOLVES else "single")


def line_of(name: str) -> list[str]:
    """The species and what it grew from."""
    name, line = plain(name), []
    while name not in line:
        line.append(name)
        name = EVOLVES_FROM.get(name, (name,))[0]
    return line


# -- the saves --

def slot_of(save: bytes) -> dict[int, bytes]:
    """The newer of the two saves in the file: {part: its data} (app/src/save.c)."""
    found = ({}, {})
    for number in range(28):
        sector = save[number * 4096:(number + 1) * 4096]
        if len(sector) < 4096:
            break
        part, _, signature, counter = struct.unpack_from("<HHII", sector, 4084)
        if signature == 0x8012025:
            found[number // 14][part] = (counter, sector[:3968])
    whole = [s for s in found if len(s) == 14]
    return {part: data for part, (_, data) in max(whole, key=lambda s: s[0][0]).items()} if whole else {}


def saved_mon(slot: bytes) -> dict | None:
    personality, ot_id = struct.unpack_from("<II", slot, 0)
    if not slot[19] & 2 or slot[19] & 4:
        return None
    blocks = struct.pack("<12I", *(w ^ personality ^ ot_id for w in struct.unpack_from("<12I", slot, 32)))
    growth, _, effort, other = (blocks[12 * BLOCK_ORDERS[personality % 24].index(c):][:12] for c in "GAEM")
    ivs = struct.unpack_from("<I", other, 4)[0]
    return {"species": SPECIES.get(struct.unpack_from("<H", growth)[0] & 0x7FF, "?"), "level": slot[84], "friendship": growth[9],
            "ev": list(effort[:6]), "iv": [ivs >> 5 * i & 31 for i in range(6)]}


def read_save(save: bytes) -> tuple[int, list[dict]] | None:
    """(play time in seconds, the party)"""
    parts = slot_of(save)
    if not parts:
        return None
    hours, minutes, seconds = struct.unpack_from("<HBB", parts[0], 0xE)
    block = parts[1] + parts[2]
    party = [saved_mon(block[0x238 + i * 100:][:100]) for i in range(min(block[0x234], 6))]
    return hours * 3600 + minutes * 60 + seconds, [m for m in party if m]


def show(ref: str) -> bytes:
    return subprocess.run(("git", "-C", str(ROOT), "show", ref), capture_output=True).stdout


def saves_of(ref: str, folder: str) -> list[tuple[int, list[dict]]]:
    """Every save of a game the branch ever held, by play time."""
    names = [f"{commit}:{folder}/game.sav" for commit in bosses.git("log", "--format=%h", ref, "--", f"{folder}/game.sav").split()]
    names += [f"{ref}:{path}" for path in bosses.git("ls-tree", "--name-only", ref, f"{folder}/states/").split() if path.endswith(".sav")]
    found = {}
    for name in names:
        data = read_save(show(name))
        if data and data[1]:
            found[data[0]] = data[1]
    return sorted(found.items())


# -- what the players did --

def told(ref: str, folder: str) -> list[tuple[str, str]]:
    """The sessions' calls (">") and replies ("<") in order."""
    names = [n for n in bosses.git("ls-tree", "--name-only", ref, f"{folder}/sessions/").split() if re.search(r"session-\d+\.json$", n)]
    out = []
    for name in sorted(names, key=lambda n: int(re.search(r"session-(\d+)", n)[1])):
        for line in show(f"{ref}:{name}").decode(errors="replace").splitlines():
            try:
                content = (json.loads(line).get("message") or {}).get("content") or []
            except ValueError:
                continue
            for part in content if isinstance(content, list) else []:
                if part.get("type") == "tool_use":
                    out.append((">", part["name"].removeprefix("mcp__gba__") + " " + json.dumps(part["input"])))
                elif part.get("type") == "tool_result":
                    text = part["content"]
                    out.append(("<", text if isinstance(text, str) else " ".join(t.get("text", "") for t in text if isinstance(t, dict))))
    return out


LISTED = re.compile(r"^\d\. (\w+) L(\d+) [^\[]*\[[^\]]*\](?: \([^)]*\))?(?: @(\w+))?[^:\n]*: (.+)$", re.M)
FOE = re.compile(r"\bagainst (\w+), \w+|^(?:\S+ )?(?:Beat|Lost against|Still fighting|Drew against) (\w+) \(", re.M)
LEARNED = re.compile(r"^(\w+) learned ([A-Z_0-9]+) over ([A-Z_0-9]+)$", re.M)


def health(text: str, before: dict) -> dict:
    """{species: the share of its HP left} after this reply: healed at a Center (written {}), or as its last list of the party says."""
    healed = max((m.end() for m in re.finditer(r"[Hh]ealed at the Pokémon Center|have been healed to perfect health", text)), default=-1)
    lists = [m for m in re.finditer(r"^Party: (.+)$", text, re.M)]
    if lists and lists[-1].start() > healed:
        return {name: int(hp) / max(1, int(most)) for name, hp, most in re.findall(r"(\w+) L\d+ (\d+)/(\d+)", lists[-1][1])}
    listed = re.findall(r"^\d\. (\w+) L\d+ (\d+)/(\d+) \[", text, re.M)
    if listed:
        return {name: int(hp) / max(1, int(most)) for name, hp, most in listed}
    return {} if healed >= 0 else before


def fights(said: list[tuple[str, str]], wanted: set[str]) -> dict:
    """{opponent: {"listed": the last list of the party before the first try, "health": of that moment, "bag", "auto", "attacks", "switches", "items"}}"""
    party, bag, well, out, now = [], {}, {}, {}, None
    for who, text in said:
        if who == ">" and now is not None:
            verb = re.match(r'battle \{"action": "(\w+) ?(\w*)', text)
            if verb:
                fight = out[now]
                fight["auto"] += verb[1] == "auto"
                fight["attacks"] += verb[1] == "fight"
                fight["switches"] += verb[1] == "switch"
                if verb[1] == "item":
                    fight["items"].append(verb[2])
            elif re.match(r"(go|heal|train|catch|fly|pc|buy)\b", text):
                now = None  # the fight is over
        if who == "<":
            for m in FOE.finditer(text):
                name = next((n for n in m.groups() if n in wanted and n not in out), None)
                if not name:
                    continue
                # A reply lists the party before a fight that waits for its first turn, and after one that is over.
                start = text[:m.start(1)] if m[1] else text[:m.start()].rpartition("\nParty: ")[0]
                before = health(start, well)
                # The battle's own screen says whether that still held: a scene can heal the party and print nothing (Route 119).
                shown = {n: int(hp) / max(1, int(most)) for n, hp, most in re.findall(r"^  Yours: (\w+) Lv\d+ .*?HP (\d+)/(\d+)", text[:m.start()], re.M)} if m[1] else {}
                checked = [before.get(n, 1.0) >= 0.97 or abs(before[n] - hp) < 0.03 for n, hp in shown.items()]
                out[name] = {"listed": party, "health": before if all(checked) else {}, "healed": None if not shown else not all(checked), "bag": bag, "auto": 0, "attacks": 0, "switches": 0, "items": [],
                             "at_once": bool(re.search(rf"(?:Beat|Lost against|Drew against) {name} \(", text))}
                now = name
            if now and re.search(rf"(?:Beat|Lost against|Drew against) {now} \(|white|You are challenged by(?!.*{now})", text) and out[now]["auto"] + out[now]["attacks"]:
                now = None
            well = health(text, well)
            listed = LISTED.findall(text)
            if listed:
                party = [{"species": s, "level": int(lv), "item": item, "moves": re.findall(r"([A-Z_0-9]+)/[A-Z?]{3}/", moves)} for s, lv, item, moves in listed]
                line = re.search(r"^Items: (.+)$", text, re.M)
                bag = {m[1]: int(m[2] or 1) for m in re.finditer(r"([A-Z_0-9]+)(?: x(\d+))?(?:, |$)", line[1])} if line else {}
            for species, new, old in LEARNED.findall(text):
                for mon in party:
                    if species in line_of(mon["species"]) + [mon["species"]] and old in mon["moves"]:
                        party = [dict(m, moves=[new if m is mon and k == old else k for k in m["moves"]]) for m in party]
                        break
    return out


def evolutions_of(species: str, kind: str, badges: int) -> list[tuple[str, bool]]:
    """The evolutions of this Pokémon that hang on its player, not on its level: [("item" or "other", done?)]. Those its
    line has behind it, and the next one if it stays in the type and (an item) a shop sells it by now."""
    found, name = [], plain(species)
    for before in line_of(name)[1:]:
        method, value = next(((m, v) for m, v, into in EVOLUTIONS.get(before, []) if into == name), ("", ""))
        if method == "EVO_ITEM" or method.startswith("EVO_LEVEL") and value == "0":
            found.append(("item" if method == "EVO_ITEM" else "other", True))
        name = before
    for method, value, into in [e for e in EVOLUTIONS.get(plain(species), []) if kind in TYPES.get(e[2], [])][:1]:
        if method == "EVO_ITEM" and SHOP.get(value.removeprefix("ITEM_"), 0) <= badges:
            found.append(("item", False))
        elif method.startswith("EVO_LEVEL") and value == "0":
            found.append(("other", False))
    return found


def slot_kind(species: str, kind: str, starter: str, taken: list[str]) -> str:
    line = line_of(species)
    if starter in line and "S" not in taken:
        return "S"
    for number, guardian in enumerate(GUARDIANS[kind], 1):
        if guardian == plain(species) and f"G{number}" not in taken:
            return f"G{number}"
    return "L" if plain(species) in LEGENDS[kind] else "O"


def match(species: str, listed: list[dict]) -> dict | None:
    """The listed Pokémon that this one was, maybe before it evolved."""
    for mon in listed:
        if plain(mon["species"]) == plain(species):
            return mon
    return next((m for m in listed if plain(m["species"]) in line_of(species)), None)


def grown(saves: list, at: int, species: str) -> tuple[int, int]:
    """(effort values, friendship) of this Pokémon at this play time, on the line between its values in the save before
    and the save after. One caught since the save before: what the save after says, less the share the whole party
    gained in between. Before a game's first save: from nothing at the start."""
    def mean(party, what):
        return st.mean(what(m) for m in party)

    out = []
    for what, start in ((lambda m: sum(m["ev"]), 0), (lambda m: m["friendship"], 50)):
        points = [(0, start, start)] + [(t, (lambda m: what(m) if m else None)(match(species, party)), mean(party, what)) for t, party in saves]
        before, after = [p for p in points if p[0] <= at][-1], next((p for p in points if p[0] > at), None)
        if after is None:
            value = before[1] if before[1] is not None else before[2]
        else:
            share = (at - before[0]) / (after[0] - before[0])
            party = before[2] + (after[2] - before[2]) * share
            if after[1] is None:
                value = before[1] if before[1] is not None else party
            elif before[1] is None:
                value = after[1] * party / max(1, after[2])
            else:
                value = before[1] + (after[1] - before[1]) * share
        out.append(round(value))
    return min(out[0], 510), min(out[1], 255)


def measure(tag: str) -> list[dict]:
    rows, quiet = [], collections.defaultdict(list)  # quiet: {boss: [did a scene heal this game's party unsaid?]}
    where = {}
    for ref in ["HEAD"] + bosses.git("for-each-ref", "--format=%(refname:short)", f"refs/remotes/origin/claude/{tag}-*").split():
        for folder in bosses.git("ls-tree", "--name-only", ref, "agents/saved_runs/").split():
            if folder.endswith(f"-{tag}"):
                where[folder.rsplit("/", 1)[-1]] = (ref, folder)
    everything = []
    for run, (battles, journal, status, _) in sorted(bosses.runs(tag).items()):
        ref, folder = where[run]
        kind = run.split("-")[0].upper()
        raw = {}  # bosses.py's name -> the game's, at the first try, and the fights before it
        for number, row in enumerate(battles):
            if row["kind"] == "trainer" and bosses.BOSS.match(row["opponent"] or ""):
                raw.setdefault(bosses.boss_name(row["opponent"]), (row["opponent"], number, int(row["start"])))
        saves = saves_of(ref, folder)
        played = fights(told(ref, folder), {name for name, *_ in raw.values()})
        for name, fight in played.items():
            if fight["healed"] is not None:
                quiet[bosses.boss_name(name)].append(fight["healed"])
        everything.append((run, kind, battles, raw, saves, played, journal, status))
    for run, kind, battles, raw, saves, played, journal, status in everything:
        for t in bosses.tries(run, battles, journal, status):
            if t["try"] != 1 or t["result"] == "unfinished" or t["boss"] not in raw:
                continue
            boss, (opponent, number, at) = sim_name(t["boss"]), raw[t["boss"]]
            fight = played.get(opponent)
            if fight and fight["healed"] is None and quiet[t["boss"]] and st.mean(quiet[t["boss"]]) > 0.5:
                fight["health"] = {}  # its first turn was not shown, and most other games were healed there
            team = []
            for text in t["party"].split():
                species, _, level = text.rpartition(":")
                known = match(species, fight["listed"]) if fight else None
                team.append({"species": plain(species), "level": int(level), "item": known["item"] if known else "", "moves": known["moves"] if known else []})
            gym, badges = BADGES.get(boss), int(battles[number]["badges"])
            advised = ADVICE.get((kind, gym), []) if gym is not None else []
            held = [(s, tm, m) for s, tm in advised for m in team if s in line_of(m["species"])]
            named = {s: m for s, _, m in reversed(held)}  # the first of each kind the mentor names
            levels = [m["level"] for m in team]
            stages = collections.Counter(stage(m["species"]) for m in team)
            kinds, slots, evolved = [], [], collections.Counter()
            for m in team:
                well = next((h for name, h in (fight["health"] if fight else {}).items() if plain(name) == m["species"]), 1.0)
                hp = max(1, round(100 * well)) if well else 0
                m["effort"], m["friendship"] = grown(saves, at, m["species"])
                own = {move for s in line_of(m["species"]) for level, move in LEARNSETS.get(s, []) if level <= m["level"]}
                kinds.append(slot_kind(m["species"], kind, STARTERS[kind][int(run.split("-")[2])], kinds))
                slots.append(f"{kinds[-1]}/{m['level']}/{m['effort']}/{m['friendship']}/{sum(k in TMS and k not in own for k in m['moves'])}/{int(any(m is n for n in named.values()))}/{hp}")
                for how, done in evolutions_of(m["species"], kind, badges):
                    evolved[how, "all"] += 1
                    evolved[how] += done
            rows.append({
                "run": run, "type": kind, "boss": boss, "won": int(t["result"] == "won"), "at": at, "battles": number, "size": len(team),
                "average": round(sum(levels) / len(levels), 1), "slots": " ".join(slots),
                **{k: stages[k] for k in ("first", "middle", "final", "single")},
                "item_evolved": evolved["item"], "item_could": evolved["item", "all"], "other_evolved": evolved["other"], "other_could": evolved["other", "all"],
                "guardians": sum(k[0] == "G" for k in kinds), "legendaries": kinds.count("L"),
                "mega": sum(m["species"] in MEGA_STONES.get(m["item"], ()) for m in team),
                "advised": len({s for s, *_ in held}), "advised_of": len(advised), "advised_tm": sum(tm in m["moves"] for _, tm, m in held),
                "items": sum(bool(m["item"]) for m in team), "listed": sum(bool(m["moves"]) for m in team),
                "status": sum(MOVES.get(k, ("", "STATUS"))[1] == "STATUS" for m in team for k in m["moves"]), "moves": sum(len(m["moves"]) for m in team),
                "played": "" if not fight else "auto" if fight["at_once"] or (fight["auto"] and not fight["attacks"] + fight["switches"]) else "both" if fight["auto"] else "hand",
                "switches": fight["switches"] if fight else "", "used": " ".join(fight["items"]) if fight else "",
                "bag_heal": sum(fight["bag"].get(i, 0) for i in HEALING) if fight else "", "bag_revive": sum(fight["bag"].get(i, 0) for i in REVIVING) if fight else "",
                "team": "; ".join(f"{m['species']} L{m['level']}" + (f" @{m['item']}" if m["item"] else "") + " " + "/".join(m["moves"]) for m in team)})
    return rows


def report(tag: str, rows: list[dict]) -> str:
    """The rows by boss, in the order the games met them."""
    order = sorted({r["boss"] for r in rows}, key=lambda b: st.median(r["at"] for r in rows if r["boss"] == b))
    mean = lambda values: st.mean(values) if values else 0
    lines = [f"# The teams the players of round `{tag}` brought to each boss", "",
             f"{len({r['run'] for r in rows})} games, the first try at each boss. Made by `python3 agents/sim/real_teams.py {tag}`; each game's team is in "
             f"`real_teams_{tag}.csv`, which the simulator gives its players (`agents/sim/README.md`, \"The player's team\").", "",
             "## Shape and growth", "",
             "**Levels**: each Pokémon's distance from its team's average, highest first, in full teams. **Stage**: the share of the Pokémon that have not evolved "
             "yet, stand in the middle of their line, are its last, or never evolve. **Effort**: effort values a Pokémon has, of 510 at most. **Hearts**: the share at friendship 255 "
             "(a critical hit every other attack, hang on, dodge) and at 220 or more. The last two are read from the games' saves (about ten a game), on the line "
             "between the save before the fight and the one after. **HP**: what a Pokémon began the fight with, and the share of the teams that were not at full HP. It is the "
             "last HP the game printed, checked against the battle's own first screen, since a scene can heal the party and print nothing: before the rival on Route 119 and at "
             "Ever Grande, and after each member of the League.", "",
             "| Boss | games | won | size | average | levels | first | middle | last | single | effort | at 255 | 220 up | HP | worn |", "|" + "---|" * 15]
    for boss in order:
        some = [r for r in rows if r["boss"] == boss]
        teams = [[tuple(w.split("/")) for w in r["slots"].split()] for r in some]
        size = collections.Counter(map(len, teams)).most_common(1)[0][0]
        full = [sorted((int(m[1]) for m in t), reverse=True) for t in teams if len(t) == size]
        away = " ".join(f"{st.mean(t[i] - st.mean(t) for t in full):+.1f}" for i in range(size))
        mons = [m for t in teams for m in t]
        share = lambda k: f"{100 * sum(r[k] for r in some) / len(mons):.0f}%"
        lines.append(f"| {boss} | {len(some)} | {100 * mean([r['won'] for r in some]):.0f}% | {len(mons) / len(some):.1f} | {mean([r['average'] for r in some]):.1f} | {away} | "
                     + " | ".join(share(k) for k in ("first", "middle", "final", "single"))
                     + f" | {mean([int(m[2]) for m in mons]):.0f} | {100 * mean([int(m[3]) == 255 for m in mons]):.0f}% | {100 * mean([int(m[3]) >= 220 for m in mons]):.0f}% | {mean([int(m[6]) for m in mons]):.0f}% | {100 * mean([any(int(m[6]) < 100 for m in t) for t in teams]):.0f}% |")
    lines += ["", "## Who, with what, and how it was played", "",
              "Per team: **starter** (its line is on it), **guardians** of the trials, **legendaries**, a **Mega** Stone on the Pokémon it is for. **Advised**: teams with at least one "
              "of the Pokémon the mentor names for that Gym; how many of them on average, of how many; how many knew the TM he names with it. **Moves**: of a Pokémon's moves, how many "
              "can only come from a TM, and the share that are status moves. **Held**: the Pokémon with anything in their paws, and those with something that works in a fight. "
              "**Played**: the share of the fights left to the tool's `auto` (the best attack each turn, a switch only when nothing can hurt the foe, no items). "
              "**Healing**: the healing items in the bag, and those used in the fight.", "",
              "| Boss | starter | guardians | legendaries | Mega | advised | of | with its TM | TM moves | status | held | useful | auto | won by auto | won by hand | in the bag | used |", "|" + "---|" * 17]
    for boss in order:
        some = [r for r in rows if r["boss"] == boss]
        mons = [w.split("/") for r in some for w in r["slots"].split()]
        items = [m[1] for r in some for m in re.finditer(r" @(\w+)", r["team"])]
        known = [r for r in some if r["played"]]
        auto, hand = [r for r in known if r["played"] == "auto"], [r for r in known if r["played"] != "auto"]
        rate = lambda rs: f"{100 * mean([r['won'] for r in rs]):.0f}% of {len(rs)}" if rs else "-"
        gym = some[0]["advised_of"] or any(r["advised_of"] for r in some)
        lines.append(f"| {boss} | {100 * mean(['S/' in r['slots'] for r in some]):.0f}% | " + " | ".join(f"{mean([r[k] for r in some]):.2f}" for k in ("guardians", "legendaries", "mega"))
                     + (f" | {100 * mean([r['advised'] > 0 for r in some]):.0f}% | {mean([r['advised'] for r in some]):.1f} of {mean([r['advised_of'] for r in some]):.1f} | {mean([r['advised_tm'] for r in some]):.2f}" if gym else " | - | - | -")
                     + f" | {mean([int(m[4]) for m in mons]):.2f} | {100 * sum(r['status'] for r in some) / max(1, sum(r['moves'] for r in some)):.0f}% | {len(items) / len(some):.2f} | {sum(useful(i) != '' for i in items) / len(some):.2f}"
                     + f" | {100 * len(auto) / max(1, len(known)):.0f}% | {rate(auto)} | {rate(hand)} | {mean([r['bag_heal'] + r['bag_revive'] for r in known]):.1f} | {mean([len(r['used'].split()) for r in known]):.2f} |")
    return "\n".join(lines) + "\n"


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("tag", help="a round: the branches origin/claude/TAG-*")
    parser.add_argument("--no-fetch", action="store_true", help="read only what is here")
    args = parser.parse_args()
    if not args.no_fetch:  # with the branches' history: their earlier saves are the measure of effort and friendship
        subprocess.run(("git", "-C", str(ROOT), "fetch", "-q", "origin", f"+refs/heads/claude/{args.tag}-*:refs/remotes/origin/claude/{args.tag}-*"))
    rows = measure(args.tag)
    if not rows:
        sys.exit(f"no game of the round {args.tag} found")
    with open(RESULTS / f"real_teams_{args.tag}.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, rows[0], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)
    (RESULTS / f"real_teams_{args.tag}.md").write_text(report(args.tag, rows))
    print(f"{len(rows)} teams of {len({r['run'] for r in rows})} games: agents/results/real_teams_{args.tag}.csv and .md")


if __name__ == "__main__":
    main()
