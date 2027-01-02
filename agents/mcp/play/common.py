"""What the other modules share: names and tables read from the game's sources (moves, items, trainers, maps, flags,
the charmap), how text is decoded, and the settings from the PLAY_* environment variables that more than one reads.
Needs nothing from the other modules."""

import json
import os
import re
import struct
from pathlib import Path


REPO = Path(__file__).resolve().parents[3] / "app"  # the game's sources


def source(path: str) -> str:
    return (REPO / path).read_text()


def numbered(path: str, pattern: str) -> dict[int, str]:
    names: dict[int, str] = {}
    for name, number in re.findall(pattern, source(path), re.M):
        names.setdefault(int(number), name)
    return names


def counted(path: str, prefix: str) -> dict[int, str]:
    """A C enum's names by number, counting through the entries that give none (MOVE_HONE_CLAWS = MOVES_COUNT_GEN4)."""
    values, n = {}, 0
    for enum, name, value in re.findall(r"^(enum)\b|^\s+(\w+)(?: = (\w+))?,", source(path), re.M):
        if enum:  # each enum counts from 0: items.h's later ones gave numbers past the last item to "USE_MAIL"
            n = 0
            continue
        n = int(value) if value.isdigit() else values.get(value, n)
        values[name], n = n, n + 1
    names: dict[int, str] = {}
    for name, number in values.items():
        if name.startswith(prefix):
            names.setdefault(number, name[len(prefix):])
    return names


MOVE_NAMES = counted("include/constants/moves.h", "MOVE_")
# (counted: ORANGE MAIL and CHERI BERRY are given by name, = FIRST_MAIL_INDEX, and read as "199" and "514", TLS-075)
ITEM_NAMES = counted("include/constants/items.h", "ITEM_")
ITEM_IDS = {name: number for number, name in ITEM_NAMES.items()}
# Who each Mega Stone is for, by the names of the item and the species: {"VENUSAURITE": {"VENUSAUR"}, ...}
MEGA_STONES: dict[str, set[str]] = {}
for _species, _stone in re.findall(r"FORM_CHANGE_BATTLE_MEGA_EVOLUTION_ITEM,\s*SPECIES_(\w+?)_MEGA(?:_[XYZ])?,\s*ITEM_(\w+)",
                                   source("src/data/pokemon/form_change_tables.h")):
    MEGA_STONES.setdefault(_stone, set()).add({"FLOETTE": "FLOETTE_ETERNAL", "ZYGARDE": "ZYGARDE_COMPLETE"}.get(_species, _species))
# {a species: (the one it evolves from, how: "at Lv39", "with a THUNDER_STONE", or "" for another way)}
EVOLVES_FROM: dict[str, tuple[str, str]] = {}
for _path in sorted((REPO / "src/data/pokemon/species_info").glob("gen_*_families.h")):
    for _species, _info in re.findall(r"^    \[SPECIES_(\w+)\] =(.*?)(?=^    \[SPECIES_|\Z)", _path.read_text(), re.M | re.S):
        for _kind, _value, _into in re.findall(r"\{(EVO_\w+), (\w+), SPECIES_(\w+)", _info):
            _how = (f"at Lv{_value}" if _kind == "EVO_LEVEL" and _value.isdigit() and int(_value) else
                    f"with a {_value.removeprefix('ITEM_')}" if _kind == "EVO_ITEM" else "")
            EVOLVES_FROM.setdefault(_into, (_species, _how))
TRAINER_NAMES = numbered("include/constants/opponents.h", r"^#define TRAINER_(\w+)\s+(\d+)")
TRAINER_IDS = {name: number for number, name in TRAINER_NAMES.items()}
_groups = json.loads(source("data/maps/map_groups.json"))
MAP_FOLDERS = [_groups[group] for group in _groups["group_order"]]  # [group][number] -> folder in data/maps/
MAP_IDS = {json.loads(p.read_text())["id"]: p.parent.name for p in (REPO / "data/maps").glob("*/map.json")}
# The story's flags by name (the hide flags in the maps' object_events); only plain hex values, which is all of those
FLAG_IDS = {n: int(v, 16) for n, v in re.findall(r"^#define (FLAG_\w+)\s+(0x[0-9A-Fa-f]+)\b", source("include/constants/flags.h"), re.M)}
_DEFINES = dict(re.findall(r"^#define (\w+)[ \t]+([^/\n]*[^/\s])", source("include/constants/flags.h"), re.M))
_DEFINES["MAX_TRAINERS_COUNT"] = re.search(r"^#define MAX_TRAINERS_COUNT_EMERALD\s+(\d+)", source("include/constants/opponents.h"), re.M)[1]


def flag_number(name: str) -> int:
    """What a name of flags.h stands for, worked out from its sum (SYSTEM_FLAGS + 0x4): such numbers move when the
    trainers' range grows."""
    return eval(re.sub(r"\b[A-Za-z_]\w*", lambda found: str(flag_number(found[0])), _DEFINES[name]))


TRAINER_FLAGS = range(flag_number("TRAINER_FLAGS_START"), flag_number("TRAINER_FLAGS_END") + 1)
# ...and the flags behind the trainers' (the system's and the daily ones), which are sums
FLAG_IDS |= {n: flag_number(n) for n, sum_ in _DEFINES.items() if n.startswith("FLAG_") and re.match(r"\((SYSTEM_FLAGS|DAILY_FLAGS_START) \+", sum_)}

NUM_BADGES = flag_number("NUM_BADGES")  # the rows of gBadgeFlags (a STATIC_ASSERT in event_data.c holds them to it)
# A Badge's place on the road by its name, "STONE": 0 (enum BadgePlace): its row in gBadgeFlags
BADGE_PLACE = {name: place for place, name in enumerate(re.findall(
    r"\bBADGE_(\w+),", re.search(r"enum BadgePlace\s*\{(.*?)BADGE_PLACES", source("include/event_data.h"), re.S)[1]))}
# The place of the Badge that each field move asks for (gFieldMoveInfo): "SURF": 4
FIELD_BADGE = {move: BADGE_PLACE[badge] for move, badge in re.findall(
    r"\[FIELD_MOVE_(\w+)\] =\s*\{[^{}]*?\.arg = (?:IS_FRLG \? \d+ : )?BADGE_(\w+),", source("src/field_move.c"))}


def badge_flags(rom: bytes, offset: int) -> tuple[int, ...]:
    """The table gBadgeFlags as the built ROM holds it (`offset`: where in it): each Badge's flag, in road order. Never
    count from the first Badge's flag: a Badge's flag can be any."""
    return struct.unpack_from(f"<{NUM_BADGES}H", rom, offset)


VAR_IDS = {n: int(v, 16) for n, v in re.findall(r"^#define (VAR_\w+)\s+(0x[0-9A-Fa-f]+)\b", source("include/constants/vars.h"), re.M)}
CHARS: dict[int, str] = {0xFE: "\n", 0xFA: "\n", 0xFB: "\n", 0x53: "PK", 0x54: "MN"}  # (the PKMN sign read as ウエ: a run filed it as garbled text)
for _char, _code in re.findall(r"^'(.|\\.)'\s*= ([0-9A-F]{2})\s*$", source("charmap.txt"), re.M):
    CHARS.setdefault(int(_code, 16), _char)  # the first wins: the Latin letters come before the Japanese ones that share codes
# Codes the Latin font draws otherwise than the Japanese letter the charmap names first (TLS-075): the blank that pads a
# number (CHAR_SPACER: the summary's stats read as "ラ19 ラ14"), {POKEBLOCK}'s five glyphs, one word ("オカキクケ"), and the
# other signs the charmap names (LV, the arrows, the zero-width space, French superscripts).
CHARS.update({0x77: " ", 0x55: "POKéBLOCK", 0x56: "", 0x57: "", 0x58: "", 0x59: "", 0x34: "Lv", 0x38: "↓", 0x3A: "",
              0x79: "↑", 0x7A: "↓", 0x7B: "←", 0x7C: "→", 0x2C: "ᵉʳ", 0x84: "ᵉ", 0xA0: "ʳᵉ"})
# Signs of two bytes (F8 a button's picture, F9 an extra sign): read one byte at a time, "met at Lv6" was "met at È6".
SYMBOLS = {(0xF9, 0x05): "Lv", (0xF9, 0x06): "PP", (0xF9, 0x07): "ID", (0xF9, 0x08): "No",
           **{(0xF8, number): button for number, button in enumerate(("A", "B", "L", "R", "START", "SELECT"))}}
STEPS = {"U": (0, -1, "NORTH"), "D": (0, 1, "SOUTH"), "L": (-1, 0, "WEST"), "R": (1, 0, "EAST")}
BUTTON = {"U": "UP", "D": "DOWN", "L": "LEFT", "R": "RIGHT"}
OPPOSITE = {"NORTH": "SOUTH", "SOUTH": "NORTH", "EAST": "WEST", "WEST": "EAST"}


def decode(data: bytes) -> str:
    """The game's text bytes as ordinary text, up to the end marker."""
    out, i = [], 0
    while i < len(data) and data[i] != 0xFF:
        byte = data[i]
        if byte == 0xFC:  # a control code (colour, pause…): skip it and its arguments
            i += 1 + {1: 1, 2: 1, 3: 1, 4: 3, 5: 1, 6: 1, 8: 1, 0xB: 2, 0x10: 2, 0x11: 1, 0x12: 1, 0x13: 1, 0x14: 1}.get(data[i + 1] if i + 1 < len(data) else 0, 0)
        elif byte in (0xF8, 0xF9):
            i += 1
            out.append(SYMBOLS.get((byte, data[i] if i < len(data) else 0), ""))
        else:
            out.append(CHARS.get(byte, ""))
        i += 1
    return " ".join("".join(out).replace("~", " ").split())  # (~ is the game's unbreakable space)


def _braille() -> dict[bytes, str]:
    """{a braille sign's bytes as the game holds them: what it spells}. Braille has codes of its own (BRAILLE_CHAR_*),
    which read as ordinary text are nonsense ("Ôç ぅá ÒÌëÌわ" for GO UP HERE, TLS-062)."""
    codes = dict(re.findall(r"^#define BRAILLE_CHAR_(\w+)\s+(0x[0-9A-F]{2})", source("include/constants/characters.h"), re.M))
    marks = {" ": "SPACE", ",": "COMMA", ".": "PERIOD", "?": "QUESTION_MARK", "!": "EXCL_MARK", ":": "COLON", ";": "SEMICOLON",
             "-": "HYPHEN", "/": "SLASH", "(": "PAREN", ")": "PAREN", "'": "APOSTROPHE"}
    signs = {}
    for block in re.findall(r'(?:^\t\.braille ".*"\n)+', source("data/text/braille.inc"), re.M):
        text = "".join(re.findall(r'"(.*)"', block)).removesuffix("$").replace("\\n", "\n")
        if all(c == "\n" or marks.get(c, c.upper()) in codes for c in text):  # (no sign has figures, which have a mark of their own)
            signs[bytes(0xFE if c == "\n" else int(codes[marks.get(c, c.upper())], 16) for c in text)] = " ".join(text.split())
    return signs


BRAILLE = _braille()


OUTCOMES = {1: "won", 2: "lost", 3: "drew", 4: "ran", 5: "teleported", 6: "foe fled", 7: "caught"}
# A trip or `train` hands back after this, to be called again: the client moves a call to the background at 120 s and
# the next ones hang behind it (TLS-038), and 30-minute calls (Dec 17) got sessions killed.
CALL_SECONDS = 90
UNTIL_BADGES = int(os.environ.get("PLAY_UNTIL_BADGES", str(NUM_BADGES + 1)))  # a trial run ends at this many badges (playthrough.py --until)
ASK_HINTS = os.environ.get("PLAY_HINTS") == "ask"  # the story's hints only through `hint`, which writes down where one was needed
# Gym Leaders, the League, the rival, Wally and the villains' bosses: `fight_trainers` leaves them to the player.
BOSS = re.compile(r"(ROXANNE|BRAWLY|WATTSON|FLANNERY|NORMAN|WINONA|TATE_AND_LIZA|JUAN|SIDNEY|PHOEBE|GLACIA|DRAKE|WALLACE|STEVEN|MAXIE|ARCHIE|MAY|BRENDAN|WALLY)(_|$)")

LEADER = re.compile(r"(ROXANNE|BRAWLY|WATTSON|FLANNERY|NORMAN|WINONA|TATE_AND_LIZA|JUAN|SIDNEY|PHOEBE|GLACIA|DRAKE|WALLACE|STEVEN)(_|$)")

MENTOR = re.compile(r"Common_EventScript_(GymTip|Mentor)_")
# TM05 -> "TM05 Mud Shot": by number alone, agents took this hack's TMs for Emerald's and reported wrong labels (Dec 18)
TM_MOVES = [m.replace("_", " ").title() for m in re.findall(r"F\((\w+)\)", source("include/constants/tms_hms.h"))]


def item_text(item: int) -> str:
    name = ITEM_NAMES.get(item, str(item))
    tm = re.fullmatch(r"(TM|HM)0*(\d+)", name)
    if not tm:
        return name
    number = int(tm[2]) - 1 + (100 if tm[1] == "HM" else 0)
    return f"{name} {TM_MOVES[number]}" if number < len(TM_MOVES) else name


def clock(seconds: int) -> str:
    return f"{seconds // 3600}:{seconds % 3600 // 60:02d}"


def is_mega(species: str) -> bool:
    """Is this species' name that of a Mega form? (VENUSAUR_MEGA, CHARIZARD_MEGA_X; not MEGANIUM or YANMEGA)"""
    return bool(re.search(r"_MEGA(_[XYZ])?$", species))


def squash(text: str) -> str:
    return re.sub("[^a-z0-9]", "", text.lower())
