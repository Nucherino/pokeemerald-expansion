# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
"""Story check: plays every mentor scene and every trial of every type in the emulator.

    uv run tests/play/story_check.py [-j 12] [FIRE WATER ...]

One emulator per type. From saves/route101-bag.sav it picks the type, takes the type's legendary at Lv91 from
the debug menu (so it wins every fight), gets all badges, and then, for each of the six mentor scenes and the
three trials, sets the story variable, warps there with the debug menu, walks to the mentor or guardian,
and plays the scene (after the second trial the mentor's practice fight too, with its Mega Evolution, and once
more as the mentor offers it to a save already past that trial). It checks that the scene advanced its variable (the gift was given, the script ended) and
that a guardian joined the party; then it talks to every Gym Leader, villain boss and League member and checks
their type line came up before the battle, that the VS screen did where they have one, and their lines during the
fight (their last Pokémon, their Mega Evolution, and, with a Water move, Roxanne's first super effective hit). After the Champion it plays the Hall of Fame and the credits twice,
watched and skipped with START, and compares the two. It screenshots every text box into runs/story-TYPE/shots/ and one
contact sheet per type into results/story/TYPE.png, for a person to read.
"""
import argparse
import json
import os
import re
import struct
import subprocess
import sys
import time
from collections import deque
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor

import os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "agents", "mcp"))  # the emulator server
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "app", "dev_scripts"))
import mcp_server as gba
import monotype_boss_text as boss_text
from check_save import damage
from play import story as play_story
from play.common import BADGE_PLACE, FLAG_IDS, ITEM_IDS, TRAINER_FLAGS, VAR_IDS, badge_flags, decode, squash
from PIL import Image

REPO = gba.APP  # the game
CENTERS = ["OldaleTown", "RustboroCity", "SlateportCity", "MauvilleCity", "LilycoveCity", "EverGrandeCity"]
MENTOR_SPOT = (9, 5)
SCENE_BADGES = (0, 1, 2, 5, 6, 8)  # sSceneBadges, src/monotype/mentor.c
VAR_MONOTYPE_MENTOR, VAR_MONOTYPE_TRIALS, VAR_REPEL_STEP_COUNT, VAR_PETALBURG_GYM_STATE = 0x4091, 0x409B, 0x4021, 0x4085
VAR_BIRCH_LAB_STATE = 0x4084
VAR_MIRAGE_TOWER_STATE = 0x40CB
VAR_DAYS = 0x4040  # the day the daily events last ran for
VAR_ABNORMAL_WEATHER_LOCATION, VAR_WEATHER_INSTITUTE_STATE = 0x4037, 0x40B3  # the storm's place: 0 none, 1-8 land, 9-16 sea
VAR_SHOULD_END_ABNORMAL_WEATHER, STORM_ROUTE_118_WEST = 0x4039, 8


def source(path: str) -> str:
    return (REPO / path).read_text()


MAPS = {name: (int(group), int(num)) for name, num, group in
        re.findall(r"MAP_(\w+)\s*=\s*\((\d+) \| \((\d+) << 8\)\)", source("include/constants/map_groups.h"))}
MAP_FOLDERS = {json.loads(p.read_text())["id"].removeprefix("MAP_"): p.parent.name
               for p in (REPO / "data/maps").glob("*/map.json")}
LAYOUTS = {l["id"]: l for l in json.loads(source("data/layouts/layouts.json"))["layouts"] if "id" in l}
SPECIES_IDS = {name: number for number, name in gba.SPECIES_NAMES.items()}
for alias, name in re.findall(r"^\s+SPECIES_(\w+) = SPECIES_(\w+),", source("include/constants/species.h"), re.M):
    SPECIES_IDS.setdefault(alias, SPECIES_IDS.get(name))
LEGENDARIES = dict(re.findall(r"\[TYPE_(\w+)\]\s*=\s*SPECIES_(\w+),",
                              source("src/monotype/data/starters.h").split("gMonotypeLegendaries")[1].split("};")[0]))
TRIALS = {t: [(m1, s1), (m2, s2), (m3, s3)] for t, m1, s1, m2, s2, m3, s3 in re.findall(
    r"\[TYPE_(\w+)\]\s*= TRIALS\((\w+), (\w+), \w+, (\w+), (\w+), \w+, (\w+), (\w+)\)", source("src/monotype/trials.c"))}
STRUGGLE = int(re.search(r"MOVE_STRUGGLE = (\d+),", source("include/constants/moves.h")).group(1))
WATER_GUN = int(re.search(r"MOVE_WATER_GUN = (\d+),", source("include/constants/moves.h")).group(1))
SPLASH = int(re.search(r"MOVE_SPLASH = (\d+),", source("include/constants/moves.h")).group(1))
TACKLE, TELEPORT, DRAGON_TAIL = (int(re.search(rf"MOVE_{name} = (\d+),", source("include/constants/moves.h")).group(1))
                                 for name in ("TACKLE", "TELEPORT", "DRAGON_TAIL"))
CRACKED_FLOOR = re.findall(r"^\s+(MB_\w+)", source("include/constants/metatile_behaviors.h"), re.M).index("MB_CRACKED_FLOOR")
MON_LEFT = (6, 10)  # B_OUTCOME_MON_FLED, B_OUTCOME_MON_TELEPORTED
VAR_MONOTYPE_GYM_TIPS, VAR_MONOTYPE_BEATEN_BY_1 = 0x40A1, 0x40F7
SUICIDE_MOVES = {int(n) for n in re.findall(r"MOVE_(?:SELF_DESTRUCT|EXPLOSION|MISTY_EXPLOSION|FINAL_GAMBIT|MIND_BLOWN|STEEL_BEAM) = (\d+),", source("include/constants/moves.h"))}
TRAINER_IDS = {name: int(number) for name, number in re.findall(r"#define TRAINER_(\w+)\s+(\d+)", source("include/constants/opponents.h"))}
BOSS_NAMES = ("ROXANNE_1 BRAWLY_1 WATTSON_1 TABITHA_MT_CHIMNEY MAXIE_MT_CHIMNEY FLANNERY_1 NORMAN_1 SHELLY_WEATHER_INSTITUTE "
              "WINONA_1 MATT TABITHA_MAGMA_HIDEOUT MAXIE_MAGMA_HIDEOUT TATE_AND_LIZA_1 SHELLY_SEAFLOOR_CAVERN ARCHIE JUAN_1 "
              "SIDNEY PHOEBE GLACIA DRAKE WALLACE").split()  # in the story's order: beating one can send another away


def find_bosses() -> dict[str, tuple[str, tuple[int, int]]]:
    """Each boss's map folder and the tile they stand on: the object whose script holds their trainerbattle,
    or else the object drawn as them (the battle is further down their script)."""
    found = {}
    for path in sorted((REPO / "data/maps").glob("*/scripts.inc")):
        script, objects = path.read_text(), None
        for match in re.finditer(r"^\ttrainerbattle\w* TRAINER_(\w+),", script, re.M):
            boss = match.group(1)
            if boss not in BOSS_NAMES or boss in found:
                continue
            objects = objects or json.loads((path.parent / "map.json").read_text())["object_events"]
            label = re.findall(r"^(\w+)::?$", script[:match.start()], re.M)[-1]
            spots = [(o["x"], o["y"]) for o in objects if o["script"] == label] or \
                    [(o["x"], o["y"]) for o in objects if boss.split("_")[0] in o["graphics_id"]]
            if spots:
                found[boss] = (path.parent.name, spots[0])
    return found


BOSSES = find_bosses()
SLIDES = {trainer: moments for trainer, _, moments in boss_text.SLIDES}  # what each boss says during the fight
ONLY_BOSSES: list[str] = []
# label, map folder, the tile they stand on or that starts their scene, step on it?, variables the scene needs, type line?
RIVAL_AND_WALLY = [
    ("rival-route103", "Route103", (10, 3), False, {}, False),
    ("rival-rustboro", "RustboroCity", (14, 53), True, {0x405A: 7}, True),   # VAR_RUSTBORO_CITY_STATE, as after the Devon errand
    ("rival-route110", "Route110", (34, 56), True, {0x4069: 0}, False),
    ("wally-mauville", "MauvilleCity", (8, 6), False, {}, False),
    ("rival-route119", "Route119", (25, 31), True, {0x4072: 0}, False),
    ("rival-lilycove", "LilycoveCity", (27, 7), False, {}, False),
    ("wally-victory-road", "VictoryRoad_1F", (2, 23), True, {0x40C3: 0}, True),
    ("rival-ever-grande", "EverGrandeCity", (18, 6), False, {}, False),
]
DEBUG_LOG = False
MENU_TYPES = re.findall(r"dynmultipush Route101_Text_Type\w+, TYPE_(\w+)", source("data/maps/Route101/scripts.inc"))


NM = subprocess.run(["nm", str(REPO / "pokeemerald.elf")], capture_output=True, text=True, check=True).stdout
WARP_DESTINATION, FIELD_LOCK = (int(re.search(rf"^([0-9a-f]{{8}}) b {name}$", NM, re.M).group(1), 16)
                                for name in ("sWarpDestination", "sLockFieldControls"))
QUEST_LOG, STORY_TABLE = (int(re.search(rf"^([0-9a-f]{{8}}) \w {name}$", NM, re.M).group(1), 16) for name in ("sLog", "sStorySteps"))
QUEST_COUNT = int(re.search(r"#define QUEST_COUNT\s+(\d+)", source("include/constants/monotype_quests.h"))[1])
MENU_CURSOR, MENU_COUNT, MENU_LINES = (int(re.search(rf"^([0-9a-f]{{8}}) \w {name}$", NM, re.M).group(1), 16)
                                       for name in ("sStartMenuCursorPos", "sNumStartMenuActions", "sCurrentStartMenuActions"))
MENU_ACTIONS = re.findall(r"MENU_ACTION_(\w+),", source("src/start_menu.c").split("// Menu actions")[1].split("};")[0])


def flag_ids(*names: str) -> dict[str, int]:
    """Flag (and variable) numbers, worked out by the C preprocessor (flags.h defines them as sums)."""
    program = '#include "constants/flags.h"\n#include "constants/vars.h"\n' + "\n".join(f'"{name}" = {name}' for name in names)
    out = subprocess.run(["arm-none-eabi-cpp", "-P", "-I", str(REPO / "include"), "-"], input=program, capture_output=True, text=True, check=True).stdout
    return {name: eval(value) for name, value in re.findall(r'^"(\w+)" = (.+)$', out, re.M)}


PRACTICE = flag_ids("FLAG_MONOTYPE_MEGA_PRACTICE")
STILL, = flag_ids("FLAG_HIDE_SKY_PILLAR_TOP_RAYQUAZA_STILL").values()
SKY = flag_ids("FLAG_HIDE_SKY_PILLAR_TOP_RAYQUAZA", "FLAG_DEFEATED_RAYQUAZA", "FLAG_HIDE_SOOTOPOLIS_CITY_GROUDON", "FLAG_HIDE_SOOTOPOLIS_CITY_KYOGRE")
VAR_SKY_PILLAR_STATE, VAR_SKY_PILLAR_CRY_DONE = 0x40CA, 0x40D7
# The road to the League: the six spots' Pokémon by type (src/monotype/data/legendary_spots.h), and the flags and trainers the scene resets.
SPOTS = {t: re.findall(r"SPECIES_(\w+)", row) for t, row in
         re.findall(r"\[TYPE_(\w+)\]\s*= \{(SPECIES_[^}]+)\}", source("src/monotype/data/legendary_spots.h").split("sSpotLegendaries")[1].split("};")[0])}
ROAD = flag_ids("FLAG_LEAGUE_GATE_OPEN", "FLAG_DEFEATED_ORIGIN_LEGEND", "FLAG_DEFEATED_GROUDON", "FLAG_DEFEATED_KYOGRE", "FLAG_DEFEATED_REGIROCK",
                "FLAG_DEFEATED_REGICE", "FLAG_DEFEATED_REGISTEEL", "FLAG_HIDE_TERRA_CAVE_MAXIE", "FLAG_HIDE_MARINE_CAVE_ARCHIE", "FLAG_HIDE_ORIGIN_GRUNTS")
ROAD_TRAINERS = ("ROXANNE_5", "BRAWLY_5", "WATTSON_5", "FLANNERY_5", "NORMAN_5", "WINONA_5", "TATE_AND_LIZA_5", "JUAN_5",
                 "MAXIE_TERRA_CAVE", "ARCHIE_MARINE_CAVE")  # the run starts with every trainer beaten
# The mentor phones about the next trial after these three gyms: boss -> the trial it opens.
CALLS = {"WATTSON_1": 0, "NORMAN_1": 1, "TATE_AND_LIZA_1": 2}
PEOPLE_FLAGS = ("FLAG_RECEIVED_PETALBURG_GIFT", "FLAG_DAILY_TOTEM_DEN", "FLAG_RECEIVED_GOLD_BOTTLE_CAP", "FLAG_DAILY_GYM_REMATCH_1", "FLAG_DAILY_GYM_REMATCH_5", "FLAG_SYS_POKEDEX_GET", "FLAG_HIDE_LITTLEROOT_TOWN_BIRCHS_LAB_BIRCH", "FLAG_HIDE_LITTLEROOT_TOWN_BIRCHS_LAB_UNKNOWN_0x380", "FLAG_NURSE_SAW_TYPE", "FLAG_QUEST_LEVEL", "FLAG_QUEST_LEVEL_DONE", "FLAG_QUEST_KINDS", "FLAG_QUEST_KINDS_DONE", "FLAG_HIDE_PETALBURG_CITY_WALLY", "FLAG_HIDE_PETALBURG_GYM_WALLY", "FLAG_HIDE_SOOTOPOLIS_CITY_LEADERS", "FLAG_HIDE_MT_PYRE_SUMMIT_MAXIE", "FLAG_HIDE_MT_PYRE_SUMMIT_ARCHIE", "FLAG_HIDE_LITTLEROOT_TOWN_BIRCHS_LAB_RIVAL", "FLAG_MET_WALLY_FORTREE", "FLAG_MET_WALLY_MOSSDEEP", "FLAG_MENTOR_SAID_GOODBYE", "FLAG_SYS_GAME_CLEAR", "FLAG_DEFEATED_WALLY_MAUVILLE", "FLAG_BIRCH_CLOSED_STUDY", "FLAG_DOCK_REJECTED_DEVON_GOODS", "FLAG_DELIVERED_DEVON_GOODS")
PEOPLE = flag_ids(*PEOPLE_FLAGS)
QUEST_FLAGS = flag_ids("FLAG_QUEST_HARBOR_MAIL", "FLAG_WINGULL_SENT_ON_ERRAND", "FLAG_RECEIVED_COIN_CASE")
QUEST_FLAGS = dict(zip(("FLAG_QUEST_HARBOR_MAIL", "FLAG_WINGULL_SENT_ON_ERRAND", "FLAG_RECEIVED_COIN_CASE"), QUEST_FLAGS.values()))
# Two NPCs whose first talk adds a side quest: map, folder, where they stand, the quest's start flag.
QUEST_GIVERS = (("MAUVILLE_CITY_HOUSE2", "MauvilleCity_House2", (4, 5), "FLAG_QUEST_HARBOR_MAIL"),
                ("FORTREE_CITY_HOUSE4", "FortreeCity_House4", (1, 3), "FLAG_WINGULL_SENT_ON_ERRAND"))
GIFT_TYPES = re.findall(r"TYPE_(\w+)", re.search(r"sGiftTypes\[\] = \{(.*?)\}", source("src/monotype/monotype.c"))[1])
MENTOR_NAMES = dict(re.findall(r'#define MENTOR_NAME_(\w+) "([A-Z]+)', source("src/monotype/data/mentor_text.h")))  # first word


# Rival and Wally objects the story brings out later.
SHOWN = flag_ids("FLAG_HIDE_RUSTBORO_CITY_RIVAL", "FLAG_HIDE_MAUVILLE_CITY_WALLY", "FLAG_HIDE_LILYCOVE_CITY_RIVAL",
                 "FLAG_HIDE_VICTORY_ROAD_ENTRANCE_WALLY", "FLAG_HIDE_EVER_GRANDE_CITY_RIVAL", "FLAG_HIDE_ROUTE_103_RIVAL")


# The quest log's Next Step after a scene of this check: the step its script has to have ended (the flag or variable of its
# row in sStorySteps, src/monotype/data/quests.h) and words of the line the player then reads (TXT-033; Run.next_step).
NEXT_STEP = {
    "lab": ("FLAG_DEFEATED_RIVAL_ROUTE103", "BIRCH's child on ROUTE 103"),
    "rival-route103": ("FLAG_DEFEATED_RIVAL_ROUTE103", "Go back to PROF. BIRCH in his LAB"),
    "Wally's lesson": ("VAR_PETALBURG_CITY_STATE", "north through PETALBURG WOODS"),
    "before the gift": ("FLAG_VISITED_RUSTBORO_CITY", "has a free POKéMON for you"),
    "petalburg gift": ("FLAG_VISITED_RUSTBORO_CITY", "Go to RUSTBORO CITY"),
    "ROXANNE_1": ("FLAG_BADGE01_GET", "Walk by ROXANNE's GYM"),
    "BRAWLY_1": ("FLAG_BADGE02_GET", "He is deep in GRANITE CAVE"),
    "before dock": ("FLAG_DOCK_REJECTED_DEVON_GOODS", "Ask DOCK where he is"),
    "dock": ("FLAG_DOCK_REJECTED_DEVON_GOODS", "CAPT. STERN is upstairs"),
    "wally-mauville": ("FLAG_DEFEATED_WALLY_MAUVILLE", "WATTSON's GYM is in MAUVILLE CITY"),
    "WATTSON_1": ("FLAG_BADGE03_GET", "TEAM MAGMA shuts the road"),
    "MAXIE_MT_CHIMNEY": ("FLAG_DEFEATED_EVIL_TEAM_MT_CHIMNEY", "Follow JAGGED PASS"),
    "FLANNERY_1": ("FLAG_BADGE04_GET", "Your father battles you now"),
    "NORMAN_1": ("FLAG_BADGE05_GET", "ADMIN SHELLY is on its top floor"),
    "SHELLY_WEATHER_INSTITUTE": ("FLAG_HIDE_ROUTE_119_TEAM_AQUA", "The bridge by the INSTITUTE is free"),
    "WINONA_1": ("FLAG_BADGE06_GET", "First climb MT. PYRE"),
    "MAXIE_MAGMA_HIDEOUT": ("FLAG_GROUDON_AWAKENED_MAGMA_HIDEOUT", "CAPT. STERN needs you at the HARBOR"),
    "MATT": ("FLAG_TEAM_AQUA_ESCAPED_IN_SUBMARINE", "The sea is open"),
    "TATE_AND_LIZA_1": ("FLAG_BADGE07_GET", "TEAM MAGMA is raiding the SPACE CENTER"),
    "ARCHIE": ("FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN", "The weather has gone mad"),
    "trial 1": ("VAR_MONOTYPE_TRIALS", "THREE TRIALS: 1 of 3"),
    "trial 2": ("VAR_MONOTYPE_TRIALS", "THREE TRIALS: 2 of 3"),
    "trial 3": ("VAR_MONOTYPE_TRIALS", "WALLACE waits at the SKY PILLAR"),
    "sky pillar with 3 trials": ("VAR_SKY_PILLAR_STATE", "The storm is not over"),
    "sootopolis": ("VAR_SKY_PILLAR_STATE", "MAXIE and ARCHIE stand by the GYM's door"),
    "JUAN_1": ("FLAG_BADGE08_GET", "VICTORY ROAD opens once you have"),
    "league gate closed": ("FLAG_LEAGUE_GATE_OPEN", "Legends faced: 0 of 3"),
    "league gate no-leaders": ("FLAG_LEAGUE_GATE_OPEN", "LEADERS beaten again: 0 of 4"),
    "before league gate open": ("FLAG_LEAGUE_GATE_OPEN", "The official at VICTORY ROAD lets you in now"),
    "league gate open": ("FLAG_LEAGUE_GATE_OPEN", "Cross VICTORY ROAD"),
    "wally-victory-road": ("FLAG_HIDE_EVER_GRANDE_CITY_RIVAL", "Cross VICTORY ROAD"),
    "rival-ever-grande": ("FLAG_HIDE_EVER_GRANDE_CITY_RIVAL", "Challenge the POKéMON LEAGUE"),
    "SIDNEY": ("FLAG_SYS_GAME_CLEAR", "Next: PHOEBE"),
    "PHOEBE": ("FLAG_SYS_GAME_CLEAR", "Next: GLACIA"),
    "GLACIA": ("FLAG_SYS_GAME_CLEAR", "Next: DRAKE"),
    "DRAKE": ("FLAG_SYS_GAME_CLEAR", "Next: WALLACE"),
    "credits": ("FLAG_SYS_GAME_CLEAR", "You are the CHAMPION! Your father"),
    "mentor-goodbye": ("FLAG_MENTOR_SAID_GOODBYE", "PROF. BIRCH's study is finished"),
    "birch-study": ("FLAG_BIRCH_CLOSED_STUDY", "WALLY wants a rematch"),
}
STORY_IDS = flag_ids(*{step for step, _ in NEXT_STEP.values()})
play_story.gba = gba


def function_names() -> dict[int, str]:
    out = subprocess.run(["nm", str(REPO / "pokeemerald.elf")], capture_output=True, text=True, check=True).stdout
    return {int(a, 16) & ~1: n for a, kind, n in re.findall(r"^([0-9a-f]{8}) ([tT]) (\w+)$", out, re.M)}


class MapData:
    """A map's collision, and the fixed things standing on it."""

    def __init__(self, folder: str):
        self.json = json.loads(source(f"data/maps/{folder}/map.json"))
        layout = LAYOUTS[self.json["layout"]]
        self.width, self.height = layout["width"], layout["height"]
        self.blocks = (REPO / layout["blockdata_filepath"]).read_bytes()
        self.objects = {(o["x"], o["y"]) for o in self.json["object_events"]}
        self.behaviours = [self.attributes(layout[key]) for key in ("primary_tileset", "secondary_tileset")]

    @staticmethod
    def attributes(tileset: str) -> bytes:
        folder = re.sub(r"(?<!^)(?=[A-Z])", "_", tileset.removeprefix("gTileset_")).lower()
        return next(p for p in (REPO / "data/tilesets").glob(f"*/{folder}/metatile_attributes.bin")).read_bytes()

    def water(self, x: int, y: int) -> bool:
        """Whether the tile takes Surf (metatile behaviours MB_POND_WATER to MB_OCEAN_WATER)."""
        return 16 <= self.behaviour(x, y) <= 21

    def behaviour(self, x: int, y: int) -> int:
        metatile = struct.unpack_from("<H", self.blocks, 2 * (y * self.width + x))[0] & 0x3FF
        return self.behaviours[metatile >= 512][2 * (metatile % 512)]

    def walkable(self, x: int, y: int) -> bool:
        if not (0 <= x < self.width and 0 <= y < self.height) or (x, y) in self.objects:
            return False
        return ((struct.unpack_from("<H", self.blocks, 2 * (y * self.width + x))[0] >> 10) & 3 == 0 and not self.water(x, y)
                and self.behaviour(x, y) != CRACKED_FLOOR)  # it gives way under anyone on foot

    def path(self, start: tuple[int, int], target: tuple[int, int]) -> tuple[list[str], str] | None:
        """Steps from start to a tile next to target, and the direction to face it from there."""
        steps = {"UP": (0, -1), "DOWN": (0, 1), "LEFT": (-1, 0), "RIGHT": (1, 0)}
        came = {start: None}
        queue = deque([start])
        while queue:
            here = queue.popleft()
            for face, (dx, dy) in steps.items():
                if (here[0] + dx, here[1] + dy) == target:
                    route = []
                    while came[here]:
                        here, button = came[here]
                        route.append(button)
                    return route[::-1], face
            for button, (dx, dy) in steps.items():
                there = (here[0] + dx, here[1] + dy)
                if there not in came and self.walkable(*there):
                    came[there] = (here, button)
                    queue.append(there)
        return None


class Run:
    def __init__(self, type_name: str, functions: dict[int, str], move_power):
        self.type, self.functions, self.move_power = type_name, functions, move_power
        self.emu = gba.launch(f"story-{type_name.lower()}", str(gba.SAVES / "route101-bag.sav"))
        self.shots, self.problems, self.sheet = 0, [], []
        self.sturdy = False  # from the Lv91 lead on
        self.losing = False  # the next fight is to be lost
        self.strike = STRUGGLE  # the sturdy lead's move
        self.leaving = None  # the foe of the next fight leaves by itself: by this move of its own, or 0 by Emergency Exit
        self.heard, self.vs = [], False  # the texts of the last battle; was the VS screen up before it
        self.birch_said = ""             # Prof. Birch's words about the mentor, in the lab
        self.birch_quests = ""           # ...and about QUESTS, right after
        info = self.emu.symbols["gMonotypeHarnessInfo"] - gba.ROM_START
        self.warp_destination = WARP_DESTINATION
        (self.vars_at, self.flags_at, self.badge_flag, self.object_size, self.coords_at,
         self.battle_mon_size, self.dex_at, self.boxes_at, self.box_mon_size, self.money_at) = struct.unpack_from("<10H", self.emu.rom, info)
        self.key_at = struct.unpack_from("<H", self.emu.rom, info + 2 * 16)[0]
        self.bag_at, self.item_slots = struct.unpack_from("<2H", self.emu.rom, info + 2 * 10)  # the Items pocket comes first

    @property
    def badge_flags(self) -> tuple[int, ...]:
        """Each Badge's flag, in road order, as the built game's table has it."""
        return badge_flags(self.emu.rom, self.emu.symbols["gBadgeFlags"] - gba.ROM_START)

    # --- the emulator ---
    def press(self, buttons: str, times: int = 1, hold: int = 4, release: int = 8) -> None:
        for _ in range(times):
            self.emu.command(f"press {buttons} {hold} {release}")

    def u32(self, symbol: str, offset: int = 0) -> int:
        return struct.unpack("<I", self.emu.read(self.emu.symbols[symbol] + offset, 4))[0]

    def screen(self) -> str:
        return self.functions.get(self.u32("gMain", 4) & ~1, "?")

    def shot(self, label: str, keep: bool = True) -> None:
        self.shots += 1
        path = self.emu.folder / "shots" / f"{self.shots:03d}-{label}.png"
        self.emu.command(f"screenshot {path}")
        if keep:
            self.sheet.append((label, path))

    def var(self, var: int, value: int | None = None) -> int:
        at = self.u32("gSaveBlock1Ptr") + self.vars_at + 2 * (var - 0x4000)
        if value is not None:
            self.emu.write(at, struct.pack("<H", value))
        return struct.unpack("<H", self.emu.read(at, 2))[0]

    def next_step(self, scene: str) -> None:
        """What the quest log's Next Step says right after `scene` (NEXT_STEP). The run holds every Badge and hardly any
        story flag, so for the moment of the look the story is put where the scene belongs: the steps before the one it
        ends are done, the later ones are not. That one step is left as the scene's own script has left it."""
        name, words = NEXT_STEP[scene]
        ends, steps = STORY_IDS[name], play_story.story_steps(self.emu.rom, STORY_TABLE)
        clear, credits = FLAG_IDS["FLAG_SYS_GAME_CLEAR"], len(self.badge_flags) + 1  # STEP_AFTER_CREDITS
        at = next(i for i, step in enumerate(steps) if step[2] == ends)
        held = steps[at][0] + (ends in (clear, *self.badge_flags) and self.flag(ends))  # this scene won the Badge
        before = self.emu.read(self.u32("gSaveBlock1Ptr") + self.flags_at, self.vars_at + 0x200 - self.flags_at)
        for badge, flag in enumerate(self.badge_flags):
            if flag != ends:
                self.set_flag(flag, badge < held)
        if clear != ends:
            self.set_flag(clear, held == credits)
        rows = [(i, done, value) for i, (group, _, done, value, _) in enumerate(steps) if group == held and done and done != ends
                and done != clear and done not in self.badge_flags]
        for past in (False, True):  # the past last: a variable can stand in an earlier and in a later row
            for i, done, value in rows:
                if (i < at) != past:
                    continue
                if done >= 0x4000:
                    self.var(done, value if past else 0)
                else:
                    self.set_flag(done, past)
        self.press("START", release=30)
        self.press("SELECT", release=120)
        if self.screen() == "CB2_QuestLog":
            log = struct.unpack("<I", self.emu.read(QUEST_LOG, 4))[0]
            self.press("DOWN", self.emu.read(log, QUEST_COUNT).index(0), release=20)  # QUEST_STORY: rewards that wait come first
            self.shot(f"next-{scene.replace(' ', '-')}-room")
            said = decode(self.emu.read(self.emu.symbols["gStringVar4"], 1000))
            if squash(words) not in squash(said):
                self.problems.append(f"Next Step after {scene}: wanted {words!r}, the log says {said!r}")
            self.press("B", release=120)
        else:
            self.problems.append(f"Next Step after {scene}: the quest log did not open ({self.screen()})")
        self.finish_scene(f"the log after {scene}")
        self.emu.write(self.u32("gSaveBlock1Ptr") + self.flags_at, before)  # (the save block can have moved)

    def set_flag(self, flag: int, on: bool = True) -> None:
        at = self.u32("gSaveBlock1Ptr") + self.flags_at + flag // 8
        byte = self.emu.read(at, 1)[0]
        self.emu.write(at, bytes([byte | 1 << flag % 8 if on else byte & ~(1 << flag % 8)]))

    def position(self) -> tuple[int, int]:
        player = self.emu.read(self.emu.symbols["gPlayerAvatar"] + 5, 1)[0]
        x, y = struct.unpack("<2h", self.emu.read(self.emu.symbols["gObjectEvents"] + player * self.object_size + self.coords_at, 4))
        return x - 7, y - 7  # MAP_OFFSET

    def party(self) -> list[str]:
        mons = [gba.describe_pokemon(self.emu.read(self.emu.symbols["gParties"] + i * gba.POKEMON_SIZE, gba.POKEMON_SIZE), self.emu.types_of) for i in range(6)]
        return [m for m in mons if m]

    def party_hp(self) -> list[tuple[int, int]]:
        """HP and most HP of everyone in the party (struct Pokemon: hp at 86, maxHP at 88)."""
        return [struct.unpack("<HH", self.emu.read(self.emu.symbols["gParties"] + i * gba.POKEMON_SIZE + 86, 4)) for i in range(len(self.party()))]

    # --- the game ---
    def debug_menu(self) -> None:
        self.press("B", 2, release=20)
        self.press("R+START", hold=6, release=40)

    def warp(self, map_name: str, spot: tuple[int, int] | None = None) -> None:
        """Warp with the debug menu: to the map's first warp, or to an exact tile."""
        group, num = MAPS[map_name]
        self.debug_menu()
        self.press("A", release=30); self.press("DOWN"); self.press("A", release=30)  # Utilities > Warp to map warp
        self.press("UP", group, release=6); self.press("A", release=20)
        self.press("UP", num, release=6); self.press("A", release=20)
        self.press("A", hold=2, release=2)                                             # warp 0
        if spot:  # while the screen fades: "no warp, these coordinates" (struct WarpData)
            self.emu.write(self.warp_destination + 2, struct.pack("<bxhh", -1, *spot))
        self.emu.command("wait 200")
        self.var(VAR_REPEL_STEP_COUNT, 250)  # no wild battles on the way

    def walk_to(self, folder: str, target: tuple[int, int], gone: tuple = ()) -> bool:
        """Walk next to target and face it. Checks every step against the game's own position.
        `gone`: the tiles of things of the map that are there no more (a smashed rock)."""
        area = MapData(folder)
        area.objects.difference_update({self.position(), *gone})
        for _ in range(60):
            here = self.position()
            found = area.path(here, target)
            if found is None:
                self.problems.append(f"{folder}: no path from {here} to {target}")
                return False
            route, face = found
            if not route:
                self.press(face, hold=2, release=12)
                return True
            self.press(route[0], hold=16, release=6)
            if self.position() == here:  # only turned, or something is in the way
                self.press(route[0], hold=16, release=6)
                if self.position() == here:
                    dx, dy = {"UP": (0, -1), "DOWN": (0, 1), "LEFT": (-1, 0), "RIGHT": (1, 0)}[route[0]]
                    area.objects.add((here[0] + dx, here[1] + dy))  # a person, or a tile the layout calls free: go around
        self.problems.append(f"{folder}: gave up walking to {target} at {self.position()}")
        return False

    def read_text(self, label: str, boxes: int) -> None:
        """Screenshot each text box of a scene, advancing with B (which never starts a new conversation)."""
        for i in range(boxes):
            self.emu.command("wait 70")
            self.shot(f"{label}-{i + 1:02d}")
            self.press("B", release=20)

    def battle_begins(self) -> bool:
        """Is the battle on? Until it is, note whether the VS screen has been seen."""
        self.vs = self.vs or "Task_Mugshot" in self.tasks()
        return self.screen() == "BattleMainCB2"

    def spoke(self, label: str, lines: dict, vs: bool = True) -> None:
        """After a fight: the VS screen was up, and one of the boss's lines was read at each of these moments."""
        if vs != self.vs:
            self.problems.append(f"{label}: {'no' if vs else 'a'} VS screen before the battle")
        heard = [squash(text) for text in self.heard]
        for moment, lines in lines.items():
            wanted = [squash(line.replace("{T}", self.type).split("{F}")[0]) for line in ([lines] if isinstance(lines, str) else lines) if line]
            if not any(line in text for line in wanted for text in heard):
                self.problems.append(f"{label}: no line at the moment {moment}")

    def fight_goes_on(self) -> bool:
        """In a battle that has no outcome yet: another screen than the battle's is then not the fight's end."""
        in_battle = self.emu.read(self.emu.symbols["gMain"] + 0x439, 1)[0] & 2  # struct Main: inBattle
        return bool(in_battle) and not self.emu.read(self.emu.symbols["gBattleOutcome"], 1)[0]

    def send_next(self, refused: set[int]) -> None:
        """One step on the way through the party screen of a fight that goes on. Where the game asks who comes in (a
        Pokémon has fainted), send out the first that can fight (not an Egg, HP above 0); while the screen is open the
        party in memory is in the order of its cards. On the way there and back: wait."""
        menu = self.emu.read(self.emu.symbols["gPartyMenu"], 12)  # struct PartyMenu: slotId at 9, action at 11
        tasks = self.tasks() if self.screen() == "CB2_UpdatePartyMenu" and menu[11] == 1 else []  # PARTY_ACTION_SEND_OUT
        party = self.emu.read(self.emu.symbols["gParties"], 6 * gba.POKEMON_SIZE)
        able = [i for i in range(6) if i not in refused and party[i * gba.POKEMON_SIZE + 19] & 0b110 == 0b010  # a species, no Egg
                and struct.unpack_from("<H", party, i * gba.POKEMON_SIZE + 86)[0]]
        if "Task_HandleSelectionMenuInput" in tasks:  # the card's little menu: SEND OUT is on top
            self.press("A", release=20)
        elif "Task_ReturnToChooseMonAfterText" in tasks:  # turned down: in a double battle, the one that is out already
            refused.add(menu[9])
            self.press("A", release=20)
        elif "Task_HandleChooseMonInput" in tasks and able:
            here, card = menu[9], able[0]  # two columns of three cards (src/monotype/party_grid.c)
            if here == card:
                button = "A"
            elif here >= 6:  # on CANCEL
                button = "DOWN"
            elif here % 2 > card % 2:  # the left column first, where a row always has its card
                button = "LEFT"
            elif here // 2 != card // 2:
                button = "DOWN" if here < card else "UP"
            else:
                button = "RIGHT"
            self.press(button, release=12)
        else:
            self.emu.command("wait 10")

    def fight(self) -> None:
        turn = 0
        self.heard = []
        refused = set()  # the party screen's cards that were turned down
        for step in range(4000):
            if self.screen() != "BattleMainCB2":
                if not self.fight_goes_on():
                    return
                self.send_next(refused)
                continue
            refused.clear()
            text = decode(self.emu.read(self.emu.symbols["gDisplayedStringBattle"], 200))
            if text and text not in self.heard[-1:]:
                self.heard.append(text)
            if step % 25 == 0:
                self.shot("battle", keep=False)
            if DEBUG_LOG:
                state = (self.emu.read(self.emu.symbols["gBattlerAttacker"], 1)[0], struct.unpack("<H", self.emu.read(self.emu.symbols["gCurrentMove"], 2))[0],
                         struct.unpack("<H", self.emu.read(self.emu.symbols["gChosenMove"], 2))[0], struct.unpack("<H", self.emu.read(self.emu.symbols["gLockedMoves"], 2))[0])
                if state != getattr(self, "last_state", None):
                    self.last_state = state
                    self.shot("state", keep=False)
                    print(self.type, "state", step, self.shots, "attacker/current/chosen/locked", state, file=sys.stderr)
            for battler in range(4) if self.losing else ():  # to lose: yours at 1 HP and doing nothing, theirs always hitting
                mon = self.emu.symbols["gBattleMons"] + battler * self.battle_mon_size
                if struct.unpack("<H", self.emu.read(mon + 42, 2))[0] > 0:
                    if battler % 2 == 0:
                        self.emu.write(mon + 42, struct.pack("<H", 1))
                    self.emu.write(mon + 12, struct.pack("<4H", *[STRUGGLE if battler % 2 else SPLASH] * 4))
                    self.emu.write(mon + 37, bytes([20] * 4))
            for battler in range(4) if self.sturdy and not self.losing else ():  # the test is of the scenes, so the fights are fixed:
                mon = self.emu.symbols["gBattleMons"] + battler * self.battle_mon_size  # struct BattlePokemon: moves 12, pp 37, hp 42, maxHP 46
                hp = struct.unpack("<H", self.emu.read(mon + 42, 2))[0]
                if battler % 2 == 0 and hp > 0:  # the player's side can't faint and has Struggle, which hits every type,
                    self.emu.write(mon + 42, struct.pack("<H", 999)); self.emu.write(mon + 46, struct.pack("<H", 999))
                    self.emu.write(mon + 12, struct.pack("<H", self.strike)); self.emu.write(mon + 37, bytes([20] * 4))
                    if self.leaving == DRAGON_TAIL:  # it ends a wild battle only against a level no higher than its user's
                        self.emu.write(mon + 44, bytes([50]))
                elif battler % 2 == 1 and self.leaving:
                    self.emu.write(mon + 12, struct.pack("<4H", *[self.leaving] * 4)); self.emu.write(mon + 37, bytes([20] * 4))
                elif battler % 2 == 1 and self.leaving == 0:  # just over half of its most HP: the next hit sends it away
                    most = struct.unpack("<H", self.emu.read(mon + 46, 2))[0]
                    if hp == most > 1:
                        self.emu.write(mon + 42, struct.pack("<H", most // 2 + 1))
                elif battler % 2 == 1 and hp > 1:  # and the other side falls to one hit
                    self.emu.write(mon + 42, struct.pack("<H", 1))
            # The player's battlers: 0, and 2 in a double battle.
            controllers = {b: self.functions.get(self.u32("gBattlerControllerFuncs", 4 * b) & ~1, "?") for b in (0, 2)}
            battler = next((b for b, c in controllers.items() if c.startswith("HandleInputChoose")), None)
            if battler is None:  # B reads on; "Use next Pokémon?" (a wild battle) takes A, for B tries to run
                self.press("A" if "usenext" in squash(text) else "B", hold=2, release=10)
            elif controllers[battler] == "HandleInputChooseMove":
                mon = self.emu.read(self.emu.symbols["gBattleMons"] + battler * self.battle_mon_size, 48)
                moves, pp = struct.unpack_from("<4H", mon, 12), mon[37:41]
                ranked = sorted((i for i in range(4) if pp[i] and moves[i] not in SUICIDE_MOVES and self.move_power(moves[i])),
                                key=lambda i: -self.move_power(moves[i]))
                best = ranked[turn // 3 % len(ranked)] if ranked else 0  # the next one down every third turn: the foe may be immune
                if self.sturdy or self.losing:
                    best = 0  # Struggle, or Splash
                turn += battler == 0
                if DEBUG_LOG:
                    print(self.type, "move", step, battler, moves, list(pp), "pick", best, file=sys.stderr)
                    self.shot("pick", keep=False)
                self.press("UP"); self.press("LEFT")  # to the first slot (together, only one of them counts)
                for button in ("RIGHT",) * (best & 1) + ("DOWN",) * (best >> 1):
                    self.press(button)
                self.press("A", hold=2, release=10)
            elif controllers[battler] == "HandleInputChooseAction":
                self.press("UP"); self.press("LEFT")  # the cursor can be left on another action
                self.press("A", hold=2, release=10)
            else:  # the target the game suggests
                self.press("A", hold=2, release=10)
        mons = self.emu.read(self.emu.symbols["gBattleMons"], 200)
        names = {int(n): name for name, n in re.findall(r"MOVE_(\w+) = (\d+),", source("include/constants/moves.h"))}
        self.problems.append("a battle did not end: moves " + ", ".join(
            f"{names.get(m, m)} {pp}pp" for m, pp in zip(struct.unpack_from("<4H", mons, 12), mons[37:41])))

    def start(self) -> None:
        self.press("START", 6, release=30); self.press("A", 8, release=45)             # title, CONTINUE
        self.press("A", 2, release=60); self.emu.command("wait 90")                    # the bag, the type menu
        self.press("DOWN", MENU_TYPES.index(self.type), release=10)
        self.press("A", release=30)
        for _ in range(100):
            if self.screen() == "CB2_StarterChoose":
                break
            self.emu.command("wait 10")
        self.emu.command("wait 60")
        self.press("LEFT", release=30)
        for ball in range(3):                                                          # each ball's picture
            self.shot(f"starter-{ball}", keep=False)
            self.press("RIGHT", release=30)
        self.press("A", release=120)
        self.shot("starter-chosen", keep=False)
        for _ in range(400):                                                           # starter, YES, the first battle
            if self.screen() == "BattleMainCB2":
                break
            self.press("A", hold=2, release=30)
        self.fight()
        for _ in range(100):                                                           # back to the map: Birch's lab
            if self.screen() == "CB2_Overworld":
                break
            self.press("B", hold=2, release=20)
        for _ in range(60):                                                            # his speech
            self.press("A", release=50)
            said = self.emu.read(self.emu.symbols["gStringVar4"], 300).split(b"\xff")[0]
            if "friendofmine" in squash(decode(said)):  # Birch names the mentor (TXT-031): kept for mentor_introduced
                self.birch_said = decode(said)
            if "quests" in squash(decode(said)) and not self.birch_quests:  # TXT-038, also for mentor_introduced
                self.birch_quests = decode(said)
                self.emu.command("wait 70")  # the box types itself out
                self.shot("lab-quests")
        self.press("B", 8, release=50)                                                 # B closes a repeat
        self.next_step("lab")
        # The type's legendary at Lv91, to the front of the party.
        number = SPECIES_IDS[LEGENDARIES[self.type]] - 1
        self.shot("setup-lab", keep=False)
        self.debug_menu(); self.press("DOWN", 3); self.press("A", release=30); self.press("DOWN"); self.press("A", release=30)
        for digit in (number % 10, number // 10 % 10, number // 100 % 10, number // 1000):
            self.press("UP", digit, release=6); self.press("RIGHT", release=10)
        self.shot("setup-species", keep=False)
        self.press("A", release=20); self.press("RIGHT", release=10); self.press("UP", 9, release=6)
        self.shot("setup-level", keep=False)
        self.press("A", 3, release=90); self.press("B", 4, release=40)
        self.shot("setup-done", keep=False)
        base = self.emu.symbols["gParties"]
        first, second = self.emu.read(base, gba.POKEMON_SIZE), self.emu.read(base + gba.POKEMON_SIZE, gba.POKEMON_SIZE)
        self.emu.write(base, second); self.emu.write(base + gba.POKEMON_SIZE, first)
        self.sturdy = True
        for flag in self.badge_flags:
            self.set_flag(flag)
        flags = self.u32("gSaveBlock1Ptr") + self.flags_at
        self.emu.write(flags + TRAINER_FLAGS.start // 8, b"\xff" * (len(TRAINER_FLAGS) // 8))  # every trainer beaten: none stops the player
        for boss in BOSS_NAMES:  # ...but the bosses, who must still fight
            flag = TRAINER_FLAGS.start + TRAINER_IDS[boss]
            self.emu.write(flags + flag // 8, bytes([self.emu.read(flags + flag // 8, 1)[0] & ~(1 << flag % 8)]))
        if "Lv91" not in " ".join(self.party()[:1]):
            self.problems.append(f"setup: lead is {self.party()[:1]}, wanted {LEGENDARIES[self.type]} at Lv91")

    def mentor_scene(self, scene: int) -> None:
        folder = CENTERS[scene] + "_PokemonCenter_1F"
        self.var(VAR_MONOTYPE_MENTOR, scene)
        for badge, flag in enumerate(self.badge_flags):  # the Badges of the visit's time: with more, the mentor skips on to a later one
            self.set_flag(flag, badge < SCENE_BADGES[scene])
        self.warp(json.loads(source(f"data/maps/{folder}/map.json"))["id"].removeprefix("MAP_"))
        self.shot(f"mentor{scene + 1}-00-room")
        if not self.walk_to(folder, MENTOR_SPOT):
            return
        self.press("A", release=30)
        if scene == 0:  # ANI-037: the first meeting says where the speed options are (the buffer holds the whole visit)
            said = decode(self.emu.read(self.emu.symbols["gStringVar4"], 1000))
            if not all(words in said for words in ("TEXT SPEED", "BATTLE SPEED")):
                self.problems.append(f"mentor scene 1: no word of TEXT SPEED and BATTLE SPEED, the mentor said {said!r}")
        self.read_text(f"mentor{scene + 1}", 20)  # the longest first scene takes 18 presses; B after the end does nothing
        self.press("B", 6, release=40)
        if self.var(VAR_MONOTYPE_MENTOR) != scene + 1:
            self.problems.append(f"mentor scene {scene + 1}: the scene did not finish (variable is {self.var(VAR_MONOTYPE_MENTOR)})")

    def mentor_introduced(self) -> None:
        """TXT-031: in the lab, with the starter, Prof. Birch says who the mentor is and where they wait."""
        said = squash(self.birch_said)
        wanted = [f"friendofmine{squash(MENTOR_NAMES[self.type])}", f"{squash(self.type)}types", "oldaletown"]
        if not all(words in said for words in wanted):
            self.problems.append(f"lab: Prof. Birch did not introduce the mentor, he said {self.birch_said!r}")
        # TXT-038: then where the quest log is, whoever the rival is.
        gender_at = self.u32("gSaveBlock2Ptr") + 8  # playerGender, 0: a boy, whose rival is May
        gender = self.emu.read(gender_at, 1)[0]
        for rival, said in ((("May", "Brendan")[gender], self.birch_quests), (("Brendan", "May")[gender], self.lab_again(gender_at))):
            if not all(words in squash(said) for words in ("profbirch", "quests", "nextstep")):
                self.problems.append(f"lab, rival {rival}: Prof. Birch did not name QUESTS and its Next Step, he said {said!r}")

    def lab_again(self, gender_at: int) -> str:
        """The lab's starter scene once more, with the other rival: the box in which Prof. Birch names QUESTS."""
        gender = self.emu.read(gender_at, 1)[0]
        self.emu.write(gender_at, bytes([1 - gender]))
        self.var(VAR_BIRCH_LAB_STATE, 2)
        self.emu.write(self.emu.symbols["gStringVar4"], b"\xff")  # it still holds the first time's words
        self.warp("LITTLEROOT_TOWN_PROFESSOR_BIRCHS_LAB", (6, 5))
        found = ""
        for _ in range(60):
            if self.var(VAR_BIRCH_LAB_STATE) == 3:  # set once the last box is closed
                break
            said = decode(self.emu.read(self.emu.symbols["gStringVar4"], 300))
            if "quests" in squash(said) and not found:
                found = said
                self.emu.command("wait 70")
                self.shot("lab-quests-other-rival")
            self.press("B" if "nickname" in squash(said) else "A", release=50)  # B: no nickname, no naming screen
        else:
            self.problems.append("lab: the starter scene did not finish a second time")
        self.emu.write(gender_at, bytes([gender]))
        return found

    def late_mentor(self) -> None:
        """All Badges and no visit made: the mentor is at the last Center, with the passed visits' gifts."""
        for flag in self.badge_flags:
            self.set_flag(flag)
        self.var(VAR_MONOTYPE_MENTOR, 0)
        self.warp("EVER_GRANDE_CITY_POKEMON_CENTER_1F")
        if not self.walk_to("EverGrandeCity_PokemonCenter_1F", MENTOR_SPOT):
            return
        self.press("A", release=60)
        self.finish_scene("late mentor", shots="mentor-late", every=60)
        if self.var(VAR_MONOTYPE_MENTOR) != 6:
            self.problems.append(f"late mentor: the visit did not finish (variable is {self.var(VAR_MONOTYPE_MENTOR)})")

    def hear(self, label: str, boxes: int) -> str:
        """Read a talk on with B, a picture of each box, and give all that was said, squashed."""
        said = []
        for i in range(boxes):
            self.emu.command("wait 110")
            said.append(decode(self.emu.read(self.emu.symbols["gStringVar4"], 300)))
            self.shot(f"{label}-{i:02d}")
            self.press("B", release=20)
        self.finish_scene(label)
        return squash(" ".join(said))

    def mega_stone(self) -> None:
        """BAL-052: with all Badges the mentor hands over the type's Mega Stone, once, and says whom it is for; with a
        full Bag it stays owed. At Ever Grande's send-off, then in the totem den."""
        stone, species = re.search(rf"\[TYPE_{self.type}\] *= STONES\((\w+), (\w+),", source("src/monotype/data/power_ups.h")).groups()
        pocket = lambda: self.u32("gSaveBlock1Ptr") + self.bag_at
        key = lambda: struct.unpack("<H", self.emu.read(self.u32("gSaveBlock2Ptr") + self.key_at, 2))[0]
        slots = lambda: list(struct.iter_unpack("<HH", self.emu.read(pocket(), 4 * self.item_slots)))
        held = lambda: sum(count ^ key() for item, count in slots() if item == ITEM_IDS[stone])
        given = lambda: self.var(VAR_IDS["VAR_MONOTYPE_POWER_UPS"]) & 1

        def check(label: str, said: str, count: int, words: tuple[str, ...]) -> None:
            if held() != count or bool(given()) != (count > 0) or not all(word in said for word in words):
                self.problems.append(f"{label}: {held()} {stone} in the Bag (wanted {count}), given {given()}, said {said[-300:]!r}")

        for flag in self.badge_flags:
            self.set_flag(flag)
        self.var(VAR_MONOTYPE_MENTOR, 5)
        self.var(VAR_IDS["VAR_MONOTYPE_POWER_UPS"], 0)
        if held():
            self.emu.write(pocket(), b"".join(struct.pack("<HH", *((0, key()) if item == ITEM_IDS[stone] else (item, count))) for item, count in slots()))
        self.warp("EVER_GRANDE_CITY_POKEMON_CENTER_1F")
        if not self.walk_to("EverGrandeCity_PokemonCenter_1F", MENTOR_SPOT):
            return
        self.press("A", release=30)
        check("mega stone at Ever Grande", self.hear("mega-stone", 24), 1,  # no Mega Ring yet, so the second trial is named
              (f"itisfor{squash(species)}", "onemegaevolutionabattle", "thesecondtrialgivesone"))

        mentor = next((o["x"], o["y"]) for o in json.loads(source("data/maps/TotemDen/map.json"))["object_events"] if o["script"] == "Common_EventScript_DenMentor")

        def den(label: str) -> str:
            self.warp("TOTEM_DEN", (mentor[0], mentor[1] + 1))
            self.press("UP", hold=2, release=12)
            self.press("UP", hold=2, release=12)
            self.emu.command("wait 30")
            self.press("A", release=20)
            return self.hear(label, 10)

        said = den("mega-stone-again")
        check("mega stone, a second talk", said, 1, ())
        if "megastone" in said:
            self.problems.append("mega stone: a second talk speaks of it again")
        # No stone in the Bag, nothing given yet, and no free place: it stays owed, and comes once there is room.
        kept = [(item, count) if item != ITEM_IDS[stone] else (0, key()) for item, count in slots()]
        write = lambda rows: self.emu.write(pocket(), b"".join(struct.pack("<HH", *row) for row in rows))
        write([row if row[0] else (ITEM_IDS["POTION"], 1 ^ key()) for row in kept])
        self.var(VAR_IDS["VAR_MONOTYPE_POWER_UPS"], 0)
        check("mega stone, a full Bag", den("mega-stone-full"), 0, ("bagisfull",))
        write(kept)
        check("mega stone, room again", den("mega-stone-room"), 1, (f"itisfor{squash(species)}",))

    def trial(self, stage: int) -> None:
        map_name, species = TRIALS[self.type][stage]
        folder = MAP_FOLDERS[map_name]
        guardian = next(o for o in json.loads(source(f"data/maps/{folder}/map.json"))["object_events"] if o["script"] == "Common_EventScript_TrialGuardian")
        self.var(VAR_MONOTYPE_TRIALS, stage)
        if stage == 1:
            self.set_flag(PRACTICE["FLAG_MONOTYPE_MEGA_PRACTICE"], False)
        before = len(self.party())
        area, (gx, gy) = MapData(folder), (guardian["x"], guardian["y"])
        sides = [(face, (gx - dx, gy - dy)) for face, (dx, dy) in (("UP", (0, -1)), ("DOWN", (0, 1)), ("LEFT", (-1, 0)), ("RIGHT", (1, 0)))
                 if area.walkable(gx - dx, gy - dy)]
        if not sides:
            self.problems.append(f"trial {stage + 1} ({species} at {map_name}): no free tile next to the guardian")
            return
        face, spot = sides[0]
        self.warp(map_name, spot)
        if self.position() != spot:
            self.problems.append(f"trial {stage + 1} ({species} at {map_name}): arrived at {self.position()}, not {spot}")
        self.press(face, hold=2, release=12)
        self.shot(f"trial{stage + 1}-00-guardian")
        self.press("A", release=120)
        self.shot(f"trial{stage + 1}-01")
        for _ in range(200):
            if self.screen() == "BattleMainCB2":
                break
            self.press("B", hold=2, release=30)
        else:
            self.problems.append(f"trial {stage + 1} ({species} at {map_name}): no battle started")
            return
        self.emu.command("wait 200")
        self.shot(f"trial{stage + 1}-02-battle")
        self.fight()
        for _ in range(100):
            if self.screen() == "CB2_Overworld":
                break
            self.press("B", hold=2, release=20)
        if stage == 1:
            self.practice(f"trial{stage + 1}", species, "B")
        else:
            self.read_text(f"trial{stage + 1}", 30)
            self.press("B", 6, release=40)
        if self.var(VAR_MONOTYPE_TRIALS) != stage + 1:
            self.problems.append(f"trial {stage + 1} ({species} at {map_name}): not passed (variable is {self.var(VAR_MONOTYPE_TRIALS)})")
        party = self.party()
        if len(party) != min(before + 1, 6) and before < 6:
            self.problems.append(f"trial {stage + 1}: {species} did not join: {party}")
        self.next_step(f"trial {stage + 1}")
        if area.json["weather"] == "WEATHER_SHADE":  # a plain fadescreen put the shade on twice (BUG-016)
            if not self.back_in_same_colours(lambda: self.warp(map_name, spot)):
                self.problems.append(f"trial {stage + 1} ({species} at {map_name}): the place was left in other colours (its shade, put on twice)")

    def practice(self, label: str, species: str, advance: str) -> None:
        """The mentor's practice fight (src/monotype/practice.c): the guardian alone with its stone, START for the Mega
        Evolution, and afterwards the party as it was before. `advance` is the button that reads on to the fight (A where
        it has to answer YES)."""
        parties, borrowed = self.emu.symbols["gParties"], self.emu.symbols["gMonotypePracticeBattle"]
        kept = lambda: (self.emu.read(parties, 6 * gba.POKEMON_SIZE), self.money())
        before = None
        for i in range(60):
            if self.screen() == "BattleMainCB2":
                break
            if not self.emu.read(borrowed, 1)[0]:
                before = kept()
            self.emu.command("wait 70")
            self.shot(f"{label}-{i + 1:02d}")
            self.press(advance, release=20)
        else:
            self.problems.append(f"{label}: the mentor's practice fight did not start")
            return
        if not self.emu.read(borrowed, 1)[0] or len(self.party()) != 1 or species.replace("_", " ") not in self.party()[0].upper().replace("_", " "):
            self.problems.append(f"{label}: the practice party is {self.party()}, wanted {species} alone")
        mega = False
        for step in range(600):
            if self.screen() != "BattleMainCB2":
                break
            mon = self.emu.read(self.emu.symbols["gBattleMons"], self.battle_mon_size)
            mega = mega or struct.unpack_from("<H", mon, 0)[0] not in (0, SPECIES_IDS[species])
            control = self.functions.get(self.u32("gBattlerControllerFuncs") & ~1, "?")
            if control == "HandleInputChooseMove":
                moves, pp = struct.unpack_from("<4H", mon, 12), mon[37:41]
                best = max(range(4), key=lambda i: self.move_power(moves[i]) if pp[i] and moves[i] not in SUICIDE_MOVES else -1)
                self.press("UP"); self.press("LEFT")
                for button in ("RIGHT",) * (best & 1) + ("DOWN",) * (best >> 1):
                    self.press(button)
                self.shot(f"{label}-move")
                if not mega:
                    self.press("START", release=20)
                    self.shot(f"{label}-mega-armed")
                self.press("A", hold=2, release=10)
            elif control == "HandleInputChooseAction":
                self.press("UP"); self.press("LEFT")
                self.press("A", hold=2, release=10)
            else:
                if step % 3 == 0:
                    self.shot("practice", keep=False)
                self.press("B", hold=2, release=10)
        else:
            self.problems.append(f"{label}: the practice fight did not end")
            return
        if not mega:
            self.problems.append(f"{label}: {species} did not Mega Evolve in the practice fight")
        self.finish_scene(f"{label} practice", shots=f"{label}-after")
        if before is None or kept() != before:
            self.problems.append(f"{label}: the party or the money is not as before the practice fight")
        if not self.flag(PRACTICE["FLAG_MONOTYPE_MEGA_PRACTICE"]):
            self.problems.append(f"{label}: the practice fight was not recorded")

    def late_practice(self) -> None:
        """A save already past the second trial: the mentor at the den asks, once."""
        mentor = next((o["x"], o["y"]) for o in json.loads(source("data/maps/TotemDen/map.json"))["object_events"] if o["script"] == "Common_EventScript_DenMentor")
        self.set_flag(PRACTICE["FLAG_MONOTYPE_MEGA_PRACTICE"], False)
        self.warp("TOTEM_DEN", (mentor[0], mentor[1] + 1))
        self.press("UP", hold=2, release=12)
        self.press("A", release=60)
        self.practice("late-practice", TRIALS[self.type][1][1], "A")
        self.press("UP", hold=2, release=12)
        self.press("A", release=60)
        for _ in range(8):
            self.press("A", release=40)  # A says YES to the offer: it must not come again
        if self.emu.read(self.emu.symbols["gMonotypePracticeBattle"], 1)[0]:
            self.problems.append("late practice: the mentor offered it a second time")
        self.finish_scene("den mentor after the practice")

    def boss(self, name: str) -> None:
        """Talk to a boss, check their type line was put up (STR_VAR_1 holds the type in capitals), and win."""
        if name not in BOSSES:
            self.problems.append(f"boss {name}: not found on any map")
            return
        folder, (bx, by) = BOSSES[name]
        area = MapData(folder)
        spot = next(((x, y) for x, y in ((bx, by + 1), (bx, by + 2), (bx - 1, by), (bx + 1, by), (bx, by - 1)) if area.walkable(x, y)), None)
        if spot is None:
            self.problems.append(f"boss {name}: no free tile next to them in {folder}")
            return
        if name in CALLS:  # as if the earlier trials were done and this one is not open yet
            self.var(VAR_MONOTYPE_TRIALS, CALLS[name])
        if name in NEXT_STEP and (won := STORY_IDS[NEXT_STEP[name][0]]) in self.badge_flags:
            self.set_flag(won, False)  # the win has to bring it (next_step asks)
        if name == "NORMAN_1":
            self.var(0x4085, 6)  # VAR_PETALBURG_GYM_STATE: four badges, he accepts
            self.set_flag(self.badge_flags[BADGE_PLACE["RAIN"]], False)  # with Badge 8 he waits at the entrance for a rematch
        map_name = json.loads(source(f"data/maps/{folder}/map.json"))["id"].removeprefix("MAP_")
        if name == "ARCHIE":  # he starts when the player steps on a tile in front of him
            self.warp(map_name, (18, 42))
            self.press("LEFT", hold=16, release=6); self.press("LEFT", hold=16, release=6)
        else:
            self.warp(map_name, None if folder.startswith("EverGrandeCity_") else spot)  # League rooms: by the door
            self.emu.command("wait 300")  # ...and their walk-in scene
            self.set_flag(self.badge_flags[BADGE_PLACE["RAIN"]])
            if not self.walk_to(folder, (bx, by)):
                return
        self.press("A", release=30)
        self.vs = False
        for i in range(60):
            if self.battle_begins():
                break
            self.emu.command("wait 50")
            self.shot(f"boss-{name}-{i:02d}")
            self.press("B", release=20)
        else:
            self.problems.append(f"boss {name}: no battle started")
            return
        said = self.emu.read(self.emu.symbols["gStringVar1"], len(self.type))
        if said != bytes(0xBB + ord(c) - ord("A") for c in self.type):
            self.problems.append(f"boss {name}: no type line before the battle")
        self.strike = WATER_GUN if name == "ROXANNE_1" else STRUGGLE  # no type beats every Pokémon of another boss
        self.fight()
        self.strike = STRUGGLE
        lines = SLIDES.get(name, {})
        lead = next((i for i, text in enumerate(self.heard) if "about to send out" in text), 0)
        hit = any("effective!" in text and "not very" not in text for text in self.heard[:lead])  # (not every type's Roxanne leads with a Pokémon weak to Water)
        self.spoke(f"boss {name}", {m: l for m, l in lines.items() if m != "HIT" or hit}, bool(lines))
        if name == "WALLACE":  # the Hall of Fame and the credits follow: the run ends here
            self.credits()
            return
        self.finish_scene(f"boss {name}", shots=f"call-{name}" if name in CALLS else None)  # the win, the badge, the way out
        if name in CALLS:
            caller = self.emu.read(self.emu.symbols["gStringVar1"], len(MENTOR_NAMES[self.type]))
            if caller != bytes(0xBB + ord(c) - ord("A") for c in MENTOR_NAMES[self.type]):
                self.problems.append(f"boss {name}: the mentor did not phone about trial {CALLS[name] + 1}")
            self.var(VAR_MONOTYPE_TRIALS, 3)
        if name in NEXT_STEP:
            self.next_step(name)
        self.debug_menu(); self.press("DOWN", 2); self.press("A", release=30)  # Party > Heal party: HP and PP for the next one
        self.press("DOWN", 2); self.shot("heal-menu", keep=False); self.press("A", release=40); self.press("B", 3, release=30)
        self.shot("healed", keep=False)

    def tasks(self) -> list[str]:
        """The running tasks' functions."""
        raw = self.emu.read(self.emu.symbols["gTasks"], 16 * 40)  # struct Task: func first, isActive at 4
        return [self.functions.get(struct.unpack_from("<I", raw, i)[0] & ~1, "?") for i in range(0, len(raw), 40) if raw[i + 4]]

    def credits(self) -> None:
        """After Wallace: the Hall of Fame saves, then the credits. START skips to THE END (owner): the game must
        stand there as after watching them all, the save untouched, and CONTINUE must bring the player home the same."""
        for _ in range(300):
            if self.screen() == "CB2_Credits":
                break
            self.press("A", hold=2, release=30)
        else:
            self.problems.append(f"credits: never started ({self.screen()})")
            return
        state, save = self.emu.folder / "credits.state", self.emu.folder / "game.sav"
        self.emu.command(f"savestate {state}")
        saved = save.read_bytes()  # the Hall of Fame's save
        self.problems += [f"credits: the Hall of Fame left a damaged save: {fault}" for fault in damage(saved)]
        ends, frames = {}, {}
        day, days = self.var(VAR_DAYS), {}  # the day the Hall of Fame's save holds, and the day after each CONTINUE
        for how in ("watched", "skipped"):
            self.emu.command(f"loadstate {state}")
            self.emu.command("wait 120")
            start = int(self.emu.command("frame"))
            if how == "skipped":
                self.press("START")
            while self.tasks() != ["Task_CreditsTheEnd6"]:  # THE END, and nothing else still running
                if int(self.emu.command("frame")) - start > (900 if how == "skipped" else 40000):
                    self.problems.append(f"credits {how}: no THE END, still running {self.tasks()}")
                    self.shot(f"credits-{how}-stuck", keep=False)
                    return
                self.emu.command("wait 30")
            frames[how] = int(self.emu.command("frame")) - start
            self.emu.command("wait 300")
            self.shot(f"credits-{how}-the-end", keep=False)
            if self.tasks() != ["Task_CreditsTheEnd6"]:
                self.problems.append(f"credits {how}: THE END did not wait for a button")
            save1, save2 = self.u32("gSaveBlock1Ptr"), bytearray(self.emu.read(self.u32("gSaveBlock2Ptr"), 0xF00))
            save2[0x0E:0x13] = bytes(5)  # the play time
            ram = (self.emu.read(save1, 0x3D00), bytes(save2), self.emu.read(self.u32("gPokemonStoragePtr"), 0x8000))  # the save blocks, the PC
            for button, screen in (("A", "CB2_MainMenu"), ("A", "CB2_Overworld")):  # the title, CONTINUE
                for _ in range(200):
                    if self.screen() == screen:
                        break
                    self.press(button, release=30)
                    if screen == "CB2_MainMenu":
                        self.press("START", release=30)
            self.emu.command("wait 200")
            self.shot(f"credits-{how}-continue", keep=False)
            if self.screen() != "CB2_Overworld":
                self.problems.append(f"credits {how}: CONTINUE never came ({self.screen()})")
                return
            save1 = self.u32("gSaveBlock1Ptr")
            ends[how] = {"RAM at THE END": ram, "place after CONTINUE": self.emu.read(save1, 6),  # x, y, map group and number
                         "flags and variables": self.emu.read(save1 + self.flags_at, self.vars_at + 0x200 - self.flags_at),
                         "party": self.party()}
            days[how] = self.var(VAR_DAYS)
            if save.read_bytes() != saved:
                self.problems.append(f"credits {how}: the save file changed after the Hall of Fame")
        self.next_step("credits")
        # The game's clock is the machine's. Where it passed midnight after the save, CONTINUE ran the daily events
        # (flags cleared, a new daily seed and lottery number): the flags and variables then differ by the day, not by
        # the credits, and are not compared (as in systems(), which holds the day still for the same reason).
        midnight = any(d != day for d in days.values())
        for what in ends["watched"]:
            if what == "flags and variables" and midnight:
                continue
            if ends["watched"][what] != ends["skipped"][what]:
                where = ""
                if what == "flags and variables":  # name them: flag numbers, then variables with both values
                    w, s, names = ends["watched"][what], ends["skipped"][what], []
                    for i in range(self.vars_at - self.flags_at):
                        names += [f"flag 0x{i * 8 + bit:X}" for bit in range(8) if (w[i] ^ s[i]) >> bit & 1]
                    for i in range(self.vars_at - self.flags_at, len(w) - 1, 2):
                        if w[i:i + 2] != s[i:i + 2]:
                            names.append(f"var 0x{0x4000 + (i - (self.vars_at - self.flags_at)) // 2:X} "
                                         f"watched {int.from_bytes(w[i:i + 2], 'little')} skipped {int.from_bytes(s[i:i + 2], 'little')}")
                    where = ": " + ", ".join(names[:12])
                self.problems.append(f"credits: skipping them leaves a different {what}{where}")
        print(f"{self.type} credits: {frames['watched'] / 60:.0f}s to THE END watched, {frames['skipped'] / 60:.1f}s with START", flush=True)

    def sky_pillar(self) -> None:
        """The summit: silent before the third trial, the waking scene after it, then the legendary's battle."""
        for flag in SKY.values():
            self.set_flag(flag, False)
        self.set_flag(STILL)  # a new game hides the awake one until Sootopolis is saved
        for trials, state in ((2, 0), (3, 1)):
            self.var(VAR_SKY_PILLAR_STATE, 0); self.var(VAR_SKY_PILLAR_CRY_DONE, 0); self.var(VAR_MONOTYPE_TRIALS, trials)
            self.warp("SKY_PILLAR_TOP", (14, 10))
            self.var(VAR_SKY_PILLAR_STATE, 0); self.var(VAR_SKY_PILLAR_CRY_DONE, 0); self.var(VAR_MONOTYPE_TRIALS, trials)
            self.press("UP", hold=16, release=12)
            self.finish_scene(f"sky pillar with {trials} trials", shots=f"sky{trials}")
            if self.var(VAR_SKY_PILLAR_STATE) != state:
                self.problems.append(f"sky pillar with {trials} trials: VAR_SKY_PILLAR_STATE is {self.var(VAR_SKY_PILLAR_STATE)}, wanted {state}")
        self.next_step("sky pillar with 3 trials")
        self.warp("SOOTOPOLIS_CITY", (43, 32))  # as if stepping out of the Pokémon Center: it arrives and ends the clash
        self.finish_scene("sootopolis", shots="sootopolis", every=8)
        if self.var(VAR_SKY_PILLAR_STATE) != 3:
            self.problems.append(f"sootopolis: VAR_SKY_PILLAR_STATE is {self.var(VAR_SKY_PILLAR_STATE)} after the scene, wanted 3")
        self.next_step("sootopolis")

        def wake() -> None:
            self.warp("SKY_PILLAR_TOP", (14, 7))
            self.press("UP", hold=2, release=12)
            self.shot("sky-legendary-room")
            self.press("A", release=60)

        self.legendary("sky-legendary", LEGENDARIES[self.type], 50, SKY["FLAG_DEFEATED_RAYQUAZA"], wake)

    def legendary(self, label: str, species: str, level: int, flag: int, wake) -> None:
        """A legendary's fight, twice. First it leaves by itself (Golisopod by its Emergency Exit, Raging Bolt by its
        Dragon Tail, any other by Teleport): its flag stays unset and it is there on the next visit (BUG-021). Then it
        is beaten, and the flag is set. `wake` brings the player into the room and wakes it."""
        for leaves in (True, False):
            wake()
            for _ in range(60):
                if self.screen() == "BattleMainCB2":
                    break
                self.press("B", hold=2, release=30)
            else:
                self.problems.append(f"{label}: the legendary's battle did not start" + ("" if leaves else " again"))
                return
            self.emu.command("wait 200")
            self.shot(f"{label}-battle")
            foe = gba.describe_pokemon(self.emu.read(self.emu.symbols["gParties"] + 6 * gba.POKEMON_SIZE, gba.POKEMON_SIZE), self.emu.types_of)
            if not (foe.startswith(species) and f" Lv{level} " in foe):  # the name may carry a form: XERNEAS_ACTIVE
                self.problems.append(f"{label}: met {foe}, wanted {species} at Lv{level}")
            if leaves:
                self.leaving = {"GOLISOPOD": 0, "RAGING_BOLT": DRAGON_TAIL}.get(species, TELEPORT)
                self.strike = SPLASH if self.leaving else TACKLE  # (Tackle cannot take the half of its HP it has left)
            self.fight()
            self.leaving, self.strike = None, STRUGGLE
            self.finish_scene(label)
            if not leaves:
                if not self.flag(flag):
                    self.problems.append(f"{label}: the spot's flag is not set after the win")
                continue
            outcome = self.emu.read(self.emu.symbols["gBattleOutcome"], 1)[0]
            if outcome not in MON_LEFT:
                self.problems.append(f"{label}: {species} was to leave by itself, and the fight ended with outcome {outcome}")
            if self.flag(flag):
                self.problems.append(f"{label}: {species} left by itself, and the spot's flag is set: it never comes back")

    def league_road(self) -> None:
        """Before the League (docs/DESIGN.md, Decided Dec 18): the official at Victory Road turns the player back, three
        legendary spots are cleared (two behind Maxie and Archie), four Leaders vouch, and he lets them through."""
        for flag in list(ROAD.values()) + [TRAINER_FLAGS.start + TRAINER_IDS[name] for name in ROAD_TRAINERS]:
            self.set_flag(flag, False)  # (the run starts with eight Badges and every trainer beaten)

        def gate(label: str, opens: bool) -> None:
            if opens:
                self.next_step(f"before league gate {label}")
            self.warp("EVER_GRANDE_CITY", (18, 44))
            self.press("UP", hold=16, release=12); self.press("UP", hold=16, release=12)
            self.finish_scene(f"league gate {label}", shots=f"gate-{label}")
            if self.flag(ROAD["FLAG_LEAGUE_GATE_OPEN"]) != opens or (self.position() == (18, 42)) != opens:
                self.problems.append(f"league gate {label}: open flag {self.flag(ROAD['FLAG_LEAGUE_GATE_OPEN'])}, player at {self.position()}")
            self.next_step(f"league gate {label}")

        def legend(label: str, spot: int, level: int, flag: str, wake) -> None:
            self.legendary(label, SPOTS[self.type][spot], level, ROAD[flag], wake)

        gate("closed", False)
        self.set_flag(flag_ids("FLAG_HIDE_CAVE_OF_ORIGIN_B1F_WALLACE")["FLAG_HIDE_CAVE_OF_ORIGIN_B1F_WALLACE"])  # he left at Badge 7; the legendary rests on his spot
        self.warp("CAVE_OF_ORIGIN_B1F", (9, 4))  # the door: walked from there, as a player does (a warp into the pit hid that nobody can walk into it)
        for key, steps in (("LEFT", 4), ("DOWN", 2), ("LEFT", 1), ("DOWN", 6), ("RIGHT", 1), ("DOWN", 1), ("RIGHT", 3)):
            for _ in range(steps):
                self.press(key, hold=16, release=12)
        if self.position() != (8, 13):
            self.problems.append(f"Cave of Origin: walked from the door to {self.position()}, not to the legendary's side (8, 13)")

        def wake_origin() -> None:
            self.warp("CAVE_OF_ORIGIN_B1F", (8, 13))  # entered anew each time (the walk above is the way in)
            self.press("RIGHT", hold=2, release=12)
            self.shot("origin-room")
            self.press("A", release=60)

        legend("origin", 5, 50, "FLAG_DEFEATED_ORIGIN_LEGEND", wake_origin)
        for cave, boss, start, step, trigger, spot, level, flag in (
                ("TERRA_CAVE_END", "MAXIE_TERRA_CAVE", (6, 26), "RIGHT", (16, 26), 0, 54, "FLAG_DEFEATED_GROUDON"),
                ("MARINE_CAVE_END", "ARCHIE_MARINE_CAVE", (20, 27), "LEFT", (10, 26), 1, 55, "FLAG_DEFEATED_KYOGRE")):
            self.warp(cave, start)
            self.shot(f"{boss}-room")
            self.press(step, hold=16, release=12); self.press(step, hold=16, release=12)  # into his sight
            for i in range(60):
                if self.screen() == "BattleMainCB2":
                    break
                self.emu.command("wait 50")
                self.shot(f"boss-{boss}-{i:02d}")
                self.press("B", release=20)
            else:
                self.problems.append(f"boss {boss}: no battle started")
                continue
            said = self.emu.read(self.emu.symbols["gStringVar1"], len(self.type))
            if said != bytes(0xBB + ord(c) - ord("A") for c in self.type):
                self.problems.append(f"boss {boss}: no type line before the battle")
            self.fight()
            self.finish_scene(f"boss {boss}", shots=f"{boss}-leaves")
            if not self.flag(TRAINER_FLAGS.start + TRAINER_IDS[boss]) or not self.flag(ROAD["FLAG_HIDE_" + ("TERRA_CAVE_MAXIE" if spot == 0 else "MARINE_CAVE_ARCHIE")]):
                self.problems.append(f"boss {boss}: he is still there after the win")

            def wake_cave() -> None:
                self.warp(cave, trigger)  # next to the tile that wakes the legendary
                self.press(step, hold=16, release=12)

            legend(cave.lower(), spot, level, flag, wake_cave)
        for chamber, spot, level, flag in (("DESERT_RUINS", 2, 51, "FLAG_DEFEATED_REGIROCK"), ("ISLAND_CAVE", 3, 52, "FLAG_DEFEATED_REGICE"),
                                           ("ANCIENT_TOMB", 4, 53, "FLAG_DEFEATED_REGISTEEL")):
            def wake_chamber() -> None:
                self.warp(chamber, (8, 8))
                self.press("UP", hold=2, release=12); self.press("UP", hold=2, release=12)
                self.shot(f"{chamber.lower()}-room")
                self.press("A", release=60)

            legend(chamber.lower(), spot, level, flag, wake_chamber)
            self.set_flag(ROAD[flag], False)  # the gate below counts three spots, not six
        # The grunts at the spots (Decided Dec 18, 16:30): one Magma and one Aqua pair is met; the Cave of Origin's
        # two are gone without the eighth Badge (the story passes through there at seven).
        for place, start, step, grunts in (("DESERT_RUINS", (8, 28), "UP", ("GRUNT_SPOT_3", "GRUNT_SPOT_4")), ("CAVE_OF_ORIGIN_1F", (7, 15), "UP", ("GRUNT_SPOT_11", "GRUNT_SPOT_12"))):
            for name in grunts:
                self.set_flag(TRAINER_FLAGS.start + TRAINER_IDS[name], False)
            self.warp(place, start)
            self.shot(f"{place.lower()}-grunts")
            for name in grunts[:1]:
                for i in range(40):
                    if self.screen() == "BattleMainCB2":
                        break
                    self.press(step, hold=16, release=12) if i < 4 else (self.shot(f"{name.lower()}-{i:02d}"), self.press("B", release=30))
                else:
                    self.problems.append(f"{name}: no battle started")
                    continue
                self.fight()
                self.finish_scene(name, shots=name.lower())
                if not self.flag(TRAINER_FLAGS.start + TRAINER_IDS[name]):
                    self.problems.append(f"{name}: not marked beaten after the win")
            for name in grunts:
                self.set_flag(TRAINER_FLAGS.start + TRAINER_IDS[name])
        self.set_flag(self.badge_flags[BADGE_PLACE["RAIN"]], False)
        self.warp("CAVE_OF_ORIGIN_1F", (7, 15))
        if not self.flag(ROAD["FLAG_HIDE_ORIGIN_GRUNTS"]):
            self.problems.append("Cave of Origin: the grunts are there before the eighth Badge")
        self.set_flag(self.badge_flags[BADGE_PLACE["RAIN"]])
        gate("no-leaders", False)
        for name in ROAD_TRAINERS[:4]:
            self.set_flag(TRAINER_FLAGS.start + TRAINER_IDS[name])
        gate("open", True)
        for flag in ROAD.values():
            self.set_flag(flag, False)
        for name in ROAD_TRAINERS:
            self.set_flag(TRAINER_FLAGS.start + TRAINER_IDS[name])

    def new_game_plus(self) -> None:
        """New Game+ (user, Dec 18): Prof. Birch restarts the Champion's study. His speech runs again, another type
        is picked, and the new game keeps the Pokédex and the finished type; the replay skips the moving-in scenes."""
        old_type, tasks = self.var(0x404E), self.emu.symbols["gTasks"]
        self.set_flag(FLAG_IDS["FLAG_SYS_GAME_CLEAR"])
        self.set_flag(0x40)                 # FLAG_BIRCH_CLOSED_STUDY
        caught = self.emu.read(self.u32("gSaveBlock1Ptr") + self.dex_at, 128)
        if not self.talk("ngplus", "LittlerootTown_ProfessorBirchsLab", (6, 4), 16, until="CB2_MainMenu"):
            return
        picked = False
        for i in range(500):
            screen = self.screen()
            if screen == "CB2_Overworld":
                break
            task_names = {self.functions.get(self.u32("gTasks", 40 * t) & ~1) for t in range(16) if self.emu.read(tasks + 40 * t + 4, 1)[0]}
            if i % 12 == 0:
                self.shot(f"ngplus-speech-{i:03d}")
            if "NamingScreen" in screen:
                self.press("START", release=20); self.press("A", release=40)
            elif "Task_NewGameBirchSpeech_ChooseType" in task_names and not picked:
                self.emu.command("wait 30")
                self.press("DOWN", (MENU_TYPES.index(self.type) + 1) % len(MENU_TYPES), release=10)
                self.shot("ngplus-type-list")
                self.press("A", release=30)
                picked = True
            else:
                self.press("A", hold=2, release=20)
        else:
            self.problems.append(f"new game plus: the speech never ended ({self.screen()})")
            return
        for _ in range(60):  # the truck stops and its door opens
            if self.var(0x4092):
                break
            self.emu.command("wait 30")
        for _ in range(8):
            self.press("RIGHT", hold=16, release=12)
        for i in range(12):
            self.emu.command("wait 60")
            if i < 3:
                self.shot(f"ngplus-arrival-{i}")
            self.press("B", release=20)
        self.shot("ngplus-home")
        done = self.var(0x40A8) | self.var(0x40B8) << 16
        if not picked or self.var(0x404E) in (0, old_type):
            self.problems.append(f"new game plus: the new type is {self.var(0x404E)} (was {old_type})")
        if done != 1 << old_type:
            self.problems.append(f"new game plus: finished types are {done:#x}, wanted bit {old_type}")
        if self.emu.read(self.u32("gSaveBlock1Ptr") + self.dex_at, 128) != caught or not any(caught):
            self.problems.append("new game plus: the Pokédex was not kept")
        if self.party() or any(self.flag(flag) for flag in self.badge_flags) or self.flag(FLAG_IDS["FLAG_SYS_GAME_CLEAR"]):
            self.problems.append(f"new game plus: party {self.party()}, Badges or the Champion flag were kept")
        if self.var(0x4092) != 7:
            self.problems.append(f"new game plus: the replay did not skip the moving-in scenes (state {self.var(0x4092)})")

    def flag(self, flag: int) -> bool:
        return bool(self.emu.read(self.u32("gSaveBlock1Ptr") + self.flags_at + flag // 8, 1)[0] >> flag % 8 & 1)

    def quest_log(self) -> None:
        """Two NPCs give their quests (once), then QUESTS in the start menu lists them and B gives control back."""
        for map_name, folder, npc, name in QUEST_GIVERS:
            flag = QUEST_FLAGS[name]
            self.warp(map_name)
            for visit in range(2):
                if not (self.walk_to(folder, npc) and self.walk_to(folder, npc)):  # the second one only turns: the first turn can be missed
                    break
                self.emu.command("wait 30")
                self.press("A", release=150)
                self.shot(f"quest-given-{name}-{visit}-0")
                self.press("A", release=150)
                self.shot(f"quest-given-{name}-{visit}-1")
                self.finish_scene(f"quest from {folder}")
                if visit == 0 and not self.flag(flag):
                    self.problems.append(f"quest log: {folder}'s NPC did not give the quest")
        self.set_flag(QUEST_FLAGS["FLAG_RECEIVED_COIN_CASE"])  # one done: it moves below the open ones
        entries = 6  # story, mentor, field moves, trials and the two given
        self.start_menu_lines()
        self.press("START", release=30)
        self.press("SELECT", release=120)   # SELECT still opens the quest log from the start menu
        texts = []
        for entry in range(entries):
            text = self.emu.read(self.emu.symbols["gStringVar4"], 600).split(b"\xff")[0]  # the page wraps it into lines
            texts.append(text)
            self.shot(f"quests-entry{entry}-0")
            for page in range(text.count(b"\xfe") // 4):  # four lines a page
                self.press("A", release=20)
                self.shot(f"quests-entry{entry}-{page + 1}")
            self.press("DOWN", release=20)
        if len(set(texts)) != len(texts) or not all(texts):
            self.problems.append(f"quest log: {len(set(texts))} different texts for {entries} entries")
        self.press("B", release=120)
        self.finish_scene("quest log")
        self.legends_row()

    def start_menu(self) -> tuple[list[str], str]:
        """Press START: the menu's lines by their MENU_ACTION_ names, and the one the cursor is on."""
        self.press("START", release=30)
        lines = [MENU_ACTIONS[action] for action in self.emu.read(MENU_LINES, self.emu.read(MENU_COUNT, 1)[0])]
        return lines, lines[self.emu.read(MENU_CURSOR, 1)[0]]

    def walk_menu(self, lines: list[str], line: str) -> None:
        """In the open start menu: UP or DOWN to a line."""
        steps = lines.index(line) - self.emu.read(MENU_CURSOR, 1)[0]
        self.press("DOWN" if steps > 0 else "UP", abs(steps), release=10)

    def start_menu_lines(self) -> None:
        """UI-009: START opens on POKéMON wherever the menu was left; QUESTS and CARD are lines that open their screens."""
        lines, on = self.start_menu()
        if on != "POKEMON":
            self.problems.append(f"start menu: it opens on {on}")
        self.shot("start-menu")
        self.walk_menu(lines, "SAVE")
        self.press("B", release=60)
        lines, on = self.start_menu()
        if on != "POKEMON":
            self.problems.append(f"start menu: left on SAVE, it opens again on {on}")
        self.walk_menu(lines, "PLAYER")
        self.press("A", release=150)
        self.shot("start-card")
        if self.screen() != "CB2_TrainerCard":
            self.problems.append(f"start menu: CARD opens {self.screen()}")
        self.press("B", release=150)
        on = lines[self.emu.read(MENU_CURSOR, 1)[0]]
        if on != "PLAYER":
            self.problems.append(f"start menu: back from the card the cursor is on {on}")
        self.press("B", release=60)
        lines, _ = self.start_menu()
        self.walk_menu(lines, "QUESTS")
        self.press("A", release=150)
        self.shot("start-quests")
        if self.screen() != "CB2_QuestLog":
            self.problems.append(f"start menu: QUESTS opens {self.screen()}")
        self.finish_scene("the start menu's lines")

    def legends_row(self) -> None:
        """With all Badges Next Step says "Press DOWN for LEGENDS": that entry is right under it, on the first page."""
        for flag in self.badge_flags:
            self.set_flag(flag)
        self.press("START", release=30)
        self.press("SELECT", release=120)
        shown = lambda: decode(self.emu.read(self.emu.symbols["gStringVar4"], 600))
        for row in range(4):  # rewards that wait come first
            if squash(shown()).startswith("victoryroad"):
                break
            self.press("DOWN", release=20)
        self.shot("quests-next-step-league")
        if "pressdownforlegends" not in squash(shown()):
            self.problems.append(f"quest log: Next Step with eight Badges is {shown()!r}")
        self.press("DOWN", release=20)
        self.shot("quests-legends")
        if not squash(shown()).startswith("legendsfaced0of3therearesixandanythreewilldo"):
            self.problems.append(f"quest log: LEGENDS is not right under Next Step: {shown()!r}")
        self.press("B", release=120)
        self.finish_scene("the log's legends")

    def talk(self, label: str, folder: str, npc: tuple[int, int], boxes: int = 10, step: bool = False, until: str | None = None) -> bool:
        """Warp next to an NPC (or below a trigger tile and step on it), talk through `boxes` text boxes, shot each.
        With `until`, say YES to everything and stop as soon as that screen opens (a battle, a menu)."""
        area, (x, y) = MapData(folder), npc
        sides = [(face, (x - dx, y - dy)) for face, (dx, dy) in (("UP", (0, -1)), ("DOWN", (0, 1)), ("LEFT", (-1, 0)), ("RIGHT", (1, 0)))
                 if area.walkable(x - dx, y - dy) and (x - dx, y - dy) not in area.objects]
        if not sides:
            self.problems.append(f"{label}: no free tile next to {npc} in {folder}")
            return False
        face, spot = sides[0]
        self.warp(json.loads(source(f"data/maps/{folder}/map.json"))["id"].removeprefix("MAP_"), spot)
        self.press(face, hold=16 if step else 2, release=12)
        if not step:
            self.press(face, hold=2, release=12)  # the first turn can be missed
            self.emu.command("wait 30")
            self.press("A", release=20)
        for i in range(boxes):
            self.emu.command("wait 110")
            if until and self.screen() == until:
                return True
            self.shot(f"{label}-{i:02d}")
            self.press("A", release=20)
        if until:
            self.problems.append(f"{label}: {until} never opened ({self.screen()})")
            return False
        self.finish_scene(label)
        return True

    def said_type(self, label: str, quiet: bool = False) -> bool:
        """Whether the last talk named the type (in gStringVar1); if not, a problem unless `quiet`."""
        said = self.emu.read(self.emu.symbols["gStringVar1"], len(self.type)) == bytes(0xBB + ord(c) - ord("A") for c in self.type)
        if not said and not quiet:
            self.problems.append(f"{label}: no line about the type")
        return said

    def ends_on(self, label: str, folder: str, npc: tuple[int, int], words: str, boxes: int) -> None:
        """Talk to someone, then check that the last message of the talk (still in gStringVar4) ends on `words`."""
        self.emu.write(self.emu.symbols["gStringVar4"], b"\xff")
        if not self.talk(label, folder, npc, boxes):
            return
        said = decode(self.emu.read(self.emu.symbols["gStringVar4"], 600))
        if not squash(said).endswith(squash(words)):
            self.problems.append(f"{label}: the talk ends {said[-90:]!r}, not on {words!r}")

    def petalburg_doors(self) -> None:
        """A shut door says what opens it: Dad at the entrance's doors before the challenge, the trainer at a room's."""
        state = self.var(VAR_PETALBURG_GYM_STATE)
        randall = TRAINER_FLAGS.start + TRAINER_IDS["RANDALL"]
        self.set_flag(randall, False)
        self.var(VAR_PETALBURG_GYM_STATE, 2)
        self.ends_on("door-father", "PetalburgCity_Gym", (1, 105), "This door is locked. Talk to your father first.", 1)
        self.var(VAR_PETALBURG_GYM_STATE, 6)
        self.ends_on("door-room", "PetalburgCity_Gym", (1, 79), "It opens when you beat this room's TRAINER.", 1)
        self.set_flag(randall)
        self.var(VAR_PETALBURG_GYM_STATE, state)

    def dock(self) -> None:
        """Dock says where Capt. Stern is, the first time and after."""
        flags = self.badge_flags[BADGE_PLACE["MIND"]], PEOPLE["FLAG_DOCK_REJECTED_DEVON_GOODS"], PEOPLE["FLAG_DELIVERED_DEVON_GOODS"]
        for flag in flags:
            self.set_flag(flag, False)
        self.next_step("before dock")
        # As many A presses as there are boxes: one more would start the talk again.
        self.ends_on("dock-first", "SlateportCity_SternsShipyard_1F", (5, 5), "Could you take that to CAPT. STERN for me?", 9)
        self.ends_on("dock-again", "SlateportCity_SternsShipyard_1F", (5, 5), "Could you deliver that parcel to him there?", 2)
        self.next_step("dock")
        self.set_flag(flags[0])

    def people(self) -> None:
        """The story pass: Mom, a townsperson, Wally's two meetings, Sootopolis's shore, Mt. Pyre and the epilogue."""
        self.petalburg_doors()
        self.dock()
        for flag in ("FLAG_HIDE_SOOTOPOLIS_CITY_LEADERS", "FLAG_HIDE_MT_PYRE_SUMMIT_MAXIE", "FLAG_HIDE_MT_PYRE_SUMMIT_ARCHIE",
                     "FLAG_HIDE_LITTLEROOT_TOWN_BIRCHS_LAB_RIVAL", "FLAG_MET_WALLY_FORTREE", "FLAG_MET_WALLY_MOSSDEEP",
                     "FLAG_MENTOR_SAID_GOODBYE", "FLAG_SYS_GAME_CLEAR"):
            self.set_flag(PEOPLE[flag], False)
        self.set_flag(PEOPLE["FLAG_DEFEATED_WALLY_MAUVILLE"])
        self.set_flag(self.badge_flags[BADGE_PLACE["BALANCE"]], False)  # Mom's own line, not the one after Dad's badge
        if self.talk("mom", "LittlerootTown_BrendansHouse_1F", (2, 6), 6):
            self.said_type("Mom")
        self.set_flag(self.badge_flags[BADGE_PLACE["BALANCE"]])
        # She wanders a tile up and down, so the talk can find her gone: try again (two misses in a row were 1 in 18).
        for attempt in range(3):
            self.emu.write(self.emu.symbols["gStringVar1"], b"\xff")  # Mom's line left the type there
            if not self.talk("town-rustboro", "RustboroCity", (22, 34), 5):
                break
            if self.said_type("Rustboro's townsperson", quiet=attempt < 2):
                break
        for town, flag in (("Fortree", "FLAG_MET_WALLY_FORTREE"), ("Mossdeep", "FLAG_MET_WALLY_MOSSDEEP")):
            if self.talk(f"wally-{town.lower()}", f"{town}City_PokemonCenter_1F", (9, 5), 12):
                self.said_type(f"Wally in {town}")
                if not self.flag(PEOPLE[flag]):
                    self.problems.append(f"Wally in {town}: the meeting was not recorded")
        self.set_flag(PEOPLE["FLAG_NURSE_SAW_TYPE"], False)
        self.warp("FORTREE_CITY_POKEMON_CENTER_1F", (7, 4))  # in front of the Nurse's counter
        self.press("UP", hold=2, release=12)
        self.press("A", release=20)
        for i in range(3):
            self.emu.command("wait 110")
            self.shot(f"nurse-{i:02d}")
            self.press("A", release=20)
        self.said_type("the first Nurse")
        self.finish_scene("the Nurse")  # B: no healing
        # Type quests: the old Trainer in Lilycove is shown the Lv91 lead at once, Rustboro's fan waits for a third kind.
        for town, key, done in (("Lilycove", "LEVEL", True), ("Rustboro", "KINDS", len(self.party()) >= 3)):  # the guardians are three more kinds
            self.set_flag(PEOPLE[f"FLAG_QUEST_{key}"], False)
            self.set_flag(PEOPLE[f"FLAG_QUEST_{key}_DONE"], False)
            if self.talk(f"quest-{key.lower()}", f"{town}City_PokemonCenter_1F", (12, 5), 10):
                if not done:  # a reward's "Obtained…" box takes the string the type was in
                    self.said_type(f"the type quest in {town}")
                if not self.flag(PEOPLE[f"FLAG_QUEST_{key}"]) or self.flag(PEOPLE[f"FLAG_QUEST_{key}_DONE"]) != done:
                    self.problems.append(f"the type quest in {town}: given {self.flag(PEOPLE[f'FLAG_QUEST_{key}'])}, done {self.flag(PEOPLE[f'FLAG_QUEST_{key}_DONE'])}")
        # Rewards in the log: with 32 kinds caught and the old Trainer's quest open again, both entries lead the
        # list with a REWARD mark and say who to visit; Prof. Birch then hands over the first Pokédex reward.
        for name in ("FLAG_QUEST_LEVEL_DONE", "FLAG_HIDE_LITTLEROOT_TOWN_BIRCHS_LAB_BIRCH", "FLAG_HIDE_LITTLEROOT_TOWN_BIRCHS_LAB_UNKNOWN_0x380"):
            self.set_flag(PEOPLE[name], False)
        self.set_flag(PEOPLE["FLAG_SYS_POKEDEX_GET"])
        self.emu.write(self.u32("gSaveBlock1Ptr") + self.dex_at, b"\xff" * 4)
        self.var(0x409D, 0)  # VAR_MONOTYPE_DEX_REWARDS
        self.var(0x40D3, 6)  # VAR_DEX_UPGRADE_JOHTO_STARTER_STATE: the lab is quiet
        self.warp("LITTLEROOT_TOWN_PROFESSOR_BIRCHS_LAB", (6, 6))
        self.press("START", release=30)
        self.press("SELECT", release=40)  # QUESTS
        self.shot("rewards-00-list")
        for entry in range(2):
            self.press("DOWN", entry, release=10)
            self.press("A", release=150)
            self.shot(f"rewards-entry{entry}-0")
            with Image.open(self.sheet[-1][1]) as picture:  # the page's orange mark (INK_REWARD), 13 pixels a row
                if picture.convert("RGB").getpixel((224, 20 + 13 * entry)) != (222, 115, 16):
                    self.problems.append(f"quest log: entry {entry} is not marked REWARD")
            self.press("A", release=150)  # \l scrolls
            self.shot(f"rewards-entry{entry}-1")
            self.press("A", release=60)
        self.press("B", release=30)
        self.finish_scene("the log with rewards")
        if self.talk("birch-reward", "LittlerootTown_ProfessorBirchsLab", (6, 4), 5) and self.var(0x409D) != 1:
            self.problems.append(f"Prof. Birch gave {self.var(0x409D)} Pokédex rewards for 32 kinds caught")
        self.set_flag(PEOPLE["FLAG_QUEST_LEVEL_DONE"])
        # Wally's catching lesson, skipped (B answers NO); the scene goes on in the Gym.
        states = self.var(0x4057), self.var(0x4085)  # VAR_PETALBURG_CITY_STATE, VAR_PETALBURG_GYM_STATE
        self.set_flag(PEOPLE["FLAG_HIDE_PETALBURG_CITY_WALLY"], False)
        self.set_flag(PEOPLE["FLAG_HIDE_PETALBURG_GYM_WALLY"], False)  # as the Gym scene before the lesson leaves it
        self.var(0x4057, 2)
        self.warp("PETALBURG_CITY", (15, 8))
        for i in range(30):
            self.emu.command("wait 110")
            self.shot(f"lesson-{i:02d}")
            self.press("B", release=20)
        self.finish_scene("Wally's lesson")
        if self.var(0x4057) != 3:
            self.problems.append("Wally's lesson: the scene did not finish")
        self.next_step("Wally's lesson")
        self.var(0x4057, states[0]); self.var(0x4085, states[1])
        self.var(0x405E, 0)  # VAR_SOOTOPOLIS_CITY_STATE: no scene starts
        # Norman with one to three Badges says what opens his doors (gym states 3 to 5; he stands at the entrance).
        for badges in (1, 2, 3):
            for badge, flag in enumerate(self.badge_flags):
                self.set_flag(flag, badge < badges)
            self.var(VAR_PETALBURG_GYM_STATE, badges + 2)
            self.ends_on(f"norman-{badges}-badges", "PetalburgCity_Gym", (4, 107), "Those doors open at four BADGES. I'll battle you then.", 9)  # 9: his last box on the sheet
        self.var(VAR_PETALBURG_GYM_STATE, states[1])
        for flag in self.badge_flags:
            self.set_flag(flag)
        # As the Institute is by Badge 8: Team Aqua gone, the scientist at (4, 6).
        aqua = flag_ids("FLAG_HIDE_ROUTE_119_TEAM_AQUA")["FLAG_HIDE_ROUTE_119_TEAM_AQUA"]
        institute, hidden_aqua = self.var(VAR_WEATHER_INSTITUTE_STATE), self.flag(aqua)
        self.var(VAR_WEATHER_INSTITUTE_STATE, 1)
        self.set_flag(aqua)
        self.castform_gift()  # first: until he has given it, that is all he talks of
        # The weather scientist's storm, on land and at sea: the last box says that it waits for the player.
        for flag in ("FLAG_DEFEATED_GROUDON", "FLAG_DEFEATED_KYOGRE"):
            self.set_flag(ROAD[flag], False)
        for label, location, words in (("storm-land", 1, "No hurry: the drought stays until you have caught or beaten what's inside."),
                                       ("storm-sea", 9, "No hurry: the rain stays until you have caught or beaten what's below.")):
            self.var(VAR_ABNORMAL_WEATHER_LOCATION, location)
            self.ends_on(label, "Route119_WeatherInstitute_2F", (4, 6), words, 6)
        self.var(VAR_ABNORMAL_WEATHER_LOCATION, 0)
        self.var(VAR_WEATHER_INSTITUTE_STATE, institute)
        self.set_flag(aqua, hidden_aqua)
        if self.talk("sootopolis-mentor", "SootopolisCity", (45, 33), 4):
            self.said_type("the mentor in Sootopolis")
        for name, tile in (("norman", (44, 42)), ("winona", (46, 43)), ("flannery", (48, 42)), ("wattson", (47, 44))):
            self.talk(f"sootopolis-{name}", "SootopolisCity", tile, 6)
        self.var(0x40B9, 2)  # VAR_MT_PYRE_STATE: Maxie and Archie have come to return the Orbs
        if self.talk("mt-pyre", "MtPyre_Summit", (23, 9), 22, step=True):
            self.said_type("Maxie at Mt. Pyre")
            if self.var(0x40B9) != 3:
                self.problems.append("Mt. Pyre: the Orb scene did not finish")
        self.set_flag(PEOPLE["FLAG_SYS_GAME_CLEAR"])
        if self.talk("mentor-goodbye", "LittlerootTown", (9, 7), 5):
            self.said_type("the mentor's goodbye")
            if not self.flag(PEOPLE["FLAG_MENTOR_SAID_GOODBYE"]):
                self.problems.append("the mentor's goodbye was not recorded")
            self.next_step("mentor-goodbye")
        self.set_flag(PEOPLE["FLAG_BIRCH_CLOSED_STUDY"], False)
        self.var(0x40D3, 6)
        if self.talk("birch-study", "LittlerootTown_ProfessorBirchsLab", (6, 4), 9):  # the Champion hears what the study found
            self.said_type("Prof. Birch's study")
            if not self.flag(PEOPLE["FLAG_BIRCH_CLOSED_STUDY"]):
                self.problems.append("Prof. Birch's study: the scene was not recorded")
            self.next_step("birch-study")
        self.encounter("rival-rematch", "LittlerootTown_ProfessorBirchsLab", (5, 10), False, {0x40D3: 6}, False)  # VAR_DEX_UPGRADE_JOHTO_STARTER_STATE
        self.set_flag(PEOPLE["FLAG_SYS_GAME_CLEAR"], False)

    def castform_gift(self) -> None:
        """The scientist's CASTFORM: a type that can't use it then hears that the exchange aide takes it (TXT-030)."""
        received = flag_ids("FLAG_RECEIVED_CASTFORM")["FLAG_RECEIVED_CASTFORM"]
        self.set_flag(received, False)
        count = len(self.party())
        self.emu.write(self.emu.symbols["gStringVar4"], b"\xff")
        self.warp("ROUTE119_WEATHER_INSTITUTE_2F", (5, 6))
        self.press("LEFT", hold=2, release=12)
        self.press("LEFT", hold=2, release=12)  # the first turn can be missed
        self.emu.command("wait 30")
        self.press("A", release=20)
        self.read_text("castform", 14)  # B: no nickname
        self.finish_scene("castform")
        said = decode(self.emu.read(self.emu.symbols["gStringVar4"], 600))
        words = "go ahead and take it." if self.type == "NORMAL" else "and gives you one that is."
        if not squash(said).endswith(squash(words)):
            self.problems.append(f"castform: the talk ends {said[-90:]!r}, not on {words!r}")
        if not self.flag(received):
            self.problems.append("castform: the gift was not given")
        self.emu.write(self.emu.symbols["gParties"] + count * gba.POKEMON_SIZE, bytes(gba.POKEMON_SIZE))  # NORMAL's joined the party
        self.emu.write(self.emu.symbols["gPartiesCount"], bytes([count]))

    def petalburg_gift(self) -> None:
        """The aide in Petalburg gives the thin types one Pokémon for nothing, once, before the first Badge; the others
        only hear of the exchange."""
        folder, aide, flag = "PetalburgCity_PokemonCenter_1F", (13, 3), PEOPLE["FLAG_RECEIVED_PETALBURG_GIFT"]
        badges = [self.flag(badge) for badge in self.badge_flags]
        for badge in self.badge_flags:
            self.set_flag(badge, False)
        self.set_flag(flag, False)
        made, before = self.var(0x40BB), len(self.party())  # VAR_MONOTYPE_EXCHANGES
        self.set_flag(STORY_IDS["FLAG_VISITED_RUSTBORO_CITY"], False)  # the run has been there: Next Step would be past it
        if self.type in GIFT_TYPES:
            self.next_step("before the gift")
        self.warp("PETALBURG_CITY_POKEMON_CENTER_1F", (aide[0] - 1, aide[1]))
        self.press("RIGHT", hold=2, release=12)
        self.press("RIGHT", hold=2, release=12)
        self.emu.command("wait 30")
        self.press("A", release=20)
        for i in range(10):  # his two boxes, the list's first Pokémon, YES
            if self.flag(flag):
                break
            self.emu.command("wait 110")
            self.shot(f"gift-{i:02d}" + ("-room" if i in (2, 3) else ""))
            self.press("A", release=20)
        for i in range(4):
            self.emu.command("wait 110")
            self.shot(f"gift-done-{i:02d}")
            self.press("B", release=20)
        self.finish_scene("petalburg gift")
        self.next_step("petalburg gift")
        wanted = self.type in GIFT_TYPES
        if self.flag(flag) != wanted or len(self.party()) != before + wanted:
            self.problems.append(f"petalburg gift: {'none came' if wanted else 'a type that gets none was given one'} (party {self.party()})")
        elif wanted and not (self.party()[-1].count("Lv5") and self.type in self.party()[-1].upper()):
            self.problems.append(f"petalburg gift: it is {self.party()[-1]}, not a Lv5 {self.type} type")
        if self.var(0x40BB) != made:
            self.problems.append("petalburg gift: it was counted as an exchange")
        if wanted and self.flag(flag):  # once: the second talk is the usual aide's, about the exchange
            if self.talk("gift-again", folder, aide, 4):
                self.said_type("Petalburg's aide after the gift")
            if len(self.party()) != before + 1:
                self.problems.append("petalburg gift: it came twice")
        self.emu.write(self.emu.symbols["gParties"] + before * gba.POKEMON_SIZE, bytes(gba.POKEMON_SIZE))  # it leaves again
        self.emu.write(self.emu.symbols["gPartiesCount"], bytes([before]))
        for badge, on in zip(self.badge_flags, badges):
            self.set_flag(badge, on)

    def storm_by_the_den(self) -> None:
        """The legendary storm's west cave on Route 118 (the totem den's old place, BUG-015) is the base game's: it can
        be entered while a totem waits, and the storm's end leaves a shut rock wall."""
        x, y = min((w["x"], w["y"]) for w in json.loads(source("data/maps/Route118/map.json"))["warp_events"] if w["dest_map"] == "MAP_TERRA_CAVE_ENTRANCE")
        self.var(VAR_ABNORMAL_WEATHER_LOCATION, STORM_ROUTE_118_WEST)
        self.warp("ROUTE118", (x, y + 1))
        self.shot("den-storm")
        self.press("UP", hold=16, release=200)
        if self.map() != MAPS["TERRA_CAVE_ENTRANCE"]:
            self.problems.append("totem den: the storm's west cave on Route 118 cannot be entered")
        self.var(VAR_SHOULD_END_ABNORMAL_WEATHER, 1)
        self.warp("ROUTE118", (x, y + 1))
        self.finish_scene("the storm's end on Route 118")
        self.shot("den-storm-over")
        width, tiles = self.u32("gBackupMapLayout"), self.u32("gBackupMapLayout", 8)
        for row, wall in ((y - 1, 0x7C), (y, 0x79)):  # METATILE_General_RockWall_RockBase, _GrassBase; +7: the map's border (MAP_OFFSET)
            now, = struct.unpack("<H", self.emu.read(tiles + 2 * ((row + 7) * width + x + 7), 2))
            if now & 0x3FF != wall or not now & 0xC00:
                self.problems.append(f"totem den: after the storm there is no rock wall at {(x, row)}")
        self.var(VAR_ABNORMAL_WEATHER_LOCATION, 0)

    def map_colours(self) -> bytes:
        """The palettes of the map's tiles as they are shown (twelve)."""
        return self.emu.read(self.emu.symbols["gPlttBufferFaded"], 12 * 32)

    def tint(self) -> bytes:
        """The time of day's tint on an outdoor map (gTimeBlend: where from, where to, how far)."""
        return self.emu.read(self.emu.symbols["gTimeBlend"], 12)

    def back_in_same_colours(self, come_back) -> bool:
        """Whether a shaded place looks the same on coming back as it was left; a plain fadescreen put the shade on
        twice (BUG-016). The time of day tints the place too: steady by day and by night, a step every minute in the
        morning and at dusk. A step between the two looks was once read as the fault (Dark, Dec 29). So where the tint
        is moving, the first look waits for its next step, which leaves a minute for both; and where it moved all the
        same, the run says that the looks were not compared instead of reporting a fault."""
        tint = self.tint()
        if tint[0:4] != tint[4:8]:  # between two times of day
            for _ in range(140):
                if self.tint() != tint:
                    break
                self.emu.command("wait 300")
                time.sleep(0.5)
            self.emu.command("wait 60")
        left, tint = self.map_colours(), self.tint()
        come_back()
        if self.map_colours() == left:
            return True
        if self.tint() != tint:
            print(f"{self.type} colours not compared: the time of day's tint moved between the two looks", flush=True)
            return True
        return False

    def den_doors(self) -> None:
        """Through the gap in Route 118's trees into the totem den, and out again."""
        gap = next(w for w in json.loads(source("data/maps/Route118/map.json"))["warp_events"] if w["dest_map"] == "MAP_TOTEM_DEN")
        self.warp("ROUTE118", (gap["x"], gap["y"] + 3))
        self.shot("den-gap")
        self.press("UP", times=4, hold=16, release=10)
        self.emu.command("wait 200")
        self.shot("den-inside")
        if self.map() != MAPS["TOTEM_DEN"]:
            self.problems.append("totem den: the gap in the trees on Route 118 does not lead in")
            return
        self.press("DOWN", times=2, hold=16, release=10)
        self.emu.command("wait 200")
        self.shot("den-outside")
        if self.map() != MAPS["ROUTE118"] or self.position() != (gap["x"], gap["y"] + 1):
            self.problems.append(f"totem den: the way out does not end before the gap ({self.position()})")

    def systems(self) -> None:
        """Petalburg's gift, P7: the totem den's daily fight behind Route 118's trees, then the exchange center's aide."""
        # The steps below read "once a day" flags. The game clears them when its clock passes midnight, and on a slow
        # machine that fell into this scene (a rematch "not closed for the day"). A day count the clock cannot reach
        # holds the day still; the real count goes back at the end, so a midnight in between is caught up afterwards.
        days = self.var(VAR_DAYS)
        self.var(VAR_DAYS, 0xFFFF)
        try:
            self.systems_steps()
        finally:
            self.var(VAR_DAYS, days)

    def systems_steps(self) -> None:
        self.petalburg_gift()
        mentor = next((o["x"], o["y"]) for o in json.loads(source("data/maps/TotemDen/map.json"))["object_events"] if o["script"] == "Common_EventScript_DenMentor")
        if sum(self.flag(flag) for flag in self.badge_flags) < 3:  # before the den opens, nobody stands in it
            self.warp("TOTEM_DEN", (mentor[0], mentor[1] + 1))
            self.press("UP", hold=2, release=12)
            self.press("A", release=60)
            if self.emu.read(FIELD_LOCK, 1)[0]:
                self.problems.append("totem den: the mentor is there before the third badge")
                self.finish_scene("den mentor, early")
        for flag in self.badge_flags[:3]:
            self.set_flag(flag)
        self.set_flag(PEOPLE["FLAG_DAILY_TOTEM_DEN"], False)
        totem = next(o for o in json.loads(source("data/maps/TotemDen/map.json"))["object_events"] if o["script"] == "Common_EventScript_DenTotem")
        sign = next((b["x"], b["y"]) for b in json.loads(source("data/maps/Route118/map.json"))["bg_events"] if b.get("script") == "Route118_EventScript_DenSign")
        if self.talk("den-sign", "Route118", sign, 5):
            self.said_type("the totem den's sign")
        if self.talk("den-mentor", "TotemDen", mentor, 4):  # without a Bottle Cap the mentor explains Hyper Training
            self.said_type("the mentor at the den")
        self.storm_by_the_den()
        self.den_doors()
        self.warp("TOTEM_DEN", (totem["x"], totem["y"] + 1))
        self.press("UP", hold=2, release=12)
        self.press("UP", hold=2, release=12)
        self.shot("den-00-room")
        self.press("A", release=120)
        self.shot("den-01")
        for _ in range(200):
            if self.screen() == "BattleMainCB2":
                break
            self.press("B", hold=2, release=30)
        else:
            self.problems.append("totem den: no battle started")
            return
        self.emu.command("wait 200")
        self.shot("den-02-battle")
        self.fight()
        for _ in range(100):
            if self.screen() == "CB2_Overworld":
                break
            self.press("B", hold=2, release=20)
        self.read_text("den", 6)
        self.finish_scene("totem den")
        self.shot("den-09-room")
        if not self.flag(PEOPLE["FLAG_DAILY_TOTEM_DEN"]):
            self.problems.append("totem den: beating the totem did not close the den for the day")
        # come back the same day: the ring is empty
        same = self.back_in_same_colours(lambda: self.warp("TOTEM_DEN", (totem["x"], totem["y"] + 1)))
        self.shot("den-10-gone")
        if not same:
            self.problems.append("totem den: after the win the den was left in other colours (its shade, put on twice)")
        self.press("UP", hold=16, release=10)
        if self.position() != (totem["x"], totem["y"]):
            self.problems.append("totem den: something still stands in the ring after today's totem is gone")
        # The exchange: with nothing to send, the aide explains.
        if self.talk("exchange-explain", "OldaleTown_PokemonCenter_1F", (13, 3), 4):
            self.said_type("the exchange aide")
        # Three copies of the starter in the PC, under a run type the starter lacks, are three Pokémon the aide takes.
        donor = self.emu.read(self.emu.symbols["gParties"] + gba.POKEMON_SIZE, self.box_mon_size)
        for slot in range(3):
            self.emu.write(self.u32("gPokemonStoragePtr") + self.boxes_at + slot * self.box_mon_size, donor)
        real, before = self.var(0x404E), len(self.party())  # VAR_MONOTYPE
        self.var(0x404E, next(number for number, name in ((1, "NORMAL"), (6, "ROCK"), (9, "STEEL")) if name not in self.party()[1]))
        self.warp("OLDALE_TOWN_POKEMON_CENTER_1F", (12, 3))
        self.press("RIGHT", hold=2, release=12)
        self.press("RIGHT", hold=2, release=12)
        self.emu.command("wait 30")
        self.var(0x40BB, 0)  # VAR_MONOTYPE_EXCHANGES: none made yet
        for i in range(16):  # the offer, YES, the list's first Pokémon, YES
            if self.screen() == "CB2_PokeStorage":
                break
            self.shot(f"exchange-{i:02d}")
            self.press("A", release=120)
        self.emu.command("wait 120")
        for pick in range(3):  # one visit to the PC: the next one over, A for its menu, A on SELECT, A past "1 of 3 picked"
            if self.screen() != "CB2_PokeStorage":
                self.problems.append(f"exchange: the PC closed before pick {pick + 1} ({self.screen()})")
                break
            self.press("RIGHT", min(pick, 1), release=20)
            self.shot(f"exchange-pick{pick}-0-room")
            self.press("A", release=60)
            self.press("A", release=60)
            self.shot(f"exchange-pick{pick}-1-room")
            if pick < 2:
                self.press("A", release=30)
        self.emu.command("wait 240")
        for i in range(8):  # are you sure, the fanfare, thanks
            self.shot(f"exchange-done-{i:02d}")
            self.press("A", release=120)
        self.finish_scene("exchange")
        boxes = self.emu.read(self.u32("gPokemonStoragePtr") + self.boxes_at, 3 * self.box_mon_size)
        if any(boxes) or len(self.party()) != before + 1:
            self.problems.append(f"exchange: three for one failed (box bytes left: {any(boxes)}, party {self.party()})")
        if self.var(0x40BB) != 1:
            self.problems.append(f"exchange: {self.var(0x40BB)} counted, not 1")
        self.var(0x40BB, 9)  # as many as the Badges allow at most: the aide has none left
        if self.talk("exchange-none", "OldaleTown_PokemonCenter_1F", (13, 3), 4):
            self.finish_scene("exchange, none left")
        self.var(0x40BB, 0)
        self.var(0x404E, real)
        self.emu.write(self.emu.symbols["gParties"] + before * gba.POKEMON_SIZE, bytes(gba.POKEMON_SIZE))  # the test's Pokémon leaves again
        self.emu.write(self.emu.symbols["gPartiesCount"], bytes([before]))
        # From Badge 8 on (the run holds all eight), Roxanne's daily rematch pays a Bottle Cap, and the mentor at the den trains a stat for it.
        self.set_flag(PEOPLE["FLAG_DAILY_GYM_REMATCH_1"], False)
        self.set_flag(TRAINER_FLAGS.start + TRAINER_IDS["ROXANNE_1"])  # TRAINER_FLAGS_START: she was beaten for the badge
        for leader in ("BRAWLY", "WATTSON", "FLANNERY", "NORMAN", "WINONA", "TATE_AND_LIZA", "JUAN"):
            self.set_flag(TRAINER_FLAGS.start + TRAINER_IDS[leader + "_5"])  # she is the last of the eight: a Gold Bottle Cap too
        self.set_flag(TRAINER_FLAGS.start + TRAINER_IDS["ROXANNE_5"], False)
        self.set_flag(PEOPLE["FLAG_RECEIVED_GOLD_BOTTLE_CAP"], False)
        if self.talk("rematch", "RustboroCity_Gym", (5, 2), 14, until="BattleMainCB2"):
            self.emu.command("wait 200")
            self.shot("rematch-battle")
            self.fight()
            for _ in range(100):
                if self.screen() == "CB2_Overworld":
                    break
                self.press("B", hold=2, release=20)
            self.read_text("rematch-won", 8)
            self.finish_scene("gym rematch")
            if not self.flag(TRAINER_FLAGS.start + TRAINER_IDS["ROXANNE_5"]):
                self.problems.append("gym rematch: the win was not counted for the quest log")
            if not self.flag(PEOPLE["FLAG_DAILY_GYM_REMATCH_1"]):
                self.problems.append("gym rematch: winning did not close it for the day")
        self.set_flag(TRAINER_FLAGS.start + TRAINER_IDS["ROXANNE_1"], False)  # the boss scene fights her for the badge
        # Once his Gym is the rematch Gym (state 8) Norman's script takes its own way in: one a day there too.
        state = self.var(VAR_PETALBURG_GYM_STATE)
        self.var(VAR_PETALBURG_GYM_STATE, 8)
        self.set_flag(PEOPLE["FLAG_DAILY_GYM_REMATCH_5"])  # today's is done
        before = len(self.problems)
        if self.talk("norman-done", "PetalburgCity_Gym", (4, 2), 14, until="BattleMainCB2"):
            self.problems.append("gym rematch: Norman gave a second one the same day")
            self.fight()
        else:
            del self.problems[before:]  # no battle is what is wanted
        self.finish_scene("norman, done for today")
        self.set_flag(PEOPLE["FLAG_DAILY_GYM_REMATCH_5"], False)
        self.var(VAR_PETALBURG_GYM_STATE, state)
        for label in ("hyper-gold", "hyper"):  # the Gold Bottle Cap is offered first: all six stats, no menu
            if not self.talk(label, "TotemDen", mentor, 6, until="CB2_UpdatePartyMenu"):
                continue
            self.emu.command("wait 60")
            for _ in range(20):  # the first Pokémon
                if self.screen() == "CB2_Overworld":
                    break
                self.press("A", release=40)
            self.emu.command("wait 90")
            self.shot(label + "-stat")
            self.press("A", release=110)  # HP
            self.shot(label + "-done")
            self.finish_scene(label)
            # Not checked here: that the Bottle Cap is spent (a stat with a perfect IV keeps it; test/monotype/shops.c has the rule).
        # Last, because the Egg takes a party slot the exchange needs.
        # Prof. Birch's Pokédex scene also gives the Exp. Share, switched on (FLAG_EXP_SHARE, 0x20).
        self.set_flag(0x20, False)
        self.var(0x4084, 4)  # VAR_BIRCH_LAB_STATE: the rival is beaten, the Pokédex waits
        hidden = [flag for flag in ("FLAG_HIDE_LITTLEROOT_TOWN_BIRCHS_LAB_RIVAL", "FLAG_HIDE_LITTLEROOT_TOWN_BIRCHS_LAB_BIRCH") if self.flag(PEOPLE[flag])]
        for flag in hidden:  # the scene moves both
            self.set_flag(PEOPLE[flag], False)
        self.warp("LITTLEROOT_TOWN_PROFESSOR_BIRCHS_LAB")
        for i in range(45):
            self.emu.command("wait 90")
            if i % 5 == 0:
                self.shot(f"pokedex-{i:02d}")
            self.press("A", release=20)
        self.finish_scene("pokedex")
        for flag in hidden:
            self.set_flag(PEOPLE[flag])
        if not self.flag(0x20):
            self.problems.append("pokedex: the Exp. Share was not given switched on")
        # Mr. Stone's thanks for the letter: an Egg of the type (FLAG_DELIVERED_STEVEN_LETTER 0xBD, FLAG_RECEIVED_EXP_SHARE 0x110).
        self.set_flag(0xBD)
        self.set_flag(0x110, False)
        self.var(0x408F, 1)  # VAR_DEVON_CORP_3F_STATE: the president has been met
        before = len(self.party())
        for stone in ((17, 5), (15, 5)):  # he stands in one of two places
            if not self.flag(0x110):
                self.talk("stone-egg", "RustboroCity_DevonCorp_3F", stone, 9)
        if len(self.party()) != before + 1 or not self.flag(0x110):
            self.problems.append("stone-egg: Mr. Stone gave no Egg")
        # The mentor's advice before a Gym (the owner, Dec 28: it was a TM): in the Gym city's Center while its Badge is missing,
        # once, and nothing is handed over. VAR_MONOTYPE_GYM_TIPS: bits 0-7 a TM handed over, 8-15 the advice heard.
        advised = re.search(r"\[TYPE_%s\] =\n    \{\n(.*?)\n    \}" % self.type, source("src/monotype/data/gym_advice.h"), re.S)[1].split("\n")
        self.var(VAR_MONOTYPE_GYM_TIPS, 0)
        for gym, folder, npc in ((1, "DewfordTown_PokemonCenter_1F", (6, 6)), (7, "SootopolisCity_PokemonCenter_1F", (6, 6))):
            self.set_flag(self.badge_flags[gym], False)
            self.emu.write(self.emu.symbols["gStringVar4"], b"\xff")
            self.talk(f"gym-tip-{gym}", folder, npc, 12)
            said = squash(decode(self.emu.read(self.emu.symbols["gStringVar4"], 1000)))
            for tm in re.findall(r"ITEM_TM_(\w+)", advised[gym]):
                if squash("can learn " + tm) not in said:
                    self.problems.append(f"gym tip {gym}: the mentor did not advise {tm} in {folder}: {said!r}")
            if self.var(VAR_MONOTYPE_GYM_TIPS) >> 8 & 1 << gym == 0 or self.var(VAR_MONOTYPE_GYM_TIPS) & 0xFF:
                self.problems.append(f"gym tip {gym}: heard and handed over are {self.var(VAR_MONOTYPE_GYM_TIPS):#x}")
            self.set_flag(self.badge_flags[gym])
        self.warp("DEWFORD_TOWN_POKEMON_CENTER_1F", (6, 7))
        self.press("UP", hold=2, release=12); self.press("A", release=60)
        if self.emu.read(FIELD_LOCK, 1)[0]:
            self.problems.append("gym tip: the mentor is in Dewford's Center after the advice and the Badge")
            self.finish_scene("gym tip, again")

    def finish_scene(self, what: str, shots: str | None = None, every: int = 30) -> None:
        """Press B until the game hands control back (script.c's sLockFieldControls)."""
        idle = 0
        for i in range(300 * 30 // every):
            if shots:
                self.shot(f"{shots}-{i:03d}")
            self.press("B", hold=2, release=every)
            idle = idle + 1 if self.screen() == "CB2_Overworld" and self.emu.read(FIELD_LOCK, 1)[0] == 0 else 0
            if idle == 3:
                return
        self.problems.append(f"{what}: the scene never ended ({self.screen()})")
        self.shot(f"{what.replace(' ', '-')}-stuck")

    def encounter(self, label: str, folder: str, tile: tuple[int, int], step: bool, variables: dict[int, int], line: bool) -> None:
        """A rival or Wally fight: talk to them, or step on the tile that starts their scene; say YES; win."""
        for var, value in variables.items():
            self.var(var, value)
        for flag in SHOWN.values():  # the story would have brought them out by now
            self.set_flag(flag, False)
        area, (x, y) = MapData(folder), tile
        sides = [(face, (x - dx, y - dy)) for face, (dx, dy) in (("UP", (0, -1)), ("DOWN", (0, 1)), ("LEFT", (-1, 0)), ("RIGHT", (1, 0)))
                 if area.walkable(x - dx, y - dy)]
        if not sides:
            self.problems.append(f"{label}: no free tile next to {tile} in {folder}")
            return
        face, spot = sides[0]
        self.warp(json.loads(source(f"data/maps/{folder}/map.json"))["id"].removeprefix("MAP_"), spot)
        for var, value in variables.items():
            self.var(var, value)
        for i in range(len(self.party())):  # the rival and Wally heal the team before every fight (BAL-025): walk in hurt
            self.emu.write(self.emu.symbols["gParties"] + i * gba.POKEMON_SIZE + 86, struct.pack("<H", 1))
        self.press(face, hold=16 if step else 2, release=12)
        self.press(face, hold=16 if step else 2, release=12)  # a second step, or the turn again: the first can be missed
        self.vs = False
        for i in range(80):
            if self.battle_begins():
                break
            self.emu.command("wait 50")
            self.shot(f"{label}-{i:02d}")
            self.press("A", release=20)  # A, not B: they ask whether to battle
        else:
            self.problems.append(f"{label}: no battle started")
            return
        if any(hp != most for hp, most in self.party_hp()):
            self.problems.append(f"{label}: the battle began with a hurt party, {self.party_hp()}")
        said = self.emu.read(self.emu.symbols["gStringVar1"], len(self.type))
        if line and said != bytes(0xBB + ord(c) - ord("A") for c in self.type):
            self.problems.append(f"{label}: no type line before the battle")
        self.fight()
        rival = [e[0] for e in RIVAL_AND_WALLY if e[0].startswith("rival")]
        rival.append("rival-rematch")  # in the lab, with Ever Grande's words
        fight = min(rival.index(label), 5) if label in rival else 0  # Route 103: the VS screen, but no words
        self.spoke(label, {"LAST": boss_text.RIVAL_SLIDES["LAST"][fight - 1]} if fight else {}, label in rival)
        for i in range(12):  # what they say after losing
            self.emu.command("wait 50")
            self.shot(f"{label}-after-{i:02d}")
            self.press("B", release=20)
        self.finish_scene(label)
        if label in NEXT_STEP:
            self.next_step(label)

    def mirage_tower(self) -> None:
        """MAP-001: the Mirage Tower stands in Route 111's desert, and is walked on foot: in at its door, over the
        solid path of the second floor, past a rock on the third and one on the fourth, to the fossils."""
        self.var(VAR_MIRAGE_TOWER_STATE, 0)  # it has not fallen
        door = next((w["x"], w["y"]) for w in json.loads(source("data/maps/Route111/map.json"))["warp_events"]
                    if w["dest_map"] == "MAP_MIRAGE_TOWER_1F")
        self.warp("ROUTE111", (door[0], door[1] + 1))
        self.shot("tower-desert")
        self.press("UP", hold=16, release=10)
        self.press("UP", hold=16, release=200)
        # each floor: the rock in the way, and the way up
        for floor, rock, up in (("1F", None, (15, 2)), ("2F", None, (18, 12)), ("3F", (3, 7), (2, 4)), ("4F", (6, 7), None)):
            folder = f"MirageTower_{floor}"
            if self.map() != MAPS[f"MIRAGE_TOWER_{floor}"]:
                self.problems.append(f"mirage tower: not on {floor} but on map {self.map()} at {self.position()}")
                return
            self.shot(f"tower-{floor}")
            if rock:
                if not self.walk_to(folder, rock):
                    return
                for _ in range(4):  # the question, YES, who uses Rock Smash
                    self.press("A", release=60)
                self.finish_scene(f"mirage tower: the rock on {floor}")
            if up:
                if not self.walk_to(folder, up, gone=(rock,)):
                    return
                # The turn toward the ladder can be a step onto it already (the player looked that way): then no more.
                x, y = self.position()
                if (x, y) != up:
                    step = {(0, -1): "UP", (0, 1): "DOWN", (-1, 0): "LEFT", (1, 0): "RIGHT"}[up[0] - x, up[1] - y]
                    self.press(step, hold=16, release=10)
                self.emu.command("wait 200")
        fossil = next((o["x"], o["y"]) for o in json.loads(source("data/maps/MirageTower_4F/map.json"))["object_events"]
                      if o["script"] == "MirageTower_4F_EventScript_RootFossil")
        if self.walk_to("MirageTower_4F", fossil, gone=((6, 7),)):
            self.shot("tower-fossils")
            self.press("A", release=60)
            if not self.emu.read(FIELD_LOCK, 1)[0]:
                self.problems.append("mirage tower: the fossil does not answer")
            self.finish_scene("mirage tower: the fossil, left alone")  # B answers NO

    def money(self) -> int:
        word = lambda block, at: struct.unpack("<I", self.emu.read(self.u32(block) + at, 4))[0]
        return word("gSaveBlock1Ptr", self.money_at) ^ word("gSaveBlock2Ptr", self.key_at)

    def map(self) -> tuple[int, int]:
        return tuple(self.emu.read(self.u32("gSaveBlock1Ptr") + 4, 2))  # location: map group, number

    def lose(self, label: str) -> bool:
        """Lose the battle that is starting (with only the lead: nobody to send out next) and read what follows up to
        a YES/NO question or the end of it. TRUE at a question."""
        self.losing = True
        self.fight()
        self.losing = False
        seen = 0
        for i in range(120):
            self.emu.command("wait 60")
            if "Task_HandleYesNoInput" in self.tasks():
                self.emu.command("wait 30")
                self.shot(f"{label}-ask")
                return True
            if self.screen() == "CB2_Overworld" and self.emu.read(FIELD_LOCK, 1)[0] == 0:
                seen += 1
                if seen == 3:
                    return False
                continue
            self.shot(f"{label}-{i:03d}")
            self.press("B", release=20)
        self.problems.append(f"{label}: the scene never ended ({self.screen()})")
        return False

    def challenge_roxanne(self, label: str) -> bool:
        folder, (bx, by) = BOSSES["ROXANNE_1"]
        self.warp("RUSTBORO_CITY_GYM", (bx, by + 1))
        self.emu.command("wait 60")
        self.press("UP", hold=2, release=12); self.press("A", release=30)
        for _ in range(60):
            if self.screen() == "BattleMainCB2":
                return True
            self.emu.command("wait 50")
            self.press("B", release=20)
        self.problems.append(f"{label}: no battle started")
        return False

    def heard_line(self, line: str) -> bool:
        return any(squash(line) in squash(text) for text in self.heard)

    def revenge(self) -> None:
        """After a lost Gym fight, the next try: the Pokemon that won is named as it comes out, its fall is revenge,
        and then it is forgotten. The game is put back as it was."""
        state = self.emu.folder / "before-revenge.state"
        self.emu.command(f"savestate {state}")
        self.strike = WATER_GUN  # (as in boss(): it takes all of Roxanne's)
        if self.challenge_roxanne("revenge"):
            self.fight()
            for what, line in (("the one that beat you was not named", "that beat you"), ("no REVENGE!", "REVENGE!"),
                               ("no word from the boss about the revenge", boss_text.REVENGE["MONOTYPE_MEMORY_ROXANNE"])):
                if not self.heard_line(line):
                    self.problems.append(f"revenge: {what}")
            self.finish_scene("revenge")  # (the variables can be read once the field is back)
            if self.var(VAR_MONOTYPE_BEATEN_BY_1):
                self.problems.append("revenge: still remembered")
        self.strike = STRUGGLE
        self.emu.command(f"loadstate {state}")

    def defeats(self) -> None:
        """A lost Gym fight: the mentor in the Center, no money gone, and back to the Gym's door (or not), and the next
        try names the Pokemon that won. A lost rival fight in Rustboro: the mentor speaks, the rival is still there, can be fought, and the one that won is
        named."""
        kept = self.emu.read(self.emu.symbols["gParties"], 6 * gba.POKEMON_SIZE)
        count = self.emu.read(self.emu.symbols["gPartiesCount"], 1)
        self.emu.write(self.emu.symbols["gParties"] + gba.POKEMON_SIZE, bytes(5 * gba.POKEMON_SIZE))
        self.emu.write(self.emu.symbols["gPartiesCount"], b"\x01")
        for flag in self.badge_flags:
            self.set_flag(flag, False)
        self.var(VAR_MONOTYPE_BEATEN_BY_1, 0)  # as if Roxanne had not won before
        for answer in ("yes", "no"):
            label = f"lost-{answer}"
            self.var(VAR_MONOTYPE_GYM_TIPS, 0)
            self.set_flag(TRAINER_FLAGS.start + TRAINER_IDS["ROXANNE_1"], False)
            self.warp("RUSTBORO_CITY_POKEMON_CENTER_1F")  # where a whiteout wakes from here on
            if answer == "yes":
                self.emu.write(self.emu.symbols["gStringVar4"], b"\xff")
                self.talk(f"{label}-guide", "RustboroCity_Gym", (3, 18), 8)
                said = decode(self.emu.read(self.emu.symbols["gStringVar4"], 200))
                if "strongestislv" not in squash(said):
                    self.problems.append(f"{label}: the Gym guide did not say the level: {said!r}")
            money = self.money()
            if not self.challenge_roxanne(label):
                break
            if not self.lose(label):
                self.problems.append(f"{label}: no mentor asking after the loss")
                break
            if self.heard_line("that beat you") != (answer == "no"):  # the second try is the one that remembers
                self.problems.append(f"{label}: the one that beat you was {'not named' if answer == 'no' else 'named with nothing lost'}")
            if self.money() != money:
                self.problems.append(f"{label}: the loss cost money ({money} to {self.money()})")
            if not self.var(VAR_MONOTYPE_BEATEN_BY_1):
                self.problems.append(f"{label}: the Pokemon that won was not kept")
            self.press("A" if answer == "yes" else "B", release=30)
            self.emu.command("wait 120")
            self.finish_scene(label)
            self.shot(f"{label}-room")
            where, spot = (MAPS["RUSTBORO_CITY"], (27, 20)) if answer == "yes" else (MAPS["RUSTBORO_CITY_POKEMON_CENTER_1F"], None)
            if self.map() != where or spot and self.position() != spot:
                self.problems.append(f"{label}: ended on map {self.map()} at {self.position()}")
        self.revenge()

        flags = flag_ids("FLAG_DEFEATED_RIVAL_RUSTBORO", "FLAG_MET_RIVAL_RUSTBORO", "FLAG_HIDE_RUSTBORO_CITY_RIVAL",
                         "FLAG_RECEIVED_POKENAV", "FLAG_VISITED_DEWFORD_TOWN")
        for name, flag in flags.items():
            self.set_flag(flag, name == "FLAG_RECEIVED_POKENAV")
        self.var(0x405A, 7)  # VAR_RUSTBORO_CITY_STATE: the rival waits
        money = self.money()
        if not self.talk("rival-lost", "RustboroCity", (16, 50), 30, until="BattleMainCB2"):
            return
        self.emu.write(self.emu.symbols["gStringVar4"], b"\xff")
        self.lose("rival-lost")  # no question: the talk has none
        said = decode(self.emu.read(self.emu.symbols["gStringVar4"], 200))
        if "whatyoucando" not in squash(said):
            self.problems.append(f"rival: no mentor after the loss: {said!r}")
        if self.money() != money:
            self.problems.append(f"rival: the loss cost money ({money} to {self.money()})")
        if self.flag(flags["FLAG_DEFEATED_RIVAL_RUSTBORO"]):
            self.problems.append("rival: a lost fight counted as won")
        self.emu.write(self.emu.symbols["gParties"], kept)
        self.emu.write(self.emu.symbols["gPartiesCount"], count)
        self.warp("ROUTE104_MR_BRINEYS_HOUSE")  # past this house the rival used to be gone
        if self.flag(flags["FLAG_HIDE_RUSTBORO_CITY_RIVAL"]):
            self.problems.append("rival: gone from Rustboro before the fight was won")
        if not self.talk("rival-again", "RustboroCity", (16, 50), 30, until="BattleMainCB2"):
            return
        self.fight()
        for what, line in (("was not named", "that beat you"), ("fell without REVENGE!", "REVENGE!"),
                           ("fell without a word from the rival", boss_text.REVENGE["MONOTYPE_MEMORY_RIVAL"])):
            if not self.heard_line(line):
                self.problems.append(f"rival: the one that beat you {what}")
        self.finish_scene("rival-again")
        if not self.flag(flags["FLAG_DEFEATED_RIVAL_RUSTBORO"]):
            self.problems.append("rival: the second fight did not count")
        self.var(VAR_MONOTYPE_BEATEN_BY_1, 0)  # the later Roxanne scene is a first try
        for flag in self.badge_flags:
            self.set_flag(flag)

    def contact_sheet(self) -> None:
        """All kept screenshots on one page, 6 across, text boxes only for the dialogue."""
        seen, tiles = None, []
        for label, path in self.sheet:
            image = Image.open(path).convert("RGB")
            tile = image if label.endswith(("room", "guardian", "battle", "lost")) else image.crop((0, 104, 240, 160))
            if tile.tobytes() == seen:  # the text had ended: the same box again
                continue
            seen = tile.tobytes()
            tiles.append(tile)
        across = 5  # every tile is a 240x56 cell; whole screens are shrunk to fit one
        sheet = Image.new("RGB", (across * 240, -(-len(tiles) // across) * 56), "black")
        for i, tile in enumerate(tiles):
            if tile.size == (240, 160):
                tile = tile.resize((84, 56))
            sheet.paste(tile, (i % across * 240 + (240 - tile.width) // 2, i // across * 56))
        out = Path(__file__).resolve().parent / "results" / "story"
        out.mkdir(parents=True, exist_ok=True)
        sheet.save(out / f"{self.type}.png")


def run(type_name: str, functions, move_power, scenes: str) -> list[str]:
    case = Run(type_name, functions, move_power)
    try:
        case.start()
        if any(problem.startswith("setup:") for problem in case.problems):
            # Seen once: the type menu took its keys before it was up, and a Poison run was played as Normal, 33
            # faults that were none. A game that starts wrong is started once more.
            case.emu.close()
            case = Run(type_name, functions, move_power)
            case.start()
        if "m" in scenes:
            case.mentor_introduced()
            for scene in range(6):
                case.mentor_scene(scene)
            case.late_mentor()
            case.mega_stone()
        if "t" in scenes:
            for stage in range(3):
                case.trial(stage)
            case.late_practice()
        if "q" in scenes:
            case.quest_log()
        if "s" in scenes:
            case.sky_pillar()
        if "p" in scenes:
            case.people()
        if "r" in scenes:
            for encounter in RIVAL_AND_WALLY:
                case.encounter(*encounter)
        if "x" in scenes:
            case.systems()
            case.mirage_tower()
        if "l" in scenes:
            case.league_road()
        if "d" in scenes:
            case.defeats()
        snapshot = case.emu.folder / "before-bosses.state"  # Wallace's win ends in the credits: New Game+ starts from here
        case.emu.command(f"savestate {snapshot}")
        if "b" in scenes:
            for name in ONLY_BOSSES or BOSS_NAMES:
                case.boss(name)
        case.problems.append("party: " + "; ".join(case.party()))
        if "n" in scenes:
            case.emu.command(f"loadstate {snapshot}")
            case.new_game_plus()  # last: it starts the game over
    except Exception as error:
        case.shot("error")
        case.problems.append(f"FAIL {type(error).__name__}: {error}")
    finally:
        case.contact_sheet()
        case.emu.close()
    return case.problems


def move_power_reader(rom: bytes, symbols: dict[str, int]):
    base = symbols["gMovesInfo"] - gba.ROM_START
    power = lambda stride, move: struct.unpack_from("<I", rom, base + stride * move + 8)[0] >> 23
    for stride in range(12, 128, 4):
        if [power(stride, m) for m in range(1, 6)] == [40, 50, 15, 18, 80]:
            return lambda move: power(stride, move)
    sys.exit("Can't find struct MoveInfo's size.")


def arguments(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("-j", type=int, default=12, help="emulators at once")
    parser.add_argument("--scenes", default="mqtsprxldbn", help="n: New Game+ (last), m: mentor scenes, q: quest log, t: trials, s: Sky Pillar, p: people (story pass), x: systems (totem den, exchange, the Mirage Tower), l: the road to the League (official, legendary spots, Maxie and Archie), r: rival and Wally, d: lost fights (the mentor, Rustboro again), b: boss lines")
    parser.add_argument("--bosses", nargs="*", default=[], help="only these bosses, e.g. FLANNERY_1")
    parser.add_argument("types", nargs="*", help="only these types")
    args = parser.parse_args(argv)
    # --bosses takes every word after it: a type's name among them is a type, anything else has to be a boss
    unknown = [word for word in args.bosses if word not in BOSS_NAMES and word not in TRIALS]
    if unknown:
        parser.error(f"--bosses: neither a boss nor a type: {' '.join(unknown)}")
    args.types += [word for word in args.bosses if word in TRIALS]
    args.bosses = [word for word in args.bosses if word in BOSS_NAMES]
    return args


def main() -> None:
    args = arguments()
    ONLY_BOSSES.extend(args.bosses)
    functions = function_names()
    move_power = move_power_reader((REPO / "pokeemerald.gba").read_bytes(), gba.load_symbols(REPO / "pokeemerald.map"))
    types = args.types or sorted(TRIALS)
    start = time.monotonic()
    with ThreadPoolExecutor(args.j) as pool:
        results = []
        for result in pool.map(lambda t: (t, run(t, functions, move_power, args.scenes)), types):
            results.append(result)
            print(f"{result[0]} played, {time.monotonic() - start:.0f}s: {result[1]}", flush=True)  # a run cut short keeps what it found
    bad = 0
    for type_name, problems in results:
        issues = [p for p in problems if not p.startswith("party: ")]
        bad += bool(issues)
        print(f"{type_name:9} {'ok  ' if not issues else 'FAIL'} {problems[-1] if problems else ''}")
        for issue in issues:
            print(f"          - {issue}")
    print(f"\n{len(results) - bad}/{len(results)} types clean in {time.monotonic() - start:.0f}s; sheets in tests/play/results/story/")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
