#!/usr/bin/env python3
"""A map's doors, edges and paths, checked from the files: python3 agents/orchestrator/map_check.py [MAP ...] [--known]

Without MAP (its name in app/data/maps/map_groups.json) every map is looked at. One line a fault: the map, the place
(x, y in squares from the upper left) and what is wrong:
- a door that leads to a map or a door that does not exist, or stands on a square that is no door;
- a connection the neighbour does not return, or whose offset leaves the two maps no square side by side;
- a person, thing, item, sign or trigger outside the map; a person, thing or item ball on a wall;
- a door or an edge that no way on foot joins to another door or edge of the map, and an item that none leads to.
A run over all maps only counts what it could not judge: give the maps you changed by name.
Ends with 0 where it has no fault to say, 1 where it has one, 2 where it could not look.

"On foot" counts what a field move opens as open: water (Surf), waterfalls (Waterfall), Cut trees, rocks (Rock Smash),
boulders (Strength), walls to climb (Rock Climb), dive spots (Dive); for a named map it says which places need which.
Ledges are jumped their own way only, bridges are walked as the game walks them (by elevation), one mounts the water
only from elevation 3, and nobody stands in the way. A door or edge is joined if the way leads in either direction.
Not judged, so never a fault (a named map says them, as "not judged" and "look"):
- what cannot be reached on a map with moving floors, warp pads or bike slopes and rails, and a wrong or unreached
  square on a map whose own script changes squares (puzzles, doors a script opens);
- doors of a map with three or more doors and no edge where no two join (cabins, link rooms);
- a door on a square that is no door where no door leads to it (a script sets the player down there);
- a person or thing on a wall beside free floor (chairs, counters, doorways); a map of one square; a map with no door or edge.
A road or cave cut in two is not a fault while each part still joins two ways in; a named map says the groups its
ways in fall into whenever there is more than one.
It does not see walls that block one side only (they are walked through), a person, thing or item a script moves, or two maps'
edges that are both wall all along.

The base game's own oddities stand in KNOWN below with a reason each and are not said; --known says them too.
It reads only, writes nothing, starts nothing and costs nothing. It is not one of the push gate's checks.
"""
import argparse
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True  # a run leaves nothing new behind

from digest import No  # noqa: E402
from map_table import ITEM_BALL, MAP_GROUPS, OBSTACLES, REPO, Tilesets, events, is_thing, read_maps, words  # noqa: E402

BEHAVIORS = "app/include/constants/metatile_behaviors.h"
BEHAVIOR_CODE = "app/src/metatile_behavior.c"
# The squares a warp works from: IsWarpMetatileBehavior, the arrow and stair warps of app/src/field_control_avatar.c,
# the floor that breaks, and the two doors a script opens.
DOORS = {f"MB_{name}" for name in (
    "ANIMATED_DOOR PETALBURG_GYM_DOOR NON_ANIMATED_DOOR WATER_DOOR DEEP_SOUTH_WARP LADDER UP_ESCALATOR DOWN_ESCALATOR "
    "LAVARIDGE_GYM_B1F_WARP LAVARIDGE_GYM_1F_WARP AQUA_HIDEOUT_WARP MT_PYRE_HOLE MOSSDEEP_GYM_WARP BRIDGE_OVER_OCEAN "
    "EAST_ARROW_WARP WEST_ARROW_WARP NORTH_ARROW_WARP SOUTH_ARROW_WARP WATER_SOUTH_ARROW_WARP SHOAL_CAVE_ENTRANCE "
    "STAIRS_OUTSIDE_ABANDONED_SHIP UP_RIGHT_STAIR_WARP UP_LEFT_STAIR_WARP DOWN_RIGHT_STAIR_WARP DOWN_LEFT_STAIR_WARP "
    "CRACKED_FLOOR_HOLE BATTLE_PYRAMID_WARP TRICK_HOUSE_PUZZLE_DOOR SKY_PILLAR_CLOSED_DOOR").split()}
# Falls and jets go one way: where such a warp leads, the player only arrives, and needs no door there.
FALLS = {f"MB_{name}" for name in ("MT_PYRE_HOLE", "CRACKED_FLOOR_HOLE", "LAVARIDGE_GYM_B1F_WARP", "LAVARIDGE_GYM_1F_WARP")}
# Floors that move the player or send him elsewhere on the same map, and the squares only a bike's tricks cross: where one
# is, a way cannot be judged.
MOVING = re.compile(r"MB_(WALK|SLIDE|SPIN)_|MB_\w+WARD_CURRENT|MB_(AQUA_HIDEOUT|MOSSDEEP_GYM|LAVARIDGE_GYM_\w+)_WARP|MB_TRICK_HOUSE_PUZZLE_8"
                    r"|MB_(MUDDY|BUMPY)_SLOPE|MB_\w*(VERTICAL|HORIZONTAL)_RAIL")
CHANGES = re.compile(r"^\s*(setmetatile|setmaplayoutindex)\b", re.M)
STEPS = {"NORTH": (0, -1), "SOUTH": (0, 1), "WEST": (-1, 0), "EAST": (1, 0)}
OPPOSITE = {"up": "down", "down": "up", "left": "right", "right": "left", "dive": "emerge", "emerge": "dive"}
OBSTACLE_MOVES = {"OBJ_EVENT_GFX_CUTTABLE_TREE": "Cut", "OBJ_EVENT_GFX_BREAKABLE_ROCK": "Rock Smash",
                  "OBJ_EVENT_GFX_PUSHABLE_BOULDER": "Strength"}
MOVES = ("Surf", "Waterfall", "Rock Climb", "Cut", "Rock Smash", "Strength")

# The faults an entry of KNOWN can excuse. A door that leads nowhere and a connection that is wrong are never excused.
NO_DOOR, OFF, WALL, ALONE = "on no door", "off the map", "on a wall", "not joined"
# The base game's own oddities on Dec 31, 2026: the one fault excused and a reason, then "Map kind place [place ...]; ..."
# (a place is x,y or an edge's direction). A layout's id in the map's place means every map drawn with it, a later copy too.
KNOWN = {
    (NO_DOOR, "an arrival spot in the League: a script walks the player on from it"):
        "EverGrandeCity_SidneysRoom door 6,13 6,2; EverGrandeCity_PhoebesRoom door 6,13 6,2;"
        "EverGrandeCity_GlaciasRoom door 6,13 6,2; EverGrandeCity_DrakesRoom door 6,13 6,2;"
        "LAYOUT_EVER_GRANDE_CITY_SHORT_HALL door 5,12; EverGrandeCity_Hall4 door 5,33; EverGrandeCity_HallOfFame door 7,11",
    (NO_DOOR, "a facility's arrival spot: its scripts move the player"):
        "BattleFrontier_BattlePalaceBattleRoom door 0,9; Route110_TrickHouseCorridor door 13,3",
    (NO_DOOR, "a room the base game gives no working door: the square is plain"):
        "MossdeepCity_GameCorner_1F door 2,0; BattleFrontier_OutsideEast door 21,45; BattleFrontier_Lounge9 door 1,9",
    (OFF, "a warp left off the map: nobody can step on it"):
        "SlateportCity door 40,7; SlateportCity_Harbor door 19,15 20,15;"
        "BattleFrontier_BattleDomeCorridor door 6,8 7,8; BattleFrontier_BattleDomePreBattleRoom door 6,8 7,8",
    (OFF, "a sign left off the map: nobody can read it"):
        "LilycoveCity_DepartmentStore_1F sign 0,8; MeteorFalls_1F_1R sign 9,58; MeteorFalls_1F_2R sign 9,58",
    (ALONE, "a part of the map reached only through other maps (a cave's ladders, a tunnel, the Center's back door)"):
        "LavaridgeTown door 9,2; Route116 door 65,10; GraniteCave_B2F door 29,2; MtPyre_3F door 6,12;"
        "MtPyre_4F door 2,12; VictoryRoad_1F door 42,38; VictoryRoad_B1F door 42,2; MagmaHideout_1F door 31,3;"
        "BattleFrontier_OutsideWest door 26,65",
    (ALONE, "a cabin beside others in one layout"): "AbandonedShip_Rooms_1F door 4,1",
    (ALONE, "the Marine Cave's spots on the seabed, of which the game opens one at a time from above"):
        "Underwater_Route105 door 13,4 17,66;"
        "Underwater_Route125 door 22,10 45,30; Underwater_Route127 door 57,5 67,38; Underwater_Route129 door 26,3 32,21",
    (ALONE, "an edge parted from the others inside the map: it is reached from the neighbouring map"):
        "Route124 edge right; Route125 edge left;"
        "SafariZone_Northwest edge right down; SafariZone_Northeast edge left down",
    (WALL, "placed on furniture or scenery for a scene, as the base game draws it"):
        "SlateportCity_SternsShipyard_2F person 10,7; RecordCorner person 10,5; InsideOfTruck thing 0,0 0,3;"
        "MossdeepCity_StevensHouse item ball 4,3",
    (WALL, "a legendary Pokemon or its stone, standing where the player cannot"):
        "MagmaHideout_4F person 16,17; TerraCave_End person 17,22; SouthernIsland_Interior person 13,2;"
        "BirthIsland_Exterior person 15,3; NavelRock_Top person 12,4",
}


def known(table: dict = KNOWN) -> dict:
    """(a fault's place, the fault excused there) -> the reason."""
    found = {}
    for (excused, reason), entries in table.items():
        for entry in filter(str.strip, entries.split(";")):
            name, rest = entry.split(None, 1)
            kind, *places = re.split(r" (?=-?\d|up\b|down\b|left\b|right\b)", rest.strip())
            found.update({(f"{name} {kind} {place}", excused): reason for place in places})
    return found


class World:
    def __init__(self, root: Path):
        self.root = root
        self.maps, self.layouts = read_maps(root)
        self.by_name = {name: data for _, name, data in self.maps}
        self.by_id = {data["id"]: name for name, data in self.by_name.items()}
        self.tilesets = Tilesets(root)
        try:
            names = re.findall(r"^\s*(MB_\w+),", (root / BEHAVIORS).read_text(encoding="utf-8"), re.M)
            code = (root / BEHAVIOR_CODE).read_text(encoding="utf-8")
        except OSError as why:
            raise No(f"the metatile behaviours cannot be read: {why}") from None
        self.names = names
        self.surfable = {name for name, flags in re.findall(r"\[(MB_\w+)\]\s*=\s*([^\n]*)", code) if "SURFABLE" in flags}
        self.attributes, self.grids = {}, {}
        self.falls = set()  # (map, number of the door) where a fall or a jet lands
        self.led = set()  # (map, number of the door) that some door leads to
        for name, data in self.by_name.items():
            for warp in events(data, self.maps).get("warp_events") or []:
                other, number = self.by_id.get(warp["dest_map"]), str(warp.get("dest_warp_id"))
                at = (warp["x"], warp["y"])
                if other and number.isdigit():
                    self.led.add((other, int(number)))
                    if self.grid(name)[2].get(at, (0, 0, ""))[2] in FALLS:
                        self.falls.add((other, int(number)))

    def behaviors(self, tileset: str) -> tuple:
        if tileset not in self.attributes:
            try:
                file = self.tilesets.metatiles[self.tilesets.headers[tileset]["metatileAttributes"]]
                self.attributes[tileset] = words(self.root / "app" / file)
            except (KeyError, OSError) as why:
                raise No(f"the tileset {tileset} cannot be read: {why}") from None
        return self.attributes[tileset]

    def grid(self, name: str) -> tuple:
        """(width, height, {(x, y): (collision, elevation, behaviour's name)}) of the map's layout."""
        if name not in self.grids:
            try:
                layout = self.layouts[self.by_name[name]["layout"]]
                width, height = layout["width"], layout["height"]
                blocks = words(self.root / "app" / layout["blockdata_filepath"])
            except (KeyError, OSError) as why:
                raise No(f"the layout of {name} cannot be read: {why}") from None
            split = 640 if layout.get("layout_version") == "frlg" else 512  # NUM_METATILES_IN_PRIMARY
            first, second = self.behaviors(layout["primary_tileset"]), self.behaviors(layout["secondary_tileset"])
            cells = {}
            for i, block in enumerate(blocks[:width * height]):
                number = block & 0x3FF
                table, at = (first, number) if number < split else (second, number - split)
                behavior = table[at] & 0xFF if at < len(table) else 0
                cells[i % width, i // width] = (block >> 10 & 3, block >> 12,
                                                self.names[behavior] if behavior < len(self.names) else "")
            self.grids[name] = width, height, cells
        return self.grids[name]

    def surface(self, name: str, cells: dict) -> set:
        """The squares where a map with a dive or emerge connection is entered by diving or coming up."""
        found = set()
        for connection in self.by_name[name].get("connections") or []:
            other = self.by_id.get(connection["map"])
            if connection["direction"] in ("dive", "emerge") and other:
                # one goes down from deep water of the upper map and comes up on the same square
                upper = cells if connection["direction"] == "dive" else self.grid(other)[2]
                deep = {at for at, (_, _, b) in upper.items() if b in ("MB_DEEP_WATER", "MB_INTERIOR_DEEP_WATER", "MB_SOOTOPOLIS_DEEP_WATER")}
                found |= {at for at in deep if at in cells and not cells[at][0]}
        return found


def flood(cells: dict, surfable: set, starts, blocked: dict, without: str = "") -> set:
    """The squares reached on foot from the starts; `without` names one field move the player has not got."""
    def shut(at):
        behavior = cells[at][2]
        return (blocked.get(at) == without
                or without == "Surf" and behavior in surfable
                or without == "Waterfall" and behavior == "MB_WATERFALL")

    todo = [(at, cells[at][1]) for at in starts if not shut(at)]
    seen = set(todo)
    while todo:
        (x, y), level = todo.pop()
        here = cells[x, y]
        for way, (dx, dy) in STEPS.items():
            at = (x + dx, y + dy)
            if at not in cells:
                continue
            collision, elevation, behavior = cells[at]
            if behavior == f"MB_JUMP_{way}":
                at = (x + 2 * dx, y + 2 * dy)
                if at not in cells or cells[at][0]:
                    continue
                new = cells[at][1]
            else:
                climbs = behavior == "MB_ROCK_CLIMB" or here[2] == "MB_ROCK_CLIMB"
                if climbs and without == "Rock Climb" or collision and behavior != "MB_ROCK_CLIMB":
                    continue
                wet, was_wet = behavior in surfable, here[2] in surfable
                # IsElevationMismatchAt, and the water is mounted from elevation 3 and left onto it
                mounts, dismounts = wet and not was_wet and level == 3, was_wet and not wet and elevation == 3
                if not (climbs or level == 0 or elevation in (0, 15, level) or mounts or dismounts):
                    continue
                new = level if 15 in (elevation, here[1]) else elevation  # ObjectEventUpdateElevation
            if (at, new) not in seen and not shut(at):
                seen.add((at, new))
                todo.append((at, new))
    return {at for at, _ in seen}


def around(at: tuple) -> set:
    return {at, *((at[0] + dx, at[1] + dy) for dx, dy in STEPS.values())}


def where(place: str) -> str:
    return "at (" + place.replace(",", ", ") + ")" if "," in place else place


def check(world: World, name: str) -> tuple:
    """(faults, notes) of one map; a fault is (key, line)."""
    data = world.by_name[name]
    width, height, cells = world.grid(name)
    if width * height == 1:  # the base game's unused halls: a placeholder of one square under a whole hall's people
        return [], [f"{name}: not judged: a placeholder of one square"]
    there = events(data, world.maps)
    faults, notes = [], []

    def fault(kind, place, what, code=None):
        keys = [(f"{of} {kind} {place}", code) for of in (name, data["layout"])]
        faults.append((keys, f"{name}: {kind} {where(place)}: {what}"))

    warps = there.get("warp_events") or []
    # FLAG_DECORATION_*: the slots of a player's own room, filled or not by the game; nobody stands there
    objects = [o for o in there.get("object_events") or []
               if o.get("type") != "clone" and not str(o.get("flag")).startswith("FLAG_DECORATION")]
    bgs = there.get("bg_events") or []
    scripts = world.root / "app/data/maps" / name / "scripts.inc"
    changes = scripts.is_file() and CHANGES.search(scripts.read_text(encoding="utf-8"))
    for number_here, warp in enumerate(warps):
        place, at = f"{warp['x']},{warp['y']}", (warp["x"], warp["y"])
        if warp["dest_map"] != "MAP_DYNAMIC":
            other = world.by_id.get(warp["dest_map"])
            number = str(warp.get("dest_warp_id"))
            if other is None:
                fault("door", place, f"leads to {warp['dest_map']}, which is no map")
            elif number.isdigit() and int(number) not in (127, 255):
                count = len(events(world.by_name[other], world.maps).get("warp_events") or [])
                if int(number) >= count:
                    fault("door", place, f"leads to door {number} of {other}, which has {count}")
        if at not in cells:
            fault("door", place, f"stands outside the map of {width} by {height}", OFF)
        elif cells[at][2] not in DOORS and (name, number_here) not in world.falls:
            what = f"stands on a square that is no door ({cells[at][2]})"
            if changes:
                notes.append(f"{name}: not judged: door at ({at[0]}, {at[1]}): {what} (its script changes squares)")
            elif (name, number_here) not in world.led:  # no door leads back to it: a script sets the player down there
                notes.append(f"{name}: look: door at ({at[0]}, {at[1]}): {what}, and no door leads to it (a script's arrival spot?)")
            else:
                fault("door", place, what, NO_DOOR)

    for kind, event in ([("person", o) for o in objects] + [("sign", b) for b in bgs]
                        + [("trigger", c) for c in there.get("coord_events") or []]):
        graphic = event.get("graphics_id")
        if graphic == ITEM_BALL:
            kind = "item ball"
        elif graphic in OBSTACLES:
            kind = "obstacle"
        elif is_thing(event):
            kind = "thing"
        elif event.get("type") == "hidden_item":
            kind = "hidden item"
        at, place = (event["x"], event["y"]), f"{event['x']},{event['y']}"
        if at not in cells:
            fault(kind, place, f"stands outside the map of {width} by {height}", OFF)
        elif graphic and graphic not in OBSTACLES and cells[at][0] and cells[at][2] not in world.surfable:
            # chairs, counters and doorways are walls too, and people stand on them: only one walled in all round is a fault
            if kind in ("person", "thing") and any(n in cells and not cells[n][0] for n in around(at)):
                notes.append(f"{name}: look: {kind} at ({at[0]}, {at[1]}) stands on a wall beside free floor (a chair, a counter, a door?)")
            else:
                fault(kind, place, "stands on a wall", WALL)

    # The ways in: each door (two side by side to one map are one), each edge that can be crossed, the dive spots.
    entries = []  # (kind, place, squares to start from)
    doors = {}
    for warp in warps:
        at = (warp["x"], warp["y"])
        if at not in cells or cells[at][2] not in DOORS:
            continue
        # a door in a wall is entered from below, a ladder or escalator in one from any side
        sides = {(at[0], at[1] + 1)} if cells[at][2] == "MB_ANIMATED_DOOR" else around(at)
        group = next((g for g in doors.get(warp["dest_map"], []) if around(at) & g[1]), None)
        if group is None:
            group = (f"{at[0]},{at[1]}", set(), set())
            doors.setdefault(warp["dest_map"], []).append(group)
        group[1].add(at)
        group[2].update(s for s in ({at} if not cells[at][0] else sides) if s in cells and not cells[s][0])
    entries += [("door", place, starts) for groups in doors.values() for place, _, starts in groups]

    for connection in data.get("connections") or []:
        way, offset = connection["direction"], int(connection.get("offset") or 0)
        other = world.by_id.get(connection["map"])
        if other is None:
            fault("connection", way, f"leads to {connection['map']}, which is no map")
            continue
        if not any(c["direction"] == OPPOSITE.get(way) and c["map"] == data["id"] and int(c.get("offset") or 0) == -offset
                   for c in world.by_name[other].get("connections") or []):
            fault("connection", way, f"{other} has no '{OPPOSITE.get(way)}' connection back with offset {-offset}")
        if way not in ("up", "down", "left", "right"):
            continue
        wide, high, beyond = world.grid(other)
        mine, theirs = (width, wide) if way in ("up", "down") else (height, high)
        if not -theirs < offset < mine:
            fault("connection", way, f"offset {offset} leaves {name} ({mine}) and {other} ({theirs}) no square side by side")
            continue
        starts = set()
        for i in range(max(0, offset), min(mine, offset + theirs)):
            here, far = {"up": ((i, 0), (i - offset, high - 1)), "down": ((i, height - 1), (i - offset, 0)),
                         "left": ((0, i), (wide - 1, i - offset)), "right": ((width - 1, i), (0, i - offset))}[way]
            if not cells[here][0] and not beyond[far][0]:
                starts.add(here)
        if starts:  # an edge that is wall all along is scenery, not a way
            entries.append(("edge", way, starts))
    if dive := world.surface(name, cells):
        entries.append(("dive spots", "dive", dive))

    blocked = {(o["x"], o["y"]): OBSTACLE_MOVES[o["graphics_id"]] for o in objects
               if o.get("graphics_id") in OBSTACLE_MOVES and (o["x"], o["y"]) in cells}
    reached = [flood(cells, world.surfable, starts, blocked) for _, _, starts in entries]
    everywhere = set().union(*reached) if reached else set()
    targets = [(("item ball" if o.get("graphics_id") == ITEM_BALL else "hidden item"), (o["x"], o["y"]))
               for o in objects + bgs if o.get("graphics_id") == ITEM_BALL or o.get("type") == "hidden_item"]
    lost = [(kind, f"{at[0]},{at[1]}", "no way on foot leads to it from any door or edge", None)
            for kind, at in targets if at in cells and entries and not around(at) & everywhere]
    alone = [(kind, place, "no way on foot joins it to another door or edge", ALONE)
             for i, (kind, place, starts) in enumerate(entries)
             if len(entries) > 1 and kind != "dive spots"
             and not any(starts & reached[j] or entries[j][2] & reached[i] for j in range(len(entries)) if j != i)]
    if len(alone) == len(entries) >= 3 and all(kind == "door" for kind, *_ in alone):
        # cabins and link rooms drawn side by side in one layout
        notes += [f"{name}: not judged: {kind} {where(place)}: {what} (no two doors join: separate rooms)" for kind, place, what, _ in alone]
    else:
        lost += alone

    if lost:
        why = ("moving floors, warp pads or bike tricks" if any(MOVING.match(b) for _, _, b in cells.values()) else
               "its script changes squares" if changes else "")
        for kind, place, what, code in lost:
            if why:
                notes.append(f"{name}: not judged: {kind} {where(place)}: {what} ({why})")
            else:
                fault(kind, place, what, code)
    groups = []  # the numbers of the entries, those joined in one group
    for i, (_, _, starts) in enumerate(entries):
        with_it = [g for g in groups if any(starts & reached[j] or entries[j][2] & reached[i] for j in g)]
        groups = [g for g in groups if g not in with_it] + [sorted([i, *(j for g in with_it for j in g)])]
    if len(groups) > 1:
        said = " | ".join(", ".join(f"{entries[i][0]} {entries[i][1]}" for i in group) for group in sorted(groups))
        notes.append(f"{name}: look: its ways in fall into {len(groups)} groups that no way on foot joins: {said}")
    if targets and not entries:
        notes.append(f"{name}: not judged: the map has no door and no edge to walk from")

    for move in MOVES if entries else ():
        fewer = [flood(cells, world.surfable, starts, blocked, move) for _, _, starts in entries]
        some = set().union(*fewer)
        notes += [f"{name}: the {kind} at {at} needs {move}" for kind, at in targets
                  if around(at) & everywhere and not around(at) & some]
        for i, (kind, place, starts) in enumerate(entries):
            joined = lambda sets: {j for j in range(len(entries)) if j != i and (starts & sets[j] or entries[j][2] & sets[i])}  # noqa: E731
            if joined(reached) and not joined(fewer):
                notes.append(f"{name}: the {kind} {where(place)} needs {move}")
    return faults, notes


def main(arguments: list[str] | None = None, root: Path = REPO) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("maps", nargs="*", metavar="MAP")
    parser.add_argument("--known", action="store_true", help="say the base game's known oddities too, with their reasons")
    a = parser.parse_args(arguments)
    try:
        world = World(root)
        if unknown := [name for name in a.maps if name not in world.by_name]:
            raise No(f"'{unknown[0]}' is not a map of {MAP_GROUPS}")
        names = a.maps or list(world.by_name)
        oddities, said, old, unjudged = known(), 0, 0, 0
        for name in names:
            try:
                faults, notes = check(world, name)
            except (KeyError, ValueError, TypeError) as why:
                raise No(f"the map {name} cannot be read: {why!r}") from None
            for keys, line in faults:
                if not (key := next((key for key in keys if key in oddities), None)):
                    said += 1
                    print(line)
                else:
                    old += 1
                    if a.known:
                        print(f"{line} [known: {oddities[key]}]")
            unjudged += sum(": not judged:" in note for note in notes)
            if a.maps:
                print("\n".join(notes), end="\n" if notes else "")
    except No as why:
        print(f"refused: {why}", file=sys.stderr)
        return 2
    hint = "" if a.maps or not unjudged else " (only counted here: name a changed map to see them)"
    print(f"{len(names)} maps looked at: {said} faults, {old} known oddities of the base game, {unjudged} places not judged{hint}")
    return 1 if said else 0


if __name__ == "__main__":
    sys.exit(main())
