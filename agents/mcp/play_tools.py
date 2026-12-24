"""Tools for agents that play the whole game the way a player does (the playthrough runs, T4).

mcp_server.py's first tools are a gamepad and a camera: press, wait, screenshot. A full game played
with only those takes hundreds of thousands of calls. The tools here raise the level without
giving the agent anything a player doesn't have:
  - what is on screen arrives as text (state, look, the dialogue that was shown);
  - a walk is one call (walk_to finds the route, harness.lua's `path` walks it);
  - the waiting is done here (advance presses A through text and stops at every real decision).
Everything still goes through the buttons. Nothing here writes the game's memory.

It also keeps the books for each run, in agents/runs/NAME/:
  battles.csv   one row per battle: who, the party, the result, the game's own play time
  status.json   badges, play time, whether the run is done or stuck (playthrough.py reads it)
  journal.md    the agent's notes, so a new session can pick up after a crash
  bugs.md       what the agent reported, with a picture, a snapshot and the save of the moment (states/bug-N.*)
  album/        a picture of everything seen for the first time, listed in album.csv (album.py makes sheets of them)

HOW IT READS THE GAME
  Addresses come from the build (game.map and game.syms, copied into the run's folder), and the
  layout of the game's structs from gMonotypeHarnessInfo (src/monotype.c), a table the compiler
  fills in. So a change to a struct can't silently shift what is read here.
"""

import csv
import heapq
import io
import itertools
import inspect
import json
import os
import re
import shutil
import struct
import threading
import time
import zlib
from collections import deque
from functools import lru_cache
from pathlib import Path

REPO = Path(__file__).resolve().parents[2] / "app"  # the game's sources
gba = None  # mcp_server, set by register(): importing it here would load a second copy of it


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
    for name, value in re.findall(r"^\s+(\w+)(?: = (\w+))?,", source(path), re.M):
        n = int(value) if value.isdigit() else values.get(value, n)
        values[name], n = n, n + 1
    names: dict[int, str] = {}
    for name, number in values.items():
        if name.startswith(prefix):
            names.setdefault(number, name[len(prefix):])
    return names


MOVE_NAMES = counted("include/constants/moves.h", "MOVE_")
ITEM_NAMES = numbered("include/constants/items.h", r"^\s+ITEM_(\w+) = (\d+),")
ITEM_IDS = {name: number for number, name in ITEM_NAMES.items()}
LEAGUE_HALL = "EverGrandeCity_PokemonLeague_1F"
# One screen a Badge to look at with a designer's eye (user, Dec 23): each run begins at another one, so 54 runs see each about 50 times.
UI_SCREENS = ("the START menu", "the party screen and the menu on one Pokémon", "a Pokémon's summary, every page", "the bag, two pockets",
              "the battle screen with FIGHT open (in your next battle)", "a Pokédex entry, every page", "the quest log (START, QUESTS)",
              "the DexNav", "the PC's boxes (in a Pokémon Center)", "a shop's list (in a Mart)", "the PokéNav's map", "the trainer card and the Options (look, change nothing)")
TM_CLERK = {name.replace("_", "") for name in re.findall(r"ITEM_(\w+)", source("data/scripts/tm_shop.inc"))}  # what the Marts' second clerk can have
BAG_POCKET = {"Items": 0, "Poké Balls": 1, "TMs": 2, "Berries": 3, "Key Items": 4}  # enum Pocket: the order the bag screen shows them
TRAINER_NAMES = numbered("include/constants/opponents.h", r"^#define TRAINER_(\w+)\s+(\d+)")
TRAINER_IDS = {name: number for number, name in TRAINER_NAMES.items()}
BEHAVIOURS = re.findall(r"^\s+(MB_\w+),", source("include/constants/metatile_behaviors.h"), re.M)  # in enum order
_groups = json.loads(source("data/maps/map_groups.json"))
MAP_FOLDERS = [_groups[group] for group in _groups["group_order"]]  # [group][number] -> folder in data/maps/
MAP_IDS = {json.loads(p.read_text())["id"]: p.parent.name for p in (REPO / "data/maps").glob("*/map.json")}
# The story's flags by name (the hide flags in the maps' object_events); only plain hex values, which is all of them
FLAG_IDS = {n: int(v, 16) for n, v in re.findall(r"^#define (FLAG_\w+)\s+(0x[0-9A-Fa-f]+)\b", source("include/constants/flags.h"), re.M)}
LAYOUTS = {l["id"]: l for l in json.loads(source("data/layouts/layouts.json"))["layouts"] if "id" in l}
CHARS: dict[int, str] = {0xFE: "\n", 0xFA: "\n", 0xFB: "\n", 0x53: "PK", 0x54: "MN"}  # (the PKMN sign read as ウエ: a run filed it as garbled text)
for _char, _code in re.findall(r"^'(.|\\.)'\s*= ([0-9A-F]{2})\s*$", source("charmap.txt"), re.M):
    CHARS.setdefault(int(_code, 16), _char)  # the first wins: the Latin letters come before the Japanese ones that share codes
STEPS = {"U": (0, -1, "NORTH"), "D": (0, 1, "SOUTH"), "L": (-1, 0, "WEST"), "R": (1, 0, "EAST")}
BUTTON = {"U": "UP", "D": "DOWN", "L": "LEFT", "R": "RIGHT"}
OPPOSITE = {"NORTH": "SOUTH", "SOUTH": "NORTH", "EAST": "WEST", "WEST": "EAST"}
OUTCOMES = {1: "won", 2: "lost", 3: "drew", 4: "ran", 5: "teleported", 6: "foe fled", 7: "caught"}
STATUS = ((0x07, "asleep"), (0x08, "poisoned"), (0x10, "burned"), (0x20, "frozen"), (0x40, "paralyzed"), (0x80, "badly poisoned"))
# The order of the four 12-byte blocks in a Pokémon's data, by personality % 24 (sSubstructOffsets in src/pokemon.c).
BLOCK_ORDER = [[0, 0, 0, 0, 0, 0, 1, 1, 2, 3, 2, 3, 1, 1, 2, 3, 2, 3, 1, 1, 2, 3, 2, 3],
               [1, 1, 2, 3, 2, 3, 0, 0, 0, 0, 0, 0, 2, 3, 1, 1, 3, 2, 2, 3, 1, 1, 3, 2]]
# The stuck rule: losses to one trainer, play time without progress (the launcher sets a shorter one: with the
# tools playing the routine, half an hour without a new trainer, level or place is a finding, not a slow patch).
STUCK_LOSSES, STUCK_SECONDS = 5, 60 * int(os.environ.get("PLAY_STUCK_MINUTES", "120"))
NUDGE_SECONDS = STUCK_SECONDS // 4          # play time without progress before the tools say so
CALL_SECONDS = 240  # fight_trainers and train hand back after this: 30-minute calls (Dec 17) got sessions killed
UNTIL_BADGES = int(os.environ.get("PLAY_UNTIL_BADGES", "9"))  # a trial run ends at this many badges (playthrough.py --until)
# EVOSTATE_REPLACE_MOVE's number in the evolution scene's list of states
EVO_REPLACE_MOVE = re.findall(r"^\s+(EVOSTATE_\w+),", source("src/evolution_scene.c"), re.M).index("EVOSTATE_REPLACE_MOVE")
PC_OPTIONS = re.findall(r"OPTION_\w+", re.search(r"OW_PC_MOVE_ORDER >= GEN_7\n(.*?)#endif" if "OW_PC_MOVE_ORDER            GEN_LATEST" in source("include/config/overworld.h")
                                                  else r"OW_PC_MOVE_ORDER <= GEN_3\n(.*?)#elif", source("src/pokemon_storage_system.c"), re.S)[1])
PICTURES = os.environ.get("PLAY_PICTURES") == "1"  # the player is shown the pictures of new places, bosses, catches and evolutions
ASK_HINTS = os.environ.get("PLAY_HINTS") == "ask"  # the story's hints only through `hint`, which writes down where one was needed
OFF_JOURNEY = re.compile(r"_Frlg$|BattleFrontier|TrainerHill|BattleTent|Contest|SecretBase|UnionRoom|BattleColosseum|RecordCorner|TradeCenter|CableClub")
MENU_TASK = re.compile(r"YesNo|Multichoice|ListMenu|Input|Shop|StartMenu|ScrollingMultichoice")


def decode(data: bytes) -> str:
    """The game's text bytes as ordinary text, up to the end marker."""
    out, i = [], 0
    while i < len(data) and data[i] != 0xFF:
        byte = data[i]
        if byte == 0xFC:  # a control code (colour, pause…): skip it and its arguments
            i += 1 + {1: 1, 2: 1, 3: 1, 4: 3, 5: 1, 6: 1, 8: 1, 0xB: 2, 0x10: 2, 0x11: 1, 0x12: 1, 0x13: 1, 0x14: 1}.get(data[i + 1] if i + 1 < len(data) else 0, 0)
        else:
            out.append(CHARS.get(byte, ""))
        i += 1
    return " ".join("".join(out).replace("~", " ").split())  # (~ is the game's unbreakable space)


# ---------------------------------------------------------------------------
# Maps: what can be walked on
# ---------------------------------------------------------------------------

CURRENTS = {"MB_EASTWARD_CURRENT": (1, 0), "MB_WESTWARD_CURRENT": (-1, 0), "MB_NORTHWARD_CURRENT": (0, -1), "MB_SOUTHWARD_CURRENT": (0, 1)}

def ice_path(ice: set, start: tuple, end: tuple) -> str | None:
    """The steps of a walk over every tile of `ice` once, from start to end (Juan's Gym: floors of 7, 19 and 38 tiles).
    Depth first; a branch is dropped as soon as the tiles left are no longer in one piece with the end among them."""
    seen, steps = {start}, []

    def whole(at: tuple) -> bool:
        left = ice - seen
        if not left:
            return at == end
        if at == end or end not in left:
            return False
        reach, queue = set(), [at]
        while queue:
            x, y = queue.pop()
            for dx, dy, _ in STEPS.values():
                if (x + dx, y + dy) in left and (x + dx, y + dy) not in reach:
                    reach.add((x + dx, y + dy))
                    queue.append((x + dx, y + dy))
        return reach == left

    def search(at: tuple) -> bool:
        if len(seen) == len(ice):
            return at == end
        for letter, (dx, dy, _) in STEPS.items():
            there = (at[0] + dx, at[1] + dy)
            if there in ice and there not in seen:
                seen.add(there)
                steps.append(letter)
                if whole(there) and search(there):
                    return True
                seen.discard(there)
                steps.pop()
        return False

    return "".join(steps) if start in ice and end in ice and search(start) else None


DYNAMIC: list = []  # [(folder, x, y)]: where a MAP_DYNAMIC door leads in the game being played (the storm caves' way out)
SKY_CRACKED: list = []  # non-empty once VAR_SKY_PILLAR_STATE >= 2 in the game being played


class Area:
    """One map's tiles, and the people, doors and signs its map.json puts on it."""

    def __init__(self, folder: str):
        self.folder = folder
        self.json = json.loads(source(f"data/maps/{folder}/map.json"))
        # Route 131's script always swaps in the layout with the Sky Pillar's island (setmaplayoutindex).
        # The Sky Pillar's floors are whole on the story's climb (the _CLEAN layouts, while VAR_SKY_PILLAR_STATE < 2): the
        # planner read the cracked ones, and four runs found "no way" to 5F (Dec 18).
        # After Sootopolis's scene the cracked floors are back (SKY_CRACKED, set by Game.refresh): no way up without the Mach Bike.
        clean = self.json["layout"] + "_CLEAN" if folder.startswith("SkyPillar_") and not SKY_CRACKED else ""
        layout = LAYOUTS["LAYOUT_ROUTE131_SKY_PILLAR" if folder == "Route131" else clean if clean in LAYOUTS else self.json["layout"]]
        self.width, self.height = layout["width"], layout["height"]
        self.blocks = (REPO / layout["blockdata_filepath"]).read_bytes()
        self.attributes = [self.tileset(layout[key]) for key in ("primary_tileset", "secondary_tileset")]
        script = source(f"data/maps/{folder}/scripts.inc") if (REPO / f"data/maps/{folder}/scripts.inc").exists() else ""
        # Which trainer each script fights: the first trainerbattle after the script's label.
        self.trainers: dict[str, str] = {}
        for label, body in re.findall(r"^(\w+)::?\n((?:(?!^\w+::?$).*\n)*)", script, re.M):
            fight = re.search(r"^\ttrainerbattle\w*\s+TRAINER_(\w+)", body, re.M)
            if fight:
                self.trainers[label] = fight.group(1)
        # What stands in the way whenever the map is entered: trees to cut, rocks, boulders, and people who never move or leave.
        # Trees and rocks can be cleared (Cut, Rock Smash) once the Badge allows: {tile: which}.
        self.clearable = {(o["x"], o["y"]): re.search("CUTTABLE_TREE|BREAKABLE_ROCK", o["graphics_id"]).group()
                          for o in self.json.get("object_events", []) if re.search("CUTTABLE_TREE|BREAKABLE_ROCK", o["graphics_id"])}
        self.fixed = {(o["x"], o["y"]) for o in self.json.get("object_events", [])
                      if "PUSHABLE_BOULDER" in o["graphics_id"]
                      or o["flag"] == "0" and re.search("MOVEMENT_TYPE_(FACE|LOOK_AROUND|NONE)", o["movement_type"])}
        self.sand = {(c["x"], c["y"]) for c in self.json.get("coord_events", []) if "ViciousSandstorm" in c.get("script", "")}
        self.boulders = {(o["x"], o["y"]) for o in self.json.get("object_events", []) if "PUSHABLE_BOULDER" in o["graphics_id"]}
        # Cracked floor (Sky Pillar, Granite Cave, Mirage Tower): on foot it gives way and you land on the floor below, on
        # the same tile (setholewarp). The Sky Pillar's way up is through one: fall from 4F into 3F's closed room.
        fall = re.search(r"setholewarp (MAP_\w+)", script)
        self.fall = MAP_IDS.get(fall.group(1), "") if fall else ""
        self.cracks = {(x, y) for y in range(self.height) for x in range(self.width) if self.tile(x, y)[2] == "MB_CRACKED_FLOOR"} if self.fall else set()
        self.reached: dict = {}
        self.underwater = self.json.get("map_type") == "MAP_TYPE_UNDERWATER"
        # Where Dive takes you from here: the map below (or above) at the same tile, or the one spot a script names.
        self.dive = [(MAP_IDS[c["map"]], None) for c in self.json.get("connections") or [] if c["direction"] in ("dive", "emerge") and c["map"] in MAP_IDS]
        self.dive += [(MAP_IDS[m], (int(x), int(y))) for m, x, y in re.findall(r"^\tsetdivewarp (\w+), (\d+), (\d+)", script, re.M) if m in MAP_IDS]
        self.pools: dict = {}

    @staticmethod
    def tileset(name: str) -> bytes:
        folder = re.sub(r"(?<!^)(?=[A-Z])", "_", name.removeprefix("gTileset_")).lower()
        return next(p for p in (REPO / "data/tilesets").glob(f"*/{folder}/metatile_attributes.bin")).read_bytes()

    def inside(self, x: int, y: int) -> bool:
        return 0 <= x < self.width and 0 <= y < self.height

    def tile(self, x: int, y: int) -> tuple[int, int, str]:
        """Collision (0: free), elevation and behaviour of a tile."""
        block = struct.unpack_from("<H", self.blocks, 2 * (y * self.width + x))[0]
        metatile = block & 0x3FF
        behaviour = self.attributes[metatile >= 512][2 * (metatile % 512)]
        return (block >> 10) & 3, block >> 12, BEHAVIOURS[behaviour] if behaviour < len(BEHAVIOURS) else "MB_?"

    def water(self, x: int, y: int) -> bool:
        behaviour = self.tile(x, y)[2]
        # the two water warps are surfable too (TILE_FLAG_SURFABLE): without them the Aqua Hideout had no way out (Dec 17)
        return behaviour in CURRENTS or behaviour in ("MB_WATER_DOOR", "MB_WATER_SOUTH_ARROW_WARP") or (16 <= BEHAVIOURS.index(behaviour) <= 21 if behaviour in BEHAVIOURS else False)

    def drift(self, x: int, y: int) -> tuple | None:
        """Where a water current (Seafloor Cavern, Route 134) leaves someone who surfs onto this tile, as
        (x, y, level, surfing): carried along until still water, a wall, or a shore, which it puts you on.
        None for a ring of currents."""
        for _ in range(200):
            if self.tile(x, y)[2] not in CURRENTS:
                return x, y, self.tile(x, y)[1], True
            cx, cy = x + CURRENTS[self.tile(x, y)[2]][0], y + CURRENTS[self.tile(x, y)[2]][1]
            if not self.inside(cx, cy) or self.tile(cx, cy)[0] or not self.water(cx, cy) and self.tile(cx, cy)[1] != 3:
                return x, y, self.tile(x, y)[1], True
            if not self.water(cx, cy):
                return cx, cy, 3, False
            x, y = cx, cy
        return None

    def step(self, x: int, y: int, elevation: int, surfing: bool, letter: str, taken: set, can: frozenset):
        """Where one step in a direction ends (a ledge carries you two tiles) and how it is made, or None if the
        game won't allow it. A lower-case letter is a step that needs a field move first (Surf from the shore,
        Cut, Rock Smash, Waterfall): face that way, press A, say Yes. `can` names the field moves the Badges allow."""
        dx, dy, compass = STEPS[letter]
        nx, ny = x + dx, y + dy
        if not self.inside(nx, ny) or (nx, ny) in taken:
            return None
        (_, from_elevation, here), (collision, tile_elevation, behaviour) = self.tile(x, y), self.tile(nx, ny)
        if here == f"MB_IMPASSABLE_{compass}" or behaviour == f"MB_IMPASSABLE_{OPPOSITE[compass]}":
            return None
        if (nx, ny) in self.clearable and self.clearable[(nx, ny)] not in can:
            return None
        if (nx, ny) in self.sand and "GO_GOGGLES" not in can:
            return None  # Route 111's desert: "The sandstorm is vicious" turns you back (five runs looped at (11, 62))
        if behaviour == "MB_MUDDY_SLOPE" and letter == "U":
            return None  # Route 119's slopes: only the Mach Bike climbs them, on foot you slide back
        if behaviour == "MB_BUMPY_SLOPE" and letter != "D":
            return None  # Jagged Pass: only the Acro Bike hops up its slopes (six runs looped from the Magma Hideout up to Mt. Chimney, Dec 20)
        if behaviour in ("MB_THIN_ICE", "MB_CRACKED_ICE") or behaviour == "MB_SLIDE_SOUTH" and letter != "D":
            return None  # Juan's Gym: ice breaks on the second step (`sootopolis` walks each floor), and its slides only go down
        if behaviour == "MB_WATERFALL":  # up it with the move, down it by drifting; either way to its far end
            if not surfing or letter not in "UD" or letter == "U" and "WATERFALL" not in can:
                return None
            while self.inside(nx, ny) and self.tile(nx, ny)[2] == "MB_WATERFALL":
                ny += dy
            if not self.inside(nx, ny) or self.tile(nx, ny)[0] or not self.water(nx, ny):
                return None
            return (nx, ny, self.tile(nx, ny)[1], True), letter.lower() if letter == "U" else letter
        if behaviour.startswith("MB_JUMP_"):
            lx, ly = nx + dx, ny + dy
            if surfing or behaviour != f"MB_JUMP_{compass}" or not self.inside(lx, ly) or self.tile(lx, ly)[0] or (lx, ly) in taken:
                return None
            return (lx, ly, elevation if self.tile(lx, ly)[1] == 15 else self.tile(lx, ly)[1], False), letter
        if collision and not (letter == "U" and behaviour.endswith("_DOOR")):
            return None  # a wall. (A door is one too, except to someone walking up into it.)
        # A surfer passes under a bridge (Route 110's Cycling Road, Routes 119 and 120): its tiles are no water, but at
        # level 1 or 15 they neither stop nor land you. (Electric's first guardian waits past one: "no way", Dec 18.)
        water = self.water(nx, ny) or surfing and behaviour.startswith("MB_BRIDGE_OVER") and tile_elevation in (1, 15)
        if water != surfing:  # the shore: Surf starts from level 3 only, and you can only land on level 3
            if water and not ("SURF" in can and elevation == 3) or not water and tile_elevation != 3:
                return None
            if not water:
                return (nx, ny, tile_elevation, False), letter
            end = self.drift(nx, ny)
            return end and (end, letter.lower())
        if behaviour in CURRENTS:
            end = self.drift(nx, ny)
            return end and (end, letter)
        if tile_elevation not in (0, 15) and elevation not in (0, tile_elevation):
            return None  # another level: under a bridge, beside a raised path
        # As ObjectEventUpdateElevation does: you take the tile's level (0 on stairs and ladders, which lets you
        # onto any level next), unless this tile or the last is a 15, which leaves you as you were.
        return (nx, ny, elevation if 15 in (tile_elevation, from_elevation) else tile_elevation, surfing), letter.lower() if (nx, ny) in self.clearable else letter

    def reach(self, start: tuple[int, int], elevation: int, surfing: bool, taken: set | None = None, avoid: set = frozenset(), can: frozenset = frozenset()) -> dict:
        """Every place that can be walked to, nearest first: {(x, y, elevation, surfing): (the place before, the step, steps so far)}.
        taken: tiles people stand on (None: the map's fixed obstacles, and the answer is kept).
        avoid: steps the game refused on an earlier try."""
        if self.underwater:
            elevation = 3  # the sea floor: arriving by a dive or a cave mouth gave 0 or 1, and the planner saw one tile (Dec 17)
        first = (*start, elevation, surfing)
        key = (first, can)
        if taken is None and key in self.reached:
            return self.reached[key]
        came = {first: (None, "", 0)}
        queue = deque([first])
        # holes and warp pads (Lavaridge Gym, Aqua Hideout): stepping on one warps you, so a walk ends there (Dec 17)
        holes = {(w["x"], w["y"]) for w in self.json.get("warp_events", []) if self.inside(w["x"], w["y"]) and self.tile(w["x"], w["y"])[2] in STEP_ON_WARPS} | self.cracks
        while queue:
            here = queue.popleft()
            for letter in STEPS:
                if (here[0], here[1], letter) in avoid:
                    continue
                # With Strength's Badge the boulders of maps ahead don't close the road: `go` takes them off the map when it
                # gets there. (From the Seafloor Cavern's entrance there was "no way" to its bottom: three runs, Dec 17.)
                there = self.step(*here, letter, (self.fixed - self.boulders if "PUSHABLE_BOULDER" in can else self.fixed) if taken is None else taken, can)
                if there and there[0] not in came:
                    came[there[0]] = (here, there[1], came[here][2] + 1)
                    if there[0][:2] not in holes:
                        queue.append(there[0])
        if taken is None:
            self.reached[key] = came
        return came

    @staticmethod
    def steps_to(came: dict, place: tuple) -> str:
        steps = ""
        while came[place][0]:
            steps = came[place][1] + steps
            place = came[place][0]
        return steps

    def beside(self, came: dict, target: tuple[int, int]):
        """The nearest place from which target is reached: on it (""), or next to it or across a counter from it
        (the way to face) when it can't be stood on. None if there is none."""
        stand = {(n[0], n[1]) for n in came}
        for place in came:
            x, y = place[0], place[1]
            if (x, y) == target:
                return place, ""
            if place[3] and self.inside(*target) and not self.water(*target):
                continue  # from the water nobody on land answers (another level): land first (Route 110's guardian, Dec 18)
            for letter, (dx, dy, _) in STEPS.items():
                if (x + dx, y + dy) == target and target not in stand:
                    return place, letter
                if (x + 2 * dx, y + 2 * dy) == target and self.inside(x + dx, y + dy) and self.tile(x + dx, y + dy)[2] == "MB_COUNTER":
                    return place, letter
        return None

    def route(self, start: tuple[int, int], elevation: int, target: tuple[int, int], surfing: bool, taken: set, avoid: set, can: frozenset = frozenset()):
        """(steps, the way to face at the end, True) to target or to a tile beside it. If it can't be reached:
        (steps, "", False) to the reachable tile nearest to it."""
        came = self.reach(start, elevation, surfing, taken, avoid, can)
        found = self.beside(came, target)
        if found:
            return self.steps_to(came, found[0]), found[1], True
        nearest = min(came, key=lambda n: abs(n[0] - target[0]) + abs(n[1] - target[1]))
        return self.steps_to(came, nearest), "", False

    def pool(self, x: int, y: int) -> tuple[int, int] | None:
        """Which stretch of water (or, under water, of sea floor) a tile belongs to: its first tile. None for a wall.
        Dive leads from any tile of one stretch to the same stretch below, so one way down per stretch is enough."""
        def open(x: int, y: int) -> bool:
            return self.inside(x, y) and not self.tile(x, y)[0] and (self.underwater or self.water(x, y))
        if (x, y) not in self.pools and open(x, y):
            queue = deque([(x, y)])
            self.pools[(x, y)] = (x, y)
            while queue:
                cx, cy = queue.popleft()
                for dx, dy, _ in STEPS.values():
                    if (cx + dx, cy + dy) not in self.pools and open(cx + dx, cy + dy):
                        self.pools[(cx + dx, cy + dy)] = (x, y)
                        queue.append((cx + dx, cy + dy))
        return self.pools.get((x, y))

    def ways_out(self, came: dict, can: frozenset = frozenset()):
        """Doors and map edges among the places in `came`: (place, the last step to take or "", the map it leads to, x, y there).
        The step "b" is Dive, down or back up: press B and say Yes."""
        warps = {(w["x"], w["y"]): w for w in self.json.get("warp_events", [])}
        # where a map has holes (Lavaridge Gym), warps on plain floor only mark where a fall lands: they never fire (Dec 17)
        if any(self.inside(*spot) and self.tile(*spot)[2] in STEP_ON_WARPS for spot in warps):
            warps = {spot: w for spot, w in warps.items() if self.tile(*spot)[2] != "MB_NORMAL"}
        # a warp on plain water never fires: of the Aqua Hideout's two way-out tiles only one is a cave mouth (Steel waited there, Dec 17)
        warps = {spot: w for spot, w in warps.items() if not (self.inside(*spot) and self.water(*spot) and not re.search("WARP|DOOR", self.tile(*spot)[2]))}
        dived = set()
        for place in came:
            x, y = place[0], place[1]
            for there, spot in self.dive if "DIVE" in can else []:
                b, behaviour = area(there), self.tile(x, y)[2]
                tx, ty = spot or (x, y)
                if (behaviour in ("MB_NO_SURFACING", "MB_SEAWEED_NO_SURFACING") or "WARP" in behaviour or "DOOR" in behaviour if self.underwater else  # (not on the cave mouth's own tile)
                        not place[3] or behaviour not in ("MB_INTERIOR_DEEP_WATER", "MB_DEEP_WATER", "MB_SOOTOPOLIS_DEEP_WATER")):
                    continue
                if b.pool(tx, ty) and (there, b.pool(tx, ty)) not in dived:
                    dived.add((there, b.pool(tx, ty)))
                    yield place, "b", there, tx, ty
            if (x, y) in self.cracks:
                yield place, "", self.fall, x, y
            w = warps.get((x, y))
            # Only the storm caves: Lilycove's store elevator also leads to MAP_DYNAMIC, and the plan rode it to wherever the
            # last dynamic warp pointed (Littleroot): `go` from Lilycove looped through the Move Deleter's house (five runs, Dec 20).
            if w and w["dest_map"] == "MAP_DYNAMIC" and DYNAMIC and self.folder in ("TerraCave_Entrance", "Underwater_MarineCave"):
                yield place, "", *DYNAMIC[0]
            if w and w["dest_map"] in MAP_IDS:
                there = area(MAP_IDS[w["dest_map"]]).json.get("warp_events", [])
                if int(w["dest_warp_id"]) < len(there):
                    yield place, "", MAP_IDS[w["dest_map"]], there[int(w["dest_warp_id"])]["x"], there[int(w["dest_warp_id"])]["y"]
            for stand, key, there, spot in RIDES.get(self.folder, ()):
                if (x, y) == stand and (self.folder, stand) not in LOCKED:
                    yield place, key, there, *spot
            for c in self.json.get("connections") or []:
                if c["map"] not in MAP_IDS:
                    continue
                b, off, d = area(MAP_IDS[c["map"]]), c["offset"], c["direction"]
                if d == "up" and y == 0:
                    yield place, "U", b.folder, x - off, b.height - 1
                elif d == "down" and y == self.height - 1:
                    yield place, "D", b.folder, x - off, 0
                elif d == "left" and x == 0:
                    yield place, "L", b.folder, b.width - 1, y - off
                elif d == "right" and x == self.width - 1:
                    yield place, "R", b.folder, 0, y - off


def plan(folder: str, start: tuple, taken: set, can: frozenset, arrived):
    """The way across maps, by the fewest steps: the first leg as (x, y, last step, the next map), or () if the
    start already satisfies `arrived(area, came)`, or None if there is no way."""
    count = itertools.count()
    heap, seen = [(0, next(count), folder, start, None)], set()
    while heap:
        cost, _, name, place, first = heapq.heappop(heap)
        if (name, place) in seen:
            continue
        seen.add((name, place))
        a = area(name)
        came = a.reach(place[:2], place[2], place[3], taken if first is None else None, can=can)
        if arrived(a, came) and (first is not None or name == folder):
            return first or ()
        for exit, step, there, x, y in a.ways_out(came, can):
            b = area(there)
            if there not in journey() or not b.inside(x, y) or b.tile(x, y)[0] and not b.tile(x, y)[2].endswith("_DOOR"):
                continue
            water = b.water(x, y)
            if step in "UDLR" and step and water != exit[3]:
                continue  # a map edge is crossed as you are: on foot onto land, surfing onto water
            elevation = b.tile(x, y)[1]
            leg = first or (exit[0], exit[1], step, there)
            heapq.heappush(heap, (cost + came[exit][2] + 2, next(count), there, (x, y, exit[2] if elevation == 15 else elevation, water), leg))
    return None


@lru_cache(maxsize=None)
def area(folder: str) -> Area:
    return Area(folder)


@lru_cache(maxsize=None)
def journey() -> list[str]:
    """The maps of the trip to the Hall of Fame: not the Frontier, the link rooms or the other region's maps."""
    hoenn = set(_groups["group_order"]) - {g for g in _groups["group_order"] if "Frlg" in g}
    return sorted(f for g in hoenn for f in _groups[g] if not OFF_JOURNEY.search(f) and (REPO / f"data/maps/{f}/map.json").exists())


# ---------------------------------------------------------------------------
# Reading the running game
# ---------------------------------------------------------------------------

class Game:
    """What the tools know about one emulator: addresses, struct layout, and the run's books."""

    def __init__(self, emulator):
        self.e = emulator
        syms = (emulator.folder / "game.syms").read_text()
        # game.map has the global variables; game.syms (nm's listing) also has the file-local ones and every function.
        self.at = dict(emulator.symbols)
        for address, name in re.findall(r"^([0-9a-f]{8}) \w (\w+)$", syms, re.M):
            self.at.setdefault(name, int(address, 16))
        self.functions = {int(a, 16) & ~1: n for a, n in re.findall(r"^([0-9a-f]{8}) [tT] (\w+)$", syms, re.M)}
        self.menus = [int(a, 16) for a in re.findall(r"^([0-9a-f]{8}) \w sMenu$", syms, re.M)]  # three statics share the name
        info = struct.unpack_from("<36H", emulator.rom, self.at["gMonotypeHarnessInfo"] - gba.ROM_START)
        (self.vars_at, self.flags_at, self.badge_flag, self.object_size, self.coords_at, self.battle_mon_size, _, self.boxes_at, self.box_mon_size,
         self.money_at, self.bag_at, *pockets) = info[:16]
        self.pockets = dict(zip(("Items", "Key Items", "Poké Balls", "TMs", "Berries"), pockets))
        (self.key_at, self.time_at, self.printer_state, self.printer_next, self.native_at, self.opponent_at, self.trainer_flags,
         self.task_size, self.move_size, self.bm_moves, self.bm_types, self.bm_pp, self.bm_hp, self.bm_level, self.bm_max_hp,
         self.bm_status, self.main_state, self.clear_flag, self.type_count, self.level_up_at) = info[16:]
        # gItemsInfo's entry size: the room up to the next symbol, shared among the items (the table above has no entry for it).
        after = min(a for a in self.at.values() if a > self.at["gItemsInfo"])
        self.item_size = (after - self.at["gItemsInfo"]) // (max(ITEM_NAMES) + 1)
        self.battle: dict | None = None  # the battle being fought, for battles.csv
        # The last text seen in the field and in battle, so each box is reported once.
        self.said = {name: self.e.read(self.at[name], 400).split(b"\xff")[0] for name in ("gStringVar4", "gDisplayedStringBattle")}
        album = emulator.folder / "album" / "album.csv"
        self.seen = {row["key"] for row in csv.DictReader(open(album)) if row["key"]} if album.exists() else set()
        self.fresh: list[tuple[str, Path]] = []  # pictures the player has not been shown yet
        self.page, self.fight, self.roster = ("", 0), False, []
        status = emulator.folder / "status.json"
        self.status = json.loads(status.read_text()) if status.exists() else {
            "state": "playing", "badges": 0, "trainers": 0, "maps": [], "playtime": 0, "progress_at": 0, "losses": {}, "battles": 0}

    # -- memory --
    def refresh(self) -> None:
        """Give this map's Area the tiles as they are now (gBackupMapLayout): Gym barriers and doors that scripts
        open and close. shortcut: only maps up to 2500 tiles, the rooms where that happens; lift it if a route needs it."""
        if bool(SKY_CRACKED) != (struct.unpack("<H", self.e.read(self.save1() + self.vars_at + 2 * 0xCA, 2))[0] >= 2):
            SKY_CRACKED[:] = [] if SKY_CRACKED else [True]
            area.cache_clear()
        # Sootopolis's old man stands before the Cave of Origin's door until Badge 8, then beside it (SetExpertAside): from
        # the Center or from afar the plan read him from the map file and found no way in (five runs, Dec 18).
        # He also stands aside once Steven has led you to the cave (FLAG_STEVEN_GUIDES_TO_CAVE_OF_ORIGIN): Bug stuck, Dec 20.
        soot, aside = area("SootopolisCity"), self.badges() >= 8 or self.flag(0x133)
        if ((31, 18) in soot.fixed) == aside:
            soot.fixed = soot.fixed - {(31, 18)} if aside else soot.fixed | {(31, 18)}
            soot.reached.clear()
        # Where the storm caves' way out leads (gSaveBlock1Ptr->dynamicWarp): without it nine runs sat in Marine and
        # Terra Cave with "No way" to anywhere (Dec 19).
        try:
            group, number, warp, x, y = struct.unpack("<bbbxhh", self.e.read(self.save1() + 0x14, 8))
            there = MAP_FOLDERS[group][number]
            if warp >= 0:
                door = area(there).json["warp_events"][warp]
                x, y = door["x"], door["y"]
            if area(there).tile(x, y)[0]:  # a storm's cave mouth, shut in the map file: you come out one step below it
                y += 1
            DYNAMIC[:] = [(there, x, y)]
        except (IndexError, KeyError, FileNotFoundError, struct.error):
            DYNAMIC[:] = []
        try:
            a = area(self.map_folder())
        except (KeyError, FileNotFoundError, StopIteration):
            return
        if a.folder == "PetalburgCity_Gym":
            shut = {(a.folder, stand) for stand, trainer in GYM_DOORS.items()
                    if self.badges() < 4 or trainer and not self.beaten(trainer)}
            if shut != LOCKED:
                LOCKED.clear()
                LOCKED.update(shut)
                a.reached.clear()
        width, grid = self.u32(self.at["gBackupMapLayout"]), self.u32(self.at["gBackupMapLayout"] + 8)
        up = storm(self)  # its cave mouth or dark patch is put on the route by a script: that route is read live too
        if a.width * a.height > 2500 and not (up and up[0] == a.folder) or width != a.width + 15 or not 0x02000000 <= grid < 0x04000000:
            return
        raw = self.e.read(grid, width * (a.height + 14) * 2)
        blocks = b"".join(raw[2 * ((y + 7) * width + 7):2 * ((y + 7) * width + 7 + a.width)] for y in range(a.height))
        if len(blocks) == len(a.blocks) and blocks != a.blocks:
            a.blocks = blocks
            a.reached.clear()

    def snap(self, keys, label: str, show: bool = False, settle: int = 0) -> None:
        """A picture for the run's album, once a run for each key ("map:Route104", "front:GASTLY"). The text tools play
        from memory, so without these nobody sees the game: the first runs missed every fault that is only visible.
        show: the player gets it too, with the reply of the tool that is running."""
        keys = [k for k in ([keys] if isinstance(keys, str) else keys) if k not in self.seen]
        if not keys or not os.environ.get("PLAY_RUN"):
            return
        self.e.command(f"wait {settle}") if settle else None
        for _ in range(30):  # a screen that is still fading in is black
            if not self.u8(self.at["gPaletteFade"] + 7) & 0x80:
                break
            self.e.command("wait 4")
        folder = self.e.folder / "album"
        folder.mkdir(exist_ok=True)
        self.shots = getattr(self, "shots", None) or len(list(folder.glob("*.png")))
        self.shots += 1
        path = folder / f"{self.shots:04d}.png"
        for tries in range(3):
            self.e.command(f"screenshot {path}")
            with gba.PILImage.open(path) as picture:
                blank = len(picture.convert("RGB").getcolors(4096) or range(9)) == 1
            if not blank:
                break
            self.e.command("wait 60")
        if blank:
            with open(self.e.folder / "bugs.md", "a") as file:
                file.write(f"- [{clock(self.status['playtime'])}, {self.status['badges']} badges, {self.map_folder()}, album/{path.name}] (auto) the whole screen is one colour: {label}\n")
        index = folder / "album.csv"
        new = not index.exists()
        with open(index, "a", newline="") as file:
            writer = csv.writer(file)
            if new:
                writer.writerow(["key", "picture", "playtime", "badges", "map", "label"])
            for key in keys:
                writer.writerow([key, path.name, self.status["playtime"], self.status["badges"], self.map_folder(), " ".join(label.split())])
        self.seen.update(keys)
        if show:
            self.fresh.append((label, path))

    def snap_place(self) -> None:
        folder = self.map_folder()
        if f"map:{folder}" not in self.seen:
            # (the insides that look alike in every town: only the first is shown)
            alike = re.search(r"PokemonCenter_[12]F|_Mart|_House", folder)
            again = alike and any(alike[0] in key for key in self.seen if key.startswith("map:"))
            self.snap(f"map:{folder}", f"{folder}, the first time here", show=not again)

    def snap_text(self) -> None:
        """The text box that waits for a button: each page once. (What a line says is in the tools' text; how it sits in its box is only here.)"""
        raw = self.said["gStringVar4"]
        pages = 1 + raw.count(b"\xfb") + raw.count(b"\xfa")  # (\\p and \\l; the same line said again starts over)
        self.page = (raw, self.page[1] % pages + 1 if self.page[0] == raw else 1)
        self.snap(f"text:{zlib.crc32(raw):08x}-{self.page[1]}", decode(raw + b"\xff")[:90])

    def snap_battle(self) -> None:
        """At the first choice of a battle, and when someone new is out: every Pokémon's front and back once, every boss once."""
        if not self.fight:
            self.fight, self.roster = True, [m["id"] for m in self.party()]
        own, foe = self.battler(0)["species"], self.battler(1)["species"]
        trainer = struct.unpack("<H", self.e.read(self.at["gTrainerBattleParameter"] + self.opponent_at, 2))[0] if self.u32(self.at["gBattleTypeFlags"]) & 8 else 0
        name = TRAINER_NAMES.get(trainer, "") if trainer else ""
        boss = bool(BOSS.match(name))
        names = [gba.SPECIES_NAMES.get(x, str(x)) for x in (own, foe)]
        first = boss and f"boss:{name}" not in self.seen
        yours = not trainer and foe not in self.status.get("owned", []) and self.status.get("type") in self.e.types_of(foe)
        self.snap([f"back:{names[0]}", f"front:{names[1]}"] + [f"boss:{name}"] * boss, f"{names[0]} against {name + ', ' if name else 'a wild '}{names[1]}",
                  show=first or yours and f"front:{names[1]}" not in self.seen, settle=32)  # (the button hint slides in for 28 frames)

    def u8(self, address: int) -> int:
        return self.e.read(address, 1)[0]

    def u32(self, address: int) -> int:
        return struct.unpack("<I", self.e.read(address, 4))[0]

    def save1(self) -> int:
        return self.u32(self.at["gSaveBlock1Ptr"])

    def save2(self) -> int:
        return self.u32(self.at["gSaveBlock2Ptr"])

    def flag(self, flag: int) -> bool:
        return bool(self.u8(self.save1() + self.flags_at + flag // 8) >> (flag % 8) & 1)

    def screen(self) -> str:
        return self.functions.get(self.u32(self.at["gMain"] + 4) & ~1, "?")

    def in_battle(self) -> bool:
        return bool(self.u8(self.at["gMain"] + self.main_state + 1) & 2)

    def locked(self) -> bool:
        return bool(self.u8(self.at["sLockFieldControls"]))

    def playtime(self) -> int:
        hours, minutes, seconds = struct.unpack("<HBB", self.e.read(self.save2() + self.time_at, 4))
        return hours * 3600 + minutes * 60 + seconds

    def badges(self) -> int:
        return sum(self.flag(self.badge_flag + i) for i in range(8))

    def can(self) -> frozenset:
        """The field moves that open roads. In this hack they need their Badge and no move (HasBadgeForFieldMove)."""
        badges = {0: "CUTTABLE_TREE", 2: "BREAKABLE_ROCK", 3: "PUSHABLE_BOULDER", 4: "SURF", 6: "DIVE", 7: "WATERFALL"}
        return frozenset([what for badge, what in badges.items() if self.flag(self.badge_flag + badge)] + ["GO_GOGGLES"] * self.flag(0xDD))

    def money(self) -> int:
        return self.u32(self.save1() + self.money_at) ^ self.u32(self.save2() + self.key_at)

    def bag(self) -> dict[str, list[tuple[int, int]]]:
        """Each pocket's (item, how many), in the order the bag lists them."""
        data, key, at, out = self.e.read(self.save1() + self.bag_at, 4 * sum(self.pockets.values())), self.u32(self.save2() + self.key_at) & 0xFFFF, 0, {}
        for pocket, size in self.pockets.items():
            out[pocket] = [(item, count ^ key) for item, count in struct.iter_unpack("<HH", data[at:at + 4 * size]) if item]
            at += 4 * size
        return out

    def wait_for(self, pattern: str, frames: int = 240) -> bool:
        """Wait until a task or the screen has a name that matches: the menu is ready for its next button."""
        for _ in range(frames // 6):
            # (gPaletteFade.active, the top bit of its second word: a screen that is fading in takes no buttons yet)
            if re.search(pattern, " ".join(self.tasks()) + " " + self.screen()) and not self.u8(self.at["gPaletteFade"] + 7) & 0x80:
                return True
            self.e.command("wait 6")
        return False

    def beaten(self, trainer: str) -> bool:
        """Is this trainer beaten? The League's four by the story's flags (FLAG_DEFEATED_ELITE_4_*), which a loss clears:
        their trainer flags stay set, so after a loss the rooms read "beaten" behind shut doors and `go` found no way (six runs, Dec 20)."""
        four = {"SIDNEY": 0x4FB, "PHOEBE": 0x4FC, "GLACIA": 0x4FD, "DRAKE": 0x4FE}
        return self.flag(four[trainer] if trainer in four else self.trainer_flags + TRAINER_IDS.get(trainer, 0))

    def trainers_beaten(self) -> int:
        start = self.save1() + self.flags_at + self.trainer_flags // 8
        return sum(bin(byte).count("1") for byte in self.e.read(start, (max(TRAINER_NAMES) + 8) // 8))

    def map_folder(self) -> str:
        group, number = self.e.read(self.save1() + 4, 2)
        try:
            return MAP_FOLDERS[group][number]
        except IndexError:
            return f"map {group}.{number}"

    # -- the player and the people on the map --
    def objects(self) -> list[dict]:
        """The people and things on screen now: where they stand (map tiles) and which map.json entry they are."""
        data, out, here = self.e.read(self.at["gObjectEvents"], 16 * self.object_size), [], tuple(self.e.read(self.save1() + 4, 2))
        for i in range(16):
            o = data[i * self.object_size:(i + 1) * self.object_size]
            if o[0] & 1:
                x, y = struct.unpack_from("<hh", o, self.coords_at)
                out.append({"index": i, "local": o[8], "x": x - 7, "y": y - 7, "elevation": o[0x0B] & 15, "facing": o[0x18] & 15,
                            "here": (o[10], o[9]) == here or o[8] >= 0xF0,  # False: someone standing on the next map over
                            # A wild Pokémon walking about: its picture is OBJ_EVENT_MON (bit 14) + the species.
                            "wild": struct.unpack_from("<H", o, 4)[0] & 0xFFF if 249 <= o[8] <= 252 and o[5] & 0x40 else 0})
        return out

    def player(self) -> dict:
        index = self.u8(self.at["gPlayerAvatar"] + 5)
        me = next((o for o in self.objects() if o["index"] == index), None)
        if me is None:
            raise gba.ToolError("The player isn't on a map right now (a menu, a cutscene or the title screen). Use advance, or screenshot.")
        me["surfing"] = bool(self.u8(self.at["gPlayerAvatar"]) & 8)
        return me

    # -- Pokémon --
    def mon(self, slot: bytes) -> dict | None:
        """One 100-byte party slot, decoded: see struct BoxPokemon and the four substructs in include/pokemon.h."""
        personality, ot_id = struct.unpack_from("<II", slot, 0)
        if not slot[19] & 2:
            return None
        words = [word ^ personality ^ ot_id for word in struct.unpack_from("<12I", slot, 32)]
        blocks = struct.pack("<12I", *words)
        growth = blocks[12 * BLOCK_ORDER[0][personality % 24]:][:12]
        attacks = blocks[12 * BLOCK_ORDER[1][personality % 24]:][:12]
        species = struct.unpack_from("<H", growth)[0] & 0x7FF
        moves = [m & 0x7FF for m in struct.unpack_from("<4H", attacks)]
        hp, max_hp = struct.unpack_from("<HH", slot, 86)
        return {"id": (personality, ot_id), "species": species, "name": gba.SPECIES_NAMES.get(species, f"species {species}"), "egg": bool(slot[19] & 4),
                "level": slot[84], "hp": hp, "max_hp": max_hp, "status": struct.unpack_from("<I", slot, 80)[0],
                "item": struct.unpack_from("<I", growth)[0] >> 16 & 0x3FF,
                "moves": [(m, attacks[8 + i] & 0x7F) for i, m in enumerate(moves) if m]}

    def party(self, enemy: bool = False) -> list[dict]:
        data = self.e.read(self.at["gParties"] + (600 if enemy else 0), 600)
        return [m for m in (self.mon(data[i * 100:(i + 1) * 100]) for i in range(6)) if m]

    def boxed(self, own: bool, but: set = frozenset()) -> list[tuple[int, int, str]]:
        """(box, place, name) of the Pokémon in the PC: those of your type (own), or all the others."""
        out, start, size = [], self.u32(self.at["gPokemonStoragePtr"]) + self.boxes_at, self.box_mon_size
        for box in range(14):
            data = self.e.read(start + box * 30 * size, 30 * size)
            for place in range(30):
                mon = self.mon(data[place * size:(place + 1) * size] + bytes(100 - size))
                if mon and not mon["egg"] and (box, place) not in but and own == (self.status.get("type") in self.e.types_of(mon["species"])):
                    out.append((box, place, mon["name"]))
        return out

    def to_send(self) -> list[tuple[int, int, str]]:
        """What the exchange aide takes from the PC, those already picked left out."""
        picks = self.e.read(self.at["sExchangeMons"], 2 * self.u8(self.at["sExchangeCount"]))
        return self.boxed(False, {(picks[i], picks[i + 1]) for i in range(0, len(picks), 2)})

    def exchanging(self) -> bool:
        """The PC is open for the exchange aide's three picks."""
        return "PokeStorage" in self.screen() and bool(self.u8(self.at["sExchangeWanted"]))

    def team(self) -> list[tuple[int, dict]]:
        """Your party with each Pokémon's number. In a battle the numbers stay those of its start: the game puts the one that
        is out first while its party screen is open, and "switch 3" then named someone else than `state` had (Dec 22)."""
        party = self.party()
        known = self.roster if self.fight and self.in_battle() and {m["id"] for m in party} <= set(self.roster) else [m["id"] for m in party]
        return sorted(((known.index(m["id"]) + 1, m) for m in party), key=lambda pair: pair[0])

    def move_text(self, move: int, pp: int) -> str:
        """Thunderbolt (ELECTRIC, special, power 90, PP 12/15): what the game's own move screens show."""
        at = self.at["gMovesInfo"] - gba.ROM_START + move * self.move_size
        word, word2 = struct.unpack_from("<II", self.e.rom, at + 8)
        kind, power = gba.TYPE_NAMES.get(word >> 16 & 31, "?"), word >> 23
        category = ("?", "physical", "special", "status")[word >> 21 & 3]  # enum DamageCategory
        accuracy = word2 & 0x7F
        return (f"{MOVE_NAMES.get(move, move)} ({kind}, {category}" + (f", power {power}" if power else "") +
                (f", accuracy {accuracy}" if accuracy else "") + f", PP {pp}/{self.e.rom[at + 14]})")

    @staticmethod
    def status_text(status: int) -> str:
        return next((f" {name}" for mask, name in STATUS if status & mask), "")

    def mon_text(self, mon: dict, moves: bool = True) -> str:
        if mon["egg"]:
            return "an Egg"
        text = f"{mon['name']} Lv{mon['level']} HP {mon['hp']}/{mon['max_hp']}{self.status_text(mon['status'])} [{'/'.join(self.e.types_of(mon['species']))}]"
        if mon["item"]:
            text += f" holds {ITEM_NAMES.get(mon['item'], mon['item'])}"
        if moves:
            text += "".join(f"\n      {i}. {self.move_text(m, pp)}" for i, (m, pp) in enumerate(mon["moves"], 1))
        return text

    def brief(self, mons: list[dict]) -> str:
        return " ".join(f"{m['name']}:{m['level']}" for m in mons)

    # -- battle --
    def battler(self, index: int) -> dict:
        b = self.e.read(self.at["gBattleMons"] + index * self.battle_mon_size, self.battle_mon_size)
        species, = struct.unpack_from("<H", b, 0)
        return {"species": species, "name": gba.SPECIES_NAMES.get(species, f"species {species}"), "level": b[self.bm_level],
                "hp": struct.unpack_from("<H", b, self.bm_hp)[0], "max_hp": struct.unpack_from("<H", b, self.bm_max_hp)[0],
                "status": struct.unpack_from("<I", b, self.bm_status)[0],
                "types": [gba.TYPE_NAMES.get(t, "?") for t in dict.fromkeys(b[self.bm_types:self.bm_types + 2])],
                "moves": [(m, b[self.bm_pp + i]) for i, m in enumerate(struct.unpack_from("<4H", b, self.bm_moves)) if m]}

    def matchup(self, kind: int, types: list[str]) -> float:
        """A move type against a Pokémon's types, from the game's own table (x1 is 1.0)."""
        ids, table, result = {n: i for i, n in gba.TYPE_NAMES.items()}, self.at["gTypeEffectivenessTable"] - gba.ROM_START, 1.0
        for t in types:
            result *= struct.unpack_from("<I", self.e.rom, table + 4 * (kind * self.type_count + ids.get(t, 0)))[0] / 4096
        return result

    def move_value(self, move: int, own_types: list[str], foe_types: list[str] | None = None) -> float:
        """How much an attack should hurt: power x accuracy x 1.5 for its own type x the type match-up (when the foe is
        known). 0 for a status move. Moves that only work now and then, or cost the user the fight, count as weak."""
        at = self.at["gMovesInfo"] - gba.ROM_START + move * self.move_size
        word, word2 = struct.unpack_from("<II", self.e.rom, at + 8)
        kind, power, accuracy = word >> 16 & 31, word >> 23, word2 & 0x7F
        if (word >> 21 & 3) == 3:
            return 0.0
        value = float(power if power > 1 else 50)  # (power 1: decided in battle, like Low Kick or a fixed-damage move)
        if MOVE_NAMES.get(move) in RISKY:
            value = 5.0
        value *= (accuracy or 100) / 100 * (1.5 if gba.TYPE_NAMES.get(kind) in own_types else 1)
        return value * self.matchup(kind, foe_types) if foe_types is not None else value

    def best_move(self, battler: int = 0) -> tuple[int, int]:
        """(the attack 1-4, the foe 1-2) with which this Pokémon of yours should hurt a foe most; (0, 0) if none can."""
        me, best, pick = self.battler(battler), 0.0, (0, 0)
        duds, turn, refused = getattr(self, "duds", set()), self.u8(self.at["gBattleTurnCounter"]), getattr(self, "refused", set())
        for target, index in ((1, 1), (2, 3)):
            foe = self.battler(index) if index < self.u8(self.at["gBattlersCount"]) else None
            if not foe or not foe["hp"]:
                continue
            for number, (move, pp) in enumerate(me["moves"], 1):
                score = self.move_value(move, me["types"], foe["types"]) if pp and (move, foe["species"]) not in duds and (turn, battler, move) not in refused else 0.0
                if score > best:
                    best, pick = score, (number, target)
        return pick

    def best_switch(self, skip: set = frozenset()) -> list[int]:
        """Party numbers able to fight, best first against the foe standing: its best attack's value, less if the foe's
        types hit it hard, scaled by the HP it has left."""
        count = self.u8(self.at["gBattlersCount"])
        foes = [f for f in (self.battler(i) for i in range(1, count, 2)) if f["hp"]]
        ids, ranked = {n: i for i, n in gba.TYPE_NAMES.items()}, []
        for number, mon in self.team():
            if mon["egg"] or not mon["hp"] or number in skip:
                continue
            types = self.e.types_of(mon["species"])
            attack = max((self.move_value(m, types, f["types"]) for m, pp in mon["moves"] if pp for f in foes), default=0.0) if foes else 1.0
            danger = max((self.matchup(ids.get(t, 0), types) for f in foes for t in f["types"]), default=1.0)
            ranked.append(((attack + 1) / max(danger, 0.25) * (mon["hp"] / mon["max_hp"]) ** 0.5, number))
        return [number for _, number in sorted(ranked, reverse=True)]

    def choices(self) -> list[str]:
        """The lines of the choice box a script has open (script_menu.c's multichoice), or []."""
        data = self.e.read(self.at["gTasks"], 16 * self.task_size)
        for i in range(16):
            task = data[i * self.task_size:(i + 1) * self.task_size]
            if task[4] and self.functions.get(struct.unpack_from("<I", task)[0] & ~1, "") == "Task_HandleScrollingMultichoiceInput":
                # A scrolling list (the exchange aide's): each line's text and number are in RAM.
                items, count = struct.unpack_from("<I", task, 8 + 2 * 3)[0], struct.unpack_from("<h", task, 8 + 2 * 5)[0]
                if not 0x02000000 <= items < 0x04000000 or not 0 < count <= 100:
                    return []
                names = [at for at, _ in struct.iter_unpack("<Ii", self.e.read(items, 8 * count))]
                return [decode((self.e.read(at, 60) if at < 0x08000000 else self.e.rom[at - gba.ROM_START:at - gba.ROM_START + 60]) + b"\xff") for at in names]
            if task[4] and self.functions.get(struct.unpack_from("<I", task)[0] & ~1, "") == "Task_HandleMultichoiceInput" and "sMultichoiceLists" in self.at:
                number, = struct.unpack_from("<h", task, 8 + 2 * 7)  # tMultichoiceId
                items, count = struct.unpack_from("<IB", self.e.rom, self.at["sMultichoiceLists"] - gba.ROM_START + 8 * number)
                return [decode(self.e.rom[at - gba.ROM_START:at - gba.ROM_START + 60] + b"\xff")
                        for at in (struct.unpack_from("<I", self.e.rom, items - gba.ROM_START + 8 * k)[0] for k in range(count))]
        return []

    def choice_cursor(self, count: int) -> int:
        """The line the open choice box's cursor is on (0 first): menu.c's sMenu, the one drawn in the box's window."""
        data = self.e.read(self.at["gTasks"], 16 * self.task_size)
        for i in range(16):
            task = data[i * self.task_size:(i + 1) * self.task_size]
            if task[4] and self.functions.get(struct.unpack_from("<I", task)[0] & ~1, "") == "Task_HandleScrollingMultichoiceInput":
                inner = struct.unpack_from("<h", task, 8)[0] * self.task_size + 8  # its list's own task: struct ListMenu, scrollOffset and selectedRow after the template
                return sum(struct.unpack_from("<HH", data, inner + 0x18))
            if task[4] and self.functions.get(struct.unpack_from("<I", task)[0] & ~1, "") == "Task_HandleMultichoiceInput":
                window, = struct.unpack_from("<h", task, 8 + 2 * 6)  # tWindowId
                for at in self.menus:
                    menu = self.e.read(at, 12)  # left, top, cursorPos, minCursorPos, maxCursorPos, windowId...
                    if menu[5] == window and menu[4] == count - 1:
                        return menu[2]
        return 0

    def controller(self, battler: int) -> str:
        return self.functions.get(self.u32(self.at["gBattlerControllerFuncs"] + 4 * battler) & ~1, "?")

    def battle_text(self, short: bool = False) -> str:
        """The battle as the screen shows it: your Pokémon in full, the foe's name, level, types and HP bar."""
        count = self.u8(self.at["gBattlersCount"])
        asking = next((b for b in range(0, count, 2) if "Input" in self.controller(b)), None)
        lines = [f"  Double battle. It is {self.battler(asking)['name']}'s turn to choose."] if count > 2 and asking is not None else []
        for index in range(count):
            b = self.battler(index)
            if not b["hp"] and index % 2:
                continue
            if index % 2:  # the foe: a player sees a bar, not a number
                lines.append(f"  Foe: {b['name']} Lv{b['level']} [{'/'.join(b['types'])}] HP about {max(1, round(100 * b['hp'] / max(1, b['max_hp'])))}%{self.status_text(b['status'])}")
            else:
                lines.append(f"  Yours: {b['name']} Lv{b['level']} [{'/'.join(b['types'])}] HP {b['hp']}/{b['max_hp']}{self.status_text(b['status'])}" +
                             ("\n      " + ", ".join(f"{i}. {self.move_text(m, pp).split(' (')[0]} PP {pp}" for i, (m, pp) in enumerate(b["moves"], 1))  # every turn's reply: names only; `state` has the rest
                              if short else "".join(f"\n      {i}. {self.move_text(m, pp)}" for i, (m, pp) in enumerate(b["moves"], 1))))
        return "\n".join(lines)

    # -- text on screen --
    def printers(self) -> tuple[bool, bool]:
        """(some text is being printed, some text waits for a button press)."""
        printer, active, waiting = self.u32(self.at["sFirstTextPrinter"]), False, False
        for _ in range(8):
            if not 0x02000000 <= printer < 0x04000000:
                break
            flags, state = self.e.read(printer + self.printer_state - 1, 2)
            if flags & 0x40:
                active, waiting = True, waiting or state in (1, 2, 3)  # RENDER_STATE_WAIT, CLEAR, SCROLL_START: a press moves the text on
            printer = self.u32(printer + self.printer_next)
        return active, waiting

    def script_waits_for_button(self) -> bool:
        context = self.at["sGlobalScriptContext"]
        return self.u8(context + 1) == 2 and self.u32(context + self.native_at) & ~1 == self.at["WaitForAorBPress"] & ~1

    def new_text(self) -> str | None:
        # (the evolution scene writes in both, in and out of a battle: its "replace a move?" went by unread, Dec 22)
        both = "Evolution" in self.screen()
        for name in ("gStringVar4", "gDisplayedStringBattle") if both else ("gDisplayedStringBattle",) if self.in_battle() else ("gStringVar4",):
            raw = self.e.read(self.at[name], 400).split(b"\xff")[0]
            if raw and raw != self.said[name]:
                self.said[name] = raw
                text = decode(raw + b"\xff")
                return None if text.startswith("PP ") or len(text) < 3 else text  # (the move menu's labels pass through the same buffer)
        return None

    def evolving(self) -> tuple[int, int] | None:
        """(what the evolution scene is asking: 4 is its own Yes/No box (MVSTATE_HANDLE_YES_NO, src/evolution_scene.c), the party
        number of the one evolving) while that scene learns a move, else None."""
        data = self.e.read(self.at["gTasks"], 16 * self.task_size)
        for i in range(16):
            task = data[i * self.task_size:(i + 1) * self.task_size]
            if task[4] and self.functions.get(struct.unpack_from("<I", task)[0] & ~1, "") == "Task_EvolutionScene":
                values = struct.unpack_from("<16h", task, 8)
                return (values[6], values[10]) if values[0] == EVO_REPLACE_MOVE else None
        return None

    def tasks(self) -> list[str]:
        data = self.e.read(self.at["gTasks"], 16 * self.task_size)
        return [self.functions.get(struct.unpack_from("<I", data, i * self.task_size)[0] & ~1, "?")
                for i in range(16) if data[i * self.task_size + 4]]

    def list_row(self) -> int:
        """The line a list menu's cursor is on, counted from the top of the whole list (struct ListMenu: scrollOffset + selectedRow)."""
        data = self.e.read(self.at["gTasks"], 16 * self.task_size)
        for i in range(16):
            task = data[i * self.task_size:(i + 1) * self.task_size]
            if task[4] and self.functions.get(struct.unpack_from("<I", task)[0] & ~1, "") == "ListMenuDummyTask":
                return sum(struct.unpack_from("<2H", task, 8 + 24))
        return 0

    # -- letting the game run until the player has to decide something --
    def advance(self, limit: int = 3600) -> tuple[str, list[str]]:
        """Run the game, pressing A only where text waits for it, until a decision is the player's.
        Returns why it stopped and the text that went by.
          free      standing on the map, in control
          battle    the battle asks for an action (the reason names the menu)
          menu      a menu or a Yes/No box is open
          screen    another screen is up (bag, party, shop…) and nothing is moving
          waiting   nothing has happened for a while: probably a box that isn't text. Look.
          busy      the limit ran out with the game still doing something"""
        said, idle, free, script = [], 0, 0, 0
        if not self.in_battle():
            self.fight = False
        for turn in range(limit // 8):
            text = self.new_text()
            if text and said and text.startswith(said[-1]):
                said[-1] = text  # the same box, caught half printed the first time
            elif text:
                said.append(text)
            battle, screen = self.in_battle(), self.screen()
            if battle and (text or script != (script := self.u32(self.at["gBattlescriptCurrInstr"]))):
                # The turn is moving on: a new line, or the battle script at a new command. (Weather, an ability pop-up and a form
                # change in a row say nothing for over 150 frames: double battles on Dec 18 were called "waiting" mid-turn.)
                idle = 0
            active, waiting = self.printers()
            if "Evolution" in screen:
                if text and "evolved into" in text:
                    self.snap("evolve:" + text.split("evolved into")[1].strip(" !\n"), text, show=True, settle=40)
                if (self.evolving() or (0, 0))[0] == 4:  # its Yes/No box is no task of its own
                    self.e.command("wait 8")
                    return "menu: EvolutionYesNo", said
            if not battle and screen != "BattleMainCB2":
                self.fight = False
            if battle and screen == "BattleMainCB2":
                controls = [self.controller(b) for b in range(self.u8(self.at["gBattlersCount"]))]
                ask = next((c for c in controls[::2] if "Input" in c), None)
                if ask:
                    self.snap_battle()
                    return f"battle: {ask}", said
                quiet = all(c in ("PlayerBufferRunCommand", "OpponentBufferRunCommand", "BattleControllerDummy", "?") or "BufferRunCommand" in c
                            for c in controls) and not self.u8(self.at["gAnimScriptActive"])
                if self.u8(self.at["gBattleScripting"] + self.level_up_at) or "Task_HandleCaughtMonPageInput" in self.tasks():
                    if "Task_HandleCaughtMonPageInput" in self.tasks():
                        species = gba.SPECIES_NAMES.get(self.battler(1)["species"], "?")
                        self.snap(f"dex:{species}", f"The Pokédex page of a new catch, {species}", show=True, settle=20)
                    else:
                        self.snap("levelup", "The level-up box")
                    waiting = True  # the level-up box, the Pokédex page of a new catch: any button
                if quiet and idle >= 40 and said and "Will you switch" in said[-1]:
                    self.e.command("press B 2 6")  # No, as every agent answered, a call each time; `battle` "switch N" costs a turn instead
                    said[-1] += " (answered No)"
                    idle = 0
                if turn % 16 == 15 and "Task_HandleMonAnimation" not in self.tasks() and "Cmd_waitanimation" in self.at:
                    # A game bug in ROMs built before Dec 17's fix (three Haiku runs froze on it at Roxanne): choosing the next
                    # Pokémon while the foe's knock-out animation played left its counter set, and the next move waited for ever.
                    code = (self.at["Cmd_waitanimation"] & ~1) - gba.ROM_START
                    if self.e.rom[code + 14:code + 18] == bytes.fromhex("e8235b00"):  # the counter is at gBattleStruct + 0x1D0
                        at = self.u32(self.at["gBattleStruct"]) + 0x1D0
                        if self.u8(at) & 7:
                            self.e.write(at, bytes([self.u8(at) & ~7]))
                if said and "nickname" in said[-1].lower():
                    waiting = False  # (a level-up flag left set must not press A here: that is Yes, and the naming screen)
                if quiet and idle >= 40 and said and "nickname" in said[-1].lower():
                    self.e.command("press B 2 6")  # "Give a nickname?": No. Names don't matter to the playtest.
                    idle = 0
                    continue
                if quiet and idle >= 40 and said and "party is full. send" in " ".join(said[-1].lower().split()):
                    self.e.command("press A 2 6")  # "Send X to the PC?": Yes. (Swapping there and then went wrong in 8 of 18 runs.)
                    said[-1] += " (answered Yes)"
                    self.learned = getattr(self, "learned", []) + ["(Your party is full: the catch went to the PC box.)"]
                    idle = 0
                    continue
            elif not battle and screen == "CB2_Overworld" and not self.locked() and not active:
                free += 1
                if free >= 3:  # three looks in a row: a trainer who spotted you has had time to start their script
                    self.snap_place()
                    return "free", said
                self.e.command("wait 8")
                continue
            else:
                quiet = screen != "CB2_OverworldBasic" and "Evolution" not in screen  # (a battle about to begin; an evolution playing)
            free = 0
            if waiting or (not battle and self.script_waits_for_button()):
                if not battle and "Evolution" not in screen:
                    self.snap_text()
                self.e.command("press A 2 6")
                idle = 0
                continue
            if not battle and idle >= 24 and "ExecuteMatchCall" in self.tasks():
                self.e.command("press B 2 6")  # a phone call's last page waits for a button with no arrow: every call cost a turn (Dec 17)
                idle = 0
                continue
            if not battle and not active:
                menu = [t for t in self.tasks() if MENU_TASK.search(t) and "Dummy" not in t]
                if menu and idle >= 16:
                    if "WaitForFade" not in menu[0]:  # (START's own fade: dark)
                        self.snap(f"menu:{menu[0]}:{zlib.crc32(self.said['gStringVar4']):08x}", f"{menu[0]}: {said[-1] if said else ''}")
                    return f"menu: {', '.join(menu)}", said
            self.e.command("wait 8")
            idle = idle + 8 if quiet and not active else 0
            if "LoadMap" in screen or "ChangeMap" in screen:
                idle = 0  # between two maps: not a screen to work
            if idle >= 120 and screen not in ("CB2_Overworld", "BattleMainCB2"):
                self.snap(f"screen:{screen}", f"The screen {screen}")
                return f"screen: {screen}", said
            if idle >= (150 if battle else 900 if screen == "CB2_Overworld" else 300):  # (a boat ride or a cutscene walk says nothing for a long while)
                return "waiting", said
        return "busy", said

    # -- the books --
    def jot(self, text: str) -> None:
        """A line in the run's journal. The tools write the milestones themselves, so a session that is cut off loses none."""
        with open(self.e.folder / "journal.md", "a") as journal:
            journal.write(f"- [{clock(self.status['playtime'])}, {self.status['badges']} badges, {self.map_folder()}] {' '.join(text.split())}\n")

    def poll(self) -> str:
        """Called after every tool: notes battles that began or ended and progress made, and applies the stuck rule.
        Returns a notice for the agent when the run is over, else ""."""
        if self.screen() not in ("CB2_Overworld", "BattleMainCB2"):
            return ""  # the title, the intro, a menu: before CONTINUE or NEW GAME the save data is noise (a Haiku run "won" Badge 1 at 0:04)
        try:
            playtime, badges, trainers, folder = self.playtime(), self.badges(), self.trainers_beaten(), self.map_folder()
        except Exception:
            return ""  # the title screen: no save data yet
        if os.environ.get("PLAY_RUN") and time.monotonic() - getattr(self, "snapped", 0) > 1:
            # A snapshot after every call. The emulator's own came every 30 seconds of play, and a session that ended
            # between two woke the next one up to a trip earlier, with the notes and the battle list ahead of the game
            # (Dec 17: runs "took over" in places they had left, and one was sent back out of a Gym it had walked into).
            self.snapped, self.snap_slot = time.monotonic(), 1 - getattr(self, "snap_slot", 0)
            try:
                self.e.command(f"savestate {self.e.folder / 'states' / 'auto.ss'}.{self.snap_slot}")
            except gba.ToolError:
                pass
        s = self.status
        if playtime > s["playtime"] + 1800 and s["playtime"] and not getattr(self, "jumped", False):
            self.jumped = True  # no call plays half an hour: a misread clock, unless the next look says the same
            return ""
        self.jumped = False
        if os.environ.get("PLAY_RUN") and not getattr(self, "quick", False):
            # A playthrough's Options (nobody watches it): text at once, no battle animations, battle style SET
            # (no "Will you switch?"). Bits of SaveBlock2's options, 6 and 7 bytes past the play time. Not BATTLE SPEED
            # FAST (bit 4): with it a thrown Poké Ball hangs the battle (found Dec 17; the game is fixed since).
            self.quick = True
            at = self.save2() + self.time_at + 6
            low, high = self.e.read(at, 2)
            speed, bits = (int(x, 0) for x in os.environ.get("PLAY_OPTIONS", "3,0b00110").split(","))
            self.e.write(at, bytes([low & 0xF8 | speed, high & ~0b10110 | bits]))
        if self.in_battle() and self.battle is None:
            self.wild = self.battler(1)["species"]
            flags = self.u32(self.at["gBattleTypeFlags"])
            trainer = struct.unpack("<H", self.e.read(self.at["gTrainerBattleParameter"] + self.opponent_at, 2))[0] if flags & 8 else 0
            # 0x200 is BATTLE_TYPE_CATCH_TUTORIAL: Wally's catching lesson is not the player's battle.
            self.battle = {"start": playtime, "map": folder, "kind": "tutorial" if flags & 0x200 else "trainer" if flags & 8 else "wild",
                           "opponent": TRAINER_NAMES.get(trainer, str(trainer)) if flags & 8 else "", "badges": badges,
                           "party": self.brief(self.party()), "foe": self.brief(self.party(enemy=True))}
            if LEADER.match(self.battle["opponent"]):  # (playthrough.py's gym report reads battles.csv; these lines are for whoever watches)
                self.jot(f"(auto) Reached {self.battle['opponent']}, try {s['losses'].get(self.battle['opponent'], 0) + 1}. Party: {self.battle['party']}. Theirs: {self.battle['foe']}.")
            if s["losses"].get(self.battle["opponent"], 0) >= STUCK_LOSSES:
                # A walkover (user, Dec 2026): five losses are the finding; the run goes on to show the rest of
                # the game. The foe's Pokémon are left with 1 HP, so the game's own scripts hand out the Badge.
                base = self.at["gParties"] + 600
                for i in range(6):
                    if self.e.read(base + 100 * i + 86, 2) != b"\0\0":
                        self.e.write(base + 100 * i + 86, b"\1\0")
                for b in range(1, self.u8(self.at["gBattlersCount"]), 2):
                    at = self.at["gBattleMons"] + b * self.battle_mon_size + self.bm_hp
                    if self.e.read(at, 2) != b"\0\0":
                        self.e.write(at, b"\1\0")
        elif not self.in_battle() and self.battle is not None:
            outcome = OUTCOMES.get(self.u8(self.at["gBattleOutcome"]) & 0x7F, "?")
            row = {**self.battle, "end": playtime, "outcome": outcome, "party_after": self.brief(self.party())}
            path = self.e.folder / "battles.csv"
            new = not path.exists()
            with open(path, "a", newline="") as file:
                writer = csv.DictWriter(file, fieldnames=list(row))
                if new:
                    writer.writeheader()
                writer.writerow(row)
            s["battles"] += 1
            if outcome == "lost" and row["opponent"]:
                s["losses"][row["opponent"]] = s["losses"].get(row["opponent"], 0) + 1
            if outcome == "caught" and row["kind"] == "wild" and getattr(self, "wild", 0) not in s.setdefault("owned", []):
                s["owned"].append(self.wild)
            if outcome in ("lost", "caught") and row["kind"] != "tutorial":
                self.jot(f"(auto) {'Lost to ' + (row['opponent'] or 'a wild Pokémon') if outcome == 'lost' else 'Caught'}: {row['foe']}. Party: {row['party_after']}.")
            if outcome == "won" and LEADER.match(row["opponent"]):
                self.jot(f"(auto) Won against {row['opponent']}.")
            self.battle = None
            if outcome == "lost" and row["opponent"] and s["losses"][row["opponent"]] >= STUCK_LOSSES:
                self.warning = (f"\n\nNOTE: that is loss {s['losses'][row['opponent']]} to {row['opponent']}. It is recorded as a fight this team "
                                "could not win. So the run can show the rest of the game, their Pokémon will have 1 HP from now on: heal, go back, "
                                "win it and carry on with the story.")
            elif outcome == "lost" and row["opponent"]:
                # Said once, right after the loss: what a friend watching would say.
                top = max((int(m.split(":")[1]) for m in row["foe"].split()), default=0)
                self.warning = (f"\nNOTE: loss {s['losses'][row['opponent']]} of {STUCK_LOSSES} to {row['opponent']} ({row['foe']}). Change something before "
                                f"the rematch: more Pokémon near Lv{top}, a catch or a TM that covers the weakness.")
        levels = sum(m["level"] for m in self.party())  # training is progress too: a team that grows is not stuck
        if badges > s["badges"] or trainers > s["trainers"] or levels > s.get("levels", 0) or (folder not in s["maps"] and not folder.startswith("map ")):
            s["progress_at"] = playtime
        s["levels"] = max(levels, s.get("levels", 0))
        if badges > s["badges"]:
            self.jot(f"(auto) Badge {badges} won. Party: {self.brief(self.party())}.")
            if ASK_HINTS and badges <= UNTIL_BADGES:
                self.warning = (f"\nNOTE: Badge {badges} is yours. Now your opinion of the stretch since the last one, before you go on: bug(kind=\"review\"), "
                                "starting with a score from 1 (I'd stop playing) to 5 (I couldn't put it down), then what was fun, what dragged, what confused "
                                "you, and how your team and type felt.\n"
                                f"Then one screen: open {UI_SCREENS[(zlib.crc32(self.e.folder.name.encode()) + badges) % len(UI_SCREENS)]} with `keys` (look=True) and file "
                                "bug(kind=\"ui\") while it is up: name the screen, what is hard to read, find or understand, and the one change that would "
                                "make it clearer or more modern. The game's style is white cards, dark text and your type's colour. "
                                "If it is good as it is, say so. Then close it and play on.")
        if folder not in s["maps"] and not folder.startswith("map "):
            s["maps"].append(folder)
        s.update(badges=max(badges, s["badges"]), trainers=max(trainers, s["trainers"]), playtime=playtime)
        kind = struct.unpack("<H", self.e.read(self.save1() + self.vars_at + 2 * (0x404E - 0x4000), 2))[0]  # VAR_MONOTYPE
        s["type"] = gba.TYPE_NAMES.get(kind, "?")  # the launcher restarts a run whose agent picked another type
        if s["state"] == "playing":
            worst = max(s["losses"].items(), key=lambda kv: kv[1], default=("", 0))
            # (the Hall of Fame room too: the game clear flag is set there, but the credits end at the title, where the save reads 0)
            if self.flag(self.clear_flag) or badges >= UNTIL_BADGES or folder == "EverGrandeCity_HallOfFame":
                s["state"] = "done"
            elif playtime - s["progress_at"] >= STUCK_SECONDS:
                s["state"], s["why"] = "stuck", "two hours of play without a new badge, trainer or place"
        temporary = self.e.folder / "status.json.tmp"
        temporary.write_text(json.dumps(s))
        temporary.replace(self.e.folder / "status.json")  # replace is atomic: a crash can't leave half a file
        if s["state"] == "playing" and playtime - s["progress_at"] >= NUDGE_SECONDS and playtime - s.get("nudged_at", 0) >= NUDGE_SECONDS:
            s["nudged_at"] = playtime
            (self.e.folder / "status.json").write_text(json.dumps(s))
            return (f"\nNOTE: {(playtime - s['progress_at']) // 60} minutes of play without a new trainer, level, Badge or place "
                    f"(the run ends as stuck at {STUCK_SECONDS // 60}). Do something else: `state` for the next step, or `train`. If the game itself is in the way, `bug`.")
        if s["state"] in ("playing", "done") and getattr(self, "warning", ""):
            warning, self.warning = self.warning, ""
            return warning
        if s["state"] == "done":
            return "\n\nRUN OVER: the run has reached its goal. Write a last note with `note`, call `stop`, and end with your summary."
        if s["state"] == "stuck":
            return f"\n\nRUN OVER: this run is recorded as stuck ({s['why']}). Write a last note with `note`, call `stop`, and end with your summary."
        return ""


games: dict[str, Game] = {}


def game(name: str) -> Game:
    emulator = gba.get(name)
    name = emulator.name
    if name not in games or games[name].e is not emulator:
        games[name] = Game(emulator)
    games[name].refresh()
    return games[name]


def poll(emulator) -> str:
    """For mcp_server's own tools (press, wait): keep the books after them too."""
    if not (emulator.folder / "game.syms").exists():
        return ""
    return game(emulator.name).poll()


def clock(seconds: int) -> str:
    return f"{seconds // 3600}:{seconds % 3600 // 60:02d}"


# Between Badges 6 and 7 the sea east of Lilycove stays shut until four story scenes are done. The people in the
# game say so, one line each, and an agent that skims them wanders for hours: (flag, what is still to do).
# shortcut: only this stretch, the one a run got lost in; the quest log itself should say it.
# Gym Leaders, the League, the rival, Wally and the villains' bosses: `fight_trainers` leaves them to the player.
# Rides a script gives, which the map files don't show as doors: {map: (where to stand, "a" + the way to face, the map
# it takes you to, where you get off)}. shortcut: the cable car only; Mr. Briney's boat depends on where it last left you.
RIDES = {"Route112_CableCarStation": [((6, 7), "aU", "MtChimney_CableCarStation", (6, 7))],
         "MtChimney_CableCarStation": [((6, 7), "aU", "Route112_CableCarStation", (6, 7))]}
# Petalburg Gym's doors are signs: press A below one, say Yes, and it takes you to a room. A room's two doors open once
# its trainer is beaten, the entrance's at four Badges. Five Haiku runs (Dec 17) stood in front of them for 45 minutes.
# {where to stand: the trainer whose win opens it, or ""}; LOCKED holds the rides shut now (Game.refresh keeps it).
GYM_DOORS: dict[tuple[int, int], str] = {}
LOCKED: set[tuple[str, tuple[int, int]]] = set()
LEAGUE = ["EverGrandeCity_PokemonLeague_1F"] + [f"EverGrandeCity_{room}" for room in (
    "Hall5", "SidneysRoom", "Hall1", "PhoebesRoom", "Hall2", "GlaciasRoom", "Hall3", "DrakesRoom", "Hall4", "ChampionsRoom")]
SWITCHES: dict[str, dict] = {}  # switches_of's answers, by map


def _gym_doors() -> None:
    gym, script = json.loads(source("data/maps/PetalburgCity_Gym/map.json")), source("data/maps/PetalburgCity_Gym/scripts.inc")
    trainers = {(o["x"], o["y"]): m.group(1) for o in gym["object_events"]
                if (m := re.search(rf"^{o['script']}::\n\ttrainerbattle\w* TRAINER_(\w+),", script, re.M))}
    RIDES["PetalburgCity_Gym"] = []
    for sign in gym["bg_events"]:
        to = re.search(rf"^{sign.get('script')}::.*?VAR_0x8008, (\d+)\n\tsetvar VAR_0x8009, (\d+)", script, re.M | re.S) if sign.get("script", "").endswith("RoomDoor") else None
        if to:
            stand = (sign["x"], sign["y"] + 1)
            RIDES["PetalburgCity_Gym"].append((stand, "aU", "PetalburgCity_Gym", (int(to.group(1)), int(to.group(2)))))
            GYM_DOORS[stand] = next((name for (x, y), name in trainers.items() if sign["y"] < y <= sign["y"] + 7), "")


_gym_doors()
# Attacks the automatic battler doesn't lean on: they faint the user, or only work in a set-up it doesn't make.
RISKY = {"EXPLOSION", "SELF_DESTRUCT", "MISTY_EXPLOSION", "MEMENTO", "FINAL_GAMBIT", "FOCUS_PUNCH", "DREAM_EATER", "LAST_RESORT",
         "BELCH", "SNORE", "FAKE_OUT", "FIRST_IMPRESSION", "COUNTER", "MIRROR_COAT", "METAL_BURST", "BIDE", "SPIT_UP", "NATURAL_GIFT"}
if os.environ.get("PLAY_TRACE"):  # a hung tool: `kill -USR1` the server writes every thread's stack to this file
    import faulthandler, signal
    faulthandler.register(signal.SIGUSR1, file=open(os.environ["PLAY_TRACE"], "w"), all_threads=True)
STEP_ON_WARPS = {"MB_LAVARIDGE_GYM_B1F_WARP", "MB_LAVARIDGE_GYM_1F_WARP", "MB_AQUA_HIDEOUT_WARP", "MB_MOSSDEEP_GYM_WARP", "MB_MT_PYRE_HOLE"}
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


# Where a storm opens its cave (data/scripts/abnormal_weather.inc, in VAR_ABNORMAL_WEATHER_LOCATION's order): the map file
# has no door there, so `go` can't plan to it and the hint gives the tile. (route, x, y, at sea)
STORMS = [(name[:8], int(x), int(y), "Deep" in tile) for name, x, y, tile in
          re.findall(r"PlaceTiles(\w+)::(?:\n\tsetmetatile [^\n]*)*?\n\tsetmetatile (\d+), (\d+), METATILE_\w+?_(\w*(?:Bottom|RoughDeepWater))", source("data/scripts/abnormal_weather.inc"))]
assert len(STORMS) == 16, STORMS


def storm(g) -> tuple | None:
    """(route, x, y, at sea) of the storm that is up now, or None. VAR_ABNORMAL_WEATHER_LOCATION: 1-8 on land, 9-16 at sea."""
    where = struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * 0x37, 2))[0]
    return STORMS[where - 1] if 1 <= where <= 16 else None


STORY_STEPS = [# (Dec 20: five of 15 runs tried the later steps first and stood before the Jagged Pass grunt and in the Harbor; one looked
               # for the couple from the summit's door, 26 tiles below them)
               (0xD4, "climb Mt. Pyre from Route 122 to the summit: go(to=\"MtPyre_Summit\"), then go(to=\"23,7\") (the old couple stand at the far top, "
                      "26 tiles above the door) and `interact` with both"),
               (0x6F, "ride the cable car up Mt. Chimney (go(to=\"Route112_CableCarStation\"), talk to the attendant), walk down Jagged Pass into Team Magma's hideout (the Magma Emblem from Mt. Pyre opens it) and reach its bottom"),
               # the Harbor scene opens only after the hideout's bottom (MagmaHideout_4F); Water waited there 15 sessions (Dec 17)
               # 0x61: the scene itself. (0x10F is set by Stern only after the hideout: Dragon went back to him for 28 minutes, Dec 17)
               # Stern waits by the door and talking to him starts nothing: the scene's trigger is three tiles left of the door.
               # Seven of 13 runs left without it and then met the hideout's two grunts, who only talk (Dec 18).
               # Outside first (Dec 19: Dragon, Fairy and Bug stood before the crowd at the Harbor's door): Capt. Stern is being
               # interviewed there (VAR_SLATEPORT_CITY_STATE 1) and talking to him plays that scene; then the crowd leaves.
               (0x61, "`fly` to Slateport. If a crowd with a TV crew stands before the Harbor's door, go(to=\"CaptStern\") and `interact` first (the "
                      "interview plays, Team Aqua speaks, the crowd leaves). Then go into the Harbor (go to SlateportCity_Harbor) and from the door walk LEFT toward the submarine (`steps` with LLL): "
                      "Team Aqua's scene plays there. Talking to Capt. Stern by the door does not start it. Until then two grunts who only talk block Team Aqua's hideout"),
               # (Dec 19: Dragon and Fairy talked to the grunts on the water outside for two sessions)
               (0x70, "enter Team Aqua's hideout, the cave in the cove at Lilycove's north-east (Surf), and reach its bottom: go(to=\"MATT\") walks there "
                      "through the warp pads (a boss battle). The grunts with WAILMER on the water outside only talk: leave them")]


# Between Badges 1 and 2: Mr. Briney sails only after the Devon goods are back (a Haiku run, Dec 17, waited at his boat).
STORY_STEPS_1 = [(0x8F, "Team Aqua stole Devon's goods: go east of Rustboro along Route 116 into Rusturf Tunnel and beat the thief "
                        "(go(to=\"GRUNT_RUSTURF_TUNNEL\"), `interact`; if he still stands there after a win, `interact` again and let the scene play out with `advance`)"),
                 (0x90, "bring the goods back to the Devon worker: he waits outside, in Rustboro City's north-east at (30, 10) on the way to Route 116 "
                        "(not inside Devon Corp.): go(to=\"RustboroCity\"), go(to=\"30,10\"), `interact`"),
                 (0xBC, "go up to Devon Corp.'s 3F (RustboroCity_DevonCorp_3F) and talk to the President: he gives you a letter for Dewford"),
                 (0x871, "talk to Mr. Briney in his cottage on Route 104 (go(to=\"Route104_MrBrineysHouse\")): he sails you to Dewford Town")]


# Between Badges 2 and 3, and 3 and 4 (Haiku runs, Dec 17: one looked for Cut, one for Strength).
STORY_STEPS_2 = [(0xBD, "take the LETTER to Steven in Granite Cave, north-west of Dewford Town (go(to=\"GraniteCave_StevensRoom\"), then go(to=\"Steven\") "
                        "and `interact`): until then Mr. Briney sails only to Petalburg and back, and has no SLATEPORT to choose"),
                 (0x877, "talk to Mr. Briney at Dewford's dock (or in his cottage on Route 104) and choose SLATEPORT"),
                 (0x94, "in Slateport, go into Stern's Shipyard and talk to Dock (go(to=\"Dock\")): Team Aqua's line outside the Oceanic Museum leaves after"),
                 (0x95, "take the Devon goods to Capt. Stern in Slateport's Oceanic Museum, 2F (Team Aqua is there): then the grunts on Route 110 leave"),
                 (0x878, "go north from Slateport City along Route 110 to Mauville City")]
STORY_STEPS_3 = [(0xCF, "go north from Mauville: Route 111, Route 112, through the Fiery Path to Route 113 and Fallarbor Town, "
                        "then Route 114 to Meteor Falls, where Team Magma shows up"),
                 (0x8B, "go back to Route 112, ride the cable car up Mt. Chimney and beat Team Magma at the top"),
                 (0x872, "walk down Jagged Pass, below Mt. Chimney, to Lavaridge Town")]


# Between Badges 5 and 6 (Flying, Dec 17: two hours at the lookouts on Route 119's bridge).
STORY_STEPS_5 = [(0x37A, "go into the Weather Institute on Route 119 and beat Team Aqua on both floors (the stairs are at the back of 1F): "
                         "then the lookouts on the bridge north leave"),
                 # Eight Haiku runs (Dec 17) reached Fortree's Gym and filed the unseen Kecleon in front of it as a bug.
                 (0x11D, "something unseen blocks Fortree's Gym: go east onto Route 120 (go(to=\"Route120\")), then go(to=\"Steven\") on the bridge, "
                         "`interact` and answer Yes: a battle with a Kecleon, then he gives the DEVON SCOPE"),
                 (0x3C9, "back in Fortree City, go(to=\"25,8\") (the unseen thing stands there, on the walkway to the Gym), `interact` and say Yes to use the DEVON SCOPE: "
                         "it shows itself and runs, and the Gym door is free")]


# Between Badges 7 and 8 (the first run looked for HM Dive for half an hour).
STORY_STEPS_7 = [(0x75, "go into Mossdeep's Space Center (the big building in the east of town), up to 2F, and beat Team Magma there with Steven"),
                 (0x7B, "visit Steven's house in Mossdeep's north-west: he gives HM Dive (nothing to teach: any Pokémon dives)"),
                 (0x81, "the Seafloor Cavern, under Route 128: go(to=\"SeafloorCavern_Room9\") dives and walks there from anywhere (any Pokémon dives: no HM to teach), "
                         "then go(to=\"17,42\") in that last room starts Archie's scene and battle"),
                 (0x137, "Dive on Route 126 to enter Sootopolis City and talk to Steven, then to Wallace in the Cave of Origin")]


# The three trials (src/monotype_trials.c): {type: [(map folder, guardian's species)] * 3}, open after Badges 3, 5 and 7.
TRIALS = {kind: [(MAP_IDS["MAP_" + args.split(", ")[i]], args.split(", ")[i + 1]) for i in (0, 3, 6)]
          for kind, args in re.findall(r"\[TYPE_(\w+)\]\s*= TRIALS\((.*?)\)", (REPO / "src/monotype_trials.c").read_text())}


def trial(g: Game) -> tuple | None:
    """(map folder, guardian's species, its place in the map's list of things) of the trial open now, or None."""
    stage = struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * 0x9B, 2))[0]  # VAR_MONOTYPE_TRIALS: how many are done
    sites = TRIALS.get(g.status.get("type", ""))
    if not sites or stage > 2 or g.badges() < (3, 5, 7)[stage]:
        return None
    folder, species = sites[stage]
    return folder, species, next(n for n, o in enumerate(area(folder).json["object_events"]) if o.get("script") == "Common_EventScript_TrialGuardian")


GYM_TOWNS = ("Rustboro City", "Dewford Town", "Mauville City", "Lavaridge Town", "Petalburg City", "Fortree City", "Mossdeep City", "Sootopolis City")


def gym_tip(g: Game) -> str:
    """The mentor's TM against the next Gym (src/monotype_mentor.c, SetUpMonotypeGymTip): one per Gym, handed over in
    that Gym's town's Pokémon Center until the Badge is won."""
    gym = next((i for i in range(8) if not g.flag(g.badge_flag + i)), 8)  # the first Badge missing, as the quest log picks it
    if gym >= 8 or g.badges() < gym or struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * 0xA1, 2))[0] >> gym & 1:  # VAR_MONOTYPE_GYM_TIPS
        return ""
    return (f" Before that Gym: your mentor waits inside {GYM_TOWNS[gym]}'s Pokémon Center with a TM that is good against it"
            " (walk in, `look`, `interact` with them, then teach the TM with `use_item`).")


LEADER_NAMES = ("ROXANNE", "BRAWLY", "WATTSON", "FLANNERY", "NORMAN", "WINONA", "TATE_AND_LIZA", "JUAN")


def story(g: Game) -> str:
    """What the story still wants before the road ahead opens, or ""."""
    if not g.flag(0x861):  # FLAG_SYS_POKEDEX_GET
        return (" But first: your rival stands at the north end of Route 103, near (10, 3). Walk up to them and `interact` (a battle),"
                " then go back to Prof. Birch's lab in Littleroot for the Pokédex. Until then the man in Oldale blocks the way west.")
    # Ten Haiku runs (Dec 17) spent seven sessions each at Petalburg's west exit: the boy there walks you back to the Gym until you go in.
    if not g.badges() and not struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * 0x57, 2))[0]:  # VAR_PETALBURG_CITY_STATE
        return (" But first: go into Petalburg City's Gym (go(to=\"PetalburgCity_Gym\")) and talk to the leader inside; a boy comes in"
                " and you show him how to catch a Pokémon. Until then the boy at Petalburg's west exit walks you back to the Gym.")
    if g.badges() == 8 and g.flag(0x864):  # FLAG_SYS_GAME_CLEAR
        return " The Champion is beaten and the credits have run: the story is finished. What is left is yours to choose."
    if g.badges() == 8 and g.flag(0x45):
        # Dec 19: ten runs asked for DRAKE or WALLACE by name and got "No way", or were walked to the Cave of Origin's Wallace
        return (" go(to=\"WALLACE\") walks the whole way, one stretch a call: through Victory Road, to your rival before the League's door (a boss battle), "
                "past the lobby's guards, then room after room; each of the five is a boss battle of yours, and after a loss all five wait again. "
                "Before the rooms: `heal` and `buy` in the lobby (EverGrandeCity_PokemonLeague_1F); inside there is no Center, but your team is healed after each of the first four rooms.")
    if g.badges() == 8 and not g.flag(0x45):  # FLAG_LEAGUE_GATE_OPEN: the official at Victory Road's door (docs/DESIGN.md, Decided Dec 18)
        spots = sum(g.flag(f) for f in (0x41, 0x1BB, 0x1BC, 0x1BD, 0x1BE, 0x1BF))  # Cave of Origin, the three Regi chambers, Marine and Terra Cave
        leaders = LEADER_NAMES
        vouch = sum(g.flag(g.trainer_flags + TRAINER_IDS[leader + "_5"]) for leader in leaders)
        open_now = ", ".join(l for l in leaders if not g.flag(g.trainer_flags + TRAINER_IDS[l + "_5"]))
        if spots < 3 or vouch < 4:
            up = storm(g)  # (Dec 18: eight runs took an ended storm for a closed road, and tried to teach Dive)
            weather = (f"A storm is up now on {up[0]} and ends after about a thousand steps: `fly` to a town near it, then go(to=\"storm\") walks (and Surfs) to its "
                       f"{'dark patch' if up[3] else 'cave mouth'} and says what comes next. " if up else
                       "No storm is up now (one that ended is not lost: he names a new one each time you ask). ")
            return (f" But first the League asks two things (its official turns you back at Victory Road until both are done). (1) Face three legendary Pokémon, "
                    f"catch or beat them: {spots} of 3 so far. " + ("" if g.flag(0x41) else "One waits in the Cave of Origin: `fly` to Sootopolis, "
                    "go(to=\"CaveOfOrigin_B1F\"), then go(to=\"9,13\") (it rests there) and `interact`. ") + "For the others, "
                    "go(to=\"Route119_WeatherInstitute_2F\"), then go(to=\"WeatherScientist\") and `interact` (upstairs, not the men on 1F; again if he first hands you "
                    "something): he names the route where a storm hides a cave "
                    "(on land a cave mouth, at sea a dark patch to DIVE into); inside, a boss fights you before the legendary: in the last room walk along "
                    "its bottom row (go(to=\"17,26\") in TerraCave_End, go(to=\"9,26\") in MarineCave_End), the legendary wakes as you pass. " + weather +
                    "Surf and Dive work with the Badges alone, for a team of any type: no Pokémon has to learn them (the HMs can't be taught and are not needed). "
                    "Two Team Magma or Aqua grunts stand at each of the six spots (Lv48-54): fight them, they are the experience for the League. "
                    + ("(2) The four Gym Leader rematches are won: nothing more to do there." if vouch >= 4 else
                       f"(2) Win four Gym Leader rematches: {vouch} of 4 so far. Go into a Gym you have beaten, go(to=\"<the Leader>\"), `interact`, answer Yes "
                       "(six Pokémon around level 50; a lost rematch can be tried again at once; a Leader you have beaten only talks). "
                       f"Not yet won: {open_now}. START > QUESTS lists both."))
    steps = {1: STORY_STEPS_1, 2: STORY_STEPS_2, 3: STORY_STEPS_3, 5: STORY_STEPS_5, 6: STORY_STEPS, 7: STORY_STEPS_7}.get(g.badges(), [])
    done = max((i for i, (flag, _) in enumerate(steps) if g.flag(flag)), default=-1)  # a later step done: the earlier ones are behind you
    left = [what for flag, what in steps[done + 1:]]
    if g.badges() == 7 and g.flag(0x137) and not g.flag(0x138):  # after the Cave of Origin, until Wallace's HM Waterfall
        # By VAR_SKY_PILLAR_STATE: five runs (Dec 18) went back up the Sky Pillar after Sootopolis's scene, as one fixed hint said.
        sky = struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * 0xCA, 2))[0]
        # (Dec 18: five runs with all three trials done read "pass the three trials" and searched for a fourth)
        done = struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * 0x9B, 2))[0] >= 3  # VAR_MONOTYPE_TRIALS
        left = [(("your three trials are done: " if done else "pass the three trials (the summit is silent until all three are done), then ") +
                 "climb the Sky Pillar (its door is on Route 131, east of Pacifidlog): go(to=\"SkyPillar_Top\"), then go(to=\"14,8\"): "
                 "the scene starts as you walk up to the one asleep there" if sky == 0 else
                 "go back to Sootopolis City (go(to=\"SootopolisCity\")): the scene there plays as you arrive" if sky == 1 else
                 "go(to=\"SootopolisCity\") first. Only once you stand in the city: go(to=\"Archie\"), `interact`; go(to=\"Maxie\"), `interact`: "
                 "they leave. Then go(to=\"Wallace\") and `interact`: he gives HM Waterfall and the Gym opens. (Your legendary waits on the Sky Pillar's top "
                 "now, but its floors have cracked and only the Mach Bike crosses them: leave it.)")]
    # Seven of ten runs (Dec 17) reached Badge 7 with no trial done, then searched whole routes for the first guardian.
    site = trial(g)
    quest = (f" A trial is open (all three are needed before the Sky Pillar): go(to=\"guardian\") walks to the {site[1].title()} that waits in {site[0]}; "
             "`interact`, then beat it or `catch` it: it is yours either way (in the PC if your party is full)." if site else "")
    if site and site[0] == "NewMauville_Inside" and not g.flag(0xD0):  # FLAG_GOT_BASEMENT_KEY_FROM_WATTSON (Electric and Steel waited at the door)
        quest += (" New Mauville's door is locked: first go(to=\"MauvilleCity\"), and once there go(to=\"Wattson\") (he stands outside) and `interact`: "
                  "he gives the BASEMENT KEY. At the door answer Yes.")
    if not left:
        return quest
    after = " After it: " + "; then ".join(left[1:]) + "." if left[1:] else ""
    return " The story's next step (nothing later opens before it is done, so do not try the later ones first): " + left[0] + "." + after + quest


def _next_steps() -> list[tuple[str, str]]:
    """The quest log's "Next Step" lines that stand in for a Badge goal: (condition, text), in the order
    BufferMonotypeQuestEntry (src/monotype_mentor.c) tries them. Read from the source, so they can't drift apart."""
    code = source("src/monotype_mentor.c")
    code = code[code.index("text = sStoryGoals[badges];"):code.index("// Badge 8 is not the last step")]
    # The one step that is put together from parts: how many trials are done, and where the next guardian waits (next_step fills those in).
    code, found = re.subn(r"\{\s*//[^\n]*\n\s*BufferMonotypeTrialsLeft\(\);.*?COMPOUND_STRING\(\"(.*?)\"\).*?return state;\s*\}",
                          lambda m: f'text = COMPOUND_STRING("{m[1]}{{STR_VAR_3}}");', code, flags=re.S)
    assert found == 1, "src/monotype_mentor.c: the trials' step of BufferMonotypeQuestEntry looks different now: fit _next_steps to it"
    steps = []
    for test, text in re.findall(r"if \((.*?)\)\s*(?://[^\n]*\s*)*text = COMPOUND_STRING\(\"(.*?)\"\);", code, re.S):
        test = " ".join(test.split()).replace("&&", "and").replace("||", "or").replace("!FlagGet", "not FlagGet")
        compile(test, "src/monotype_mentor.c", "eval")  # a condition cut wrong must fail here, not in the middle of a game (Dec 24: `state` broke in 20 runs)
        steps.append((test, re.sub(r"\\[nlp]", " ", text)))
    return steps


NEXT_STEPS = _next_steps()


def next_step(g: Game) -> str:
    """The quest log's first line, as START > QUESTS shows it now. (Dec 23: `state` gave only the Badge's line, so players
    circled Lilycove for hours where the log itself says "Climb MT. PYRE".)"""
    badges = next((i for i in range(8) if not g.flag(g.badge_flag + i)), 8)  # the first Badge missing, as the game picks it
    var = lambda at: struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * (at & 0xFFF), 2))[0]
    try:
        here = g.map_folder()
    except (KeyError, StopIteration):
        here = ""
    if badges == 8 and (here in LEAGUE or here.startswith("EverGrandeCity_Hall")):  # BufferLeagueStep, which the log asks first
        if here == LEAGUE_HALL:
            return "The ELITE FOUR wait behind the door in this hall. Beyond it there is no shop: stock up on REVIVES first."
        beaten = next((i for i in range(4) if not g.flag(0x4FB + i)), 4)
        return (f"Next: {('SIDNEY and his DARK types', 'PHOEBE and her GHOST types', 'GLACIA and her ICE types', 'DRAKE and his DRAGON types', 'WALLACE, the CHAMPION')[beaten]}. "
                f"ELITE FOUR beaten: {beaten} of 4. Your team is healed after each win. If you lose, you start again at SIDNEY.")
    if badges == 8 and not g.flag(0x864) and not g.flag(0x45):  # FLAG_SYS_GAME_CLEAR, FLAG_LEAGUE_GATE_OPEN
        spots = sum(g.flag(f) for f in (0x41, 0x1BB, 0x1BC, 0x1BD, 0x1BE, 0x1BF))
        again = sum(g.flag(g.trainer_flags + TRAINER_IDS[leader + "_5"]) for leader in LEADER_NAMES)
        if spots < 3 or again < 4:
            left = ", ".join(leader.replace("_", " ").replace("TATE AND LIZA", "TATE and LIZA") for leader in LEADER_NAMES
                             if not g.flag(g.trainer_flags + TRAINER_IDS[leader + "_5"]))
            text = "VICTORY ROAD opens once you have faced 3 legendary POKéMON and beaten 4 GYM LEADERS again. "
            text += f"Legends faced: {spots} of 3. The entry LEGENDS in this log says where they are. " if spots < 3 else f"Legends faced: {spots}. That is enough. "
            return text + (f"LEADERS beaten again: {again} of 4. They wait in their GYMS. Still to face: {left}." if again < 4
                           else f"LEADERS beaten again: {again}. That is enough.")
    if badges == 8 and g.flag(0x864):
        return "You are the CHAMPION! Your rival, WALLY and the GYM LEADERS all want rematches."
    names = {"badges": badges, "trials": var(0x9B), "type": 0, "TYPE_NONE": -1, "VAR_SOOTOPOLIS_CITY_STATE": 0x405E, "VAR_PETALBURG_CITY_STATE": 0x4057, "VAR_MOSSDEEP_CITY_STATE": 0x405D,
             "FLAG_SYS_POKEDEX_GET": 0x861, "FlagGet": g.flag, "VarGet": var} | FLAG_IDS
    for test, text in NEXT_STEPS:
        if eval(test, {"__builtins__": {}}, names):
            site = trial(g) if "{STR_VAR_3}" in text else None
            return text.replace("{STR_VAR_2}", str(names["trials"])).replace("{STR_VAR_3}", f"{site[1].replace('_', ' ')}, waiting in {site[0]}." if site else "a guardian.")
    goal = struct.unpack_from("<I", g.e.rom, g.at["sStoryGoals"] - gba.ROM_START + 4 * badges)[0] - gba.ROM_START
    return decode(g.e.rom[goal:goal + 400])


def way(g: Game) -> str:
    """What a blocked road's message says of the story: the next step, or who to ask for it."""
    return " Read what people here say, `state` for the quest log's line, or ask with `hint`." if ASK_HINTS else story(g)


def report(g: Game, why: str, said: list[str]) -> str:
    """What every action tool returns: the text that went by, why the game stopped, and what it waits for."""
    # The last few boxes, without the one-word ones (a cry's name) and cut where they run long: every line is re-read at every later call.
    heard = [t for t in said if " " in t or len(t) >= 20]
    heard = [t for t in heard[:-6] if "TRIAL PASSED" in t] + heard[-6:]  # (Dec 24: two players thought that nobody had said so)
    lines = [f'"{text if len(text) <= 220 else text[:217] + "…"}"' for text in heard]
    if why.startswith("battle") and "YesNo" in why:
        lines.append("The battle asks Yes or No (see the text above). `keys` \"A\" answers Yes, \"DOWN A\" No; then `advance`.")
    elif why.startswith("battle"):
        lines.append(f"Battle, your turn ({why.split(': ')[1]}). Choose with `battle`.\n{g.battle_text(short=True)}")
    elif why == "free":
        me = g.player()
        lines.append(f"You can move. {g.map_folder()} ({me['x']}, {me['y']}).")
    elif why.startswith("menu"):
        if "YesNo" in why:
            lines.append("A Yes/No box is open. answer(choice=1) says Yes, answer(choice=2) No.")
        elif g.choices()[3:4] == ["POKéNAV"] and len(g.choices()) == 8:
            # Rustboro's Match Call lesson: a made-up START menu that takes only POKéNAV, then a call to Mr. Stone and SWITCH OFF.
            # Two Haiku runs (Dec 17) spent a session each on it, so the tool does it.
            for _ in range(3 - g.choice_cursor(8)):
                g.e.command("press DOWN 3 9")
            for press in ["A 4 240", "DOWN 4 20", "DOWN 4 20", "A 4 120", "A 4 60", "A 4 200"] + ["B 4 90"] * 12 + ["B 4 180"]:  # B reads the call, then leaves the list
                g.e.command("press " + press)
            for _ in range(3):
                if g.screen() == "CB2_Pokenav":
                    g.e.command("press DOWN 4 20")
                    g.e.command("press A 4 240")
            return report(g, *g.advance(), ) if not g.choices() else "\n".join(lines + ["The scientist's START menu is open: pick 4 (POKéNAV), call Mr. Stone in MATCH CALL, then SWITCH OFF."])
        elif g.choices():
            lines.append("A choice box is open: " + "  ".join(f"{i}. {text}" for i, text in enumerate(g.choices(), 1)) + ". Pick one with `answer`.")
        else:
            lines.append(f"A menu or choice is open ({why.split(': ')[1]}). Use `keys` (it returns a picture) to answer it.")
            if "HandleChooseMonInput" in why and g.u8(g.at["gPartyMenu"] + 8) & 0xF == 4:  # PARTY_MENU_TYPE_CHOOSE_NUMBER: STEVEN's tag battle and the like (Dec 23: two runs walked off from this screen)
                lines.append("You pick who fights: A on a Pokémon, then A on ENTER, for each one the screen asks for; then A on CONFIRM. The battle starts after that.")
    elif why.startswith("screen") and "PartyMenu" in why and g.in_battle():
        party = g.party()  # while this screen is open the party is in battle order: the one out is first
        able = ", ".join(f"{i}. {m['name']} Lv{m['level']} HP {m['hp']}/{m['max_hp']}" for i, m in g.team() if m["hp"] and not m["egg"]
                         and not (g.u8(g.at["gBattlersCount"]) == 4 and m["id"] in {o["id"] for o in party[:2]}))  # (a double battle: the partner is out already, Dec 23)
        if party and party[0]["hp"]:  # "Will you switch?" answered Yes: the switch is optional
            lines.append(f"The party screen is open to switch. Choose with battle(action=\"switch N\"), or `keys` \"B\" keeps {party[0]['name']} in. Able to fight: {able}.")
        else:
            lines.append(f"Your Pokémon is out of the fight and the game asks who comes in. Choose with battle(action=\"switch N\"). Able to fight: {able}.")
    elif why.startswith("screen") and g.exchanging():
        mons = g.to_send()
        lines.append(f"The PC is open for the exchange, {g.u8(g.at['sExchangeCount'])} of 3 picked. The aide takes: " +
                     "  ".join(f"{i}. {name}" for i, (_, _, name) in enumerate(mons[:40], 1)) + ". `answer` with a number sends that one; `keys` \"B\" leaves.")
    elif why == "screen: MainCB2" or "ReplaceMove" in why:  # the summary screen, here to pick the move a new one replaces (it cost runs a call or two each time, and one a scene)
        lines.append("The move screen: a new move wants a slot. `keys` \"A\" on the move to forget (DOWN moves the cursor; the fifth line is the new move: "
                     "A there, or B, keeps the old four), then `advance` until the battle's text is over.")
    elif why == "screen: CB2_QuestLog":
        text = lambda name: " ".join(decode(g.e.read(g.at[name], 600).split(b"\xff")[0] + b"\xff").split())
        lines = [f"The quest log is open, on \"{text('gStringVar1')}\": {text('gStringVar4')}\n"
                 "It is one page: `keys` \"DOWN\" or \"UP\" goes to the next quest and its text is under the list, \"A\" turns a long text's page, \"B\" closes."]
    elif why.startswith("screen"):
        lines.append(f"Another screen is up ({why.split(': ')[1]}). Use `keys` to work it, or `screenshot` to look.")
    elif why == "waiting":
        lines.append("The game seems to wait for you, with no text asking. `screenshot` to see why (a Yes/No box, a level-up, a cutscene).")
    else:
        lines.append("The game is still busy. Call `advance` again.")
    return "\n".join(lines) + g.poll()


# ---------------------------------------------------------------------------
# The tools
# ---------------------------------------------------------------------------

def register(server) -> None:
    """Add the tools to mcp_server's MCP server. Called once by mcp_server.py."""
    global gba
    gba = server
    mcp = server.mcp
    def with_pictures(result):
        """The reply with what the player saw for the first time, two pictures at most, side by side as one (about 400 tokens):
        no turn is spent on asking for them, and a picture is paid for once a run, not at every step."""
        g = games.get(os.environ["PLAY_RUN"])
        if g is None or not g.fresh:
            return result
        new, g.fresh = g.fresh[-2:], []
        if not PICTURES or not isinstance(result, str):  # (a reply that has its own picture keeps to that one)
            return result
        sheet = gba.PILImage.new("RGB", (480 * len(new) + 8 * (len(new) - 1), 320), "white")
        for i, (_, path) in enumerate(new):
            with gba.PILImage.open(path) as picture:
                sheet.paste(picture.convert("RGB").resize((480, 320), gba.PILImage.NEAREST), (488 * i, 0))
        png = io.BytesIO()
        sheet.save(png, "PNG")
        return [result + "\n(New things seen during this call, not what is up now: " + " | ".join(label for label, _ in new) + ")", gba.Image(data=png.getvalue(), format="png")]

    # One tool at a time: a call the client gave up on goes on here, and the next one then drove the same game (Dec 23: the
    # play clock was misread between two of its frames, and a run of 47 minutes was closed as "stuck for two hours").
    one_call = threading.RLock()
    if os.environ.get("PLAY_RUN"):
        # A playthrough session has one run, so its tools take no `name` (about 10 tokens less in each of a run's
        # 4,500 calls) and answer in plain text, not JSON (no `\n` for each line break, no output schema).
        class Slim:
            @staticmethod
            def tool():
                def add(fn):
                    sig = inspect.signature(fn)
                    def tool(**kw):
                        with one_call:
                            return with_pictures(fn(name=os.environ["PLAY_RUN"], **kw))
                    tool.__name__, tool.__doc__ = fn.__name__, fn.__doc__
                    tool.__signature__ = sig.replace(parameters=[v for k, v in sig.parameters.items() if k != "name"])
                    tool.__annotations__ = {k: v for k, v in fn.__annotations__.items() if k != "name"}
                    server.mcp.tool(structured_output=False)(tool)
                    return fn
                return add
        mcp = Slim

    @mcp.tool()
    def state(name: str) -> str:
        """Where you are, Badges, money, the next story step, trainers left on this map, your party (moves as
        name/type/power/PP) and your bag. In a battle, the battle too."""
        g = game(name)
        lines = []
        try:
            me = g.player()
            lines.append(f"{g.map_folder()} ({me['x']}, {me['y']})" + (", surfing" if me["surfing"] else "") + f". Badges {g.badges()}, ¥{g.money()}, play time {clock(g.playtime())}.")
            a = area(g.map_folder())
            left = [a.trainers[o["script"]] for o in a.json["object_events"] if o["script"] in a.trainers and not g.beaten(a.trainers[o["script"]])]
            if left:
                came = a.reach((me["x"], me["y"]), me["elevation"], me["surfing"], in_the_way(g, a, me), can=g.can())
                spots = {a.trainers[o["script"]]: (o["x"], o["y"]) for o in a.json["object_events"] if o["script"] in a.trainers}
                far = [t for t in left if a.beside(came, spots[t]) is None]  # (Dec 23: a player spent its calls on four behind trees to Cut)
                near = [t for t in left if t not in far]
                lines.append("Trainers not beaten here: " + "; ".join(filter(None, [", ".join(dict.fromkeys(near)),
                             "no way to them from this spot now: " + ", ".join(dict.fromkeys(far)) if far else ""])) + ".")
        except (gba.ToolError, KeyError, FileNotFoundError, StopIteration):
            lines.append(f"Screen: {g.screen()}. Badges {g.badges()}, ¥{g.money()}.")
        if "sStoryGoals" in g.at:  # the "Next Step" entry of START > QUESTS: one line per Badge count
            lines.append(f"Next: {next_step(g)}" + ("" if ASK_HINTS else story(g) + gym_tip(g)))
        if g.map_folder() == LEAGUE_HALL:
            lines.append("This hall has a nurse and a shop counter (`buy`: Potions, Revives). Past the door there is neither until the Champion is beaten.")
        if g.in_battle():
            lines.append("Battle:\n" + g.battle_text(short=True))
        def brief(move: int, pp: int) -> str:
            word, = struct.unpack_from("<I", g.e.rom, g.at["gMovesInfo"] - gba.ROM_START + move * g.move_size + 8)
            return f"{MOVE_NAMES.get(move, move)}/{gba.TYPE_NAMES.get(word >> 16 & 31, '?')[:3]}/{(word >> 23) or '-'}/{pp}"
        for i, m in g.team():
            lines.append(f"{i}. an Egg" if m["egg"] else f"{i}. {m['name']} L{m['level']} {m['hp']}/{m['max_hp']}{g.status_text(m['status'])} [{'/'.join(g.e.types_of(m['species']))}]"
                         + (f" @{ITEM_NAMES.get(m['item'], m['item'])}" if m["item"] else "") + ": " + " ".join(brief(x, pp) for x, pp in m["moves"]))
        bag = [f"{pocket}: " + ", ".join(item_text(i) + (f" x{n}" if n > 1 else "") for i, n in items) for pocket, items in g.bag().items() if items]
        if not g.bag()["Poké Balls"]:  # two runs took an empty pocket for Balls that "vanished after a heal" (Dec 17, 18)
            bag.append("Poké Balls: none (a Mart sells them)")
        # The bag is a third of this reply late in the game, and every reply is read again at each later turn: list it when it changed.
        lines += bag if bag != getattr(g, "bag_shown", None) else ["Bag: as in your last `state`."]
        g.bag_shown = bag
        return "\n".join(lines) + g.poll()

    @mcp.tool()
    def look(name: str, radius: int = 8) -> str:
        """The map around you as text: a grid of tiles, then the people, doors, signs and exits with their
        coordinates. Use the coordinates with walk_to. Costs far less than a screenshot.
        Grid: @ you, . floor, # wall, " tall grass, ~ water, v ^ < > ledges and water currents (one way), D door or stairs,
        a letter for each person or thing (listed below the grid). radius: tiles shown each way (default 8, max 20);
        the doors, signs and exits listed below the grid cover the whole map whatever the radius."""
        g = game(name)
        try:
            me, a = g.player(), area(g.map_folder())
        except (KeyError, FileNotFoundError, StopIteration):
            raise gba.ToolError("The map can't be read just now (a ride, a cutscene, a special room). `advance`, or `screenshot`.")
        radius = max(4, min(radius, 20))
        live = [o for o in g.objects() if o["index"] != me["index"]]
        entries = a.json["object_events"]
        letters, legend = {}, []
        for n, o in enumerate(live):
            letter = "abcdefghijklmnopqrstuwxyz"[n % 25]
            letters[(o["x"], o["y"])] = letter
            entry = entries[o["local"] - 1] if 1 <= o["local"] <= len(entries) and o["here"] else None
            if entry is None:
                what = ("your Pokémon, following you (you can walk through it)" if o["local"] >= 0xFE else
                        f"a wild {gba.SPECIES_NAMES.get(o['wild'], '?')} [{'/'.join(g.e.types_of(o['wild']))}]: go(to=\"{gba.SPECIES_NAMES.get(o['wild'], '?')}\") walks into it to battle it"
                        if o["wild"] else "someone on the next map")
            else:
                what = entry["graphics_id"].removeprefix("OBJ_EVENT_GFX_").replace("_", " ").lower()
                if MENTOR.search(entry["script"]):  # two runs "found no mentor": the list called them "var 4" (Dec 18)
                    what = "your mentor"
                if entry["script"] == "EventScript_ExchangeAide":
                    what = "the PROFESSOR's aide, who trades Pokémon: go(to=\"aide\")"
                trainer = a.trainers.get(entry["script"])
                if trainer:
                    beaten = g.beaten(trainer)
                    what += f": trainer {trainer}" + (" (beaten)" if beaten else " (NOT beaten" + (", will challenge you on sight)" if entry["trainer_type"] != "TRAINER_TYPE_NONE" else ")"))
            legend.append(f"  {letter} ({o['x']}, {o['y']}) {what}")
        warps = {(w["x"], w["y"]): w for w in a.json.get("warp_events", [])}
        signs = {(b["x"], b["y"]): b for b in a.json.get("bg_events", []) if b["type"] == "sign"}
        rows = []
        for y in range(me["y"] - radius, me["y"] + radius + 1):
            row = ""
            for x in range(me["x"] - radius, me["x"] + radius + 1):
                if (x, y) == (me["x"], me["y"]):
                    row += "@"
                elif (x, y) in letters:
                    row += letters[(x, y)]
                elif not a.inside(x, y):
                    row += " "
                elif (x, y) in warps:
                    row += "D"
                else:
                    collision, _, behaviour = a.tile(x, y)
                    ledge = {"MB_JUMP_SOUTH": "v", "MB_JUMP_NORTH": "^", "MB_JUMP_WEST": "<", "MB_JUMP_EAST": ">", "MB_SOUTHWARD_CURRENT": "v",
                             "MB_NORTHWARD_CURRENT": "^", "MB_WESTWARD_CURRENT": "<", "MB_EASTWARD_CURRENT": ">"}.get(behaviour)
                    row += ledge or ("~" if a.water(x, y) else "#" if collision else "s" if (x, y) in signs else
                                     '"' if behaviour in ("MB_TALL_GRASS", "MB_LONG_GRASS") else ".")
            rows.append(row)
        # Off the map is blank: drop blank rows and columns at the edges (they cost tokens and say nothing).
        top = next(i for i, r in enumerate(rows) if r.strip())
        rows = [r.rstrip() for r in rows[top:len(rows) - next(i for i, r in enumerate(reversed(rows)) if r.strip())]]
        left = min(len(r) - len(r.lstrip(" ")) for r in rows if r.strip())
        rows = [r[left:] for r in rows]
        out = [f"{a.folder}, {a.width}x{a.height} tiles. You are at ({me['x']}, {me['y']}); the grid's top-left is ({me['x'] - radius + left}, {me['y'] - radius + top}). x grows right, y grows down."]
        out += rows
        if legend:
            out += ["People and things:"] + legend
        near = lambda x, y: abs(x - me["x"]) <= radius and abs(y - me["y"]) <= radius  # the rest of the map: `go` knows it
        if any(near(*spot) for spot in warps):
            out += ["Doors: " + ", ".join(f"({x}, {y}) {MAP_IDS.get(w['dest_map'], w['dest_map'])}" for (x, y), w in sorted(warps.items()) if near(x, y)
                                           # (a Terra Cave mouth is only there while the storm is on it: Steel walked up to two closed ones, Dec 18)
                                           and (w["dest_map"] != "MAP_TERRA_CAVE_ENTRANCE" or storm(g) == (a.folder, x, y, False)))]
        if any(near(*spot) for spot in signs):
            out += ["Signs: " + ", ".join([f"({x}, {y})" for x, y in sorted(signs) if near(x, y)][:4])]
        for c in a.json.get("connections") or []:
            out.append(f"Exit {c['direction']}: {MAP_IDS.get(c['map'], c['map'])}")
        return "\n".join(out) + g.poll()

    def free(g: Game) -> bool:
        return not g.in_battle() and g.screen() == "CB2_Overworld" and not g.locked()

    def back_to_the_map(g: Game) -> None:
        for _ in range(6):
            if free(g):
                return
            g.e.command("press B 4 40")
            g.advance(600)  # a goodbye line, a screen fading back

    def ready(g: Game) -> bool:
        """Before a tool that starts from the map: let text finish and close any menu left open with B, as a
        player does on the way out. False if the game still wants something (a battle, a question B can't close)."""
        if free(g):
            return True
        why, _ = g.advance()
        if why.startswith(("menu", "screen")):
            back_to_the_map(g)
        return free(g)

    def walk(g: Game, steps: str) -> tuple[int, str]:
        """Send steps to harness.lua's `path`. Stops for a battle, a script taking the controls, or a new map."""
        me = g.player()
        coords = g.at["gObjectEvents"] + me["index"] * g.object_size + g.coords_at
        group, number = g.e.read(g.save1() + 4, 2)
        save = g.at["gSaveBlock1Ptr"]
        # No B under water: there it asks to surface, and every walk ended at that question (three runs, Dec 17).
        run = "" if area(g.map_folder()).underwater else "B"
        reply = g.e.command(f"path {coords:x} {run}{steps} {g.at['gMain'] + g.main_state + 1:x}:02:02 !{g.at['sLockFieldControls']:x}:ff:00 "
                            f"!*{save:x}+4:ff:{group:x} !*{save:x}+5:ff:{number:x}").split()
        return int(reply[1]), " ".join(reply[2:4]) if reply[2] == "stop" else reply[2]

    def search(g: Game, spot: tuple[int, int], limit: int = 1500) -> bool:
        """A room whose way changes as you walk it (Fortree's turning gates, ice that cracks): find the way by
        walking it. A search over real steps, nearest to `spot` first, with a snapshot at each new
        place-and-room-state. Stops where a step starts something (a trainer's eyes): the
        game is left there. False, back at the start, if `limit` places don't reach it.
        shortcut: the room's state is its tiles, the 16 temporary variables (the gates' positions) and where its
        people and things stand (Mossdeep's sliding blocks); add what another puzzle keeps elsewhere."""
        folder, states = g.map_folder(), g.e.folder / "states"
        def key():
            me = g.player()
            g.refresh()
            people = len(area(folder).json.get("object_events", []))  # (not the Pokémon that follows you)
            # shortcut: only the people and things on screen count (all of them makes Mossdeep Gym 180,000 states),
            # so a switch that moves things off screen can be missed: see mossdeep()
            return (me["x"], me["y"], area(folder).blocks, g.e.read(g.save1() + g.vars_at, 32),
                    tuple(sorted((o["local"], o["x"], o["y"]) for o in g.objects() if o["here"] and 0 < o["local"] <= people)))
        g.e.command(f"savestate {states / 'search-0.ss'}")
        seen, queue, found = {key()}, [(0, 0)], False
        while queue and len(seen) < limit and not found:
            _, node = heapq.heappop(queue)
            for step in "UDLR":
                g.e.command(f"loadstate {states / f'search-{node}.ss'}")
                walk(g, step)
                last = None
                for _ in range(80):  # let a spin tile, a slide or a warp pad finish: the same free tile twice running
                    g.e.command("wait 8")
                    now = g.player() if free(g) else None
                    if now and (now["x"], now["y"]) == last:
                        break
                    last = (now["x"], now["y"]) if now else None
                if g.in_battle():  # a wild Pokémon (a cave): chance, not the way; this step is tried again from another place
                    continue
                if not free(g) or g.map_folder() != folder:
                    found = g.map_folder() == folder  # someone saw you: that is the way on
                    if found:
                        break
                    continue
                here = key()
                if here in seen:
                    continue
                seen.add(here)
                if abs(here[0] - spot[0]) + abs(here[1] - spot[1]) <= 1:
                    found = True
                    break
                g.e.command(f"savestate {states / f'search-{len(seen) - 1}.ss'}")
                heapq.heappush(queue, (abs(here[0] - spot[0]) + abs(here[1] - spot[1]), len(seen) - 1))
        if not found:
            g.e.command(f"loadstate {states / 'search-0.ss'}")
        for file in states.glob("search-*.ss"):
            file.unlink()
        return found

    def switches_of(a: Area) -> dict:
        """{floor switch: the tiles its script shuts and opens (x, y, shut)} for this map's switches whose script says so
        (setmetatile x, y, tile, TRUE/FALSE, also through a call). A Gym's switches are specials: not here."""
        if a.folder not in SWITCHES:
            script = source(f"data/maps/{a.folder}/scripts.inc") if (REPO / f"data/maps/{a.folder}/scripts.inc").exists() else ""

            def tiles(name: str, depth: int = 0) -> list:
                body = re.search(rf"^{name}::?\n(.*?)\n\t(?:end|return)\b", script, re.S | re.M)
                out = []
                for line in body[1].splitlines() if body and depth < 3 else []:
                    m = re.match(r"\tsetmetatile (\d+), (\d+), \w+, (TRUE|FALSE)", line)
                    if m:
                        out.append((int(m[1]), int(m[2]), m[3] == "TRUE"))
                    m = re.match(r"\tcall (\w+)$", line)
                    if m:
                        out += tiles(m[1], depth + 1)
                return out

            found = {(c["x"], c["y"]): tiles(c["script"]) for c in a.json.get("coord_events", []) if c.get("script")}
            SWITCHES[a.folder] = {spot: changes for spot, changes in found.items() if changes}
        return SWITCHES[a.folder]

    def switched(a: Area, blocks: bytes, changes: list) -> bytes:
        new = bytearray(blocks)
        for x, y, shut in changes:
            at = 2 * (y * a.width + x)
            new[at + 1] = new[at + 1] & ~0x0C | (0x04 if shut else 0)  # the block's collision bits
        return bytes(new)

    def live_switches(a: Area, blocks: bytes | None = None) -> set:
        """Switches not to walk over: those that would change the doors now and that another switch undoes (New
        Mauville's blue and green buttons). Walking over one on the way to the next shut the way again (Dec 18).
        A trigger nothing undoes (Jagged Pass's hideout door) is the story's and is walked over as before."""
        all_of = switches_of(a)
        blocks = blocks or a.blocks
        undone = {spot for spot, changes in all_of.items()
                  if any((x, y, not shut) in other for other in all_of.values() for x, y, shut in changes)}
        return {spot for spot in undone if switched(a, blocks, all_of[spot]) != blocks}

    def switch_order(g: Game, a: Area, me: dict, arrived):
        """The floor switch to step on next so that, switch after switch, the way opens: New Mauville's blue and green
        buttons undo each other, and stepping on whichever is near leads into a dead end. The order is searched on
        what each switch's script shuts and opens. None if the map has no such switches or no order opens the way."""
        switches = switches_of(a)
        live, start = a.blocks, (me["x"], me["y"])
        seen, queue = {(live, start)}, [(live, start, None)]
        try:
            while queue and switches:
                blocks, at, first = queue.pop(0)
                a.blocks = blocks
                a.reached.clear()
                shun = live_switches(a, blocks) - {at}
                if first and plan(a.folder, (at[0], at[1], me["elevation"], False), shun, g.can(), arrived) is not None:
                    return first
                came = {(n[0], n[1]) for n in a.reach(at, me["elevation"], False, shun, can=g.can())}
                for spot, changes in switches.items():
                    new = switched(a, blocks, changes)
                    near = spot in came or any((spot[0] + dx, spot[1] + dy) in came for dx, dy, _ in STEPS.values())
                    if near and new != blocks and (new, spot) not in seen:
                        seen.add((new, spot))
                        queue.append((new, spot, first or spot))
            return None
        finally:
            a.blocks = live
            a.reached.clear()

    def folder_now(g: Game) -> str:
        try:
            return g.map_folder()
        except (KeyError, StopIteration):
            return ""

    def pressed_ice(pressed: set) -> bool:
        """At most six tries at the ice in one trip (three floors, and a fall or two)."""
        tries = sum(1 for key in pressed if key[0] == "ice")
        pressed.add(("ice", tries))
        return tries < 6

    def sootopolis(g: Game) -> bool:
        """Juan's Gym: walk the next ice floor, every tile once, which opens the stairs above it. Each floor is entered
        and left at x = 8. True if a floor was walked (or the room had to be reset), False if there is nothing to do here.
        (Four runs, Dec 18, crossed the ice the short way, fell, and tried to climb the basement's slides.)"""
        g.refresh()
        a = area("SootopolisCity_Gym_1F")
        for bottom, top in ((19, 17), (14, 12), (9, 6)):
            if a.tile(8, top - 1)[2] != "MB_SLIDE_SOUTH":
                continue  # its stairs are open
            tiles = {(x, y): a.tile(x, y)[2] for y in range(top, bottom + 1) for x in range(a.width)}
            ice = {spot for spot, kind in tiles.items() if kind == "MB_THIN_ICE"}
            steps = ice_path(ice, (8, bottom), (8, top))
            if "MB_CRACKED_ICE" in tiles.values() or not steps or walk_xy(g, 8, bottom + 1) != ("done", True):
                # ice already stepped on can't be walked whole: the door and back makes the room new
                if walk_xy(g, 8, 24) != ("done", True):
                    return False
                walk(g, "DD")
                g.advance()
                walk(g, "U")
                g.advance()
                return g.map_folder() == "SootopolisCity_Gym_1F"
            for letter in "U" + steps:  # one step a command: a step sent twice breaks the ice
                if walk(g, letter)[0] != 1:
                    break
            g.advance()  # the stairs open (a pause, a sound)
            return True
        return False

    def mossdeep(g: Game) -> str | None:
        """Mossdeep Gym's last lock: the green switch at (15, 34) turns the statues in the small room at (11-13, 32-35),
        which is entered from the pad at (11, 3) and left by the pad at (13, 32) into the Leaders' room.
        Returns a report if something stopped the walk (a trainer), "" once in the Leaders' room, None if it can't.
        shortcut: a route written by hand for this one room, because the search can't see statues off screen."""
        for _ in range(3):
            for spot in ((15, 34), (11, 3)):
                me = g.player()
                if 11 <= me["x"] <= 13 and me["y"] >= 32:
                    break
                if (me["x"], me["y"]) != spot and not search(g, spot):
                    return None
                why, said = g.advance()
                if why != "free":
                    return report(g, why, said)
                for _ in range(5 if spot == (15, 34) else 1):  # onto the switch until the way past the statues is clear
                    walk_xy(g, *spot)
                    g.advance()
                    if spot != (15, 34) or not {(o["x"], o["y"]) for o in g.objects() if o["here"]} & {(12, 34), (13, 34), (13, 33)}:
                        break
                    walk(g, "R")
            walk(g, "RURUU")
            g.advance()
            if g.player()["x"] > 14 and g.player()["y"] < 12:
                return ""
        return None

    def follow(g: Game, steps: str) -> tuple[int, str]:
        """Walk a planned path. A lower-case step needs a field move: face that way, press A, say Yes
        (Surf and Waterfall then carry you; a cut tree or smashed rock leaves the step to take)."""
        done = 0
        for part in re.findall("a[UDLR]|[UDLR]+|[udlrb]", steps):
            if part[0] == "a":  # a ride: face the attendant, ask, say Yes, sit through it
                folder = (g.map_folder(), g.player()["x"], g.player()["y"])
                g.e.command(f"press {BUTTON[part[1]]} 2 10")
                g.e.command("press A 4 12")
                if g.advance()[0].startswith("menu"):
                    g.e.command("press A 4 12")
                for _ in range(8):
                    if g.advance()[0] == "free":
                        break
                if (g.map_folder(), g.player()["x"], g.player()["y"]) == folder:
                    return done, "blocked"
                done += 1
            elif part == "b":  # Dive: A on deep water, B to come back up, then Yes (B on the surface does nothing: Dec 17)
                g.e.command(f"press {'B' if area(g.map_folder()).underwater else 'A'} 4 12")
                why, _ = g.advance()
                if why.startswith("menu"):
                    g.e.command("press A 4 12")
                    g.advance()
                done += 1
            elif part.islower():
                before = g.player()
                g.e.command(f"press {BUTTON[part.upper()]} 2 10")
                g.e.command("press A 4 12")
                why, _ = g.advance()
                if why.startswith("menu"):
                    g.e.command("press A 4 12")
                    why, _ = g.advance()
                if why != "free":
                    return done, "stop"
                now = g.player()
                if (now["x"], now["y"]) == (before["x"], before["y"]) and walk(g, part.upper())[1] != "done":
                    return done, "blocked"
                done += 1
            else:
                while part:  # a step onto a water current is sent alone and left to carry you: `path` counts tiles, not steps
                    me, a, cut = g.player(), area(g.map_folder()), 0
                    x, y = me["x"], me["y"]
                    for cut, letter in enumerate(part, 1):
                        x, y = x + STEPS[letter][0], y + STEPS[letter][1]
                        if a.inside(x, y) and a.tile(x, y)[2] in CURRENTS:
                            break
                    carried = a.inside(x, y) and a.tile(x, y)[2] in CURRENTS
                    n, why = walk(g, part[:cut])
                    if carried and why in ("done", "blocked") and n >= cut - 1:
                        last = None
                        for _ in range(80):
                            g.e.command("wait 8")
                            now = g.player()
                            if (now["x"], now["y"]) == last:
                                break
                            last = (now["x"], now["y"])
                        n, why = cut, "done"
                    done += n
                    if why != "done":
                        return done, why
                    part = part[cut:]
        return done, "done"

    def in_the_way(g: Game, a: Area, me: dict, wild: bool = True) -> set:
        """Tiles people and things stand on now. Not your own Pokémon, a wild one, or a tree or rock the Badges let you clear."""
        can = g.can()
        # wild=False: without the wild Pokémon. One in a corridor one tile wide would shut the cave; walking into it is a battle.
        return {(o["x"], o["y"]) for o in g.objects() if o["index"] != me["index"] and o["local"] < 0xFE and (wild or not o["wild"])
                and a.clearable.get((o["x"], o["y"])) not in can} | (live_switches(a) - {(me["x"], me["y"])})

    def step_on(g: Game, folder: str, x: int, y: int) -> None:
        """A warp you step onto (Lavaridge Gym's holes, Aqua Hideout's pads) fires only when the step ends with the
        button still held, and a walk lets go as it lands (three runs, Dec 17, stood on Lavaridge's for hours).
        Step off, then back on holding the button."""
        for letter, (dx, dy, _) in STEPS.items():
            walk(g, {"U": "D", "D": "U", "L": "R", "R": "L"}[letter])
            me = g.player()
            if g.map_folder() != folder:
                return
            if (me["x"], me["y"]) == (x - dx, y - dy):
                g.e.command(f"press {BUTTON[letter]} 24 30")
                return

    def walk_xy(g: Game, x: int, y: int) -> tuple[str, bool]:
        """Walk to a tile of this map, or beside it if it can't be stood on, or as near as the map allows.
        Returns how the walk ended (done, or what stopped it) and whether it got there."""
        a, avoid, why, exact = area(g.map_folder()), set(), "done", True
        for _ in range(12):
            me = g.player()
            if (me["x"], me["y"]) == (x, y):
                # An exit mat (the way out of most buildings) only works when you push against the wall behind it.
                arrow = re.fullmatch(r"MB_(?:WATER_)?(NORTH|SOUTH|EAST|WEST)_ARROW_WARP", a.tile(x, y)[2])
                if arrow:
                    walk(g, {"NORTH": "U", "SOUTH": "D", "EAST": "R", "WEST": "L"}[arrow.group(1)])
                break
            steps, face, exact = a.route((me["x"], me["y"]), me["elevation"], (x, y), me["surfing"],
                                         in_the_way(g, a, me) - (live_switches(a) & {(x, y)}), avoid, g.can())  # (a switch asked for by name is stepped on)
            if not exact and any(o["wild"] for o in g.objects()):  # a wild Pokémon shuts the only way: into it
                through = a.route((me["x"], me["y"]), me["elevation"], (x, y), me["surfing"],
                                  in_the_way(g, a, me, wild=False) - (live_switches(a) & {(x, y)}), avoid, g.can())
                if through[2]:
                    steps, face, exact = through
            if not steps:
                if face:
                    g.e.command(f"press {BUTTON[face]} 2 10")
                break
            done, why = follow(g, steps)
            if why == "blocked":
                at = g.player()
                avoid.add((at["x"], at["y"], steps[done].upper()))  # the game refused this step: plan around it
            elif why != "done":
                break
        return why, exact

    @mcp.tool()
    def walk_to(name: str, x: int, y: int) -> str:
        """Walk (running, if you have the shoes) to a tile on this map, by the shortest way the map allows.
        Prefer `go`, which takes a name and crosses maps; this is for an exact tile (an item ball, a patch of grass).
        If the tile is a person, a sign or a counter, you stop next to it, facing it: then call `interact`.
        The walk stops early when something happens (a wild Pokémon, a trainer who sees you, a cutscene);
        the reply says what, and what the game now waits for."""
        g = game(name)
        if not ready(g):
            return report(g, *g.advance())
        _, exact = walk_xy(g, x, y)
        note = "" if exact else f"({x}, {y}) can't be reached from where you were (water, a ledge, a tree, another level): you went as near as the map allows.\n"
        return note + report(g, *g.advance())

    def squash(text: str) -> str:
        return re.sub("[^a-z0-9]", "", text.lower())

    def met(g: Game, label: str, number: int) -> str:
        """Beside someone at the end of a trip, unless the story has them elsewhere (Wattson before New Mauville is done,
        Capt. Stern before the museum: some twenty calls for help, Dec 23)."""
        if any(o["here"] and o["local"] == number + 1 for o in g.objects()):
            return f"You are beside {label}, facing them. `interact` to talk.\n"
        return f"This is where {label} stands, but nobody is here now: the story has them elsewhere, or not here yet.\n"

    def find(g: Game, to: str):
        """What `go` was asked for: ("person", map, number in the map's file, label) or ("maps", {maps}, label)."""
        want, here = squash(to), area(g.map_folder())
        tile = re.fullmatch(r"\s*\(?(\d+)\s*,\s*(\d+)\)?\s*", to)
        if tile:
            return "tile", here.folder, (int(tile[1]), int(tile[2])), f"({tile[1]}, {tile[2]})"
        if want in ("wild", "wildpokemon") or want in {squash(n) for n in gba.SPECIES_NAMES.values()}:
            return "wild", want, to
        if want in ("wallace", "champion", "thechampion") and g.badges() >= 8:
            # the Champion, not the Wallace of the Cave of Origin's scene (six runs were walked there, Dec 19)
            return "maps", {"EverGrandeCity_ChampionsRoom"}, "the Champion's room"  # (the scene starts as you walk in)
        if want == "steven":
            # From the next map over, the name matched his house and two caves: `go` walked to the wrong end of Route 120 (Dec 23)
            for folder in ("GraniteCave_StevensRoom", "Route120", "MossdeepCity_SpaceCenter_2F", "MossdeepCity_StevensHouse"):
                for n, o in enumerate(area(folder).json.get("object_events", [])):
                    if o["graphics_id"].endswith("_STEVEN") and not (o["flag"] in FLAG_IDS and g.flag(FLAG_IDS[o["flag"]])):
                        return "person", folder, n, "STEVEN"
        if want in ("storm", "stormcave", "darkpatch", "cavemouth"):
            up = storm(g)
            if not up:
                raise gba.ToolError("No storm is up now. A storm that ended is not lost: go(to=\"Route119_WeatherInstitute_2F\"), "
                                "go(to=\"WeatherScientist\") and `interact`: he names a new one (it lasts about a thousand steps, so `fly` near it).")
            route, x, y, sea = up
            return "tile", route, (x, y if sea else y + 1), "the storm's dark patch" if sea else "the storm's cave mouth"
        if want in ("guardian", "trialguardian"):
            site = trial(g)
            if not site:
                raise gba.ToolError("No trial is open now: they open after Badges 3, 5 and 7, one at a time.")
            return "person", site[0], site[2], f"the guardian {site[1].title()}"
        folders = journey()
        me, shown = g.player(), {o["local"] for o in g.objects() if o["here"]}
        if want in ("mart", "shop", "pokemart", "pokmart") and here.folder == LEAGUE_HALL:  # its shop is a counter in the hall, not a building:
            for n, o in enumerate(here.json.get("object_events", [])):  # "Mart" flew seven players to Mossdeep or left them without one (Dec 23)
                if "MART_EMPLOYEE" in o["graphics_id"]:
                    return "person", here.folder, n, "the League's shop clerk"
        for exact in (True, False):  # someone on this map: a trainer by name, or a kind of person (nurse, mart employee)
            if not exact and want in ("mart", "gym", "center", "pokemoncenter"):
                break  # the building, not Oldale's "mart employee" in the street (Dragon could not buy a Ball, Dec 18)
            for n, o in enumerate(here.json.get("object_events", [])):
                if abs(o["x"] - me["x"]) <= 6 and abs(o["y"] - me["y"]) <= 4 and n + 1 not in shown:
                    continue  # in view by the map file but not there: the story has hidden them (Prof. Birch on Route 103)
                if o["flag"] in FLAG_IDS and g.flag(FLAG_IDS[o["flag"]]):
                    continue  # hidden out of view too: Sootopolis's Wallace, so go(WALLACE) walked to the empty spot by the cave (Dec 20)
                trainer, kind = here.trainers.get(o["script"], ""), o["graphics_id"].removeprefix("OBJ_EVENT_GFX_")
                role = o["script"].rpartition("EventScript_")[2]  # who the script says they are: Dock, Briney, Nurse
                if want == "mentor" and MENTOR.search(o["script"]):
                    return "person", here.folder, n, "your mentor"
                if want in ("aide", "exchangeaide", "professorsaide", "theprofessorsaide") and o["script"] == "EventScript_ExchangeAide":
                    return "person", here.folder, n, "the PROFESSOR's aide"
                if want and (want in (squash(trainer), squash(role)) if exact else want in squash(trainer) or want in squash(kind)):
                    return "person", here.folder, n, trainer or (role if squash(role) == want else kind.replace("_", " ").lower())
        if want == "nurse":  # none on this map: the nearest Center, not the first map with a nurse in its script (Mossdeep to Dewford, Dec 23)
            return find(g, "Pokemon Center")
        tokens = re.findall(r"[a-z]+|\d+", to.lower())
        hits = [f for f in folders if squash(f) == want] or [f for f in folders if tokens and all(t in f.lower() for t in tokens)]
        if hits:
            return "maps", set([f for f in hits if "_" not in f] or hits), to
        for folder in folders:  # a trainer somewhere else (before someone a script names: WALLACE was found in the Cave of Origin, Dec 19)
            a = area(folder)
            for n, o in enumerate(a.json.get("object_events", [])):
                if want and squash(a.trainers.get(o["script"], "")).startswith(want):
                    return "person", folder, n, a.trainers[o["script"]]
        for folder in folders:
            a = area(folder)
            for n, o in enumerate(a.json.get("object_events", [])):
                if want and squash(o["script"].rpartition("EventScript_")[2]) == want:  # someone the story names: Dock
                    return "person", folder, n, o["script"].rpartition("EventScript_")[2]
        raise gba.ToolError(f"Nothing is called {to!r}. Give a map's name as `look` and `todo` write it (RustboroCity_Gym, Route104; "
                            "\"Pokemon Center\", \"Mart\" or \"Gym\" for the nearest), a trainer's name, or a kind of person on this map (nurse).")

    @mcp.tool()
    def go(name: str, to: str, fight: bool = True) -> str:
        """Travel to a place or a person by name, across maps and through doors, the shortest way you can walk
        (and Surf, once you can). This is the normal way to get anywhere.
          a map:      "RustboroCity_Gym", "Route 104", "Petalburg Woods", "Rustboro" (names as `look` and `todo` show them)
          the nearest: "Pokemon Center", "Mart", "Gym"
          a trainer:  "IVAN" (from `todo`): you stop beside them, facing them, or they challenge you first
          someone on this map by kind: "nurse", "mentor", "aide" (kinds as `look` lists them). Then `interact`.
          a wild Pokémon you can see: "ZIGZAGOON", or "wild" for the nearest. You walk into it and the battle starts.
            (Wild Pokémon appear in tall grass, caves and water as you walk around in them; `look` lists those in view.)
          a tile of this map: "12,7"
        On every map it passes through, the trip beats the trainers left there and picks up the item balls;
        battles are fought as an average player would (one line each in the reply) and a worn-out party is
        healed at a Pokémon Center first. It hands back to you for what is yours to decide: a boss, a wild
        Pokémon of your type you don't have, a loss, a question. It knows the maps, not the story: where a
        story event or a missing Badge blocks the road, it says there is no way.
        fight=False: only walk, and stop at any battle."""
        g = game(name)
        nested = getattr(g, "sweeping", False)  # called by clear_map: its list of what happened, and it does the telling
        heard: list[str] = g.heard if nested else []
        g.heard = heard
        told = lambda: "" if nested else tell(g, heard)
        if not ready(g):
            stop = settle(name, g, *g.advance(), heard) if fight else report(g, *g.advance())
            if stop:
                return told() + stop
        if not nested and folder_now(g) in LEAGUE:
            # The rooms' doors change as their trainers are beaten and shut again after a loss, but a room's walls were read
            # live only while you stood in it: a long session kept an old room shut and said "No way" from the halls (ten runs,
            # Dec 20; the same spot from a snapshot, in a fresh process, walked on). Forget them and read again.
            area.cache_clear()
            g.refresh()
        target, label, still = find(g, to), to, 0
        if target[0] == "tile":
            label = target[3]
        pressed, been = set(), {}
        deadline, heals, cleared, halted = time.monotonic() + CALL_SECONDS, 0, set(), {}
        def kept(kind: str) -> None:
            """A snapshot of the spot, to try the same call again by hand: the League's "No way" and Victory Road's loop (ten
            runs, Dec 20) showed in no copy made afterwards. states/KIND.ss holds the last one, stops.log every one."""
            if not nested:
                g.e.command(f"savestate {g.e.folder / 'states' / kind}.ss")
                with open(g.e.folder / "stops.log", "a") as log:
                    log.write(f"{kind} {g.playtime()} {folder} {me} to={to!r} target={target!r} party={[(m['name'], m['hp']) for m in g.party()]}\n")

        for _ in range(120):
            if time.monotonic() > deadline:
                return told() + f"Still on the way to {label}: this call's {CALL_SECONDS // 60} minutes are up. Call `go` again." + g.poll()
            if fight and target[0] != "wild" and not getattr(g, "healing", False):
                front(name, g)
                # (not inside the League: no Center can be reached there, and the trip must go on to the next room. Ground and Grass sat there, Dec 18)
                if worn_out(g) and heals < 2 and not re.fullmatch(r"EverGrandeCity_(\w+Room|Hall\d)", folder_now(g)):
                    heals += 1
                    g.healing = True
                    try:
                        heard.append("(The party was worn out: healed at a Pokémon Center on the way.)")
                        healed = heal(name)
                    finally:
                        g.healing = False
                    if worn_out(g):
                        return told() + "The party is worn out and the Pokémon Center could not be reached:\n" + healed
                    been.clear()
            me, folder = g.player(), g.map_folder()
            if label.startswith("the storm's") and not storm(g):
                return told() + ("The storm ended on the way (it lasts about a thousand steps from when the scientist names it). It is not lost: ask him again "
                                 "(go(to=\"Route119_WeatherInstitute_2F\"), go(to=\"WeatherScientist\"), `interact`), then `fly` to the town nearest "
                                 "to the route he names and go(to=\"storm\") at once.\n") + report(g, *g.advance())
            if (fight and target[0] != "wild" and folder not in cleared and not getattr(g, "healing", False) and not getattr(g, "sweeping", False)
                    and not label.startswith("the storm's")):  # (no trainers and items on the way to a storm: its steps are counted)
                cleared.add(folder)  # every map on the way: its trainers and its items
                stop = clear_map(name, g, heard, deadline)
                if stop:
                    return told() + stop
                if g.map_folder() != folder:
                    cleared.discard(folder)  # left it to heal: the rest when the trip comes back through
                been.clear()
                continue
            if fight and target[0] != "wild" and not getattr(g, "healing", False):
                # A wild Pokémon of your type in view that you don't have: yours to catch (said once a species a session).
                mine = {m["species"] for m in g.party()} | set(g.status.get("owned", [])) | getattr(g, "offered", set())
                new = next((o["wild"] for o in g.objects() if o["wild"] and o["wild"] not in mine and g.status.get("type") in g.e.types_of(o["wild"])), 0)
                balls = sum(n for _, n in g.bag()["Poké Balls"])
                if new and balls:  # (without Balls there is nothing to decide)
                    g.offered = getattr(g, "offered", set()) | {new}
                    species = gba.SPECIES_NAMES.get(new, "?")
                    return told() + (f"A wild {species} of your type, which you don't have, is in view: catch(pokemon=\"{species}\")"
                                     f" ({balls} Balls in the bag{'' if balls else ': buy some first'}), then `go` on.\n") + report(g, "free", [])
            g.refresh()
            g.snap_place()
            a = area(folder)
            # Back on the same tile a third time: going round in a loop (Sootopolis, Dec 17: someone off screen stands
            # in the doorway, so the plan from afar walks up to them, then goes round through another door and back).
            been[folder, me["x"], me["y"]] = been.get((folder, me["x"], me["y"]), 0) + 1
            if been[folder, me["x"], me["y"]] == 2:
                g.e.command("wait 60")  # someone walking past, or your own Pokémon still stepping aside: a moment, then look again
            if been[folder, me["x"], me["y"]] == 3:
                if target[0] == "person" and target[1] == folder and "WALK" in a.json["object_events"][target[2]]["movement_type"]:
                    # Someone who runs round the room (Mr. Briney in his cottage, five calls a time on Dec 22): `interact` waits for them
                    g.talk_to = (folder, target[2] + 1)
                    return told() + f"{label} keeps walking about, close to you. `interact` catches up with them.\n" + report(g, *g.advance())
                kept("loop")
                return f"Something blocks the way to {label}: going round in a loop.{way(g)} `look` shows who stands in the way; from the water or from far away, `fly` to a town near it first.\n" + report(g, *g.advance())
            if target[0] == "wild":  # it wanders: walk up to where it is now, then into it
                wild = [o for o in g.objects() if o["wild"] and target[1] in ("wild", "wildpokemon", squash(gba.SPECIES_NAMES.get(o["wild"], "?")))]
                # Only those you can walk up to: the nearest one behind a wall or a ledge sent `go` round in a loop
                # (Granite Cave, Jagged Pass: a dozen reports, Dec 18).
                came = a.reach((me["x"], me["y"]), me["elevation"], me["surfing"], in_the_way(g, a, me), can=g.can())
                wild = [o for o in wild if a.beside(came, (o["x"], o["y"])) is not None]
                if not wild:  # none in view: walk about in the nearest tall grass until one shows
                    grass = [n for n in came if a.tile(n[0], n[1])[2] in ("MB_TALL_GRASS", "MB_LONG_GRASS", "MB_CAVE", "MB_INDOOR_ENCOUNTER")]
                    still += 1
                    kinds = ("MB_TALL_GRASS", "MB_LONG_GRASS", "MB_CAVE", "MB_INDOOR_ENCOUNTER")
                    if not grass and "grass" not in pressed and not nested:
                        # A dead-end pocket at the map's edge (Route 117 from Verdanturf, Dec 20: `train` found no battle on a
                        # route full of grass): walk to the map's nearest grass by the whole-map plan, which may leave and come back.
                        pressed.add("grass")
                        far_grass = sorted((abs(x - me["x"]) + abs(y - me["y"]), x, y) for y in range(a.height) for x in range(a.width) if a.tile(x, y)[2] in kinds)
                        g.sweeping = True
                        try:
                            for _, x, y in far_grass[:1]:
                                go(name, f"{x},{y}", fight=False)
                        except gba.ToolError:
                            pass
                        finally:
                            g.sweeping = False
                        if far_grass and free(g):
                            still = 0
                            continue
                    if not grass or still > 12:
                        seen = sorted({gba.SPECIES_NAMES.get(o["wild"], "?") for o in g.objects() if o["wild"]})
                        return (f"No {'wild Pokémon' if target[1].startswith('wild') else to} showed up" + ("" if grass else ": there is no tall grass you can reach on this map") +
                                (f". In view now: {', '.join(seen)}" if seen else "") + ".\n") + report(g, *g.advance())
                    # Farther out each time: wild Pokémon in view on a ledge you can't reach keep new ones from appearing until they are
                    # left behind. Coming back over a tile is no loop here, `still` ends it (Granite Cave, both faults, Dec 23).
                    spot = grass[min(len(grass) - 1, still * 9)]
                    been.clear()
                    walk_xy(g, spot[0], spot[1])
                    why, said = g.advance()
                    if why != "free" or said:
                        return report(g, why, said)
                    continue
                if not wild:
                    return f"The wild Pokémon is gone. `look` for another.\n" + report(g, *g.advance())
                it = min(wild, key=lambda o: abs(o["x"] - me["x"]) + abs(o["y"] - me["y"]))
                if abs(it["x"] - me["x"]) + abs(it["y"] - me["y"]) == 1:
                    walk(g, next(l for l, (dx, dy, _) in STEPS.items() if (me["x"] + dx, me["y"] + dy) == (it["x"], it["y"])))
                else:
                    walk_xy(g, it["x"], it["y"])
                why, said = g.advance()
                if why != "free" or said:
                    return report(g, why, said)
                continue
            if target[0] == "tile":
                _, there, spot, label = target  # (the way to a tile may lead out of its map and back in: Route 125's sea, Dec 18)
                arrived = lambda b, came: b.folder == there and b.beside(came, spot) is not None
            elif target[0] == "person":
                _, there, number, label = target
                if fight and heard and label in TRAINER_IDS and g.beaten(label):
                    return told() + f"{label} is beaten.\n" + report(g, *g.advance())
                g.talk_to = (there, number + 1)  # for `interact`, if they walk off
                entry = area(there).json["object_events"][number]
                live = next((o for o in g.objects() if o["local"] == number + 1 and o["here"]), entry) if there == folder else entry
                spot = (live["x"], live["y"])
                arrived = lambda b, came: b.folder == there and b.beside(came, spot) is not None
            else:
                arrived = lambda b, came: b.folder in target[1]
            # The League's doors open one by one, as each room's trainer is beaten: a target further in is walked to room
            # after room (ten runs got "No way" to DRAKE or WALLACE from the lobby, Dec 19).
            far = target[1] if target[0] in ("person", "tile") else next(iter(target[1])) if target[0] == "maps" and len(target[1]) == 1 else ""
            if folder == "EverGrandeCity" and far in LEAGUE and me["y"] < 30 and not g.flag(0x25) and "rival" not in pressed and not nested:
                # FLAG_HIDE_EVER_GRANDE_CITY_RIVAL: your rival stands before the League's door (18, 6) and fights you there.
                # The plan from afar walked up, found the door shut by them and went back into Victory Road (Rock, Ghost, Dec 19).
                pressed.add("rival")
                walk_xy(g, 18, 6)
                g.e.command("press A 4 12")
                why, said = g.advance()
                if not fight and (why != "free" or said):
                    return f"On the way to {label}:\n" + report(g, why, said)
                stop = settle(name, g, why, said, heard)
                if stop:
                    return told() + f"Your rival before the League's door:\n" + stop
                been.clear()
                continue
            wally = area("MauvilleCity").json["object_events"]
            wally = next(o for o in wally if o["flag"] == "FLAG_HIDE_MAUVILLE_CITY_WALLY")
            if far == "MauvilleCity_Gym" and folder == "MauvilleCity" and not g.flag(FLAG_IDS[wally["flag"]]) and "wally" not in pressed and not nested:
                # Wally stands at the Gym's door until you battle him; planned round him, the trip left the city (Dec 22).
                pressed.add("wally")
                if walk_xy(g, wally["x"], wally["y"])[0] == "done":
                    g.e.command("press A 4 12")
                    why, said = g.advance()
                    return told() + "WALLY stands before the Gym's door.\n" + report(g, why, said)
            if folder == LEAGUE[0] and far in LEAGUE[1:] and not g.flag(0x107) and "guards" not in pressed and not nested:
                # FLAG_ENTERED_ELITE_FOUR: the two guards stand before the lobby's inner door until one is spoken to
                pressed.add("guards")
                walk_xy(g, 9, 2)  # (where the map's script puts him until then)
                g.e.command("press A 4 12")
                for _ in range(4):
                    why, said = g.advance()
                    if why == "free":
                        break
                been.clear()
                continue
            if folder in LEAGUE and far in LEAGUE and LEAGUE.index(far) > LEAGUE.index(folder) + 1:
                arrived = lambda b, came, after=LEAGUE[LEAGUE.index(folder) + 1]: b.folder == after
            elif folder not in LEAGUE and far in LEAGUE[2:]:
                arrived = lambda b, came: b.folder == LEAGUE[0]  # first to the lobby
            elif far == "MauvilleCity_Gym" and folder not in ("MauvilleCity", far) and not g.flag(FLAG_IDS[wally["flag"]]):
                arrived = lambda b, came: b.folder == "MauvilleCity"  # first to the city: its Gym's door is taken
            # Without the wild Pokémon: one in a corridor one tile wide sent the trip back out by another ladder and in again
            # (Victory Road's loop, all 18 games of Dec 23). walk_xy goes round one where it can, else into it: a battle.
            leg = plan(folder, (me["x"], me["y"], me["elevation"], me["surfing"]), in_the_way(g, a, me, wild=False), g.can(), arrived)
            if os.environ.get("PLAY_DEBUG"):
                print("LEG", folder, me["x"], me["y"], to, sorted(in_the_way(g, a, me)), sorted(g.can()), leg if leg is None else leg[:12] if isinstance(leg, (list, str)) else leg, file=open(os.environ["PLAY_DEBUG"], "a"))
            if leg is None and a.width * a.height <= 2500:  # a Gym's barriers: step on a floor switch not tried yet, look again
                came = a.reach((me["x"], me["y"]), me["elevation"], me["surfing"], in_the_way(g, a, me), can=g.can())
                # Once for each state of the doors: New Mauville's blue and green buttons undo each other, and its
                # way in needs a button pressed again after another (Psychic and Steel went round in loops, Dec 18).
                # (and of the statues: Mossdeep's switches turn objects, not tiles, so each switch was tried only once, Dec 20)
                doors = hash((a.blocks, frozenset((o["x"], o["y"]) for o in g.objects() if o["here"] and o["index"] != me["index"])))
                switch = switch_order(g, a, me, arrived) or next(((c["x"], c["y"]) for c in a.json.get("coord_events", [])
                               if (folder, c["x"], c["y"], doors) not in pressed and any(n[0] == c["x"] and n[1] == c["y"] for n in came)), None)
                if switch:
                    pressed.add((folder, *switch, doors))
                    if (me["x"], me["y"]) == switch:  # standing on it already: off and on again (Mossdeep's red switch, 22 "No way"s, Dec 20)
                        step_on(g, folder, *switch)
                    else:
                        walk_xy(g, *switch)
                    now = g.player()
                    if (now["x"], now["y"]) != switch and ("on it", *switch) not in pressed:
                        # an item ball lies on the button (New Mauville has four): pick it up, then step on
                        pressed.add(("on it", *switch))
                        pressed.discard((folder, *switch, doors))
                        g.e.command("press A 4 12")
                    why, said = g.advance()
                    if why != "free":
                        return report(g, why, said)
                    g.e.command("wait 90")  # Mossdeep's statues turn for a moment after the switch
                    been.clear()  # each switch state is tried once (`pressed`), so coming back to a tile is no loop
                    continue
            if leg is None and folder == "SootopolisCity_Gym_1F" and pressed_ice(pressed) and sootopolis(g):
                continue
            if leg is None and folder == "SootopolisCity_Gym_1F" and me["y"] <= 16 and target[1] != folder:
                # Down from Juan there is no way round the ice you broke going up: through it, and out by the basement (190 "No way"s, Dec 23)
                walk(g, "DDDDDD")
                g.advance()
                if g.map_folder() != folder:
                    been.clear()
                    continue
            if leg is None and target[0] == "person" and folder != target[1] and "_Gym" in target[1]:
                # A Leader behind the Gym's switches or puzzle can't be planned to from outside (Wattson from Mauville's Center:
                # nine "No way"s, Tate and Liza, Dec 20): first into the Gym, where its switches and maze are handled.
                leg = plan(folder, (me["x"], me["y"], me["elevation"], me["surfing"]), in_the_way(g, a, me), g.can(), lambda b, came: b.folder == target[1])
            if leg is None and folder != "SootopolisCity_Gym_1F" and target[0] == "person" and target[1] == "SootopolisCity_Gym_1F":
                # Juan can't be planned to until the ice is walked: first to his floor (from the basement: down the slides, up the ladder)
                leg = plan(folder, (me["x"], me["y"], me["elevation"], me["surfing"]), in_the_way(g, a, me), g.can(), lambda b, came: b.folder == "SootopolisCity_Gym_1F")
            if leg is None and folder == "MossdeepCity_Gym" and target[0] == "person" and target[1] == folder and "maze" not in pressed:
                pressed.add("maze")
                said = mossdeep(g)
                if said:
                    return said
                continue
            if "PUSHABLE_BOULDER" in g.can():  # (also when a way round through other rooms was planned: it led back here, in a loop)
                # Strength boulders (Seafloor Cavern, Victory Road). shortcut: the tools can't solve the pushes (a search
                # by real steps ran past ten minutes), and an agent jams them. So where the only thing in the way is
                # boulders on screen, they are taken off the map until it is entered again, and the journal says so:
                # a walkover, like the fifth loss to a trainer. Solve the pushes when a run is meant to judge them.
                # All of the map's boulders, from its list of things in the save (24 bytes each, 64 of them, just before the
                # flags; read again when the map is entered), not only those on screen: one off screen let the plan walk
                # through it while the walk stopped before it, and `go` went round in a loop (Magma Hideout, six runs, Dec 20).
                events, base = a.json["object_events"], g.save1() + g.flags_at - 64 * 24
                rocks = {}
                for i, event in enumerate(events[:64]):
                    if "PUSHABLE_BOULDER" in event["graphics_id"] and g.u8(base + i * 24) == i + 1:
                        x, y = struct.unpack("<hh", g.e.read(base + i * 24 + 4, 4))
                        if x < 300:
                            rocks[i + 1] = (x, y)
                tiles = set(rocks.values())
                seen = (folder, "boulders", frozenset(tiles))
                start = (me["x"], me["y"], me["elevation"], me["surfing"])
                clear = rocks and seen not in pressed and plan(folder, start, in_the_way(g, a, me) - tiles, g.can(), arrived)
                pressed.add(seen)
                if clear and clear != plan(folder, start, in_the_way(g, a, me) | tiles, g.can(), arrived):
                    away = struct.pack("<hh", 300, 300)
                    for local in rocks:
                        # Where it stands in the list, and where it stands now if it is on screen: the game then takes it
                        # away itself at the next step. (Switching the object off left its picture behind, and
                        # the game put a second boulder there: "too many objects".)
                        g.e.write(base + (local - 1) * 24 + 4, away)
                        for o in g.objects():
                            if o["here"] and o["local"] == local:
                                g.e.write(g.at["gObjectEvents"] + o["index"] * g.object_size + g.coords_at - 4, away * 3)
                    journal = g.e.folder / "journal.md"
                    if f"Boulders in {folder} " not in (journal.read_text() if journal.exists() else ""):  # once a map: it repeats on every visit
                        g.jot(f"(auto) Boulders in {folder} were in the way and the tool took them off the map (the pushes are not played).")
                    continue
            # An unseen Kecleon on the road (Routes 119 and 120; Fire's second trial lies past one): with the Devon Scope,
            # walk up to it, show it and fight it, then look again.
            for o in g.objects() if g.flag(0x11D) else []:
                tile = (o["x"], o["y"])
                if (not o["here"] or not 0 < o["local"] <= len(a.json["object_events"]) or (folder, "kecleon", tile) in pressed
                        or "Kecleon" not in a.json["object_events"][o["local"] - 1]["script"]):
                    continue
                pressed.add((folder, "kecleon", tile))
                clear = plan(folder, (me["x"], me["y"], me["elevation"], me["surfing"]), in_the_way(g, a, me) - {tile}, g.can(), arrived)
                if clear and clear != leg and walk_xy(g, *tile)[0] == "done":
                    g.e.command("press A 4 12")
                    why, said = g.advance()
                    if "YesNo" in why:
                        g.e.command("press A 4 12")
                        why, said = g.advance()
                    stop = settle(name, g, why, said, heard)
                    if stop:
                        return told() + stop
                    been.clear()
                    leg = "again"
                    break
            if leg == "again":
                continue
            if leg is None and target[0] == "person" and target[1] == folder and a.width * a.height <= 2500 and "searched" not in pressed and not nested \
                    and a.json["map_type"] == "MAP_TYPE_INDOOR":  # (outdoors it is a tree to Cut or water: Route 116 took minutes, Dec 23)
                pressed.add("searched")  # a maze of warp pads and spin tiles (Mossdeep Gym): find the way by walking it
                if search(g, spot):
                    walk_xy(g, *spot)
                    why, said = g.advance()
                    return (met(g, label, number) if why == "free" and not said else "") + report(g, why, said)
            ashore = target[1] if target[0] == "maps" else {target[1]} if target[0] == "person" else set()
            if leg is None and not nested and re.fullmatch(r"EverGrandeCity_\w+Room", folder) and ("league", folder) not in pressed:
                # The League: the way on opens when the room's own trainer is beaten, and after a loss all of them wait again.
                # (Ground stood in Sidney's room for six sessions looking for a door, Dec 18.)
                pressed.add(("league", folder))
                boss = next((o for o in a.json["object_events"] if o["script"] in a.trainers), None)
                if boss and walk_xy(g, boss["x"], boss["y"])[0] == "done":
                    g.e.command("press A 4 12")
                    stop = settle(name, g, *g.advance(), heard)
                    if stop:
                        return told() + stop
                    been.clear()
                    continue
            if leg is None and fight and not nested and folder == "PetalburgCity_Gym":
                # The way on is behind a door that a room's trainer keeps shut: beat one who can be reached, then look again.
                fought = False
                for trainer in sorted(set(GYM_DOORS.values()) - {""} - pressed):
                    if g.beaten(trainer):
                        continue
                    pressed.add(trainer)
                    g.sweeping = True
                    try:
                        last = go(name, trainer)
                    finally:
                        g.sweeping = False
                    if "facing them" in last:
                        g.e.command("press A 4 12")
                        stop = settle(name, g, *g.advance(), heard)
                        if stop:
                            return told() + stop
                        fought = True
                        break
                    if not free(g):
                        return told() + last
                g.refresh()
                if fought:
                    been.clear()
                    continue
            coast = lambda fs: ("DEWFORD" if all(re.match(r"(Dewford|GraniteCave|Route10[67])", f) for f in fs) else
                                "PETALBURG" if all(re.match(r"(Route10[1234]|Route11[56]|Petalburg|Rustboro|Oldale|Littleroot|Rusturf)", f) for f in fs) else "SLATEPORT")
            side = coast(ashore)
            if (leg is None and not nested and ashore and coast({folder}) != side and pressed.isdisjoint({"sailed twice", "no boat"}) and not g.badges() >= 5
                    and (side != "SLATEPORT" or g.flag(0xBD))):  # (FLAG_DELIVERED_STEVEN_LETTER: before it he sails only to Petalburg and back)
                # Mr. Briney's boat, the only way between Dewford, Route 109 and Route 104 before Surf: a run that lost
                # near Slateport woke up in Dewford and spent ten calls a time on the way back (Dec 17).
                pressed.add("sailed twice" if "sailed" in pressed else "sailed")
                for dock, role in (("DewfordTown", "briney"), ("Route109", "mrbriney"), ("Route104_MrBrineysHouse", "briney")):
                    g.sweeping = True  # the trips to him tell nothing of their own
                    try:
                        if g.map_folder() != dock:
                            go(name, dock, False)
                        if g.map_folder() != dock:
                            continue
                        for _ in range(5):  # in his house he and PEEKO walk about: A can reach the bird instead
                            go(name, role, False)
                            interact(name)  # (it catches up with someone who has walked on)
                            why, said = g.advance(120)
                            if "YesNo" in why or g.choices():
                                break
                    finally:
                        g.sweeping = False
                    if g.in_battle():  # a wild Pokémon on the way to the dock (Granite Cave)
                        return told() + f"On the way to {label}:\n" + report(g, *g.advance())
                    options = [o.upper() for o in g.choices()]
                    want = next((i for i, o in enumerate(options) if o.startswith(side)), 0)
                    if "YesNo" in why:  # at Dewford he asks about Petalburg, in his house about Dewford
                        if (dock == "DewfordTown") != (side == "PETALBURG"):
                            g.e.command("press B 4 12")
                            g.advance()
                            continue
                        g.e.command("press A 4 12")
                    elif options:
                        at = g.choice_cursor(len(options))
                        for _ in range(abs(want - at)):
                            g.e.command("press DOWN 3 9" if want > at else "press UP 3 9")
                        g.e.command("press A 4 12")
                    else:
                        continue
                    for _ in range(6):  # the voyage: nothing to press, and `advance` gives up on a still screen
                        why, said = g.advance()
                        if why == "free" and g.map_folder().split("_")[0] != dock.split("_")[0]:
                            break
                    heard.append(f"Sailed with Mr. Briney from {dock} to {g.map_folder()}.")
                    break
                else:
                    pressed.add("no boat")
                been.clear()
                continue
            if leg is None:
                later = frozenset({"CUTTABLE_TREE", "BREAKABLE_ROCK", "SURF", "DIVE", "WATERFALL"})
                if plan(folder, (me["x"], me["y"], me["elevation"], me["surfing"]), in_the_way(g, a, me) - set(a.clearable), later, arrived) is not None:
                    return told() + (f"No way to {label} yet: the road needs a field move you don't have. Cut comes with Badge 1, Rock Smash with 3, "
                            "Surf with 5, Dive with 7, Waterfall with 8, and no Pokémon needs to know the move: `go` uses it. If the story sends you there now, it gives you a ride (a boat, a cable car): "
                            "talk to the person who offers it. Mr. Briney's boat waits where you last got off it: Route104_MrBrineysHouse, the beach of "
                            f"Route109 (south of Slateport) or DewfordTown. Otherwise come back later.{way(g)}") + g.poll()
                kept("noway")
                return told() + (f"No way to {label} from here" + (" on foot or by Surf" if "SURF" in g.can() else " on foot") + ". The story, a tree to cut, "
                        f"water or a ledge is in the way.{way(g)} `look` shows this map.") + g.poll()
            if leg == ():
                if target[0] == "maps":
                    return told() + f"You are on {folder}." + g.poll()
                walk_xy(g, *spot)
                why, said = g.advance()
                if fight and (why != "free" or g.in_battle()):
                    stop = settle(name, g, why, said, heard)
                    if stop:
                        return told() + stop
                    been.clear()
                    continue
                if target[0] == "tile":
                    then = {"the storm's dark patch": "You are on the storm's dark patch. Now go(to=\"MarineCave_End\"): it dives here (no Pokémon has to know "
                                                      "Dive) and walks in past the grunts; then go(to=\"9,26\") there: the boss, then the legendary.\n",
                            "the storm's cave mouth": "The storm's cave mouth is right above you. Now go(to=\"TerraCave_End\"): it walks in past the grunts; "
                                                      "then go(to=\"17,26\") there: the boss, then the legendary.\n"}
                    now = g.player()
                    there_now = g.map_folder() == there and (now["x"], now["y"]) == tuple(spot)
                    if label in then and why == "free" and not said and not there_now and (now["x"], now["y"]) != (me["x"], me["y"]):
                        continue  # the walk was cut short (a long way over water): on from here
                    return told() + (then.get(label, "") if why == "free" and there_now else "") + report(g, why, said)
                now = g.player()
                if why == "free" and not said and abs(now["x"] - spot[0]) + abs(now["y"] - spot[1]) > 2 and len(pressed) < 12:
                    if (now["x"], now["y"]) == (me["x"], me["y"]) or (folder, now["x"], now["y"], "cut short") in pressed:
                        # no step forward: the room isn't what its map says (turning gates). Find the way by walking it.
                        if a.width * a.height <= 2500 and search(g, spot):
                            walk_xy(g, *spot)
                            why, said = g.advance()
                            return (met(g, label, number) if why == "free" and not said else "") + report(g, why, said)
                        return f"No way to {label} was found in this room. `look`, or `screenshot`.\n" + report(g, *g.advance())
                    pressed.add((folder, now["x"], now["y"], "cut short"))  # a floor switch on the way moved the barriers: plan again from here
                    continue
                if target[0] == "person" and why == "free" and not said and len(pressed) < 12:
                    moved = next(((o["x"], o["y"]) for o in g.objects() if o["local"] == number + 1 and o["here"] and there == g.map_folder()), spot)
                    now = g.player()
                    if moved != spot and abs(moved[0] - now["x"]) + abs(moved[1] - now["y"]) > 1:  # they walk about (BILLY on Route 104, two runs, Dec 18)
                        pressed.add(("moved",) + moved)
                        continue
                return told() + (met(g, label, number) if why == "free" and not said else "") + report(g, why, said)
            x, y, step, _ = leg
            why, exact = walk_xy(g, x, y)
            if os.environ.get("PLAY_DEBUG"):
                print("WALK", (x, y), why, exact, g.player()["x"], g.player()["y"], file=open(os.environ["PLAY_DEBUG"], "a"))
            if why == "done" and exact and step:
                follow(g, step)
            why, said = g.advance()
            now = g.player()
            # (a ladder too, when the trip starts on the one it has to take: Victory Road, where eight runs went "round in a loop", Dec 19)
            if (why == "free" and not said and g.map_folder() == folder and (now["x"], now["y"]) == (x, y)
                    and (a.tile(x, y)[2] in STEP_ON_WARPS or a.tile(x, y)[2] == "MB_LADDER" and (me["x"], me["y"]) == (x, y))):
                step_on(g, folder, x, y)
                why, said = g.advance()
            if why != "free" or said:
                if not fight:
                    return f"On the way to {label}:\n" + report(g, why, said)
                fought = g.in_battle()
                stop = settle(name, g, why, said, heard)
                if stop:
                    return told() + f"On the way to {label}:\n" + stop
                halted[folder, me["x"], me["y"]] = halted.get((folder, me["x"], me["y"]), 0) + (not fought)
                if halted[folder, me["x"], me["y"]] == 2:  # someone who sends you back each time (Petalburg's west exit before the Gym visit)
                    return told() + f"Stopped here twice on the way to {label}: what was said tells why.{way(g)}\n" + report(g, "free", [])
                been.clear()
                continue
            now = g.player()
            still = still + 1 if (g.map_folder(), now["x"], now["y"]) == (folder, me["x"], me["y"]) else 0
            if still == 3:
                return told() + f"Something blocks the way to {label} here.{way(g)} `look`, or `screenshot`.\n" + report(g, why, said)
        return f"Gave up on the way to {label} after 60 legs.{way(g)} `look`, or `screenshot`.\n" + report(g, *g.advance())

    @mcp.tool()
    def steps(name: str, path: str) -> str:
        """Walk exact steps, one letter per tile: U D L R (e.g. "UUR"). For what `go` and walk_to can't plan:
        a puzzle, a push against something, a step toward a wild Pokémon.
        Stops early like walk_to, and says how many steps were taken."""
        g = game(name)
        path = path.upper().replace(" ", "")
        if not path or re.search("[^UDLR]", path) or len(path) > 200:
            raise gba.ToolError("path is 1 to 200 letters out of U D L R.")
        if g.in_battle() or g.locked() or g.screen() != "CB2_Overworld":
            return report(g, *g.advance())
        done, why = walk(g, path)
        note = "" if why == "done" else f"Took {done} of {len(path)} steps ({'something blocks the next one' if why == 'blocked' else 'something happened'}).\n"
        return note + report(g, *g.advance())

    @mcp.tool()
    def interact(name: str) -> str:
        """Press A at whatever you face (talk to a person, read a sign, pick up an item, use a PC or a
        counter), then read on until the game needs you. Returns the text that was said."""
        g = game(name)
        if g.in_battle() or g.screen() != "CB2_Overworld" or g.locked():
            return report(g, *g.advance())
        # Forget the last text, in the game's buffer too: talking to someone twice read as silence (Dec 24, 5 runs).
        g.e.write(g.at["gStringVar4"], b"\xff")
        g.said["gStringVar4"] = b""
        g.e.command("press A 4 12")
        why, said = g.advance()
        # Someone who walks a beat (Mr. Briney in his house: a Haiku run tried 80 times, Dec 17) has stepped off the
        # tile you face: turn to them, or catch up with the one `go` went to, and try again.
        want = getattr(g, "talk_to", None)
        for tries in range(150):
            if why != "free" or said:
                break
            me = g.player()
            away = lambda o: abs(o["x"] - me["x"]) + abs(o["y"] - me["y"])
            people = [o for o in g.objects() if o["here"] and o["local"] < 0xFE and not o["wild"] and o["index"] != me["index"]]
            if want and want[0] == g.map_folder():
                people = [o for o in people if o["local"] == want[1]] or people
            near = next((o for o in people if away(o) == 1), None)
            if near:
                step = next(l for l, (dx, dy, _) in STEPS.items() if (me["x"] + dx, me["y"] + dy) == (near["x"], near["y"]))
                g.e.command(f"press {BUTTON[step]} 2 6")  # a tap turns without a step
                g.e.command("press A 4 12")
                why, said = g.advance()
                continue
            close = min(people, key=away, default=None)
            if not (want and close and away(close) <= 6) and tries >= 6:
                break
            if close and 1 < away(close) <= 5 and tries % 50 == 0:  # walk up to them, then wait for them to come by
                walk_xy(g, close["x"], close["y"])
            else:
                g.e.command("wait 4")
        return report(g, why, said)

    @mcp.tool()
    def advance(name: str) -> str:
        """Let the game run until it needs you: reads through dialogue and battle messages (pressing A only
        where text waits for it) and stops at every real choice. Returns the text that went by and what
        the game waits for. Call it after `keys` or `press` set something in motion."""
        g = game(name)
        return report(g, *g.advance())

    def move_cursor(g: Game, address: int, want: int) -> None:
        """The battle's four-box menus: 0 top left, 1 top right, 2 bottom left, 3 bottom right."""
        for _ in range(4):
            now = g.u8(address)
            if now == want:
                return
            g.e.command(f"press {('RIGHT' if want % 2 else 'LEFT') if now % 2 != want % 2 else ('DOWN' if want // 2 else 'UP')} 3 9")

    def item_id(g: Game, words: list[str]) -> int:
        """The item a tool was asked for, which must be in the bag."""
        want = re.sub("[^A-Z0-9]", "", " ".join(words).upper().replace("É", "E"))
        short = lambda name: re.sub(r"^(TM|HM)0+", r"\1", name.replace("_", ""))  # TM011 is TM11, and the bag's TM06 is TM6 too
        have = [i for items in g.bag().values() for i, _ in items]
        found = next((i for i in have if short(ITEM_NAMES.get(i, "")) == short(want)), None)
        if found is None:
            raise gba.ToolError(f"No {' '.join(words)!r} in the bag. You have: " + (", ".join(ITEM_NAMES.get(i, str(i)) for i in have) or "nothing") + ".")
        return found

    def bag_pick(g: Game, item: int) -> bool:
        """With the bag open: go to the item's pocket and row and press A on it (its little menu opens, cursor on top)."""
        if not g.wait_for("Task_BagMenu_HandleInput"):
            return False
        pocket = next(name for name, items in g.bag().items() if any(i == item for i, _ in items))
        want, position = BAG_POCKET[pocket], g.at["gBagPosition"]
        g.e.command("wait 20")  # the bag takes no buttons for a moment after it appears
        g.snap(f"screen:bag-{g.status['badges']}", f"The bag at {g.status['badges']} Badges")
        for _ in range(5):
            if g.u8(position + 5) == want:
                break
            g.e.command("press RIGHT 4 8")
            g.e.command("wait 12")
            g.wait_for("Task_BagMenu_HandleInput")
        # The row is read only now: the bag sorts the TM and Berry pockets as each is shown (UpdatePocketItemList).
        # Read before, a TM just received was still last in memory and its row held another TM or an HM
        # (15 runs on Dec 18: "the mentor said Rock Slide, TM037 taught Strength").
        row = [i for i, _ in g.bag()[pocket]].index(item)
        for _ in range(80):
            cursor = sum(struct.unpack("<H", g.e.read(position + at + 2 * want, 2))[0] for at in (8, 18))
            if cursor == row:
                break
            g.e.command(f"press {'DOWN' if cursor < row else 'UP'} 3 7")
        for _ in range(4):  # a press too soon after the bag appears is lost: press until the item's menu is up
            g.e.command("press A 4 12")
            if g.wait_for("Task_ItemContext", 40):
                chosen = struct.unpack("<H", g.e.read(g.at["gSpecialVar_ItemId"], 2))[0]
                if chosen == item:
                    return True
                with open(g.e.folder / "bag_pick.log", "a") as file:  # the cursor is on another item: never use that one
                    file.write(f"wanted {item} at row {row}, the cursor was on {chosen}\n")
                g.e.command("press B 4 20")
                return False
        return False

    def party_pick(g: Game, slot: int, want: dict | None = None) -> bool:
        """With the party screen open: move to a Pokémon (1 to 6) and press A on it. want: that Pokémon as the
        party read before the screen opened: in a battle the screen lists the party in battle order (the one out
        first), and the party in memory is in that order while it is open, so the Pokémon is looked up there."""
        if not g.wait_for("Task_HandleChooseMonInput"):
            return False
        g.e.command("wait 10")
        g.snap(f"screen:party-{g.status['badges']}", f"The party screen at {g.status['badges']} Badges", show=True)
        if g.in_battle() and want:
            slot = next((i for i, m in enumerate(g.party(), 1) if m["id"] == want["id"]), slot)
        for _ in range(8):
            if g.u8(g.at["gPartyMenu"] + 9) == slot - 1:
                break
            g.e.command("press DOWN 3 9")
        for _ in range(4):
            g.e.command("press A 4 16")
            if "Task_HandleChooseMonInput" not in g.tasks():
                break
        return True

    def battle_menu(g: Game) -> bool:
        """Close a bag or party screen opened from the battle menu. True if one was open."""
        was = g.screen() != "BattleMainCB2"
        for _ in range(4):
            if g.screen() == "BattleMainCB2":
                break
            g.e.command("press B 4 40")
            g.wait_for("BattleMainCB2", 120)
        for _ in range(2):  # a move list or a target left open: B, back to the four choices
            if any(re.search("ChooseMove|ChooseTarget|Show(EntireField)?Targets", g.controller(b)) for b in range(0, g.u8(g.at["gBattlersCount"]), 2)):
                g.e.command("press B 4 20")
        return was

    @mcp.tool()
    def battle(name: str, action: str, repeat: int = 1) -> str:
        """Your choice in a battle, made on the battle menus like a player's:
          "fight 1" to "fight 4"   use that move (the numbers are those `state` and the battle report show)
                                   In a double battle the report says whose turn it is; "fight 2 foe 2" aims
                                   at the second foe listed (without it: the first foe still standing)
                                   repeat=5 keeps using it for up to 5 turns, like holding A through an easy
                                   fight (up to 10). It stops early when a foe comes in that is not at least
                                   3 levels under yours, your Pokémon changes or drops under a third of its
                                   HP, the move runs out of PP, or the game asks anything.
          "ball POKE_BALL"         throw that Ball from your bag (wild battles; weaken the Pokémon first)
          "item POTION 1"          use that item from your bag on party Pokémon 1 (numbers as `state` lists them)
          "switch 2"               send in party Pokémon 2, or by name, "switch GASTLY" (also when the game asks who
                                   comes in after a faint)
          "run"                    try to flee (wild battles)
          "bag" or "pokemon"       only open that menu; then work it with `keys`, which returns a picture
          "auto"                   the rest of this battle is played for you as an average player would (best
                                   attack each turn, sensible switches, no items); one line comes back
        After the choice the turn plays out, and the reply tells what happened and what is asked next.
        """
        g = game(name)
        words = action.lower().split()
        foe = 0
        if words == ["auto"]:
            if not g.in_battle():
                raise gba.ToolError("No battle is going on.")
            heard: list[str] = []
            summary, stop = auto_battle(name, g)
            if stop:
                return summary + "\n" + stop
            return summary + "\n" + (settle(name, g, *g.advance(), heard) or tell(g, heard) + report(g, "free", []))
        if len(words) == 4 and words[2] == "foe" and words[3] in ("1", "2"):
            foe, words = int(words[3]), words[:2]
        if not g.in_battle():
            raise gba.ToolError("No battle is going on.")
        verb = words[0] if words else ""
        if verb != "switch":
            battle_menu(g)  # a bag or party screen left open: B, back to the battle
        why, said = g.advance()
        if "HandleInputChooseMove" in why:
            # A refused move ("only allows the use of Sing!", a Disabled one) leaves the move list up, and nothing here worked
            # from there: every `battle` came back without a turn played (Dec 23). Back to the battle menu.
            g.e.command("press B 4 20")
            why, more = g.advance()
            said += more
        party = [m for _, m in g.team()]
        if verb == "switch":
            if len(words) == 2 and not words[1].isdigit():
                words[1] = next((str(i) for i, m in enumerate(party, 1) if squash(m["name"]) == squash(words[1]) and m["hp"]), words[1])
            if len(words) != 2 or not words[1].isdigit() or not 1 <= int(words[1]) <= len(party):
                raise gba.ToolError(f"Give the party number, 1 to {len(party)}: " + ", ".join(f"{i}. {m['name']}" for i, m in enumerate(party, 1)) + ".")
            if not party[int(words[1]) - 1]["hp"] or party[int(words[1]) - 1]["egg"]:
                raise gba.ToolError("That one has fainted. Able to fight: " + (", ".join(f"{i}. {m['name']}" for i, m in enumerate(party, 1) if m["hp"] and not m["egg"]) or "none") + ".")
        if verb == "switch" and "PartyMenu" in g.screen():  # the game has already opened the party screen (after a faint)
            party_pick(g, int(words[1]), party[int(words[1]) - 1])
            g.e.command("press A 4 20")
            return report(g, *said_after(g, said))
        if "HandleInputChooseAction" not in why:
            return report(g, why, said)  # the game wants something else first
        battler = next(b for b in range(0, g.u8(g.at["gBattlersCount"]), 2) if "Input" in g.controller(b))
        box = {"fight": 0, "bag": 1, "ball": 1, "item": 1, "pokemon": 2, "switch": 2, "run": 3}.get(verb)
        if box is None:
            raise gba.ToolError('action is "fight N", "ball NAME", "item NAME N", "switch N", "run", "bag" or "pokemon".')
        if verb == "fight":
            moves = g.battler(battler)["moves"]
            if len(words) != 2 or not words[1].isdigit() or not 1 <= int(words[1]) <= len(moves):
                raise gba.ToolError(f"Give the move's number, 1 to {len(moves)}.")
            if not moves[int(words[1]) - 1][1] and any(pp for _, pp in moves):
                raise gba.ToolError("That move has no PP left.")
        target = int(words.pop()) if verb == "item" and len(words) > 2 and words[-1].isdigit() else 1
        item = item_id(g, words[1:]) if verb in ("ball", "item") else 0
        for turn in range(max(1, min(repeat, 10)) if verb == "fight" and g.u8(g.at["gBattlersCount"]) == 2 else 1):
            if turn:  # holding A: only while nothing has changed that a player would stop to think about
                mine, foe = g.battler(battler), g.battler(battler ^ 1)
                fresh = (foe["species"], foe["level"]) != same[1:]  # a new foe: go on only against one clearly weaker
                if ("HandleInputChooseAction" not in why or not g.in_battle() or mine["species"] != same[0]
                        or (fresh and foe["level"] + 3 > mine["level"]) or (not fresh and foe["hp"] > foe_hp)
                        or mine["hp"] * 3 < mine["max_hp"] or not mine["moves"][int(words[1]) - 1][1]):
                    break
            same, foe_hp = (g.battler(battler)["species"], g.battler(battler ^ 1)["species"], g.battler(battler ^ 1)["level"]), g.battler(battler ^ 1)["hp"]
            move_cursor(g, g.at["gActionSelectionCursor"] + battler, box)
            g.e.command("press A 3 20")
            if verb == "fight":
                for _ in range(20):
                    if "ChooseMove" in g.controller(battler):
                        break
                    g.e.command("wait 4")
                move_cursor(g, g.at["gMoveSelectionCursor"] + battler, int(words[1]) - 1)
                g.e.command("press A 3 20")
                if "ChooseTarget" in g.controller(battler):  # a double battle: foes are battlers 1 and 3
                    alive = [b for b in (1, 3) if g.battler(b)["hp"]]
                    want = (1, 3)[foe - 1] if foe and (1, 3)[foe - 1] in alive else alive[0] if alive else 1
                    for _ in range(4):
                        if g.u8(g.at["gMultiUsePlayerCursor"]) == want:
                            break
                        g.e.command("press RIGHT 3 9")
                    g.e.command("press A 3 20")
                elif re.search("Show(EntireField)?Targets", g.controller(battler)):
                    # a move that hits several (Earthquake, Discharge, Surf) in a double battle: the game shows whom, A confirms.
                    # (Ground and Electric, Dec 18: "a target prompt that never resolves", then A by hand each turn.)
                    g.e.command("press A 3 20")
            elif verb in ("bag", "pokemon"):
                g.e.command("wait 60")
                return [f"The {verb} menu is open. Work it with `keys`; B goes back." + g.poll(), g.e.screenshot(2)]
            elif verb == "switch":
                party_pick(g, int(words[1]), party[int(words[1]) - 1])
                g.e.command("press A 4 20")  # SHIFT, the first entry of the little menu
            elif verb in ("ball", "item"):
                if not bag_pick(g, item):
                    return ["The bag didn't open on that item. Work it with `keys`; B goes back." + g.poll(), g.e.screenshot(2)]
                g.e.command("press A 4 20")  # USE
                if g.wait_for("Task_HandleChooseMonInput|BattleMainCB2", 180) and "PartyMenu" in g.screen():
                    party_pick(g, target, party[target - 1] if target <= len(party) else None)
            why, said = said_after(g, said)
            if verb in ("ball", "item") and why.startswith("screen") and battle_menu(g):  # the game gave the item back
                why, more = g.advance()
                said += more + ["(Nothing was used: it would have no effect, or can't be used here. Your turn is not spent.)"]
        return report(g, why, said)

    KEPT = {"CUT", "FLY", "SURF", "STRENGTH", "FLASH", "ROCK_SMASH", "WATERFALL", "DIVE"}  # the game may refuse to forget these

    def learn(g: Game, text: str, forget: int | None = None) -> bool:
        """The Yes/No box "replace a move with NEW?" (or "give up on NEW?"), answered without a picture.
        forget: 1-4 drops that move, 0 keeps the four; None decides as an average player does: a new attack
        replaces the weakest move if it is stronger. True if the box was one of these and has been answered."""
        if re.search("give up on having|Stop trying to teach", text):
            g.e.command("press A 4 20")
            return True
        # Already on the summary screen, picking the move to drop. The line that named the move may be long gone (a
        # trip's last battle, read by another call): the game's own gMoveToLearn and the Pokémon the screen shows say it.
        # (Without this the screen went to the agents 358 times in the ten runs of Dec 18, and 226 moves were turned down.)
        chooser = g.screen() == "MainCB2" and "Task_HandleReplaceMoveInput" in g.tasks()
        scene = g.evolving()  # an evolution's own box, whose text may have been read by an earlier call (Dec 22: agents stood before it)
        new = re.search(r"replaced with (.+?)\?", text) or (re.search(r"wants to learn the\s+move (.+?)\.", text) if chooser else None)
        if not new and not chooser and not scene:
            return False
        move = next((i for i, n in MOVE_NAMES.items() if squash(n) == squash(new.group(1))), 0) if new else struct.unpack("<H", g.e.read(g.at["gMoveToLearn"], 2))[0]
        who = squash((re.search(r"([^.!?]*?) wants to learn", text) or re.search("()", ""))[1])
        full = [m for m in g.party() if len(m["moves"]) == 4 and not m["egg"] and move not in [x for x, _ in m["moves"]]]
        mon = next((m for m in full if who and squash(m["name"]).startswith(who)), full[0] if full else None)
        if chooser and "sMonSummaryScreen" in g.at:
            shown = g.mon(g.e.read(g.u32(g.at["sMonSummaryScreen"]) + 0xC, 100))  # PokemonSummaryScreenData.currentMon
            mon = shown if shown and len(shown["moves"]) == 4 else mon
        elif scene:
            mon = g.party()[scene[1]]
        if forget is None and mon:
            types = g.e.types_of(mon["species"])
            worth = [999.0 if MOVE_NAMES.get(m) in KEPT else g.move_value(m, types) or 12.0 for m, _ in mon["moves"]]
            forget = worth.index(min(worth)) + 1 if g.move_value(move, types) > min(worth) + 5 else 0
        if not forget:
            g.e.command("press B 4 20")  # No; "give up on it?" comes next and is answered Yes above
            return True
        if not chooser:
            g.e.command("press A 4 20")
        for _ in range(60):  # the summary screen opens on the moves (its callback is MainCB2), the cursor on the first
            if g.screen() == "MainCB2":
                break
            g.e.command("wait 10")
        g.e.command("wait 40")
        for _ in range(forget - 1):
            g.e.command("press DOWN 4 12")
        g.e.command("press A 4 20")
        g.learned = getattr(g, "learned", []) + [f"{mon['name'] if mon else '?'} learned {new.group(1) if new else MOVE_NAMES.get(move, '?')} over {MOVE_NAMES.get(mon['moves'][forget - 1][0], '?') if mon else 'a move'}"]
        return True

    def prompt(name: str, g: Game, why: str, said: list[str], tried: set) -> bool:
        """In a battle, the questions that need no thought: a new move (see learn), "Use next Pokémon?" (Yes), and who
        comes in after a faint (the best match-up left). True if `why` was one of them and it has been answered."""
        if "HandleInputChooseMove" in why:  # the move list, left up by a refused move: back to the battle menu
            g.e.command("press B 4 20")
            return True
        text = " ".join(said[-4:])
        if ("MainCB2" in why or "ReplaceMove" in why) and learn(g, " ".join(said[-8:])):  # the battle's own "replace a move?" was read past: pick on the summary screen
            return True
        if "YesNo" in why:
            if learn(g, text):
                return True
            if "Use next" in text:
                g.e.command("press A 4 20")
                return True
            if "nickname" in text:  # No
                g.e.command("press B 4 20")
                return True
            return False
        if why == "waiting" and "use next" not in tried and g.in_battle() and not g.battler(0)["hp"]:
            # "Use next Pokémon?" with its text read in an earlier call: Yes (Ghost's catch stopped here, Dec 18)
            tried.add("use next")
            g.e.command("press A 4 20")
            return True
        if why.startswith("screen") and "PartyMenu" in why and g.in_battle():
            order = [n for n in g.best_switch() if n not in tried]
            if not order:
                return False
            tried.add(order[0])
            battle(name, f"switch {order[0]}")
            return True
        return False

    def auto_battle(name: str, g: Game, flee: bool = False) -> tuple[str, str]:
        """Play the battle that is on as an average player would, with the buttons: each turn the attack that should
        hurt most (power, type match-up, own-type bonus), a switch when nothing can hurt the foe, the best match-up in
        after a faint. No items. Returns (one line on how it went, "" if it is over, else the report of a question
        this doesn't answer)."""
        g.duds, g.refused = set(), set()
        trainer = bool(g.u32(g.at["gBattleTypeFlags"]) & 8)
        number = struct.unpack("<H", g.e.read(g.at["gTrainerBattleParameter"] + g.opponent_at, 2))[0]
        who = TRAINER_NAMES.get(number, str(number)) if trainer else "a wild " + g.battler(1)["name"]
        foes = g.brief(g.party(enemy=True)) if trainer else f"Lv{g.battler(1)['level']}"
        turns, stop, tried, benched, runs, idle = 0, "", set(), set(), 0, 0
        deadline = time.monotonic() + 2 * CALL_SECONDS
        while g.in_battle():
            why, said = g.advance()
            if os.environ.get("PLAY_DEBUG"):
                print("AUTO", why, g.screen(), said[-3:], file=open(os.environ["PLAY_DEBUG"], "a"))
            if not g.in_battle():
                break
            if turns > 150 or time.monotonic() > deadline:
                stop = report(g, why, said)
                break
            if prompt(name, g, why, said, tried):
                continue
            if "HandleInputChooseAction" not in why:
                idle = idle + 1 if why == "busy" and not said else 0
                if why == "busy" and idle < 6:
                    continue
                stop = report(g, why, said)  # (six waits with nothing said: the battle hangs, which is a finding)
                break
            tried, idle = set(), 0
            asking = next(b for b in range(0, g.u8(g.at["gBattlersCount"]), 2) if "Input" in g.controller(b))
            move, target = g.best_move(asking)
            turns += 1
            if flee and not trainer and runs < 3:
                runs += 1
                battle(name, "run")
                continue
            if not move:
                out = g.party()[g.u8(g.at["gBattlerPartyIndexes"] + asking)]["id"]
                current = next(i for i, m in g.team() if m["id"] == out)
                benched.add(current)
                order = [n for n in g.best_switch(skip=benched)] if g.u8(g.at["gBattlersCount"]) == 2 else []
                if order:
                    battle(name, f"switch {order[0]}")
                    continue
                shut = [m for t, b, m in getattr(g, "refused", set()) if (t, b) == (g.u8(g.at["gBattleTurnCounter"]), asking)]
                move = next((i for i, (m, pp) in enumerate(g.battler(asking)["moves"], 1) if pp and m not in shut), 1)
            used, foe = g.battler(asking)["moves"][move - 1][0], g.battler((1, 3)[max(target, 1) - 1])["species"]
            turn = g.u8(g.at["gBattleTurnCounter"])
            result = battle(name, f"fight {move}" + (f" foe {target}" if target else ""))
            if isinstance(result, str) and re.search("doesn’t affect|doesn't affect|had no effect", result):
                g.duds.add((used, foe))  # an ability the type table doesn't know (Levitate…): not that move again
            if (g.in_battle() and g.u8(g.at["gBattleTurnCounter"]) == turn and "InputChoose" in g.controller(asking)
                    and g.battler(asking)["moves"][move - 1][0] == used):
                # The same choice is asked again in the same turn: the game refused the move (Disable, Torment, Taunt, Encore, a
                # Choice item). Another one this turn; without this the same move was picked until the turns ran out (Dec 22).
                g.refused = {r for r in getattr(g, "refused", set()) if r[0] == turn} | {(turn, asking, used)}
        outcome = OUTCOMES.get(g.u8(g.at["gBattleOutcome"]) & 0x7F, "?")
        return f"{'Beat' if outcome == 'won' else outcome.capitalize() + ' against'} {who} ({foes}) in {turns} turns.", stop

    def tell(g: Game, heard: list[str], always: bool = False) -> str:
        """What happened on the way, in a few lines: trainers one line each, wild battles as a count, the last
        things people said, and the party if there was any fighting."""
        lines = [h if len(h) <= 150 else h[:147] + "…" for h in heard]
        wild = sum(h.startswith(("Beat a wild", "Ran against a wild")) for h in lines)
        fights = [h for h in lines if not h.startswith(("Beat a wild", "Ran against a wild", '"'))]
        out = fights[-14:] + ([f"{wild} wild battles on the way."] if wild else []) + [h for h in lines if h.startswith('"')][-3:]
        if fights or wild or always:
            out.append("Party: " + ", ".join(f"{m['name']} L{m['level']} {m['hp']}/{m['max_hp']}" for m in g.party() if not m["egg"]) + ".")
        return "".join(line + "\n" for line in out)

    def worn_out(g: Game) -> bool:
        team = [m for m in g.party() if not m["egg"]]
        # ...or nobody standing has an attack with PP left (Ground's Sandile fought on with Leer and Sand Attack, Dec 18)
        # Half the team or more under a third (it was all of them: trips went on with one left standing, a dozen reports, Dec 23)
        return (sum(m["hp"] * 3 >= m["max_hp"] for m in team) * 2 <= len(team) - (len(team) == 2)
                or not any(m["hp"] and any(pp and g.move_value(move, []) for move, pp in m["moves"]) for m in team))

    def front(name: str, g: Game) -> None:
        """Between battles: if the first Pokémon has fainted or is under a third, the healthiest goes first."""
        team = g.party()
        if team and (team[0]["egg"] or team[0]["hp"] * 3 < team[0]["max_hp"]):
            fit = [(m["hp"] / m["max_hp"], i) for i, m in enumerate(team[1:], 2) if not m["egg"] and m["hp"] * 3 >= m["max_hp"]]
            if fit:
                try:
                    lead(name, max(fit)[1])
                except gba.ToolError:
                    pass

    def settle(name: str, g: Game, why: str, said: list[str], heard: list[str]) -> str:
        """Something happened on a trip or after a talk: read on, fight ordinary battles with the usual policy, answer
        the new-move question. Returns "" when you stand free again; else the report of what is yours to decide: a
        boss, a wild Pokémon of your type you don't have, a loss, any other question."""
        for _ in range(12):
            heard += [f'"{t}"' for t in said if len(t) >= 24 and not g.in_battle()]
            if g.in_battle():
                flags = g.u32(g.at["gBattleTypeFlags"])
                foe = g.battler(1)
                number = struct.unpack("<H", g.e.read(g.at["gTrainerBattleParameter"] + g.opponent_at, 2))[0]
                if flags & 8 and BOSS.match(TRAINER_NAMES.get(number, "")):
                    return f"A boss battle: {TRAINER_NAMES[number]}. Play it (battle(action=\"auto\") lets the usual policy play it).\n" + report(g, *g.advance())
                mine = {m["species"] for m in g.party()} | set(g.status.get("owned", []))
                if (not flags & 8 and g.status.get("type") in foe["types"] and foe["species"] not in mine and foe["species"] not in getattr(g, "offered", set())
                        and g.bag()["Poké Balls"]):
                    g.offered = getattr(g, "offered", set()) | {foe["species"]}
                    return f"A wild {foe['name']} of your type, which you don't have: `catch` it, or battle(action=\"auto\").\n" + report(g, *g.advance())
                lead_hp = g.battler(0)
                # On the way to a Pokémon Center wild Pokémon are run from: a team of one, out of PP, never got there (Dec 17).
                summary, stop = auto_battle(name, g, flee=not flags & 8 and (lead_hp["hp"] * 2 < lead_hp["max_hp"] or getattr(g, "healing", False)))
                heard.append(summary)
                if stop:
                    return stop
                why, said = g.advance()
                if summary.startswith("Lost"):
                    return "You lost and were taken to a Pokémon Center.\n" + report(g, why, [])
                continue
            if why == "free":
                heard += getattr(g, "learned", [])
                g.learned = []
                return ""
            if "YesNo" in why and learn(g, " ".join(said[-4:])):
                why, said = g.advance()
                continue
            if why == "busy":
                why, said = g.advance()
                continue
            return report(g, why, said)
        return report(g, why, said)

    @mcp.tool()
    def train(name: str, move: int = 0, battles: int = 10, until_level: int = 0) -> str:
        """Train your first Pokémon on the wild Pokémon of this map, one battle after another in one call, with
        its best attack (or move `move`, 1-4). Stops after `battles` battles (at most 30), at `until_level`,
        under half its HP, when no wild Pokémon shows, or at a question. `lead` chooses who trains."""
        g = game(name)
        first, fought, last, why, foes = None, 0, "", "", []
        deadline = time.monotonic() + CALL_SECONDS
        for _ in range(max(1, min(battles, 30))):
            if time.monotonic() > deadline:
                why = f" Stopped: {CALL_SECONDS // 60} minutes are up. Call it again to go on."
                break
            mine = g.party()[0]
            first = first or f"{mine['name']} Lv{mine['level']}"
            if mine["hp"] * 2 < mine["max_hp"]:
                why = f" Stopped: {mine['name']} is at {mine['hp']}/{mine['max_hp']} HP. Heal it, or `lead` another."
                break
            if until_level and mine["level"] >= until_level:
                break
            last = go(name, "wild")
            if not g.in_battle() and "showed up" in last:
                last = go(name, "wild")  # they come back after a moment: one more walk through the grass
            if not g.in_battle():
                break
            foe = g.battler(1)
            if (g.status.get("type") in foe["types"] and foe["species"] not in {m["species"] for m in g.party()} | set(g.status.get("owned", [])) | getattr(g, "offered", set())
                    and g.bag()["Poké Balls"]):  # a player would look twice (Dec 23: it beat the Goomy a Dragon player was after)
                g.offered = getattr(g, "offered", set()) | {foe["species"]}
                last = f"A wild {foe['name']} of your type, which you don't have: `catch` it, or battle(action=\"auto\").\n" + report(g, *g.advance())
                break
            fought += 1
            foes.append(foe["level"])
            if move:
                for _ in range(8):
                    last = battle(name, f"fight {move}", 10)
                    if not g.in_battle() or "Choose with `battle`" not in last or g.battler(0)["hp"] * 2 < g.battler(0)["max_hp"]:
                        break
            else:
                heard: list[str] = []
                _, last = auto_battle(name, g)
                last = last or settle(name, g, *g.advance(), heard) or "You can move"
            if g.in_battle() or "You can move" not in last:
                break
        else:
            last = ""
        mine = g.party()[0]
        team = ", ".join(f"{m['name']} Lv{m['level']} HP {m['hp']}/{m['max_hp']}" for m in g.party())
        if foes and max(foes) + 8 <= mine["level"]:  # said because agents ground for hours on the first routes
            why += (f" The wild Pokémon here are Lv{min(foes)}-{max(foes)}: far too weak to train a Lv{mine['level']}, each gives almost nothing."
                    " Train where they are near your level (later routes and caves), or on trainers.")
        return f"Trained: {fought} wild battles, {first} -> {mine['name']} Lv{mine['level']}.{why} Team: {team}." + (f"\nStopped here:\n{last}" if last else "")

    def clear_map(name: str, g: Game, heard: list[str], deadline: float) -> str:
        """Beat every trainer left on this map (bosses apart) and pick up the item balls in reach. Battle lines
        go to `heard`. Returns "" when done, else what stopped it (a decision for the player, or the clock)."""
        folder, skipped = g.map_folder(), set()
        a = area(folder)
        spots = {a.trainers[o["script"]]: (o["x"], o["y"]) for o in a.json["object_events"] if o["script"] in a.trainers}
        def unbeaten() -> list[str]:
            return [t for t in spots if not BOSS.match(t) and not g.beaten(t)]
        g.sweeping = True
        try:
            while True:
                left = [t for t in unbeaten() if t not in skipped]
                if not left or g.map_folder() != folder:
                    break
                if time.monotonic() > deadline:
                    return f"This call's {CALL_SECONDS // 60} minutes are up: call it again."
                me = g.player()
                came = a.reach((me["x"], me["y"]), me["elevation"], me["surfing"], in_the_way(g, a, me), can=g.can())
                near = [t for t in left if a.beside(came, spots[t]) is not None]
                if not near:  # the rest stand across water, a ledge or a puzzle: go(to=their name) tries harder
                    skipped.update(left)
                    break
                left = sorted(near, key=lambda t: abs(spots[t][0] - me["x"]) + abs(spots[t][1] - me["y"]))
                last = go(name, left[0])
                if g.map_folder() != folder:  # lost (back at a Pokémon Center), healed on the way or walked out a door: the reply says
                    return last if not free(g) or "lost" in last else ""
                if "facing them" in last and left[0] in unbeaten():
                    g.e.command("press A 4 12")
                    stop = settle(name, g, *g.advance(), heard)
                    if stop:
                        return stop
                elif not free(g):
                    return last
                if left[0] in unbeaten():  # out of reach, or only a line to say
                    skipped.add(left[0])
            done = g.status.setdefault("items", [])
            for n, o in enumerate(a.json["object_events"], 1):
                if g.map_folder() != folder or time.monotonic() > deadline:
                    break
                if "ITEM_BALL" not in o["graphics_id"] or f"{folder}:{n}" in done:
                    continue
                me = g.player()
                came = a.reach((me["x"], me["y"]), me["elevation"], me["surfing"], in_the_way(g, a, me), can=g.can())
                if a.beside(came, (o["x"], o["y"])) is None:
                    continue  # behind a field move or a puzzle: another visit
                if not any(x["local"] == n and x["here"] for x in g.objects()) and abs(o["x"] - me["x"]) <= 6 and abs(o["y"] - me["y"]) <= 4:
                    done.append(f"{folder}:{n}")  # in view and not there: picked up before
                    continue
                walk_xy(g, o["x"], o["y"])
                why, said = g.advance()
                if why == "free" and not said and any(x["local"] == n and x["here"] for x in g.objects()):
                    g.e.command("press A 4 12")
                    why, said = g.advance()
                    heard += [f"Picked up: {t}" for t in said if "found" in t][:1]
                done.append(f"{folder}:{n}")
                if why != "free":
                    stop = settle(name, g, why, said, heard)
                    if stop:
                        return stop
            if skipped and folder not in g.status.setdefault("out_of_reach", []):  # said once a run; `state` lists who is left
                g.status["out_of_reach"].append(folder)
                heard.append(f"(Out of reach on {folder} for now: {', '.join(sorted(skipped))}.)")
            return ""
        finally:
            g.sweeping = False

    @mcp.tool()
    def sweep(name: str) -> str:
        """Clear the map you are on: beat every trainer left on it (bosses apart) and pick up its item balls.
        `go` already does this for every map it passes through; use `sweep` for a place you are standing in."""
        g = game(name)
        heard: list[str] = []
        g.heard = heard
        stop = settle(name, g, *g.advance(), heard) if not ready(g) else ""
        stop = stop or clear_map(name, g, heard, time.monotonic() + CALL_SECONDS)
        return tell(g, heard, True) + (stop if stop else report(g, "free", []))

    @mcp.tool()
    def catch(name: str, pokemon: str = "") -> str:
        """Catch a wild Pokémon in one call: the one you are fighting, or first walk into `pokemon` (a species
        in view; "" for the nearest wild one). It is weakened, then your Balls are thrown until it is caught,
        faints or flees. Needs Balls in the bag."""
        g = game(name)
        heard: list[str] = []
        for _ in range(4):
            if not g.in_battle():
                last = go(name, pokemon or "wild", fight=False)
                if not g.in_battle():
                    return last
            wrong = pokemon and squash(pokemon) not in ("wild", squash(g.battler(1)["name"]))
            if not g.u32(g.at["gBattleTypeFlags"]) & 8 and not wrong:
                break
            g.offered = getattr(g, "offered", set()) | {g.battler(1)["species"]}
            stop = settle(name, g, *g.advance(), heard)  # a trainer saw you, or another wild Pokémon walked in: that fight first
            if stop:
                return tell(g, heard) + stop
        else:
            return tell(g, heard) + "Trainers kept stepping in. " + report(g, *g.advance())
        target, throws, tried, last = g.battler(1), 0, set(), ""
        for _ in range(30):
            why, said = g.advance()
            if not g.in_battle():
                break
            if prompt(name, g, why, said, tried):
                continue
            if "HandleInputChooseAction" not in why:
                return report(g, why, said)
            tried = set()
            me, foe = g.battler(0), g.battler(1)
            # The Master Ball only when it was asked for by name (Psychic's went on a Reuniclus, Dec 23)
            balls = sorted(((n, i) for i, n in g.bag()["Poké Balls"] if ITEM_NAMES[i] != "MASTER_BALL"), reverse=True)
            if not balls:
                return ((f"{throws} Balls thrown, all gone" if throws else "No Balls in the bag") + ": buy some at a Mart. The battle is still on.\n") + report(g, why, said)
            hits = sorted((g.move_value(m, me["types"], foe["types"]), i) for i, (m, pp) in enumerate(me["moves"], 1) if pp)
            # Not one that could knock it out, a critical hit included ("won, 0 Balls thrown": a dozen reports, Dec 23)
            hits = [h for h in hits if h[0] > 0 and ((0.4 * me["level"] + 2) * h[0] / 50 + 2) * 2 < foe["hp"]]
            if foe["hp"] * 2 > foe["max_hp"] and hits and me["level"] < foe["level"] + 12 and throws == 0:
                last = battle(name, f"fight {hits[0][1]}")  # the weakest attack that works, until it is under half
            else:
                last = battle(name, f"ball {ITEM_NAMES[balls[0][1]]}")
                if "(Nothing was used" in (last if isinstance(last, str) else str(last[0])):
                    # it is out of reach (Bounce, Dig, Fly): the game gives the Ball back, so let its turn pass
                    # (Dec 23: "15 Balls thrown" with none gone, in three runs)
                    if hits:
                        last = battle(name, f"fight {hits[0][1]}")
                        continue
                    break
                throws += 1
                if throws >= 15:
                    break
        outcome = OUTCOMES.get(g.u8(g.at["gBattleOutcome"]) & 0x7F, "?") if not g.in_battle() else "still fighting"
        rest = settle(name, g, *g.advance(), heard) if not g.in_battle() else report(g, *g.advance())
        boxed = next((" " + h for h in heard if h.startswith("(Your party is full")), "")
        return (f"{target['name']} Lv{target['level']}: {'caught' if outcome == 'caught' else outcome}, {throws} Balls thrown.{boxed} "
                f"Party: {g.brief(g.party())}." + ("".join(f" {m['name']} fainted." for m in g.party() if not m["hp"])) + "\n" + (rest or report(g, "free", [])))

    def pc_cursor(g: Game, box: int, place: int) -> bool:
        """With the PC's boxes open: walk the cursor to a place in a box."""
        for _ in range(60):  # sCursorArea: 0 in the box, 2 the box's title, where LEFT and RIGHT turn to another box
            where, at, now = g.u8(g.at["sCursorArea"]), g.u8(g.at["sCursorPosition"]), g.u8(g.u32(g.at["gPokemonStoragePtr"]))
            if now != box:
                press = "UP" if where == 0 else ("RIGHT" if (box - now) % 14 <= 7 else "LEFT") if where == 2 else "DOWN"
            elif where != 0:
                press = "DOWN" if where == 2 else "UP"
            elif at == place:
                return True
            else:
                press = ("DOWN" if at // 6 < place // 6 else "UP") if at // 6 != place // 6 else "RIGHT" if at % 6 < place % 6 else "LEFT"
            g.e.command(f"press {press} 3 {40 if now != box else 14}")
        return False

    @mcp.tool()
    def pc(name: str, take_out: str = "", put_in: int = 0) -> str:
        """The PC in a Pokémon Center, where catches and trades go when your team is full. Alone it lists what is in
        there. take_out: a Pokémon of your type to bring into the team, by name; put_in: the party number of the one that
        makes room for it. Both at once swap them. Works in any Pokémon Center (`go` there first)."""
        g = game(name)
        if not ready(g):
            return report(g, *g.advance())
        contents = lambda: ("In the PC, of your type: " + (", ".join(n for _, _, n in g.boxed(True)) or "none") +
                            ". Others: " + (", ".join(n for _, _, n in g.boxed(False)) or "none") + ".")
        if not take_out and not put_in:
            return contents() + g.poll()
        a, team = area(g.map_folder()), g.party()
        spot = next(((x, y) for y in range(a.height) for x in range(a.width) if a.tile(x, y)[2] == "MB_PC"), None)
        if spot is None:
            raise gba.ToolError('There is no PC here. go(to="Pokemon Center") first.')
        if take_out and squash(take_out) not in [squash(n) for _, _, n in g.boxed(True)]:
            raise gba.ToolError(f"No {take_out} of your type in there. " + contents())
        if put_in and (not 1 <= put_in <= len(team) or len(team) == 1):
            raise gba.ToolError(f"Give a party number from 1 to {len(team)}, and keep at least one Pokémon.")
        if take_out and not put_in and len(team) == 6:
            raise gba.ToolError("Your team is full: put_in names the one that makes room.")
        walk_xy(g, *spot)
        for _ in range(12):  # "booted up the PC", which PC (the first), "storage system opened"
            if "Task_PCMainMenu" in g.tasks():
                break
            g.e.command("press A 4 40")
        for option, wanted in ((PC_OPTIONS.index("OPTION_DEPOSIT"), put_in), (PC_OPTIONS.index("OPTION_WITHDRAW"), take_out)):
            if not wanted or not g.wait_for("Task_PCMainMenu", 240):
                continue
            g.e.command("wait 20")
            for _ in range(8):  # (its list starts on the last one used, and is a menu.c menu)
                at = struct.unpack("b", g.e.read(g.at["sMenu"] + 2, 1))[0]
                if at == option:
                    break
                g.e.command("press DOWN 3 9" if at < option else "press UP 3 9")
            g.e.command("press A 4 150")
            g.snap("screen:pc-" + ("deposit" if option == PC_OPTIONS.index("OPTION_DEPOSIT") else "withdraw"), "The PC's boxes")
            if wanted == put_in:
                for _ in range(8):  # the cursor starts in the party: place 0 on the left, the others below one another
                    if g.u8(g.at["sCursorArea"]) == 1 and g.u8(g.at["sCursorPosition"]) == put_in - 1:
                        break
                    g.e.command("press DOWN 3 14")
                g.e.command("press A 4 40")   # STORE
                g.e.command("press A 4 60")   # in which box?
                g.e.command("press A 4 120")
            else:
                box, place, _ = next(m for m in g.boxed(True) if squash(m[2]) == squash(take_out))
                if pc_cursor(g, box, place):
                    g.e.command("press A 4 40")   # WITHDRAW
                    g.e.command("press A 4 120")
            g.e.command("press B 4 40")  # "Continue BOX operations?" No
            g.e.command("press B 4 150")
        back_to_the_map(g)
        now = g.party()
        return (("Done. " if [m["id"] for m in now] != [m["id"] for m in team] else "Nothing changed: work the PC with `interact` and `keys`. ") +
                "Team: " + ", ".join(f"{i}. {m['name']} Lv{m['level']}" for i, m in enumerate(now, 1)) + ". " + contents() + "\n" + report(g, *g.advance()))

    def send(g: Game, choice: int) -> str:
        """In the PC opened by the exchange aide: walk the cursor to the Pokémon `report` listed as `choice` and pick it."""
        mons = g.to_send()
        if not 1 <= choice <= len(mons):
            raise gba.ToolError(f"Give a number from 1 to {len(mons)}.")
        box, place, name = mons[choice - 1]
        picked = g.u8(g.at["sExchangeCount"])
        if not pc_cursor(g, box, place):
            return f"The cursor didn't reach {name}. Pick with `keys`.\n" + report(g, *g.advance())
        g.e.command("press A 4 40")  # its little menu, SELECT on top
        g.e.command("press A 4 40")
        if picked < 2:
            g.e.command("press A 4 30")  # past "1 of 3 picked"
        return f"Picked {name}.\n" + report(g, *g.advance())

    @mcp.tool()
    def answer(name: str, choice: int) -> str:
        """Answer the box that is open, without a picture: a Yes/No box (1 Yes, 2 No) or a choice box (the
        number of the line, as the report listed them). Then the game goes on until it needs you again."""
        g = game(name)
        why, _ = g.advance(120)
        options = g.choices()
        if "YesNo" in why:
            g.e.command("press A 4 12" if choice == 1 else "press B 4 12")
        elif g.exchanging():
            return send(g, choice)
        elif options and 1 <= choice <= len(options):
            # Some boxes start lower: Mr. Briney's at Dewford on EXIT (two runs, Dec 17, chose EXIT for "2").
            for _ in range(len(options) + 4):
                at = g.choice_cursor(len(options))
                if at == choice - 1:
                    break
                g.e.command("press DOWN 3 9" if choice - 1 > at else "press UP 3 9")
            g.e.command("press A 4 12")
        else:
            raise gba.ToolError(f"No box to answer with {choice} ({why})." + (" Its lines: " + "  ".join(f"{i}. {t}" for i, t in enumerate(options, 1)) if options else " Use `keys`."))
        return report(g, *g.advance())

    @mcp.tool()
    def lead(name: str, pokemon: int) -> str:
        """Put party Pokémon `pokemon` (numbered as `state` lists them) first: it goes out first in a battle,
        and `train` trains it. START > POKéMON > SWITCH, in one call. Not during a battle."""
        g = game(name)
        if g.in_battle() or not ready(g):
            raise gba.ToolError("Not now: finish the battle or the text first.")
        before = [(m["name"], m["level"], m["hp"]) for m in g.party()]
        if not 2 <= pokemon <= len(before):
            raise gba.ToolError(f"Give a party number from 2 to {len(before)}.")
        if not start_menu(g, 1) or not party_pick(g, pokemon):
            raise gba.ToolError("The party screen didn't open. " + report(g, *g.advance()))
        g.e.command("press UP 3 9")  # the little menu ends SWITCH, ITEM, CANCEL, and UP from the top wraps to the end
        g.e.command("press UP 3 9")
        g.e.command("press UP 3 9")
        g.e.command("press A 4 20")
        for _ in range(8):
            if g.u8(g.at["gPartyMenu"] + 10) == 0:  # slotId2: the cursor while a switch is being made
                break
            g.e.command("press UP 3 9")
        g.e.command("press A 4 90")
        ready(g)
        after = [(m["name"], m["level"], m["hp"]) for m in g.party()]
        if after[0] != before[pokemon - 1]:
            return "The switch didn't go through. Order now: " + ", ".join(f"{i}. {m[0]} Lv{m[1]}" for i, m in enumerate(after, 1)) + ". Try `keys`."
        return "Order now: " + ", ".join(f"{i}. {m[0]} Lv{m[1]}" for i, m in enumerate(after, 1)) + "."

    def said_after(g: Game, before: list[str]) -> tuple[str, list[str]]:
        why, said = g.advance()
        return why, before + said

    @mcp.tool()
    def keys(name: str, sequence: str = "", look: bool = False):
        """Press buttons one after the other, then let the game run until it needs you: for menus, and with no
        buttons just to read on. sequence: e.g. "START DOWN DOWN A"; "DOWN*3" repeats; WAIT is half a second.
        Buttons: A B START SELECT UP DOWN LEFT RIGHT L R. At most 40. The reply is what was said and what the
        game waits for, with a picture when a menu or another screen is up (look=True: always)."""
        g = game(name)
        presses = []
        for token in sequence.upper().split():
            button, _, times = token.partition("*")
            if button not in ("A", "B", "START", "SELECT", "UP", "DOWN", "LEFT", "RIGHT", "L", "R", "WAIT"):
                raise gba.ToolError(f"No button {button}. Buttons: A B START SELECT UP DOWN LEFT RIGHT L R, and WAIT (half a second).")
            presses += [button] * (int(times) if times.isdigit() else 1)
        if len(presses) > 40:
            raise gba.ToolError("Give at most 40 presses.")
        for button in presses:
            g.e.command("wait 30" if button == "WAIT" else f"press {button} 4 14")
        why, said = g.advance(900)
        text = report(g, why, said)
        return [text, g.e.screenshot(2)] if look or why.startswith(("menu", "screen")) or why == "waiting" else text

    @mcp.tool()
    def bug(name: str, text: str, kind: str = "bug") -> str:
        """Report on the game, in two sentences. kind "bug": something wrong: a freeze or crash, garbled or wrong
        text, a person, door or item that doesn't work, a place you can't get out of, a fight no team could win
        (what you did and what happened). kind "issue": it works, but it is unfair, confusing, boring, too hard
        or too easy. kind "idea": something the game should add or change. kind "review": your opinion after a
        Badge, up to six sentences. kind "ui": a screen or menu that could be clearer or look more modern: name it, say
        what is wrong and the change you want, and file it while the screen is up. A picture of the screen is kept with it. Then play on."""
        if kind not in ("bug", "issue", "idea", "review", "ui"):
            return 'kind is "bug", "issue", "idea", "review" or "ui".'
        g = game(name)
        g.poll()
        bugs = g.e.folder / "bugs.md"
        number = len(bugs.read_text().splitlines()) + 1 if bugs.exists() else 1
        shot = g.e.folder / "shots" / f"bug-{number}.png"
        g.e.command(f"screenshot {shot}")
        try:
            me = g.player()
            where = f"{g.map_folder()} ({me['x']}, {me['y']})"
        except gba.ToolError:
            where = g.screen()
        # Ten Haiku runs (Dec 17) filed 194 reports, most of them the same freeze again, up to 20 times.
        place = f"{g.status['badges']} badges, {where.split(' (')[0]} ("
        if bugs.exists() and sum(place in line and f"] ({kind}) " in line for line in bugs.read_text().splitlines()) >= 2:
            return "Already reported twice from this place: it is on file, don't report it again. Play on another way (`state` for the next step, `train` elsewhere)."
        if kind not in ("review", "ui"):  # to see it again: the moment itself, and the last save (which a later build can still load)
            try:
                g.e.command(f"savestate {g.e.folder / 'states' / f'bug-{number}.ss'}")
                shutil.copy(g.e.folder / "game.sav", g.e.folder / "states" / f"bug-{number}.sav")
            except (gba.ToolError, OSError):
                pass
        with open(bugs, "a") as file:
            file.write(f"- [{clock(g.status['playtime'])}, {g.status['badges']} badges, {where}, {shot.name}] ({kind}) {' '.join(text.split())}\n")
        return "Reported."

    if ASK_HINTS:
        @mcp.tool()
        def hint(name: str, stuck_on: str) -> str:
            """Ask a friend who has finished the game where the story goes next, once you have looked yourself (the quest log's
            line in `state`, what people said, the places you haven't been) and are lost. stuck_on: what you can't find or
            don't understand, one sentence: it is kept as a place where the game should say more."""
            g = game(name)
            g.poll()
            with open(g.e.folder / "hints.md", "a") as file:
                file.write(f"- [{clock(g.status['playtime'])}, {g.status['badges']} badges, {g.map_folder()}] {' '.join(stuck_on.split())}\n")
            return ("Your friend says:" + story(g) + gym_tip(g)) if story(g) or gym_tip(g) else "Your friend says: nothing is in the way, just follow the quest log's line."

    def start_menu(g: Game, entry: int) -> bool:
        """Open the START menu and press A on an entry (MENU_ACTION_* in src/start_menu.c: 1 Pokémon, 2 Bag, 5 Save)."""
        g.e.command("press START 4 30")
        count = g.u8(g.at["sNumStartMenuActions"])
        entries = list(g.e.read(g.at["sCurrentStartMenuActions"], count))
        if not g.wait_for("Task_ShowStartMenu", 60) or entry not in entries:
            return False
        g.snap(f"screen:start-menu-{g.status['badges']}", f"The START menu at {g.status['badges']} Badges")
        for _ in range(count):
            cursor = g.u8(g.at["sStartMenuCursorPos"])
            if cursor == entries.index(entry):
                break
            g.e.command(f"press {'DOWN' if cursor < entries.index(entry) else 'UP'} 3 8")
        g.e.command("press A 4 20")
        return True

    @mcp.tool()
    def use_item(name: str, item: str, pokemon: int = 1, forget: int = 0):
        """Outside battle: use an item from your bag on a party Pokémon: medicine, a TM, an evolution stone, a
        Rare Candy, a Repel. item: its name as `state` shows it ("POTION", "TM_DIG"). pokemon: the party number.
        forget: for a TM when the Pokémon knows four moves, the move (1-4) it gives up; 0 gives up its weakest."""
        g = game(name)
        if not ready(g):
            return report(g, *g.advance())
        if re.match(r"HM_?\d*", item.strip().upper()):  # (Dec 18: six runs took "can't be learned" for a closed road)
            return ("HMs are not taught in this hack and are not needed: Cut, Rock Smash, Strength, Surf, Dive and Waterfall work with the Badges alone, "
                    "for a team of any type. `go` uses them on the way; `fly` flies." + g.poll())
        which = item_id(g, item.split())
        count = lambda: sum(n for items in g.bag().values() for i, n in items if i == which)
        before = count()
        if not start_menu(g, 2) or not bag_pick(g, which):
            return ["The bag didn't open on that item. Work it with `keys`; B goes back." + g.poll(), g.e.screenshot(2)]
        g.e.command("press A 4 20")  # USE, the first entry of the item's menu
        if g.wait_for("Task_ShowTMHMContainedMessage", 90):
            # A TM: "Booted up a TM." waits for a button with no text printing, then "It contained X. Teach X to a
            # Pokémon?" (Unanswered, the tool backed out and nothing was learned: 8 of 10 runs on Dec 18.)
            g.e.command("press A 4 20")
            for _ in range(6):
                if g.wait_for("YesOrNo|YesNo", 60):
                    break
                g.e.command("press A 4 20")
            g.e.command("press A 4 20")
        if g.wait_for("Task_HandleChooseMonInput", 240):
            party_pick(g, pokemon)
        why, said = g.advance()
        for _ in range(4):  # "replace a move?" (a TM, a level from a Rare Candy), answered as asked
            if not ("YesNo" in why or "ReplaceMove" in why) or not learn(g, " ".join(said[-4:]), forget or None):
                break
            why, more = g.advance()
            said += more
        if why.startswith("screen") or why == "waiting" or "ChooseMon" in why or "BagMenu" in why:  # (the bag again: "not compatible")
            back_to_the_map(g)  # nothing more is asked (or it had no effect): close the bag and the menu
            why, more = g.advance()
            said += more
        kept = count() == before and which in ITEM_IDS.values() and not re.match("[TH]M", ITEM_NAMES.get(which, ""))  # (a TM is never used up)
        return ("(The item was not used up: if you expected it to be, it had no effect.)\n" if kept else "") + report(g, why, said)

    # The towns you can fly to: Littleroot to Ever Grande, MAPSEC 0 to 15. Their FLAG_VISITED_ flags follow in the same
    # order, 8 after FLAG_BADGE01_GET. FLY in the party menu's list: MENU_FIELD_MOVES + FIELD_MOVE_FLY.
    # From the JSON, not the header made from it: the server must start in a fresh clone, before the first build.
    TOWNS = [m["id"].removeprefix("MAPSEC_") for m in json.loads(source("src/data/region_map/region_map_sections.json"))["map_sections"][:16]]
    FLY_ACTION = (re.findall(r"MENU_\w+", re.search(r"enum\s*\{\s*(MENU_SUMMARY,.*?)\};", source("src/party_menu.c"), re.S)[1]).index("MENU_FIELD_MOVES")
                  + re.findall(r"^\s+(FIELD_MOVE_\w+)", source("include/constants/field_move.h"), re.M).index("FIELD_MOVE_FLY"))

    @mcp.tool()
    def fly(name: str, to: str):
        """Fly to a town or city you have been to: START > POKéMON > FLY > the town, in one call. Needs the 3rd
        Badge (in this hack no Pokémon has to know FLY) and works outdoors only. to: a town's name ("Slateport",
        "EVER GRANDE CITY"). A wrong name lists the places you can fly to."""
        g = game(name)
        if not ready(g):
            return report(g, *g.advance())
        want = squash(to)
        can = [i for i in range(len(TOWNS)) if g.flag(g.badge_flag + 8 + i)]
        town = next((i for i in can if want and squash(TOWNS[i]).startswith(want)), None)
        if not g.flag(g.badge_flag + 2):
            raise gba.ToolError("Flying needs the 3rd Badge (DYNAMO, from WATTSON in Mauville City).")
        if town is None:
            raise gba.ToolError(f"You can't fly to {to}. You can fly to: " + ", ".join(TOWNS[i].replace("_", " ") for i in can) + ".")
        if area(g.map_folder()).json.get("map_type") not in ("MAP_TYPE_TOWN", "MAP_TYPE_CITY", "MAP_TYPE_ROUTE", "MAP_TYPE_OCEAN_ROUTE"):
            raise gba.ToolError("You can only fly from outdoors. `go` outside first.")
        if not start_menu(g, 1):
            return ["The party screen didn't open. Work it with `keys`; B goes back." + g.poll(), g.e.screenshot(2)]
        for slot in range(1, len(g.party()) + 1):  # an Egg's little menu has no FLY: try the next Pokémon
            party_pick(g, slot)
            inner = g.u32(g.at["sPartyMenuInternal"])
            actions = list(g.e.read(inner + 15, g.u8(inner + 23)))  # PartyMenuInternal.actions[8], numActions
            if FLY_ACTION in actions:
                break
            g.e.command("press B 4 20")
        else:
            back_to_the_map(g)
            raise gba.ToolError("No Pokémon's menu offered FLY.")
        for _ in range(len(actions)):
            if struct.unpack("b", g.e.read(g.at["sMenu"] + 2, 1))[0] == actions.index(FLY_ACTION):  # sMenu.cursorPos
                break
            g.e.command("press DOWN 3 8")
        g.e.command("press A 4 20")
        opened = g.wait_for("CB2_FlyMap", 600)
        if opened:
            g.snap("screen:fly-map", "The town map to fly", show=True, settle=30)
        if not opened:
            return ["The town map didn't open. Work it with `keys`; B goes back." + g.poll(), g.e.screenshot(2)]
        g.e.command("wait 30")
        x, y, width, height = g.e.rom[g.at["gRegionMapEntries"] - gba.ROM_START + 8 * town:][:4]  # RegionMapLocation
        for _ in range(80):
            region = g.u32(g.at["sRegionMap"])
            section, = struct.unpack("<H", g.e.read(region, 2))
            if section == town:
                break
            cx, cy = struct.unpack("<HH", g.e.read(region + 0x54, 4))  # cursorPosX, cursorPosY: 1 and 2 past the map's x, y
            dx, dy = x + 1 - cx, y + 2 - cy
            g.e.command(f"press {'RIGHT' if dx > 0 else 'LEFT' if dx < 0 else 'DOWN' if dy > 0 else 'UP'} 2 14")
        else:
            back_to_the_map(g)
            raise gba.ToolError(f"The cursor didn't reach {to} on the town map.")
        g.e.command("press A 4 20")
        why, said = g.advance()
        return (f"You flew to {TOWNS[town].replace('_', ' ')}.\n" if g.map_folder().upper().startswith(TOWNS[town].replace("_", "")) else "") + report(g, why, said)

    @mcp.tool()
    def buy(name: str, item: str, quantity: int = 1):
        """Buy from the clerk of the Poké Mart you are in: walks to the counter, asks to BUY, picks the item and
        the number, pays, and leaves the counter. item "?" lists what this shop sells and the prices.
        item: a name as the list shows it ("POTION", "POKE_BALL", "TM05"). Money is in `state`."""
        g = game(name)
        if not ready(g):
            return report(g, *g.advance())
        a = area(g.map_folder())
        clerks = [n for n, o in enumerate(a.json.get("object_events", []), 1) if "MART_EMPLOYEE" in o["graphics_id"]
                  and "MartEmployee" not in o["script"]]  # (not Oldale's clerk in the street, who only hands out a Potion)
        # The second clerk in most Marts sells TMs and evolution stones; `buy` only ever spoke to the first (Dec 22).
        tms = [n for n in clerks if "TMClerk" in a.json["object_events"][n - 1]["script"]]
        want = re.sub("[^A-Z0-9]", "", re.sub(r"^(TM_?\d+)\b.*", r"\1", item.strip().upper()).replace("É", "E"))  # ("TM05 Mud Shot": the number)
        special = want in ("TM", "TMS") or want in TM_CLERK
        clerk = (tms if special and tms else [n for n in clerks if n not in tms] or clerks or [None])[0]
        at = next((o for o in g.objects() if o["local"] == clerk and o["here"]), None)
        if at is None:
            raise gba.ToolError('There is no shop clerk here. go(to="Mart") first.')
        walk_xy(g, at["x"], at["y"])
        g.e.command("press A 4 12")
        why, said = g.advance()
        if "Shop" not in why:
            return report(g, why, said)
        g.e.command("press A 4 20")  # BUY
        if not g.wait_for("Task_BuyMenu"):
            return ["The shop's list didn't open. Work it with `keys`." + g.poll(), g.e.screenshot(2)]
        mart = g.at["sMartInfo"]
        count = struct.unpack("<H", g.e.read(mart + 12, 2))[0]
        stock = struct.unpack(f"<{count}H", g.e.read(g.u32(mart + 8), 2 * count))
        info, size = g.at["gItemsInfo"] - gba.ROM_START, g.item_size
        prices = {i: struct.unpack_from("<I", g.e.rom, info + i * size)[0] for i in stock}
        row = next((n for n, i in enumerate(stock) if want and ITEM_NAMES.get(i, "").replace("_", "") == want), None)
        g.e.command("wait 40")  # the list fades in, and takes no buttons until it has
        g.snap(f"shop:{g.map_folder()}:{clerk}", f"The shop in {g.map_folder()}", show=not any(k.startswith("shop:") for k in g.seen))
        result = ""
        if row is None or quantity < 1 or prices[stock[row]] * quantity > g.money():
            result = ("" if item.strip().upper() in ("?", "TM", "TMS", "TM?") else f"Can't buy {quantity} {item}: " + ("not sold here.\n" if row is None else f"you have ¥{g.money()}.\n"))
            result += "This clerk sells: " + ", ".join(f"{item_text(i)} ¥{prices[i]}" for i in stock) + f". You have ¥{g.money()}."
            if tms and clerk not in tms:
                result += " A second clerk here sells TMs, evolution stones and other special items: item=\"TM\" lists those."
        else:
            before = sum(n for items in g.bag().values() for i, n in items if i == stock[row])
            # The cursor's own row says when it is there: the shop's page drops presses while it draws and just after it opens
            # (Dec 24: counted presses bought Ultra Balls for Hyper Potions in 8 runs).
            for _ in range(3 * len(stock) + 10):
                if (at_row := g.list_row()) == row:
                    break
                g.e.command(f"press {'DOWN' if at_row < row else 'UP'} 4 10")
            else:
                back_to_the_map(g)
                return f"The cursor didn't get to {item} in the shop's list; nothing was bought. Try again, or work the list with `keys`.\n" + report(g, *g.advance())
            for _ in range(4):
                g.e.command("press A 4 12")
                if not g.wait_for("Task_BuyMenu$|Task_BuyMenu ", 6):  # (a press that was lost leaves the list open)
                    break
            if g.wait_for("Task_BuyHowManyDialogueHandleInput"):
                for button, times in (("RIGHT", (quantity - 1) // 10), ("UP", (quantity - 1) % 10)):
                    for _ in range(times):
                        g.e.command(f"press {button} 3 7")
                g.e.command("press A 4 12")
            for _ in range(8):  # "That will be ¥…": Yes. "Here you are": A. Perhaps a free Premier Ball: A.
                if g.wait_for("Task_BuyMenu$|Task_BuyMenu ", 40):
                    break
                g.e.command("press A 4 12")
            got = sum(n for items in g.bag().values() for i, n in items if i == stock[row]) - before
            result = f"Bought {got} {ITEM_NAMES.get(stock[row])} for ¥{got * prices[stock[row]]}. You have ¥{g.money()} left."
        back_to_the_map(g)
        why, more = g.advance()
        return result + "\n" + report(g, why, [])

    @mcp.tool()
    def heal(name: str) -> str:
        """Go to the nearest Pokémon Center you can walk to, have the nurse heal your party, and save the game."""
        g = game(name)
        if re.fullmatch(r"EverGrandeCity_(\w+Room|Hall\d)", g.map_folder()):
            # Flying and Water (Dec 18) looked for a way out between two of the Elite Four and filed the shut doors as a bug.
            return ("Inside the League the doors behind you stay shut until you win or lose: there is no Pokémon Center between rooms. "
                    "Heal from the bag with `use_item` (Potions, Revives, Full Heals), then walk on with `go`. With nothing left to heal with, "
                    "walk on all the same: a loss puts you back at Ever Grande's Pokémon Center, healed, and the League starts over.\n" + report(g, *g.advance()))
        for place in ("Pokemon Center", "nurse"):
            if not g.map_folder().endswith("PokemonCenter_1F") or place == "nurse":
                was, g.healing = getattr(g, "healing", False), True
                try:
                    reply = go(name, place)
                finally:
                    g.healing = was
                # The nearest one can be behind people the story has not moved yet (Fortree's, past the lookouts on
                # Route 119: a run with three fainted Pokémon was ended as stuck there, Dec 17): try the ones visited, newest first.
                for known in reversed([m for m in g.status.get("maps", []) if m.endswith("PokemonCenter_1F")] if place == "Pokemon Center" else []):
                    if not free(g) or g.map_folder().endswith("PokemonCenter_1F"):
                        break
                    g.healing = True
                    try:
                        reply = go(name, known)
                    finally:
                        g.healing = was
                if not free(g) or not g.map_folder().endswith("PokemonCenter_1F"):
                    return reply
        g.e.command("press A 4 12")
        why, said = g.advance()
        if "YesNo" in why:
            g.e.command("press A 4 12")
            why, more = g.advance()
            said += more
        healed = any("restored" in t for t in said)
        if healed and why == "free":
            save(name)
            return "Healed at the Pokémon Center and saved. " + report(g, "free", [])
        return report(g, why, said)

    @mcp.tool()
    def save(name: str) -> str:
        """Save the game with START > SAVE, answering Yes. Do it at every Pokémon Center."""
        g = game(name)
        if not ready(g):
            return report(g, *g.advance())
        if not start_menu(g, 5):
            return report(g, *g.advance())
        said = []
        for _ in range(12):
            why, more = g.advance()
            said += more
            if not why.startswith("menu"):
                break
            g.e.command("press A 4 30")  # Yes: save; Yes: over the old save. (The menu closes itself when the save is written.)
        return report(g, why, said)

    @mcp.tool()
    def type_chart(name: str, attack: str, defender: str) -> str:
        """How a move type does against a Pokémon's types, from the game's own table.
        attack: a type, e.g. "FIRE". defender: one or two types, e.g. "WATER" or "GRASS/STEEL"."""
        g = game(name)
        ids = {n: i for i, n in gba.TYPE_NAMES.items()}
        try:
            a, d = ids[attack.strip().upper()], [ids[t.strip().upper()] for t in defender.split("/")]
        except KeyError as error:
            raise gba.ToolError(f"No type {error}.")
        table, result = g.at["gTypeEffectivenessTable"] - gba.ROM_START, 1.0
        for t in d:
            result *= struct.unpack_from("<I", g.e.rom, table + 4 * (a * g.type_count + t))[0] / 4096  # uq4_12_t: 4096 is x1
        return f"{attack.upper()} against {defender.upper()}: x{result:g}"

    @mcp.tool()
    def todo(name: str, everywhere: bool = False) -> str:
        """Trainers you have not beaten yet. By default those on this map, with where they stand; with
        everywhere=True, a count for every map that still has some. A full run beats them all."""
        g = game(name)
        if not everywhere:
            a = area(g.map_folder())
            left = [f"  ({o['x']}, {o['y']}) {a.trainers[o['script']]}" for o in a.json["object_events"]
                    if o["script"] in a.trainers and not g.beaten(a.trainers[o["script"]])]
            return (f"Not beaten on {a.folder}:\n" + "\n".join(left) if left else f"Every trainer on {a.folder} is beaten.") + g.poll()
        lines = []
        for folder in journey():
            a = area(folder)
            trainers = {a.trainers[o["script"]] for o in a.json["object_events"] if o["script"] in a.trainers}
            left = [t for t in trainers if not g.beaten(t)]
            if left:
                lines.append(f"  {folder}: {len(left)} of {len(trainers)}")
        return ("Maps with trainers not beaten:\n" + "\n".join(lines) if lines else "Every trainer is beaten.") + g.poll()

    def open_run(name: str) -> None:
        """A playthrough session's emulator starts itself at the first tool call, where the run left off (its last
        snapshot, or CONTINUE from the title). A new run is begun here too, the same way every time: the type
        (PLAY_TYPE_INDEX, its row in the type menu) and the starter (PLAY_STARTER: 0 left, 1 middle, 2 right) are
        picked, the first battle is fought and Prof. Birch's talk read, up to standing in his lab."""
        fresh = not (gba.RUNS / name / "game.gba").exists()
        gba.start(name, save=str(Path(__file__).resolve().parent / "saves/route101-bag.sav") if fresh else None, resume=not fresh)
        g = game(name)
        def until(test, command: str, limit: int) -> None:
            for _ in range(limit):
                if test():
                    return
                g.e.command(command)
        if g.screen() not in ("CB2_Overworld", "BattleMainCB2") and not g.in_battle():  # the title screen: CONTINUE
            until(lambda: g.screen() == "CB2_MainMenu", "press START 4 30", 100)
            until(lambda: g.screen() == "CB2_Overworld", "press A 4 30", 100)
            g.e.command("wait 60")
        if not fresh:
            return
        g.e.command("press A 2 60")  # Prof. Birch's bag: "help me", then the type menu
        g.e.command("press A 2 60")
        for _ in range(int(os.environ.get("PLAY_TYPE_INDEX", "0"))):
            g.e.command("press DOWN 4 8")
        g.e.command("press A 4 8")
        until(lambda: g.screen() == "CB2_StarterChoose", "wait 10", 600)
        g.e.command("wait 60")
        starter = int(os.environ.get("PLAY_STARTER", "1"))
        if starter != 1:
            g.e.command(f"press {'LEFT' if starter == 0 else 'RIGHT'} 4 30")
        until(lambda: g.screen() == "BattleMainCB2", "press A 2 30", 200)
        calm, asked = 0, False
        for _ in range(60):  # the first battle, the nickname question (No), Prof. Birch's talk in the lab
            why, said = g.advance()
            if why == "free" and "Lab" in g.map_folder():
                calm += 1  # twice, a moment apart: his script takes a few frames to begin
                if calm == 2:
                    break
                g.e.command("wait 90")
                continue
            calm = 0
            if g.in_battle() and "HandleInputChooseAction" in why:
                auto_battle(name, g)
            elif "YesNo" in why:  # the nickname: No. Then "will you go and meet my kid?": Yes (No asks again)
                g.e.command("press A 4 20" if asked else "press B 4 20")
                asked = True
            elif why != "busy":
                g.e.command("press A 4 20")
        # The game's clock runs on from the opening save's (the first cloud runs saw nothing but night): the three starters of
        # a type begin in the morning, the afternoon and the evening. Local time = the console's clock - this offset.
        offset = g.save2() + 0x98  # localTimeOffset in struct SaveBlock2
        days, hours = struct.unpack("<hb", g.e.read(offset, 3))
        hours -= ((9, 15, 18)[starter] - g.e.read(g.at["gLocalTime"] + 2, 1)[0]) % 24
        g.e.write(offset, struct.pack("<hb", days - (hours < 0), hours % 24))
        g.poll()
        g.jot(f"(auto) The run began: type {g.status.get('type', '?')}, starter {g.brief(g.party())}. In Prof. Birch's lab in Littleroot.")
    gba.open_run = open_run

    @mcp.tool()
    def note(name: str, text: str) -> str:
        """Write in the run's journal: what you just did, your plan, what to remember. A later session
        (after a crash, or when your memory is full) starts from these notes, so write one at every
        milestone: a new town, a badge, a catch, a change of team, a loss and what you will change.
        Also keeps a copy of the in-game save, if you have saved."""
        g = game(name)
        g.poll()
        g.jot(text)
        save = g.e.folder / "game.sav"
        if save.exists():
            shutil.copy(save, g.e.folder / "game.sav.note")
        return "Noted." + g.poll()

    @mcp.tool()
    def notes(name: str, last: int = 40) -> str:
        """Read the run's journal (the last `last` notes). Do this first when you resume a run."""
        journal = gba.get(name).folder / "journal.md"
        return "\n".join(journal.read_text().splitlines()[-last:]) if journal.exists() else "The journal is empty."
