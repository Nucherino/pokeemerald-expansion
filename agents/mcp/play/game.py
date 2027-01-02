"""One emulator's game, read from its memory (Game): the addresses, the structs' layout, the map, the player and the
people, money, bag and flags. Its other methods are in pokemon.py, screen.py and books.py. game(name) is the one Game
of a running emulator. Nothing here presses a button.
Needs common, maps and those three."""

import ast
import csv
import json
import re
import struct
from pathlib import Path

from .common import FIELD_BADGE, FLAG_IDS, ITEM_IDS, MAP_FOLDERS, TRAINER_IDS, TRAINER_NAMES, badge_flags
from .maps import DYNAMIC, GYM_DOORS, LOCKED, SHUT, SKY_CRACKED, STORM_NOW, area, storm
from .pokemon import ReadsPokemon
from .screen import TEXT_BYTES, ReadsScreen
from .books import KeepsBooks

gba = None  # mcp_server, set by play_tools.register()

# The longest one read of the saved game waits for the game to have it in one piece (10 s of game time; a new map takes a few frames).
SAVE_WAIT_FRAMES = 600


class Game(ReadsPokemon, ReadsScreen, KeepsBooks):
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
        (self.vars_at, self.flags_at, _, self.object_size, self.coords_at, self.battle_mon_size, _, self.boxes_at, self.box_mon_size,
         self.money_at, self.bag_at, *pockets) = info[:16]
        self.pockets = dict(zip(("Items", "Key Items", "Poké Balls", "TMs", "Berries"), pockets))
        self.badge_flags = badge_flags(emulator.rom, self.at["gBadgeFlags"] - gba.ROM_START)
        (self.key_at, self.time_at, self.printer_state, self.printer_next, self.native_at, self.opponent_at, self.trainer_flags,
         self.task_size, self.move_size, self.bm_moves, self.bm_types, self.bm_pp, self.bm_hp, self.bm_level, self.bm_max_hp,
         self.bm_status, self.main_state, self.clear_flag, self.type_count, self.level_up_at) = info[16:]
        # gItemsInfo's entry size: the room up to the next symbol, shared among the items (the table above has no entry for it).
        after = min(a for a in self.at.values() if a > self.at["gItemsInfo"])
        self.item_size = (after - self.at["gItemsInfo"]) // ITEM_IDS["FIELD_ARROW"]  # (= ITEMS_COUNT: an id past the table)
        self.battle: dict | None = None  # the battle being fought, for battles.csv
        # The last text seen in the field and in battle, so each box is reported once.
        self.said = {name: self.e.read(self.at[name], TEXT_BYTES).split(b"\xff")[0] for name in ("gStringVar4", "gDisplayedStringBattle")}
        album = emulator.folder / "album" / "album.csv"
        self.seen = {row["key"] for row in csv.DictReader(open(album)) if row["key"]} if album.exists() else set()
        self.fresh: list[tuple[str, Path]] = []  # pictures the player has not been shown yet
        self.deadline = float("inf")  # when the tool call that is running should hand back (play_tools.telling)
        # A search of a room cut short by that (walking.search), and the trip it belongs to (travel.go). Kept in the run's
        # folder too: a new session of the same game started the search over (TLS-068).
        self.unfinished = self.pending = None
        self.search_file = emulator.folder / "states" / "search.txt"
        if self.search_file.exists():
            try:
                self.unfinished, self.pending = ast.literal_eval(self.search_file.read_text())
            except (ValueError, SyntaxError):  # cut short when a machine was lost: the search starts again, the game goes on
                self.unfinished = self.pending = None
        self.stalled = None  # (label, [((map, x, y), without a step)]): where calls of this `go` ran out of time (travel.py)
        self.field: list[str] = []  # the field's last lines (screen.advance)
        self.news: list[str] = []  # what the game told that no reply has carried yet (screen.is_news)
        self.fight_news: set[str] = set()  # the news lines of the fight going on, so that none is kept twice
        self.page, self.fight, self.roster = ("", 0), False, []
        self.picked: tuple[int, int, int] | None = None  # (turn, battler, party number) of the last switch (bench)
        self.mega_used = False  # a Pokémon of yours has Mega Evolved in this battle (mega_refusal)
        self.in_view: dict[int, tuple[str, int]] = {}  # wild species `go` has said are in view: (map, Balls then)
        self.mega_at = 0  # the boss whose fight has been told who can Mega Evolve (replies.with_news)
        status = emulator.folder / "status.json"
        self.status = json.loads(status.read_text()) if status.exists() else {
            "state": "playing", "badges": 0, "trainers": 0, "maps": [], "playtime": 0, "progress_at": 0, "losses": {}, "battles": 0}

    def keep_search(self) -> None:
        """Write the search cut short to the run's folder, or take it away there if there is none."""
        if self.unfinished:
            self.search_file.write_text(repr((self.unfinished, self.pending)))
        else:
            self.search_file.unlink(missing_ok=True)

    # -- memory --
    def refresh(self) -> None:
        """Give this map's Area the tiles as they are now (gBackupMapLayout): Gym barriers and doors that scripts
        open and close. shortcut: only maps up to 2500 tiles, the rooms where that happens; lift it if a route needs it."""
        if bool(SKY_CRACKED) != (struct.unpack("<H", self.e.read(self.save1() + self.vars_at + 2 * 0xCA, 2))[0] >= 2):
            SKY_CRACKED[:] = [] if SKY_CRACKED else [True]
            area.cache_clear()
        up = storm(self)
        if STORM_NOW != [up]:
            STORM_NOW[:] = [up]
            area.cache_clear()
        # Sootopolis's old man stands before the Cave of Origin's door until Badge 8, then beside it (SetExpertAside): from
        # the Center or from afar the plan read him from the map file and found no way in (five runs, Dec 18).
        # He also stands aside once Steven has led you to the cave (FLAG_STEVEN_GUIDES_TO_CAVE_OF_ORIGIN): Bug stuck, Dec 20.
        soot, aside = area("SootopolisCity"), self.badges() >= len(self.badge_flags) or self.flag(0x133)
        if ((31, 18) in soot.fixed) == aside:
            soot.fixed = soot.fixed - {(31, 18)} if aside else soot.fixed | {(31, 18)}
            soot.reached.clear()
        closed: dict[str, set] = {}
        for folder, flag, tiles, *_ in SHUT:
            if flag == "CAVE_OF_ORIGIN":  # VAR_SOOTOPOLIS_CITY_STATE 6: the old man is back before the door
                opened = self.badges() >= len(self.badge_flags) or struct.unpack("<H", self.e.read(self.save1() + self.vars_at + 2 * 0x5E, 2))[0] < 6
            elif flag == "NEW_MAUVILLE_DOOR":  # VAR_NEW_MAUVILLE_STATE: 0 until opened; with the key `go` walks up and it asks
                opened = (struct.unpack("<H", self.e.read(self.save1() + self.vars_at + 2 * 0xBA, 2))[0] > 0
                          or ITEM_IDS["BASEMENT_KEY"] in [i for i, _ in self.bag()["Key Items"]])
            elif flag == "MAGMA_EMBLEM":  # VAR_JAGGED_PASS_STATE 2: the hideout's door has opened (travel.go opens it)
                opened = (struct.unpack("<H", self.e.read(self.save1() + self.vars_at + 2 * 0xC8, 2))[0] >= 2
                          or ITEM_IDS["MAGMA_EMBLEM"] in [i for i, _ in self.bag()["Key Items"]])
            else:
                opened = self.flag(flag if isinstance(flag, int) else FLAG_IDS[flag])
            closed.setdefault(folder, set()).update(set() if opened else tiles)
        for folder, shut in closed.items():
            road = area(folder)
            if road.shut != shut:
                road.shut = shut
                road.reached.clear()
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
            # Only while you are in that cave is it the way out. From outside, the planner rode in at Route 118's cliff door
            # and out wherever the save last pointed: trips to Petalburg looped between Route 118 and Mauville.
            DYNAMIC[:] = [(there, x, y)] if re.match(r"(Underwater_)?(Terra|Marine)Cave", self.map_folder()) else []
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
        # (a storm's cave mouth or dark patch is put on the route by a script: that route is read live too)
        # Never Jagged Pass: all its script changes there is the hideout's door, open in the map's file. Read live it was rock
        # until a trigger was stepped on, and was kept so for plans from other maps: "No way" to the hideout (TLS-085).
        if a.folder == "JaggedPass":
            return
        if a.width * a.height > 2500 and not (up and up[0] == a.folder) or width != a.width + 15 or not 0x02000000 <= grid < 0x04000000:
            return
        raw = self.e.read(grid, width * (a.height + 14) * 2)
        blocks = b"".join(raw[2 * ((y + 7) * width + 7):2 * ((y + 7) * width + 7 + a.width)] for y in range(a.height))
        if len(blocks) == len(a.blocks) and blocks != a.blocks:
            a.blocks = blocks
            a.reached.clear()

    def u8(self, address: int) -> int:
        return self.e.read(address, 1)[0]

    def u32(self, address: int) -> int:
        return struct.unpack("<I", self.e.read(address, 4))[0]

    def wait_for_save(self) -> None:
        """Let the game run while it may be moving the saved game in memory. While it loads a map or starts a battle, it puts
        the two save blocks and the PC at another address (MoveSaveBlocks_ResetHeap, src/load_save.c; walking over a map's
        edge into the next does not): the pointers first, then the data, then the key that money and the bag are encrypted
        with. A command that ends in between leaves the game there, and it read as 0 Badges, money in the millions, another
        map and the story's first line (TLS-232: seven players, after a lost fight). The game has no VBlank callback all that
        time, but for the key at a battle's start, in CB2_InitBattle."""
        for _ in range(SAVE_WAIT_FRAMES // 4):
            screen, vblank = struct.unpack("<I4xI", self.e.read(self.at["gMain"] + 4, 12))  # callback2, vblankCallback
            if vblank and screen & ~1 != self.at["CB2_InitBattle"]:
                return
            self.e.command("wait 4")
        raise gba.ToolError(f"The saved game can't be read now: the game has been loading for {SAVE_WAIT_FRAMES // 60} s "
                            f"(screen {self.screen()}). Nothing is lost by this, but what you asked for may not have been done. Only waiting helps, "
                            "and the game runs on during each try, so ask again in a moment. If it goes on saying this, no other tool helps: end "
                            "your play there and say in your last words what you were doing. What was saved in the game is kept.")

    # Where the saved game is now. Ask for it at every read: the game moves it.
    def save1(self) -> int:
        self.wait_for_save()
        return self.u32(self.at["gSaveBlock1Ptr"])

    def save2(self) -> int:
        self.wait_for_save()
        return self.u32(self.at["gSaveBlock2Ptr"])

    def storage(self) -> int:
        """The PC's Pokémon."""
        self.wait_for_save()
        return self.u32(self.at["gPokemonStoragePtr"])

    def flag(self, flag: int) -> bool:
        return bool(self.u8(self.save1() + self.flags_at + flag // 8) >> (flag % 8) & 1)

    def balls_from(self) -> str:
        """Where Poké Balls come from, for a reply to say when there are none. Oldale's Mart, the only one in reach at
        first, stocks them after the Pokédex (data/maps/OldaleTown_Mart): four players went there for them before."""
        if self.flag(FLAG_IDS["FLAG_ADVENTURE_STARTED"]):
            return "a Mart sells them"
        return "Oldale's Mart sells them only after the Pokédex, and your rival gives you 5 with it"

    def screen(self) -> str:
        return self.functions.get(self.u32(self.at["gMain"] + 4) & ~1, "?")

    def in_battle(self) -> bool:
        return bool(self.u8(self.at["gMain"] + self.main_state + 1) & 2)

    def loaded(self) -> bool:
        """A game is in play: CONTINUE or NEW GAME started its clock (sPlayTimeCounterState, src/play_time.c), which a reset
        stops. Until then the saved game in memory is not one the player is in: after a reset there is none for some
        seconds, and it read as 0 Badges, ¥0 and the story's first step (TLS-259: after the credits)."""
        return bool(self.u8(self.at["sPlayTimeCounterState"]))

    def locked(self) -> bool:
        return bool(self.u8(self.at["sLockFieldControls"]))

    def playtime(self) -> int:
        hours, minutes, seconds = struct.unpack("<HBB", self.e.read(self.save2() + self.time_at, 4))
        return hours * 3600 + minutes * 60 + seconds

    def badge(self, place: int) -> bool:
        """Is the Badge at this place on the road (from 0) held?"""
        return self.flag(self.badge_flags[place])

    def badges(self) -> int:
        return sum(self.flag(flag) for flag in self.badge_flags)

    def first_missing(self) -> int:
        """The place of the first Badge not held, their number with all of them (GetFirstMissingBadge). Not the count:
        they can be won out of order."""
        return next((place for place, flag in enumerate(self.badge_flags) if not self.flag(flag)), len(self.badge_flags))

    def can(self) -> frozenset:
        """The field moves that open roads. In this hack they need their Badge and no move (HasBadgeForFieldMove)."""
        opens = {"CUT": "CUTTABLE_TREE", "ROCK_SMASH": "BREAKABLE_ROCK", "STRENGTH": "PUSHABLE_BOULDER", "SURF": "SURF", "DIVE": "DIVE", "WATERFALL": "WATERFALL"}
        bike = any(i == ITEM_IDS["MACH_BIKE"] for i, _ in self.bag()["Key Items"])  # up muddy slopes (maps.Area.climb)
        return frozenset([what for move, what in opens.items() if self.badge(FIELD_BADGE[move])] + ["GO_GOGGLES"] * self.flag(0xDD)
                         + ["MACH_BIKE"] * bike)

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
            if re.search(pattern, " ".join(self.tasks()) + " " + self.screen()) and not self.fading():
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
                            "gfx": struct.unpack_from("<H", o, 4)[0],  # the picture it shows (a variable one is read as it spawns)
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
