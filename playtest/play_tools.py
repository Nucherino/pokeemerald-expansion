"""Tools for agents that play the whole game the way a player does (the playthrough runs, T4).

mcp_server.py's first tools are a gamepad and a camera: press, wait, screenshot. A full game played
with only those takes hundreds of thousands of calls. The tools here raise the level without
giving the agent anything a player doesn't have:
  - what is on screen arrives as text (state, look, the dialogue that was shown);
  - a walk is one call (walk_to finds the route, harness.lua's `path` walks it);
  - the waiting is done here (advance presses A through text and stops at every real decision).
Everything still goes through the buttons. Nothing here writes the game's memory.

It also keeps the books for each run, in playtest/runs/NAME/:
  battles.csv   one row per battle: who, the party, the result, the game's own play time
  status.json   badges, play time, whether the run is done or stuck (playthrough.py reads it)
  journal.md    the agent's notes, so a new session can pick up after a crash

HOW IT READS THE GAME
  Addresses come from the build (game.map and game.syms, copied into the run's folder), and the
  layout of the game's structs from gMonotypeHarnessInfo (src/monotype.c), a table the compiler
  fills in. So a change to a struct can't silently shift what is read here.
"""

import csv
import json
import os
import re
import shutil
import struct
from collections import deque
from functools import lru_cache
from pathlib import Path

REPO = Path(__file__).resolve().parent.parent
gba = None  # mcp_server, set by register(): importing it here would load a second copy of it


def source(path: str) -> str:
    return (REPO / path).read_text()


def numbered(path: str, pattern: str) -> dict[int, str]:
    names: dict[int, str] = {}
    for name, number in re.findall(pattern, source(path), re.M):
        names.setdefault(int(number), name)
    return names


MOVE_NAMES = numbered("include/constants/moves.h", r"^\s+MOVE_(\w+) = (\d+),")
ITEM_NAMES = numbered("include/constants/items.h", r"^\s+ITEM_(\w+) = (\d+),")
TRAINER_NAMES = numbered("include/constants/opponents.h", r"^#define TRAINER_(\w+)\s+(\d+)")
TRAINER_IDS = {name: number for number, name in TRAINER_NAMES.items()}
BEHAVIOURS = re.findall(r"^\s+(MB_\w+),", source("include/constants/metatile_behaviors.h"), re.M)  # in enum order
_groups = json.loads(source("data/maps/map_groups.json"))
MAP_FOLDERS = [_groups[group] for group in _groups["group_order"]]  # [group][number] -> folder in data/maps/
MAP_IDS = {json.loads(p.read_text())["id"]: p.parent.name for p in (REPO / "data/maps").glob("*/map.json")}
LAYOUTS = {l["id"]: l for l in json.loads(source("data/layouts/layouts.json"))["layouts"] if "id" in l}
CHARS: dict[int, str] = {0xFE: "\n", 0xFA: "\n", 0xFB: "\n"}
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
STUCK_LOSSES, STUCK_SECONDS = 5, 2 * 3600  # the stuck rule: losses to one trainer, play time without progress
UNTIL_BADGES = int(os.environ.get("PLAY_UNTIL_BADGES", "9"))  # a trial run ends at this many badges (playthrough.py --until)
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
    return " ".join("".join(out).split())


# ---------------------------------------------------------------------------
# Maps: what can be walked on
# ---------------------------------------------------------------------------

class Area:
    """One map's tiles, and the people, doors and signs its map.json puts on it."""

    def __init__(self, folder: str):
        self.folder = folder
        self.json = json.loads(source(f"data/maps/{folder}/map.json"))
        layout = LAYOUTS[self.json["layout"]]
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
        return 16 <= BEHAVIOURS.index(self.tile(x, y)[2]) <= 21 if self.tile(x, y)[2] in BEHAVIOURS else False

    def step(self, x: int, y: int, elevation: int, letter: str, surfing: bool, taken: set) -> tuple[int, int, int] | None:
        """Where one step in a direction ends (a ledge carries you two tiles), or None if the game won't allow it."""
        dx, dy, compass = STEPS[letter]
        nx, ny = x + dx, y + dy
        if not self.inside(nx, ny) or (nx, ny) in taken:
            return None
        here, (collision, tile_elevation, behaviour) = self.tile(x, y)[2], self.tile(nx, ny)
        if here == f"MB_IMPASSABLE_{compass}" or behaviour == f"MB_IMPASSABLE_{OPPOSITE[compass]}":
            return None
        if behaviour.startswith("MB_JUMP_"):
            lx, ly = nx + dx, ny + dy
            if behaviour != f"MB_JUMP_{compass}" or not self.inside(lx, ly) or self.tile(lx, ly)[0] or (lx, ly) in taken:
                return None
            return lx, ly, elevation
        if collision or self.water(nx, ny) != surfing and not (surfing and not self.water(nx, ny)):
            return None  # a wall; or water on foot (from the water, stepping onto land is fine)
        if tile_elevation not in (0, 15) and elevation not in (0, tile_elevation):
            return None  # another level: under a bridge, beside a raised path
        return nx, ny, tile_elevation if tile_elevation not in (0, 15) else elevation

    def route(self, start: tuple[int, int], elevation: int, target: tuple[int, int], surfing: bool, taken: set, avoid: set):
        """The steps to target, or to a tile next to it (or across a counter from it) and the way to face.
        None if there is none. `avoid` holds steps the game refused on an earlier try."""
        def goal(x: int, y: int) -> str | None:
            if (x, y) == target:
                return ""
            for letter, (dx, dy, _) in STEPS.items():
                if (x + dx, y + dy) == target and (target in taken or not self.inside(*target) or self.tile(*target)[0] or self.water(*target) != surfing):
                    return letter
                if (x + 2 * dx, y + 2 * dy) == target and self.inside(x + dx, y + dy) and self.tile(x + dx, y + dy)[2] == "MB_COUNTER":
                    return letter
            return None

        first = (*start, elevation)
        came = {first: None}
        queue = deque([first])
        while queue:
            here = queue.popleft()
            face = goal(here[0], here[1])
            if face is not None:
                steps = ""
                while came[here]:
                    here, letter = came[here]
                    steps = letter + steps
                return steps, face
            for letter in STEPS:
                if (here[0], here[1], letter) in avoid:
                    continue
                there = self.step(*here, letter, surfing, taken)
                if there and there not in came:
                    came[there] = (here, letter)
                    queue.append(there)
        return None


@lru_cache(maxsize=None)
def area(folder: str) -> Area:
    return Area(folder)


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
        info = struct.unpack_from("<36H", emulator.rom, self.at["gMonotypeHarnessInfo"] - gba.ROM_START)
        (self.vars_at, self.flags_at, self.badge_flag, self.object_size, self.coords_at, self.battle_mon_size, _, _, _,
         self.money_at, self.bag_at, *pockets) = info[:16]
        self.pockets = dict(zip(("Items", "Key Items", "Poké Balls", "TMs", "Berries"), pockets))
        (self.key_at, self.time_at, self.printer_state, self.printer_next, self.native_at, self.opponent_at, self.trainer_flags,
         self.task_size, self.move_size, self.bm_moves, self.bm_types, self.bm_pp, self.bm_hp, self.bm_level, self.bm_max_hp,
         self.bm_status, self.main_state, self.clear_flag, self.type_count, self.level_up_at) = info[16:]
        self.battle: dict | None = None  # the battle being fought, for battles.csv
        # The last text seen in the field and in battle, so each box is reported once.
        self.said = {name: self.e.read(self.at[name], 400).split(b"\xff")[0] for name in ("gStringVar4", "gDisplayedStringBattle")}
        status = emulator.folder / "status.json"
        self.status = json.loads(status.read_text()) if status.exists() else {
            "state": "playing", "badges": 0, "trainers": 0, "maps": [], "playtime": 0, "progress_at": 0, "losses": {}, "battles": 0}

    # -- memory --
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
        data, out = self.e.read(self.at["gObjectEvents"], 16 * self.object_size), []
        for i in range(16):
            o = data[i * self.object_size:(i + 1) * self.object_size]
            if o[0] & 1:
                x, y = struct.unpack_from("<hh", o, self.coords_at)
                out.append({"index": i, "local": o[8], "x": x - 7, "y": y - 7, "elevation": o[0x0B] & 15, "facing": o[0x18] & 15})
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
        return {"species": species, "name": gba.SPECIES_NAMES.get(species, f"species {species}"), "egg": bool(slot[19] & 4),
                "level": slot[84], "hp": hp, "max_hp": max_hp, "status": struct.unpack_from("<I", slot, 80)[0],
                "item": struct.unpack_from("<I", growth)[0] >> 16 & 0x3FF,
                "moves": [(m, attacks[8 + i] & 0x7F) for i, m in enumerate(moves) if m]}

    def party(self, enemy: bool = False) -> list[dict]:
        data = self.e.read(self.at["gParties"] + (600 if enemy else 0), 600)
        return [m for m in (self.mon(data[i * 100:(i + 1) * 100]) for i in range(6)) if m]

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

    def controller(self, battler: int) -> str:
        return self.functions.get(self.u32(self.at["gBattlerControllerFuncs"] + 4 * battler) & ~1, "?")

    def battle_text(self) -> str:
        """The battle as the screen shows it: your Pokémon in full, the foe's name, level, types and HP bar."""
        count = self.u8(self.at["gBattlersCount"])
        lines = []
        for index in range(count):
            b = self.battler(index)
            if not b["hp"] and index % 2:
                continue
            if index % 2:  # the foe: a player sees a bar, not a number
                lines.append(f"  Foe: {b['name']} Lv{b['level']} [{'/'.join(b['types'])}] HP about {max(1, round(100 * b['hp'] / max(1, b['max_hp'])))}%{self.status_text(b['status'])}")
            else:
                lines.append(f"  Yours: {b['name']} Lv{b['level']} [{'/'.join(b['types'])}] HP {b['hp']}/{b['max_hp']}{self.status_text(b['status'])}" +
                             "".join(f"\n      {i}. {self.move_text(m, pp)}" for i, (m, pp) in enumerate(b["moves"], 1)))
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
        name = "gDisplayedStringBattle" if self.in_battle() else "gStringVar4"
        raw = self.e.read(self.at[name], 400).split(b"\xff")[0]
        if raw and raw != self.said[name]:
            self.said[name] = raw
            return decode(raw + b"\xff") or None
        return None

    def tasks(self) -> list[str]:
        data = self.e.read(self.at["gTasks"], 16 * self.task_size)
        return [self.functions.get(struct.unpack_from("<I", data, i * self.task_size)[0] & ~1, "?")
                for i in range(16) if data[i * self.task_size + 4]]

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
        said, idle, free = [], 0, 0
        for _ in range(limit // 8):
            text = self.new_text()
            if text and said and text.startswith(said[-1]):
                said[-1] = text  # the same box, caught half printed the first time
            elif text:
                said.append(text)
            battle, screen = self.in_battle(), self.screen()
            active, waiting = self.printers()
            if battle and screen == "BattleMainCB2":
                controls = [self.controller(b) for b in range(self.u8(self.at["gBattlersCount"]))]
                ask = next((c for c in controls[::2] if "Input" in c), None)
                if ask:
                    return f"battle: {ask}", said
                quiet = all(c in ("PlayerBufferRunCommand", "OpponentBufferRunCommand", "BattleControllerDummy", "?") or "BufferRunCommand" in c
                            for c in controls) and not self.u8(self.at["gAnimScriptActive"])
                if self.u8(self.at["gBattleScripting"] + self.level_up_at):
                    waiting = True  # the level-up box: any button
            elif not battle and screen == "CB2_Overworld" and not self.locked() and not active:
                free += 1
                if free >= 3:  # three looks in a row: a trainer who spotted you has had time to start their script
                    return "free", said
                self.e.command("wait 8")
                continue
            else:
                quiet = True
            free = 0
            if waiting or (not battle and self.script_waits_for_button()):
                self.e.command("press A 2 6")
                idle = 0
                continue
            if not battle and not active:
                menu = [t for t in self.tasks() if MENU_TASK.search(t) and "Dummy" not in t]
                if menu and idle >= 16:
                    return f"menu: {', '.join(menu)}", said
            self.e.command("wait 8")
            idle = idle + 8 if quiet and not active else 0
            if idle >= 120 and screen not in ("CB2_Overworld", "BattleMainCB2"):
                return f"screen: {screen}", said
            if idle >= (150 if battle else 300):
                return "waiting", said
        return "busy", said

    # -- the books --
    def poll(self) -> str:
        """Called after every tool: notes battles that began or ended and progress made, and applies the stuck rule.
        Returns a notice for the agent when the run is over, else ""."""
        try:
            playtime, badges, trainers, folder = self.playtime(), self.badges(), self.trainers_beaten(), self.map_folder()
        except Exception:
            return ""  # the title screen: no save data yet
        s = self.status
        if self.in_battle() and self.battle is None:
            flags = self.u32(self.at["gBattleTypeFlags"])
            trainer = struct.unpack("<H", self.e.read(self.at["gTrainerBattleParameter"] + self.opponent_at, 2))[0] if flags & 8 else 0
            # 0x200 is BATTLE_TYPE_CATCH_TUTORIAL: Wally's catching lesson is not the player's battle.
            self.battle = {"start": playtime, "map": folder, "kind": "tutorial" if flags & 0x200 else "trainer" if flags & 8 else "wild",
                           "opponent": TRAINER_NAMES.get(trainer, str(trainer)) if flags & 8 else "", "badges": badges,
                           "party": self.brief(self.party()), "foe": self.brief(self.party(enemy=True))}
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
            self.battle = None
        if badges > s["badges"] or trainers > s["trainers"] or (folder not in s["maps"] and not folder.startswith("map ")):
            s["progress_at"] = playtime
        if folder not in s["maps"] and not folder.startswith("map "):
            s["maps"].append(folder)
        s.update(badges=max(badges, s["badges"]), trainers=max(trainers, s["trainers"]), playtime=playtime)
        if s["state"] == "playing":
            worst = max(s["losses"].items(), key=lambda kv: kv[1], default=("", 0))
            if self.flag(self.clear_flag) or badges >= UNTIL_BADGES:
                s["state"] = "done"
            elif worst[1] >= STUCK_LOSSES:
                s["state"], s["why"] = "stuck", f"lost {worst[1]} times to {worst[0]}"
            elif playtime - s["progress_at"] >= STUCK_SECONDS:
                s["state"], s["why"] = "stuck", "two hours of play without a new badge, trainer or place"
        temporary = self.e.folder / "status.json.tmp"
        temporary.write_text(json.dumps(s))
        temporary.replace(self.e.folder / "status.json")  # replace is atomic: a crash can't leave half a file
        if s["state"] == "done":
            return "\n\nRUN OVER: the run has reached its goal. Write a last note with `note`, call `stop`, and end with your summary."
        if s["state"] == "stuck":
            return f"\n\nRUN OVER: this run is recorded as stuck ({s['why']}). Write a last note with `note`, call `stop`, and end with your summary."
        return ""


games: dict[str, Game] = {}


def game(name: str) -> Game:
    emulator = gba.get(name)
    if name not in games or games[name].e is not emulator:
        games[name] = Game(emulator)
    return games[name]


def poll(emulator) -> str:
    """For mcp_server's own tools (press, wait): keep the books after them too."""
    if not (emulator.folder / "game.syms").exists():
        return ""
    return game(emulator.name).poll()


def clock(seconds: int) -> str:
    return f"{seconds // 3600}:{seconds % 3600 // 60:02d}"


def report(g: Game, why: str, said: list[str]) -> str:
    """What every action tool returns: the text that went by, why the game stopped, and what it waits for."""
    lines = [f'"{text}"' for text in said[-12:]]
    if why.startswith("battle"):
        lines.append(f"Battle, your turn ({why.split(': ')[1]}). Choose with `battle`.\n{g.battle_text()}")
    elif why == "free":
        me = g.player()
        lines.append(f"You can move. {g.map_folder()} ({me['x']}, {me['y']}).")
    elif why.startswith("menu"):
        lines.append(f"A menu or choice is open ({why.split(': ')[1]}). Use `keys` (it returns a picture) to answer it.")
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

    @mcp.tool()
    def state(name: str) -> str:
        """Everything a player knows without leaving the screen they are on: where you are, badges, money,
        play time, your party with moves and PP, and your bag. In a battle, the battle too."""
        g = game(name)
        lines = [f"Screen: {g.screen()}" + (" (battle)" if g.in_battle() else "")]
        try:
            me = g.player()
            lines.append(f"Place: {g.map_folder()} ({me['x']}, {me['y']})" + (", surfing" if me["surfing"] else ""))
        except gba.ToolError:
            pass
        money = g.u32(g.save1() + g.money_at) ^ g.u32(g.save2() + g.key_at)
        lines.append(f"Badges: {g.badges()}   Money: ¥{money}   Play time: {clock(g.playtime())}   Trainers beaten: {g.trainers_beaten()}")
        if g.in_battle():
            lines.append("Battle:\n" + g.battle_text())
        lines.append("Party:")
        lines += [f"  {i}. {g.mon_text(m)}" for i, m in enumerate(g.party(), 1)] or ["  (empty)"]
        bag, key, at = g.e.read(g.save1() + g.bag_at, 4 * sum(g.pockets.values())), g.u32(g.save2() + g.key_at) & 0xFFFF, 0
        for pocket, size in g.pockets.items():
            items = [(item, count ^ key) for item, count in struct.iter_unpack("<HH", bag[at:at + 4 * size]) if item]
            at += 4 * size
            if items:
                lines.append(f"{pocket}: " + ", ".join(f"{ITEM_NAMES.get(i, i)} x{n}" for i, n in items))
        return "\n".join(lines) + g.poll()

    @mcp.tool()
    def look(name: str, radius: int = 12) -> str:
        """The map around you as text: a grid of tiles, then the people, doors, signs and exits with their
        coordinates. Use the coordinates with walk_to. Costs far less than a screenshot.
        Grid: @ you, . floor, # wall, " tall grass, ~ water, v ^ < > ledges (one way), D door or stairs,
        a letter for each person or thing (listed below the grid). radius: tiles shown each way (max 20)."""
        g = game(name)
        me, a = g.player(), area(g.map_folder())
        radius = max(4, min(radius, 20))
        live = [o for o in g.objects() if o["index"] != me["index"]]
        entries = a.json["object_events"]
        letters, legend = {}, []
        for n, o in enumerate(live):
            letter = "abcdefghijklmnopqrstuwxyz"[n % 25]
            letters[(o["x"], o["y"])] = letter
            entry = entries[o["local"] - 1] if 1 <= o["local"] <= len(entries) else None
            if entry is None:
                what = ("your Pokémon, following you (you can walk through it)" if o["local"] >= 0xFE else
                        "a wild Pokémon: walk into it to battle it (walk_to its tile, then `steps` toward it)" if 249 <= o["local"] <= 252 else "someone")
            else:
                what = entry["graphics_id"].removeprefix("OBJ_EVENT_GFX_").replace("_", " ").lower()
                trainer = a.trainers.get(entry["script"])
                if trainer:
                    beaten = g.flag(g.trainer_flags + TRAINER_IDS.get(trainer, 0))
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
                    ledge = {"MB_JUMP_SOUTH": "v", "MB_JUMP_NORTH": "^", "MB_JUMP_WEST": "<", "MB_JUMP_EAST": ">"}.get(behaviour)
                    row += ledge or ("~" if a.water(x, y) else "#" if collision else "s" if (x, y) in signs else
                                     '"' if behaviour in ("MB_TALL_GRASS", "MB_LONG_GRASS") else ".")
            rows.append(row)
        out = [f"{a.folder}, {a.width}x{a.height} tiles. You are at ({me['x']}, {me['y']}); the grid's top-left is ({me['x'] - radius}, {me['y'] - radius}). x grows right, y grows down."]
        out += rows
        if legend:
            out += ["People and things:"] + legend
        if warps:
            out += ["Doors, stairs and cave mouths:"] + [f"  ({x}, {y}) to {MAP_IDS.get(w['dest_map'], w['dest_map'])}" for (x, y), w in sorted(warps.items())]
        if signs:
            out += ["Signs: " + ", ".join(f"({x}, {y})" for x, y in sorted(signs))]
        for c in a.json.get("connections") or []:
            edge = {"up": "y = 0, then step up", "down": f"y = {a.height - 1}, then step down", "left": "x = 0, then step left", "right": f"x = {a.width - 1}, then step right"}[c["direction"]]
            out.append(f"Exit {c['direction']}: {MAP_IDS.get(c['map'], c['map'])} (walk to the edge at {edge})")
        return "\n".join(out) + g.poll()

    def walk(g: Game, steps: str) -> tuple[int, str]:
        """Send steps to harness.lua's `path`. Stops for a battle, a script taking the controls, or a new map."""
        me = g.player()
        coords = g.at["gObjectEvents"] + me["index"] * g.object_size + g.coords_at
        group, number = g.e.read(g.save1() + 4, 2)
        save = g.at["gSaveBlock1Ptr"]
        reply = g.e.command(f"path {coords:x} B{steps} {g.at['gMain'] + g.main_state + 1:x}:02:02 !{g.at['sLockFieldControls']:x}:ff:00 "
                            f"!*{save:x}+4:ff:{group:x} !*{save:x}+5:ff:{number:x}").split()
        return int(reply[1]), " ".join(reply[2:4]) if reply[2] == "stop" else reply[2]

    @mcp.tool()
    def walk_to(name: str, x: int, y: int) -> str:
        """Walk (running, if you have the shoes) to a tile on this map, by the shortest way the map allows.
        If the tile is a person, a sign or a counter, you stop next to it, facing it: then call `interact`.
        To use a door, walk to its tile. To leave by an edge of the map, walk to the edge and take the last
        step with `steps`. The walk stops early when something happens (a wild Pokémon, a trainer who
        sees you, a cutscene); the reply says what, and what the game now waits for."""
        g = game(name)
        if g.in_battle() or g.locked() or g.screen() != "CB2_Overworld":
            return report(g, *g.advance())
        a, avoid, why = area(g.map_folder()), set(), "done"
        for _ in range(12):
            me = g.player()
            if (me["x"], me["y"]) == (x, y):
                # An exit mat (the way out of most buildings) only works when you push against the wall behind it.
                arrow = re.fullmatch(r"MB_(?:WATER_)?(NORTH|SOUTH|EAST|WEST)_ARROW_WARP", a.tile(x, y)[2])
                if arrow:
                    walk(g, {"NORTH": "U", "SOUTH": "D", "EAST": "R", "WEST": "L"}[arrow.group(1)])
                break
            taken = {(o["x"], o["y"]) for o in g.objects() if o["index"] != me["index"] and o["local"] < 0xFE}
            found = a.route((me["x"], me["y"]), me["elevation"], (x, y), me["surfing"], taken, avoid)
            if found is None:
                return f"No way to ({x}, {y}) from ({me['x']}, {me['y']}) on foot. Something is in the way (water, a ledge, a tree to cut, another level). Use `look`." + g.poll()
            steps, face = found
            if not steps:
                if face:
                    g.e.command(f"press {BUTTON[face]} 2 10")
                break
            done, why = walk(g, steps)
            if why == "blocked":
                at = g.player()
                avoid.add((at["x"], at["y"], steps[done]))  # the game refused this step: plan around it
            elif why != "done":
                break
        return report(g, *g.advance())

    @mcp.tool()
    def steps(name: str, path: str) -> str:
        """Walk exact steps, one letter per tile: U D L R (e.g. "UUR"). For what walk_to can't plan: the
        last step off the edge of a map, through a door that needs a push, on water, along a puzzle.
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
        if not g.in_battle() and g.screen() == "CB2_Overworld" and not g.locked():
            g.e.command("press A 4 12")
        return report(g, *g.advance())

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

    @mcp.tool()
    def battle(name: str, action: str) -> str:
        """Your choice in a battle, made on the battle menu like a player's:
          "fight 1" to "fight 4"   use that move (the numbers are those `state` and the battle report show)
          "run"                    try to flee (wild battles)
          "bag" or "pokemon"       open that menu; then work it with `keys`, which returns a picture
        After the choice the turn plays out, and the reply tells what happened and what is asked next.
        In a double battle a move may then ask for a target: pick it with `keys`."""
        g = game(name)
        words = action.lower().split()
        if not g.in_battle():
            raise gba.ToolError("No battle is going on.")
        why, said = g.advance()
        if "HandleInputChooseAction" not in why:
            return report(g, why, said)  # the game wants something else first
        battler = next(b for b in range(0, g.u8(g.at["gBattlersCount"]), 2) if "Input" in g.controller(b))
        box = {"fight": 0, "bag": 1, "pokemon": 2, "run": 3}.get(words[0] if words else "")
        if box is None:
            raise gba.ToolError('action is "fight N", "run", "bag" or "pokemon".')
        if box == 0:
            moves = g.battler(battler)["moves"]
            if len(words) != 2 or not words[1].isdigit() or not 1 <= int(words[1]) <= len(moves):
                raise gba.ToolError(f"Give the move's number, 1 to {len(moves)}.")
            if not moves[int(words[1]) - 1][1] and any(pp for _, pp in moves):
                raise gba.ToolError("That move has no PP left.")
        move_cursor(g, g.at["gActionSelectionCursor"] + battler, box)
        g.e.command("press A 3 20")
        if box == 0:
            for _ in range(20):
                if "ChooseMove" in g.controller(battler):
                    break
                g.e.command("wait 4")
            move_cursor(g, g.at["gMoveSelectionCursor"] + battler, int(words[1]) - 1)
            g.e.command("press A 3 20")
        elif box in (1, 2):
            g.e.command("wait 60")
            return [f"The {words[0]} menu is open. Work it with `keys`; B goes back." + g.poll(), g.e.screenshot(2)]
        return report(g, *said_after(g, said))

    def said_after(g: Game, before: list[str]) -> tuple[str, list[str]]:
        why, said = g.advance()
        return why, before + said

    @mcp.tool()
    def keys(name: str, sequence: str, look: bool = True):
        """Press a row of buttons, one after the other, and get a picture of the result: for menus.
        sequence: buttons separated by spaces, e.g. "START DOWN DOWN A". "DOWN*3" repeats a button.
        Buttons: A B START SELECT UP DOWN LEFT RIGHT L R. At most 40 presses.
        Then, if text or a battle follows, call `advance`."""
        g = game(name)
        presses = []
        for token in sequence.upper().split():
            button, _, times = token.partition("*")
            presses += [button] * (int(times) if times.isdigit() else 1)
        if not presses or len(presses) > 40:
            raise gba.ToolError("Give 1 to 40 presses.")
        for button in presses:
            g.e.command(f"press {button} 4 14")
        g.e.command("wait 20")
        note = f"Pressed {len(presses)}. Screen: {g.screen()}." + g.poll()
        return [note, g.e.screenshot(2)] if look else note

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
                    if o["script"] in a.trainers and not g.flag(g.trainer_flags + TRAINER_IDS.get(a.trainers[o["script"]], 0))]
            return (f"Not beaten on {a.folder}:\n" + "\n".join(left) if left else f"Every trainer on {a.folder} is beaten.") + g.poll()
        lines = []
        for folder in sorted(MAP_IDS.values()):
            if re.search(r"_Frlg$|BattleFrontier|TrainerHill|BattleTent|Contest|SecretBase|UnionRoom|BattleColosseum", folder):
                continue  # not part of the journey to the Hall of Fame
            a = area(folder)
            trainers = {a.trainers[o["script"]] for o in a.json["object_events"] if o["script"] in a.trainers}
            left = [t for t in trainers if not g.flag(g.trainer_flags + TRAINER_IDS.get(t, 0))]
            if left:
                lines.append(f"  {folder}: {len(left)} of {len(trainers)}")
        return ("Maps with trainers not beaten:\n" + "\n".join(lines) if lines else "Every trainer is beaten.") + g.poll()

    @mcp.tool()
    def note(name: str, text: str) -> str:
        """Write in the run's journal: what you just did, your plan, what to remember. A later session
        (after a crash, or when your memory is full) starts from these notes, so write one at every
        milestone: a new town, a badge, a catch, a change of team, a loss and what you will change.
        Also keeps a copy of the in-game save, if you have saved."""
        g = game(name)
        g.poll()
        with open(g.e.folder / "journal.md", "a") as journal:
            journal.write(f"- [{clock(g.status['playtime'])}, {g.status['badges']} badges, {g.map_folder()}] {' '.join(text.split())}\n")
        save = g.e.folder / "game.sav"
        if save.exists():
            shutil.copy(save, g.e.folder / "game.sav.note")
        return "Noted." + g.poll()

    @mcp.tool()
    def notes(name: str, last: int = 40) -> str:
        """Read the run's journal (the last `last` notes). Do this first when you resume a run."""
        journal = gba.get(name).folder / "journal.md"
        return "\n".join(journal.read_text().splitlines()[-last:]) if journal.exists() else "The journal is empty."
