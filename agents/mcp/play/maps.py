"""The game's maps, read from app/data (no emulator needed): which tiles can be walked on (Area), the route planner
across doors, edges, water and ice (plan), the rides and Gym doors that scripts make, and where a storm opens its cave.
Needs common."""

import heapq
import itertools
import json
import re
import struct
from collections import deque
from functools import lru_cache

from .common import FLAG_IDS, MAP_IDS, NUM_BADGES, OPPOSITE, REPO, STEPS, _groups, source


CURRENTS = {"MB_EASTWARD_CURRENT": (1, 0), "MB_WESTWARD_CURRENT": (-1, 0), "MB_NORTHWARD_CURRENT": (0, -1), "MB_SOUTHWARD_CURRENT": (0, 1)}


def same_level(a: int, b: int) -> bool:
    """Whether two that stand at these levels meet (AreElevationsCompatible; 0, on stairs, meets every level)."""
    return not a or not b or a == b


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
# [storm(g)] in the game being played (Game.refresh): the one cave mouth or dark patch that is open. [None]: no storm, all
# shut. []: no game, the map files as they are. Route 118's mouth is a door in the file: `go` rode in there to any cave.
STORM_NOW: list = []
STORM_CAVES = ("MAP_TERRA_CAVE_ENTRANCE", "MAP_UNDERWATER_MARINE_CAVE")  # the warps behind a storm's mouths
LEAGUE_HALL = "EverGrandeCity_PokemonLeague_1F"
BEHAVIOURS = re.findall(r"^\s+(MB_\w+),", source("include/constants/metatile_behaviors.h"), re.M)  # in enum order
# What can be surfed on: the seventeenth to twenty-second behaviours, the currents and the two water warps (which are
# surfable too, TILE_FLAG_SURFABLE: without them the Aqua Hideout had no way out, Dec 17).
WATER = set(BEHAVIOURS[16:22]) | set(CURRENTS) | {"MB_WATER_DOOR", "MB_WATER_SOUTH_ARROW_WARP"}
LAYOUTS = {l["id"]: l for l in json.loads(source("data/layouts/layouts.json"))["layouts"] if "id" in l}
OFF_JOURNEY = re.compile(r"_Frlg$|BattleFrontier|TrainerHill|BattleTent|Contest|SecretBase|UnionRoom|BattleColosseum|RecordCorner|TradeCenter|CableClub")
STEP_ON_WARPS = {"MB_LAVARIDGE_GYM_B1F_WARP", "MB_LAVARIDGE_GYM_1F_WARP", "MB_AQUA_HIDEOUT_WARP", "MB_MOSSDEEP_GYM_WARP", "MB_MT_PYRE_HOLE"}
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


# The chambers' walls that a field move from the party menu opens, which `go` doesn't use: {map: (the flag set once it is
# open, what to do there)}. Said on arriving, and by a road that wall shuts. With 8 Badges every Pokémon offers DIG and
# ROCK SMASH in the party menu, learned or not (party_menu.c, sBadgeFieldMoves), and FLASH whatever its Badges.
MENU = 'open the menu with `keys` "START", POKéMON, a Pokémon, {} (every Pokémon offers it with ' f'{NUM_BADGES}' ' Badges, learned or not){}'
WALLS = {
    "SealedChamber_OuterRoom": (FLAG_IDS["FLAG_SYS_BRAILLE_DIG"],
        'The back wall here is shut and opens to DIG: go(to="SealedChamber_OuterRoom 10,3"), then ' + MENU.format("DIG", ", and answer Yes") +
        '. Then go(to="SealedChamber_InnerRoom 10,5"), face the back wall (`keys` "UP") and `interact`: with ' f'{NUM_BADGES}' ' Badges and two Pokémon the '
        "three ruins' doors open."),
    "SealedChamber_InnerRoom": (0xE4,  # FLAG_REGI_DOORS_OPENED
        'go(to="SealedChamber_InnerRoom 10,5"), face the back wall (`keys` "UP") and `interact`: with ' f'{NUM_BADGES}' ' Badges and two Pokémon the three '
        "ruins' doors open."),
    "DesertRuins": (FLAG_IDS["FLAG_SYS_REGIROCK_PUZZLE_COMPLETED"],
        'The inner wall is shut and opens to ROCK SMASH: go(to="DesertRuins 6,23"), then ' + MENU.format("ROCK SMASH", "") + "."),
    "IslandCave": (FLAG_IDS["FLAG_SYS_BRAILLE_REGICE_COMPLETED"],
        'The inner wall is shut and opens to a lap: go(to="IslandCave 8,21"), face the wall (`keys` "UP"), `interact`, then walk once round '
        'the cave along its walls and back: `steps` "RRRRDDRDDDDLDDLLLLLLLLUULUUUURUURRRR".'),
    "AncientTomb": (FLAG_IDS["FLAG_SYS_REGISTEEL_PUZZLE_COMPLETED"],
        'The inner wall is shut and opens to FLASH in the middle of the room: go(to="AncientTomb 8,25"), then ' +
        'open the menu with `keys` "START", POKéMON, a Pokémon, FLASH (every Pokémon offers it).'),
}
SEALED_DOOR = ('SEALED: the back wall of the SEALED CHAMBER under ROUTE 134 opens all three ruins (with all ' f'{NUM_BADGES}' ' Badges and two Pokémon; no '
               'Pokémon has to learn a move), and go(to="SealedChamber_OuterRoom") dives there and says what to do. The ruins are '
               "optional: any three legends will do (the CAVE OF ORIGIN and the two storm caves are enough).")

# Roads the story shuts with someone or something the map files don't count as fixed, so the planner read them as open,
# walked up, turned back and went "round in a loop" (players of the first night): (the map, the flag that opens the
# road, the tiles, who stands there, what to do), in story order. Game.refresh keeps Area.shut by it.
SHUT = [
    ("Route112", "FLAG_HIDE_ROUTE_112_TEAM_MAGMA", {(26, 30), (27, 30)}, "two MAGMA grunts before the cable car",
     "Come back after Team Magma at Meteor Falls."),
    ("MtChimney", "FLAG_DEFEATED_EVIL_TEAM_MT_CHIMNEY", {(x, 39) for x in range(19, 23)},
     "both teams' grunts, across the way down Jagged Pass", "Beat Maxie at the top first."),
    # The hideout's door and the grunt before it (not a flag: Game.refresh). The map's file has the door open.
    ("JaggedPass", "MAGMA_EMBLEM", {(16, 18), (16, 19)}, "Team Magma's hideout in the rock face is shut",
     "It opens to the MAGMA EMBLEM, which the old couple at the top of Mt. Pyre give you."),
    ("FortreeCity", "FLAG_RECEIVED_DEVON_SCOPE", {(25, 8)}, "something unseen", "Get the DEVON SCOPE from Steven on Route 120."),
    # Maxie fills the corridor to the short way out. Off screen he was read as gone, so `go` and `heal` from beside him
    # left the floor by the way in, came back through his tile and went round "in a loop" (68 games of 126, TLS-077).
    ("MagmaHideout_4F", "FLAG_HIDE_MAGMA_HIDEOUT_GRUNTS", {(16, 21)}, "MAXIE", 'Beat him: go(to="MAXIE").'),
    ("LilycoveCity", "FLAG_TEAM_AQUA_ESCAPED_IN_SUBMARINE",  # (the map is too big to be read live: its script's tiles)
     {(int(x), int(y)) for x, y in re.findall(r"setmetatile (\d+), (\d+), METATILE_Lilycove_Wailmer\w+, TRUE",
                                              source("data/maps/LilycoveCity/scripts.inc"))},
     "Team Aqua's WAILMER in the water",
     "They leave when Team Aqua is beaten in its hideout, the last of several story steps: take them in order, not the hideout first."),
    # Sootopolis's two doors: read as open, `go` walked up and back "in a loop" (35 games of 54, TLS-043).
    ("SootopolisCity", "FLAG_SOOTOPOLIS_ARCHIE_MAXIE_LEAVE", {(31, 32)}, "the GYM's door is shut",
     "It opens when GROUDON and KYOGRE are calmed and Team Magma and Aqua have left."),
    # Then WALLACE stands before it until he is spoken to; the map's file has him elsewhere (TLS-056). (The tile he stands
    # on, not the door's: two entries on one tile can't be told apart.)
    ("SootopolisCity", "FLAG_RECEIVED_HM_WATERFALL", {(31, 33)}, "WALLACE bars the GYM's door",
     'go(to="SootopolisCity 31,33") and `interact`: he gives HM Waterfall and steps aside.'),
    # (not a flag: Game.refresh. Once Wallace has given HM Waterfall the old man bars the cave again until Badge 8)
    ("SootopolisCity", "CAVE_OF_ORIGIN", {(31, 16)}, "the CAVE OF ORIGIN is shut", "It opens again with the 8th Badge."),
    # The three ruins' doors: on maps too big to be read live, so `go` walked up and back "in a loop" (42 games, TLS-054).
    ("Route111", "FLAG_REGI_DOORS_OPENED", {(29, 87)}, "the door of the DESERT RUINS is shut", "It is " + SEALED_DOOR),
    ("Route105", "FLAG_REGI_DOORS_OPENED", {(9, 20)}, "the door of the ISLAND CAVE is shut", "It is " + SEALED_DOOR),
    ("Route120", "FLAG_REGI_DOORS_OPENED", {(7, 55)}, "the door of the ANCIENT TOMB is shut", "It is " + SEALED_DOOR),
    # New Mauville's door, shut until its key is had (not a flag: Game.refresh): `go` walked up to it call after call, and
    # "The door is locked." was all the game said (an Electric game, three hours, TLS-071).
    ("NewMauville_Entrance", "NEW_MAUVILLE_DOOR", {(4, 1)}, "New Mauville's door is locked",
     'WATTSON in Mauville City has the key: go(to="MauvilleCity"), then go(to="Wattson") and `interact`. At the door answer Yes.'),
    ("SealedChamber_OuterRoom", WALLS["SealedChamber_OuterRoom"][0], {(10, 2)}, "the chamber's back wall is shut",
     WALLS["SealedChamber_OuterRoom"][1]),
]
# Surfacing under the Sealed Chamber leads into it from one tile only, and to Route 134 from all others (its OnDive script).
_dive = source("data/maps/Underwater_SealedChamber/scripts.inc")
SEALED_SURFACE = tuple(int(re.search(rf"goto_if_ne VAR_0x800{n}, (\d+)", _dive)[1]) for n in (4, 5))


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
        members = {o["script"] for o in self.json.get("object_events", []) if re.search("(MAGMA|AQUA)_MEMBER", o["graphics_id"])}
        for label, body in re.findall(r"^(\w+)::?\n((?:(?!^\w+::?$).*\n)*)", script, re.M):
            fight = re.search(r"^\ttrainerbattle(\w*)\s+TRAINER_(\w+)", body, re.M)
            # A grunt a story script fights is not the one you talk to: Capt. Stern read as GRUNT_MUSEUM_1 (TLS-050).
            if fight and not (fight[1] == "_no_intro" and fight[2].startswith("GRUNT") and label not in members):
                self.trainers[label] = fight[2]
        # What stands in the way whenever the map is entered: trees to cut, rocks, boulders, and people who never move or leave.
        # Trees and rocks can be cleared (Cut, Rock Smash) once the Badge allows: {tile: which}.
        self.clearable = {(o["x"], o["y"]): re.search("CUTTABLE_TREE|BREAKABLE_ROCK", o["graphics_id"]).group()
                          for o in self.json.get("object_events", []) if re.search("CUTTABLE_TREE|BREAKABLE_ROCK", o["graphics_id"])}
        # Triggers that only note where you stand (Rusturf Tunnel's three by its rocks) are no floor switches (TLS-067).
        quiet = {label for label, body in re.findall(r"^(\w+)::?\n((?:(?!^\w+::?$).*\n)*)", script, re.M)
                 if re.fullmatch(r"(?:\s*(?:setvar [^\n]*|end|@[^\n]*)?\n)+", body)}
        self.switches = [(c["x"], c["y"]) for c in self.json.get("coord_events", []) if c.get("script") not in quiet]
        self.fixed = {(o["x"], o["y"]) for o in self.json.get("object_events", [])
                      if "PUSHABLE_BOULDER" in o["graphics_id"]
                      or o["flag"] == "0" and re.search("MOVEMENT_TYPE_(FACE|LOOK_AROUND|NONE)", o["movement_type"])}
        self.shut: set = set()  # tiles the story shuts now (SHUT)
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

    @property
    def blocks(self) -> bytes:
        return self._blocks

    @blocks.setter
    def blocks(self, blocks: bytes) -> None:
        self._blocks, self._tiles = blocks, None

    def tile(self, x: int, y: int) -> tuple[int, int, str]:
        """Collision (0: free), elevation and behaviour of a tile."""
        if self._tiles is None:  # worked out once: a trip across the world asks millions of times (TLS-038)
            self._tiles = []
            for block, in struct.iter_unpack("<H", self._blocks):
                metatile = block & 0x3FF
                behaviour = self.attributes[metatile >= 512][2 * (metatile % 512)]
                self._tiles.append(((block >> 10) & 3, block >> 12, BEHAVIOURS[behaviour] if behaviour < len(BEHAVIOURS) else "MB_?"))
        return self._tiles[y * self.width + x]

    def water(self, x: int, y: int) -> bool:
        return self.tile(x, y)[2] in WATER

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

    @property
    def one_way(self) -> bool:
        """Whether an open route here is crossed by currents: a walk back from where you strayed may not exist."""
        return self.json.get("map_type") == "MAP_TYPE_OCEAN_ROUTE" and any(
            self.tile(x, y)[2] in CURRENTS for y in range(self.height) for x in range(self.width))

    def swept(self, x: int, y: int) -> bool:
        """Whether a current that brings you here carries you on off the map: the only way from this tile is across."""
        behaviour = self.tile(x, y)[2]
        if behaviour not in CURRENTS:
            return False
        dx, dy = CURRENTS[behaviour]
        side = {(-1, 0): "left", (1, 0): "right", (0, -1): "up", (0, 1): "down"}[dx, dy]
        return not self.inside(x + dx, y + dy) and any(c["direction"] == side for c in self.json.get("connections") or [])

    def step(self, x: int, y: int, elevation: int, surfing: bool, letter: str, taken: set, can: frozenset):
        """Where one step in a direction ends (a ledge carries you two tiles) and how it is made, or None if the
        game won't allow it. A lower-case letter is a step that needs a field move first (Surf from the shore,
        Cut, Rock Smash, Waterfall): face that way, press A, say Yes. `can` names the field moves the Badges allow."""
        dx, dy, compass = STEPS[letter]
        nx, ny = x + dx, y + dy
        if not self.inside(nx, ny) or (nx, ny) in taken or (nx, ny) in self.shut:
            return None
        (_, from_elevation, here), (collision, tile_elevation, behaviour) = self.tile(x, y), self.tile(nx, ny)
        if here == f"MB_IMPASSABLE_{compass}" or behaviour == f"MB_IMPASSABLE_{OPPOSITE[compass]}":
            return None
        if (nx, ny) in self.clearable and self.clearable[(nx, ny)] not in can:
            return None
        if (nx, ny) in self.sand and "GO_GOGGLES" not in can:
            return None  # Route 111's desert: "The sandstorm is vicious" turns you back (five runs looped at (11, 62))
        if "MB_MUDDY_SLOPE" in (here, behaviour) and letter != "D":
            return None  # on foot you only slide down a muddy slope; up it goes the Mach Bike (climb)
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
        mouth = bool(STORM_NOW) and STORM_NOW[0] == (self.folder, nx, ny, False)  # open while its storm is up
        if collision and not (letter == "U" and (behaviour.endswith("_DOOR") or mouth)):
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

    def climb(self, x: int, y: int, elevation: int, surfing: bool, taken: set, can: frozenset):
        """Up a muddy slope with the Mach Bike, as `step` answers ("mU"). The game slides you back unless you meet
        the mud going north at the bike's full speed (ForcedMovement_MuddySlope), which two tiles of riding give:
        so it starts on the second tile below the slope and ends on the tile above it (the bike may roll on)."""
        if ("MACH_BIKE" not in can or surfing or not self.inside(x, y - 2) or self.tile(x, y - 2)[2] != "MB_MUDDY_SLOPE"
                or self.tile(x, y - 1)[2] == "MB_MUDDY_SLOPE"):
            return None
        run = self.step(x, y, elevation, False, "U", taken, can)
        if not run or run[1] != "U" or run[0][:2] != (x, y - 1) or "MB_LONG_GRASS" in (self.tile(x, y)[2], self.tile(x, y - 1)[2]):
            return None  # (no bike in long grass)
        level, cy = run[0][2], y - 2
        while self.inside(x, cy):
            collision, tile_elevation, behaviour = self.tile(x, cy)
            if collision or (x, cy) in taken or (x, cy) in self.shut or self.water(x, cy) or tile_elevation not in (0, 15) and level not in (0, tile_elevation):
                return None
            level = level if tile_elevation == 15 else tile_elevation
            if behaviour != "MB_MUDDY_SLOPE":
                return (x, cy, level, False), "mU"
            cy -= 1
        return None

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
        known = self.reached.setdefault(can, {}) if taken is None and not avoid else {}  # {place: where its steps lead}
        # holes and warp pads (Lavaridge Gym, Aqua Hideout): stepping on one warps you, so a walk ends there (Dec 17)
        holes = {(w["x"], w["y"]) for w in self.json.get("warp_events", []) if self.inside(w["x"], w["y"]) and self.tile(w["x"], w["y"])[2] in STEP_ON_WARPS} | self.cracks
        while queue:
            here = queue.popleft()
            # With Strength's Badge the boulders of maps ahead don't close the road: `go` takes them off the map when it
            # gets there. (From the Seafloor Cavern's entrance there was "no way" to its bottom: three runs, Dec 17.)
            stands = (self.fixed - self.boulders if "PUSHABLE_BOULDER" in can else self.fixed) if taken is None else taken
            moves = known.get(here)  # the same from wherever you set out: asked once a map, not once a doorway (TLS-038)
            if moves is None:
                moves = [self.step(*here, letter, stands, can) for letter in STEPS if (here[0], here[1], letter) not in avoid]
                moves.append(self.climb(*here, stands, can))
                known[here] = moves
            for there in moves:
                if there and there[0] not in came:
                    came[there[0]] = (here, there[1], came[here][2] + (abs(there[0][1] - here[1]) if there[1] == "mU" else 1))
                    if there[0][:2] not in holes and not self.swept(*there[0][:2]):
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

    def beside(self, came: dict, target: tuple[int, int], level: int = 0):
        """The nearest place from which target is reached: on it (""), or next to it or across a counter from it
        (the way to face) when it can't be stood on. None if there is none. level: only places on this level
        (what stands at the target is on it; 0: any), so not from under the bridge it stands on."""
        stand = {(n[0], n[1]) for n in came if same_level(n[2], level)}
        for place in came:
            x, y = place[0], place[1]
            if not same_level(place[2], level):
                continue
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

    def route(self, start: tuple[int, int], elevation: int, target: tuple[int, int], surfing: bool, taken: set, avoid: set, can: frozenset = frozenset(), level: int = 0):
        """(steps, the way to face at the end, True) to target or to a tile beside it. If it can't be reached:
        (steps, "", False) to the reachable tile nearest to it."""
        came = self.reach(start, elevation, surfing, taken, avoid, can)
        found = self.beside(came, target, level)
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
        ways = set(warps) | self.cracks | {stand for stand, *_ in RIDES.get(self.folder, ())}
        dive, right, bottom = self.dive if "DIVE" in can else [], self.width - 1, self.height - 1
        # Only a door, a hole, a ride, an edge or a dive leads out (a dive from the sea floor, or while surfing): not every
        # tile is asked. A plan passes some two thousand ways into maps, and this was two thirds of its time (TLS-068).
        came = [p for p in came if p[0] == 0 or p[1] == 0 or p[0] == right or p[1] == bottom or (p[0], p[1]) in ways
                or dive and (self.underwater or p[3])]
        route = self.folder.removeprefix("Underwater_")
        borders = [(c["direction"], c["offset"], area(MAP_IDS[c["map"]])) for c in self.json.get("connections") or [] if c["map"] in MAP_IDS]
        for place in came:
            x, y = place[0], place[1]
            for there, spot in dive:
                b, behaviour = area(there), self.tile(x, y)[2]
                tx, ty = spot or (x, y)
                if self.folder == "Underwater_SealedChamber" and (there == "SealedChamber_OuterRoom") != ((x, y) == SEALED_SURFACE):
                    continue
                patch = bool(STORM_NOW) and STORM_NOW[0] == (self.folder, x, y, True)  # the storm makes it deep water
                if (behaviour in ("MB_NO_SURFACING", "MB_SEAWEED_NO_SURFACING") or "WARP" in behaviour or "DOOR" in behaviour if self.underwater else  # (not on the cave mouth's own tile)
                        not place[3] or not patch and behaviour not in ("MB_INTERIOR_DEEP_WATER", "MB_DEEP_WATER", "MB_SOOTOPOLIS_DEEP_WATER")):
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
            if w and STORM_NOW and w["dest_map"] in STORM_CAVES and route.startswith("Route"):
                # Shut unless the storm is here. On land a route has two mouths, both doors in its file, and one is open:
                # Route 118's other one is shut, and `go` went round in a loop at it (TLS-059).
                up = STORM_NOW[0]
                if not up or up[0] != route or not self.folder.startswith("Underwater_") and up[1:3] != (x, y):
                    w = None
            if w and w["dest_map"] in MAP_IDS:
                there = area(MAP_IDS[w["dest_map"]]).json.get("warp_events", [])
                if int(w["dest_warp_id"]) < len(there):
                    yield place, "", MAP_IDS[w["dest_map"]], there[int(w["dest_warp_id"])]["x"], there[int(w["dest_warp_id"])]["y"]
            for stand, key, there, spot in RIDES.get(self.folder, ()):
                if (x, y) == stand and (self.folder, stand) not in LOCKED:
                    yield place, key, there, *spot
            if not (x == 0 or y == 0 or x == right or y == bottom):
                continue
            for d, off, b in borders:
                if d == "up" and y == 0:
                    yield place, "U", b.folder, x - off, b.height - 1
                elif d == "down" and y == self.height - 1:
                    yield place, "D", b.folder, x - off, 0
                elif d == "left" and x == 0:
                    yield place, "L", b.folder, b.width - 1, y - off
                elif d == "right" and x == self.width - 1:
                    yield place, "R", b.folder, 0, y - off


def spread(seeds: list, taken: set | None, can: frozenset, trail: dict | None = None):
    """Every way into a map that can be walked to, by the fewest steps: (the steps so far, its Area, the places
    reached from there, the mark of the way, the place it was entered at). seeds: where to set out from, as (steps so far, map, place, mark); the
    caller may add more while it reads. A way keeps its seed's mark, but one marked None takes its first leg, as
    `plan` gives it, when it leaves its map. taken: who stands on that map (None: the map's fixed obstacles).
    A way with a seed's own mark (a str) and one without are two searches: each may pass where the other has.
    trail: filled with {(map, place): (steps, (the map, the place) it was entered from)}, the seeds apart."""
    count = itertools.count()
    heap, seen, maps = [], set(), set(journey())
    seeded = {(folder, place) for _, folder, place, _ in seeds}
    while heap or seeds:
        while seeds:
            cost, folder, place, mark = seeds.pop()
            heapq.heappush(heap, (cost, next(count), folder, place, mark))
        cost, _, name, place, mark = heapq.heappop(heap)
        if (name, place, isinstance(mark, str)) in seen:
            continue
        seen.add((name, place, isinstance(mark, str)))
        a = area(name)
        came = a.reach(place[:2], place[2], place[3], taken if mark is None else None, can=can)
        yield cost, a, came, mark, place
        for exit, step, there, x, y in a.ways_out(came, can):
            b = area(there)
            if there not in maps or not b.inside(x, y) or b.tile(x, y)[0] and not b.tile(x, y)[2].endswith("_DOOR"):
                continue
            water = b.water(x, y)
            if step in "UDLR" and step and water != exit[3]:
                continue  # a map edge is crossed as you are: on foot onto land, surfing onto water
            elevation = b.tile(x, y)[1]
            elevation = exit[2] if elevation == 15 else elevation
            if step and step in "UDLR" and b.tile(x, y)[2] in CURRENTS:  # a current takes you on from the edge (Route 134)
                end = b.drift(x, y)
                if not end:
                    continue
                x, y, elevation, water = end
            leg = mark or (exit[0], exit[1], step, there)
            entry, steps = (there, (x, y, elevation, water)), cost + came[exit][2] + 2
            if trail is not None and entry not in seeded and (entry not in trail or steps < trail[entry][0]):
                trail[entry] = (steps, (name, place))
            heapq.heappush(heap, (steps, next(count), *entry, leg))


def plan(folder: str, start: tuple, taken: set, can: frozenset, arrived):
    """The way across maps, by the fewest steps: the first leg as (x, y, last step, the next map), or () if the
    start already satisfies `arrived(area, came)`, or None if there is no way."""
    for _, a, came, first, _ in spread([(0, folder, start, None)], taken, can):
        if arrived(a, came) and (first is not None or a.folder == folder):
            return first or ()
    return None


def walked(folder: str, start: tuple, taken: set, can: frozenset, arrived) -> list[tuple[str, tuple]]:
    """The whole way `plan` takes, leg after leg: [(map, the place it is entered at)], the first (folder, start).
    [] if there is no way."""
    trail: dict = {}
    for _, a, came, first, place in spread([(0, folder, start, None)], taken, can, trail):
        if arrived(a, came) and (first is not None or a.folder == folder):
            way = [(a.folder, place)]
            while way[-1] in trail:
                way.append(trail[way[-1]][1])
            return way[::-1]
    return []


OUTDOORS = ("MAP_TYPE_TOWN", "MAP_TYPE_CITY", "MAP_TYPE_ROUTE", "MAP_TYPE_OCEAN_ROUTE")  # where `fly` works
FLY_STEPS = 20  # what `fly`'s menus and flight are worth in steps


def is_center(folder: str) -> bool:
    """A nurse's map: a Pokémon Center, or the Pokémon League's hall."""
    return folder.endswith("PokemonCenter_1F") or folder == LEAGUE_HALL


def centers(folder: str, start: tuple, taken: set, can: frozenset, flyable: set = frozenset(), hall: bool = False,
            only: set | None = None) -> list[tuple[str, bool]]:
    """The Pokémon Centers to heal at, the best first, as (map, whether to fly there): the best has the shortest
    way there and back to this spot, since the trip goes on from here and a lost battle returns to the Center.
    Counted one way, Meteor Falls sent players to Rustboro: down Route 115's ledges it is nearer than Fallarbor,
    and before Surf the walk back is six times as long. The rest that the search passed follow, the nearest on
    foot first (where no Center has a way back, so do they all). flyable: the Centers that `fly` can take you to.
    hall: count the Pokémon League's hall as one (its nurse; not while your rival stands before its door).
    only: choose among these (`heal`, when the chosen one is shut: the search stops at the best, so those it did not
    walk to follow in no order but their names', and the next one tried was Dewford from Route 119, TLS-061)."""
    if only is not None:
        flyable = set(flyable) & only
    walks, out = {}, None  # {Center: steps on foot}, the steps to the nearest spot under the open sky
    best, total = None, float("inf")
    seeds = [(0, folder, start, None)]

    def back(center: str, steps: int) -> None:  # the search for the way back sets out from its door with what it took to get there
        a, door = area(center), area(center).json["warp_events"][0]
        seeds.append((steps, center, (door["x"], door["y"], a.tile(door["x"], door["y"])[1], False), center))

    for cost, a, came, mark, _ in spread(seeds, taken, can):
        if cost >= total:
            break
        if isinstance(mark, str):  # on the way back from the Center `mark`
            found = a.folder == folder and a.beside(came, start[:2])
            if found and cost + came[found[0]][2] < total:
                best, total = mark, cost + came[found[0]][2]
            continue
        if out is None and a.json.get("map_type") in OUTDOORS:
            out = cost
            for center in sorted(flyable):
                back(center, out + FLY_STEPS)
        if is_center(a.folder) and (hall or a.folder != LEAGUE_HALL) and a.folder not in walks and (only is None or a.folder in only):
            walks[a.folder] = cost
            back(a.folder, cost)
    flights = set() if out is None else {c for c in flyable if c not in walks or out + FLY_STEPS < walks[c]}
    return [(c, c in flights) for c in sorted(walks.keys() | flights, key=lambda c: (c != best, walks.get(c, float("inf")), c))]


FLY_SAVES = 100  # the steps a flight must save before `go` flies somewhere: what is walked past keeps its trainers


def nearest(folder: str, start: tuple, taken: set, can: frozenset, flyable: set, arrived) -> tuple[str, str]:
    """(the first map that satisfies `arrived(area, came)`, the Center of `flyable` to fly to first, on the way there,
    where that saves more than FLY_SAVES steps over walking, or ""); ("", "") if there is no way."""
    seeds, out = [(0, folder, start, None)], False
    for cost, a, came, mark, _ in spread(seeds, taken, can):
        if arrived(a, came):
            return a.folder, mark if isinstance(mark, str) else ""
        if not out and a.json.get("map_type") in OUTDOORS:
            out = True
            for center in sorted(flyable):
                there, door = area(center), area(center).json["warp_events"][0]
                seeds.append((cost + FLY_STEPS + FLY_SAVES, center, (door["x"], door["y"], there.tile(door["x"], door["y"])[1], False), center))
    return "", ""


def flies_first(folder: str, start: tuple, taken: set, can: frozenset, flyable: set, arrived) -> str:
    """The Center of `flyable` to fly to first, on the way to a map that satisfies `arrived(area, came)`, where that
    saves more than FLY_SAVES steps over walking; else "". (A trip walked from Mauville to Juan ran past 900 s.)"""
    return nearest(folder, start, taken, can, flyable, arrived)[1]


def shut_by(folder: str, start: tuple, taken: set, can: frozenset, arrived) -> tuple | None:
    """The entry of SHUT that leaves no way: the first, in story order, that has to open. None if none would help."""
    shut = [entry for entry in SHUT if area(entry[0]).shut & entry[2]]

    def way(opened: list) -> bool:
        for name in {entry[0] for entry in shut}:  # (a map can have two entries: Sootopolis's doors)
            area(name).shut = set().union(*(e[2] for e in shut if e[0] == name and e not in opened))
            area(name).reached.clear()
        there = {tile for entry in opened if entry[0] == folder for tile in entry[2]}
        return plan(folder, start, taken - there, can, arrived) is not None

    if not shut or way([]):
        return None
    try:
        return next((e for e in shut if not way([o for o in shut if o != e])), shut[0]) if way(shut) else None
    finally:
        way([])


@lru_cache(maxsize=None)
def area(folder: str) -> Area:
    return Area(folder)


@lru_cache(maxsize=None)
def journey() -> list[str]:
    """The maps of the trip to the Hall of Fame: not the Frontier, the link rooms or the other region's maps."""
    hoenn = set(_groups["group_order"]) - {g for g in _groups["group_order"] if "Frlg" in g}
    return sorted(f for g in hoenn for f in _groups[g] if not OFF_JOURNEY.search(f) and (REPO / f"data/maps/{f}/map.json").exists())


# Where a storm opens its cave (data/scripts/abnormal_weather.inc, in VAR_ABNORMAL_WEATHER_LOCATION's order): the map file
# has no door there, so `go` can't plan to it and the hint gives the tile. (route, x, y, at sea)
STORMS = [(name[:8], int(x), int(y), "Deep" in tile) for name, x, y, tile in
          re.findall(r"PlaceTiles(\w+)::(?:\n\tsetmetatile [^\n]*)*?\n\tsetmetatile (\d+), (\d+), METATILE_\w+?_(\w*(?:Bottom|RoughDeepWater))", source("data/scripts/abnormal_weather.inc"))]
assert len(STORMS) == 16, STORMS


def storm(g) -> tuple | None:
    """(route, x, y, at sea) of the storm that is up now, or None. VAR_ABNORMAL_WEATHER_LOCATION: 1-8 on land, 9-16 at sea."""
    where = struct.unpack("<H", g.e.read(g.save1() + g.vars_at + 2 * 0x37, 2))[0]
    return STORMS[where - 1] if 1 <= where <= 16 else None
