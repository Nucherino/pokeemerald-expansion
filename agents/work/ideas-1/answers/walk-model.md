# The walk model behind `forced-fights.md`, kept as text

*Written by the writer of [`forced-fights.md`](forced-fights.md) on Dec 31, 2026. A record, not a tool: no check runs it, no test holds
it, nothing reads it. It ran against the game of that day, once with the bodies of standing trainers in the way (`run.py solid`) and once
without (`run.py passable`), about 20 seconds each.*

It walks the campaign from the first town to the League hall in 55 legs, over the squares a player can walk on, with doors, edges, dives,
ledges, currents and the sight of every trainer, and says for each leg how long it is and which trainers cannot be passed. No tool of
the repository does that: `agents/orchestrator/map_check.py` looks at one map at a time. Whoever plans a chapter can use it to see whether a
changed map still joins the way and how many fights it forces: copy the three blocks into files of these names in a scratch folder, put
the new stops into `legs.py`, and run `python3 -B run.py solid` and `python3 -B run.py passable` there. It reads the repository and writes
`result-solid.json` and `result-passable.json` beside itself. The truth lies between the two.

What it cannot see: the player's timing, boulders and turning gates, and people whom a script moves (part "How it was counted" of the
paper). A leg it calls open may still be shut by a story flag.

## `world.py`: the walkable world and the trainers' sight

```python
"""World graph over every map's walkable squares, with trainer sight. Read-only; imports agents/orchestrator/map_check.py."""
import heapq
import json
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
REPO = Path("/home/user/pokeemerald-expansion")
sys.path.insert(0, str(REPO / "agents/orchestrator"))
from map_check import World, STEPS, DOORS, OBSTACLE_MOVES  # noqa: E402
from map_table import events, ITEM_BALL  # noqa: E402

W = World(REPO)
DIRS = {"UP": "NORTH", "DOWN": "SOUTH", "LEFT": "WEST", "RIGHT": "EAST"}
ARROWS = re.compile(r"MB_\w*ARROW_WARP|MB_(UP|DOWN)_(LEFT|RIGHT)_STAIR_WARP")
FORCED = re.compile(r"MB_(?:WALK|SLIDE)_(NORTH|SOUTH|EAST|WEST)|MB_(NORTH|SOUTH|EAST|WEST)WARD_CURRENT")
DEEP = ("MB_DEEP_WATER", "MB_INTERIOR_DEEP_WATER", "MB_SOOTOPOLIS_DEEP_WATER")


class Map:
    def __init__(self, name):
        self.name = name
        self.data = W.by_name[name]
        self.width, self.height, self.cells = W.grid(name)
        there = events(self.data, W.maps)
        self.objects = [o for o in there.get("object_events") or [] if o.get("type") != "clone"]
        self.warps = there.get("warp_events") or []
        self.warp_at = {(w["x"], w["y"]): w for w in self.warps}
        self.triggers = there.get("coord_events") or []
        self.conn = {c["direction"]: c for c in self.data.get("connections") or []}
        path = REPO / "app/data/maps" / name / "scripts.inc"
        self.scripts = path.read_text(encoding="utf-8") if path.is_file() else ""


MAPS = {}


def M(name):
    if name not in MAPS:
        MAPS[name] = Map(name)
    return MAPS[name]


# ---------------------------------------------------------------- trainers
def script_trainers(m, label):
    """The TRAINER ids of the trainerbattle lines of a label's block (up to the next label)."""
    found = re.search(rf"^{re.escape(label)}::?\n(.*?)(?=^\w+::?\s*$)", m.scripts + "\nEND_OF_FILE::\n", re.M | re.S)
    if not found:
        return []
    return re.findall(r"^\s*trainerbattle(?!_rematch)\w*\s+(?:\w+,\s*)?TRAINER_(\w+)", found[1], re.M)


def facing(mt):
    mt = mt.removeprefix("MOVEMENT_TYPE_")
    if mt.startswith(("ROTATE", "LOOK_AROUND", "BURIED", "COPY_PLAYER")):
        return ["UP", "DOWN", "LEFT", "RIGHT"], "turns" if not mt.startswith("COPY") else "copies"
    if mt.startswith(("TREE_DISGUISE", "MOUNTAIN_DISGUISE")):
        return ["DOWN"], "fixed"
    if m := re.match(r"(?:FACE|WALK_IN_PLACE|JOG_IN_PLACE|WALK_SLOWLY_IN_PLACE)_(.*)", mt):
        ways = [w for w in m[1].split("_") if w != "AND"]
        return ways, "fixed" if len(ways) == 1 else "turns"
    if m := re.match(r"WALK_SEQUENCE_(\w+)", mt):
        return m[1].split("_"), "walks-loop"
    if m := re.match(r"WALK_(\w+?)_AND_(\w+)", mt):
        return [m[1], m[2]], "walks"
    raise ValueError(mt)


def walkable_for_trainer(m, at, elevation):
    if at not in m.cells:
        return False
    collision, el, _ = m.cells[at]
    if collision:
        return False
    return elevation == 0 or el in (0, 15, elevation)


class Trainer:
    def __init__(self, m, o, ids):
        self.map, self.obj = m.name, o
        self.id = ids[0] if ids else "?" + o["script"]
        self.home = (o["x"], o["y"])
        self.sight = int(o.get("trainer_sight_or_berry_tree_id") or 0)
        buried = o.get("trainer_type") == "TRAINER_TYPE_BURIED"
        self.ways, self.kind = facing(o["movement_type"])
        if buried:
            self.ways, self.kind = ["UP", "DOWN", "LEFT", "RIGHT"], "turns"
        self.flag = o.get("flag")
        self.elevation = m.cells.get(self.home, (0, 3, ""))[1]

    def positions(self, m, occupied):
        """(position, ways it may face there) over the trainer's movement."""
        o = self.obj
        if self.kind not in ("walks", "walks-loop"):
            return [(self.home, self.ways)]
        rx, ry = int(o["movement_range_x"]) or 1, int(o["movement_range_y"]) or 1
        hx, hy = self.home

        def free(at):
            return (walkable_for_trainer(m, at, self.elevation) and at not in occupied
                    and abs(at[0] - hx) <= rx and abs(at[1] - hy) <= ry)

        found = {(self.home, self.ways[0])}
        if self.kind == "walks":
            for way in self.ways:
                dx, dy = STEPS[DIRS[way]]
                at = self.home
                found.add((at, way))
                while free((at[0] + dx, at[1] + dy)):
                    at = (at[0] + dx, at[1] + dy)
                    found.add((at, way))
        else:
            at, i = self.home, 0
            for _ in range(300):
                way = self.ways[i % 4]
                dx, dy = STEPS[DIRS[way]]
                nxt = (at[0] + dx, at[1] + dy)
                if free(nxt):
                    at = nxt
                    found.add((at, way))
                else:
                    i += 1
                    found.add((at, self.ways[i % 4]))
        return [(at, [way]) for at, way in found]

    def seen(self, occupied, strict):
        """The squares it sees. strict: every direction it turns or walks to; else only a trainer that stands and faces one way."""
        m = M(self.map)
        if not strict and self.kind != "fixed":
            return set()
        cells = set()
        others = occupied - {self.home}
        for (x, y), ways in self.positions(m, others):
            for way in ways:
                dx, dy = STEPS[DIRS[way]]
                for d in range(1, self.sight + 1):
                    at = (x + dx * d, y + dy * d)
                    if not walkable_for_trainer(m, at, self.elevation) or at in others:
                        break
                    cells.add(at)
        return cells


def map_objects(name):
    """Trainers of a map, and the other objects that stand in the way."""
    m = M(name)
    trainers, others = [], []
    for o in m.objects:
        ids = script_trainers(m, o.get("script", ""))
        if o.get("trainer_type", "TRAINER_TYPE_NONE") not in ("TRAINER_TYPE_NONE", "0"):
            trainers.append(Trainer(m, o, ids))
        else:
            others.append((o, ids))
    return trainers, others


# ---------------------------------------------------------------- the graph
class Graph:
    """One leg's world: `maps` are open, `moves` the field moves the player has, `shut` squares closed by the story,
    `links` extra edges (map, x, y) -> (map, x, y), `open_cells` squares a script opens."""

    def __init__(self, maps, moves, shut=(), links=(), open_cells=(), npcs=True):
        self.maps = set(maps)
        self.moves = set(moves)
        self.links = {}
        for a, b in links:
            self.links.setdefault(a, []).append(b)
        self.open_cells = set(open_cells)
        self.solid = {}
        for name in self.maps:
            m = M(name)
            solid = {(x, y) for n, x, y in shut if n == name}
            for o in m.objects:
                at = (o["x"], o["y"])
                gfx = o.get("graphics_id")
                if o.get("trainer_type", "TRAINER_TYPE_NONE") not in ("TRAINER_TYPE_NONE", "0") or script_trainers(m, o.get("script", "")):
                    continue
                if gfx in OBSTACLE_MOVES:
                    if OBSTACLE_MOVES[gfx] not in self.moves:
                        solid.add(at)
                elif gfx == ITEM_BALL or not npcs:
                    continue
                elif str(o.get("flag")) == "0" and str(o.get("script")) not in ("0x0", "0", "NULL") and not re.search("WANDER|WALK_(?!IN_PLACE)|INVISIBLE", o.get("movement_type", "")):
                    if gfx != "OBJ_EVENT_GFX_BERRY_TREE":
                        solid.add(at)
            self.solid[name] = solid

    def cell(self, name, at):
        m = M(name)
        c = m.cells.get(at)
        if c and (name, at[0], at[1]) in self.open_cells:
            return (0, 3, "MB_NORMAL")
        return c

    def passable(self, name, here, level, at, way):
        """The elevation after a step onto `at` from the cell `here`, or None (the rules of map_check.flood)."""
        c = self.cell(name, at)
        if c is None:
            return None
        collision, elevation, behavior = c
        if collision or at in self.solid[name]:
            return None
        wet, was_wet = behavior in W.surfable, here[2] in W.surfable
        if wet and "Surf" not in self.moves:
            return None
        if behavior == "MB_WATERFALL" and "Waterfall" not in self.moves and way == "NORTH":
            return None
        mounts, dismounts = wet and not was_wet and level == 3, was_wet and not wet and elevation == 3
        if not (level == 0 or elevation in (0, 15, level) or mounts or dismounts):
            return None
        return level if 15 in (elevation, here[1]) else elevation

    def arrive(self, warp):
        dest = warp["dest_map"]
        name = W.by_id.get(dest)
        number = str(warp.get("dest_warp_id"))
        if name is None or name not in self.maps or not number.isdigit() or int(number) >= len(M(name).warps):
            return None
        w = M(name).warps[int(number)]
        at = (w["x"], w["y"])
        c = M(name).cells.get(at)
        if c is None:
            return None
        if c[0] or c[2] == "MB_ANIMATED_DOOR":
            at = (at[0], at[1] + 1)
            c = M(name).cells.get(at)
        return (name, at, c[1]) if c else None

    def land(self, name, at, level):
        """Forced movement (currents, slides): the node where the player comes to rest, and the squares crossed."""
        crossed = [(name, at)]
        for _ in range(200):
            c = self.cell(name, at)
            found = FORCED.match(c[2])
            if not found:
                break
            way = found[1] or found[2]
            nxt = (at[0] + STEPS[way][0], at[1] + STEPS[way][1])
            new = self.passable(name, c, level, nxt, way)
            if new is None:
                break
            at, level = nxt, new
            crossed.append((name, at))
        return (name, at, level), crossed

    def neighbors(self, node):
        """((map, at, level), squares crossed, steps) for each move from the node."""
        name, at, level = node
        m = M(name)
        here = self.cell(name, at)
        x, y = at
        for way, (dx, dy) in STEPS.items():
            to = (x + dx, y + dy)
            if to in m.warp_at:
                warp = m.warp_at[to]
                c = m.cells.get(to)
                door = c and c[2] in ("MB_ANIMATED_DOOR", "MB_PETALBURG_GYM_DOOR", "MB_WATER_DOOR")
                if door and way == "NORTH" or c and c[0] and not door:
                    if dest := self.arrive(warp):
                        yield dest, [(dest[0], dest[1])], 1
                    continue
            if to not in m.cells:
                direction = {"NORTH": "up", "SOUTH": "down", "WEST": "left", "EAST": "right"}[way]
                found = None
                for c in m.data.get("connections") or []:  # a side may have two neighbours (Route111's west)
                    other = W.by_id.get(c["map"])
                    if c["direction"] != direction or other not in self.maps:
                        continue
                    o = M(other)
                    off = int(c.get("offset") or 0)
                    far = {"up": (x - off, o.height - 1), "down": (x - off, 0), "left": (o.width - 1, y - off), "right": (0, y - off)}[direction]
                    if far in o.cells:
                        found = other, far
                if found is None:
                    continue
                other, to = found
                new = self.passable(other, here, level, to, way)
                if new is not None:
                    dest, crossed = self.land(other, to, new)
                    yield dest, crossed, len(crossed)
                continue
            behavior = m.cells[to][2]
            if behavior == f"MB_JUMP_{way}":
                over = (x + 2 * dx, y + 2 * dy)
                c = self.cell(name, over)
                if c and not c[0] and over not in self.solid[name]:
                    yield (name, over, c[1]), [(name, over)], 2
                continue
            new = self.passable(name, here, level, to, way)
            if new is None:
                continue
            warp = m.warp_at.get(to)
            if warp:
                dest = self.arrive(warp)
                if dest:
                    yield dest, [(name, to), (dest[0], dest[1])], 1
                    if not (ARROWS.match(behavior) or behavior not in DOORS):
                        continue
            dest, crossed = self.land(name, to, new)
            yield dest, crossed, len(crossed)
        if "Dive" in self.moves:
            if "dive" in m.conn and here[2] in DEEP and (other := W.by_id[m.conn["dive"]["map"]]) in self.maps:
                c = M(other).cells.get(at)
                if c and not c[0]:
                    yield (other, at, c[1]), [(other, at)], 1
            if "emerge" in m.conn and here[2] != "MB_NO_SURFACING" and (other := W.by_id[m.conn["emerge"]["map"]]) in self.maps:
                c = M(other).cells.get(at)
                if c and not c[0] and c[2] in W.surfable:
                    yield (other, at, c[1]), [(other, at)], 1
        for n2, x2, y2 in self.links.get((name, x, y), ()):
            c = M(n2).cells[x2, y2]
            yield (n2, (x2, y2), c[1]), [(n2, (x2, y2))], 1

    def search(self, starts, goals, seeing=None, forbid=frozenset()):
        """Least (fights, steps) from the start nodes to a goal square. `seeing`: {(map, at): set of trainer ids}.
        `forbid`: trainer ids whose squares may not be entered. Returns (fights set, steps, path nodes) or None."""
        seeing = seeing or {}
        best, heap, back = {}, [], {}
        for node in starts:
            best[node] = (0, 0)
            heapq.heappush(heap, (0, 0, node, frozenset()))
        while heap:
            fights, steps, node, met = heapq.heappop(heap)
            if (fights, steps) > best[node]:
                continue
            if (node[0], node[1]) in goals:
                path = [node]
                while path[-1] in back:
                    path.append(back[path[-1]][0])
                return met_of(path, back), steps, path[::-1]
            for dest, crossed, cost in self.neighbors(node):
                saw = set()
                for square in crossed:
                    saw |= seeing.get(square, set())
                if saw & forbid:
                    continue
                new = saw - met
                value = (fights + len(new), steps + cost)
                if value < best.get(dest, (10**9, 0)):
                    best[dest] = value
                    back[dest] = (node, frozenset(saw))
                    heapq.heappush(heap, (value[0], value[1], dest, met | new))
        return None

    def node(self, name, at):
        return (name, at, M(name).cells[at][1])


def met_of(path, back):
    found = set()
    for node in path:
        if node in back:
            found |= back[node][1]
    return found
```

## `legs.py`: the 55 legs, written by hand

```python
"""The main path as a list of legs, in the order of sStorySteps (app/src/monotype/data/quests.h). Hand written; each leg ends at a stop.
(badges, name, kind, maps, goal, start_override, flags). goal: ('on', map, x, y) a square; ('by', map, x, y) a square beside a person.
kind: fight / talk / item / walk. A fight stop's `n` = scripted fights it holds (sight fights are found by the search)."""

L = []


def leg(badges, name, kind, maps, goal, start=None, scripted=(), flag="", fly=True):
    L.append(dict(badges=badges, name=name, kind=kind, maps=maps.split(), goal=goal, start=start, scripted=list(scripted), flag=flag, fly=fly))


# ---- to Roxanne
leg(0, "Save Birch (bag on Route 101)", "fight", "LittlerootTown Route101", ("by", "Route101", 7, 14), start=("LittlerootTown", 5, 9))
leg(0, "Starter in the lab", "talk", "LittlerootTown LittlerootTown_ProfessorBirchsLab", ("by", "LittlerootTown_ProfessorBirchsLab", 6, 4), start=("LittlerootTown_ProfessorBirchsLab", 6, 11))
leg(0, "Rival, Route 103", "fight", "LittlerootTown LittlerootTown_ProfessorBirchsLab Route101 OldaleTown Route103", ("by", "Route103", 10, 3), scripted=["rival 1"], flag="FLAG_DEFEATED_RIVAL_ROUTE103")
leg(0, "Pokedex in the lab", "talk", "LittlerootTown LittlerootTown_ProfessorBirchsLab Route101 OldaleTown Route103", ("by", "LittlerootTown_ProfessorBirchsLab", 6, 4), flag="FLAG_SYS_POKEDEX_GET")
leg(0, "Dad in Petalburg Gym (Wally scene)", "talk", "LittlerootTown LittlerootTown_ProfessorBirchsLab Route101 OldaleTown Route102 PetalburgCity PetalburgCity_Gym", ("on", "PetalburgCity_Gym", 4, 109), flag="VAR_PETALBURG_CITY_STATE")
leg(0, "Aqua grunt, Petalburg Woods", "fight", "PetalburgCity_Gym PetalburgCity Route104 PetalburgWoods", ("on", "PetalburgWoods", 26, 23), scripted=["GRUNT_PETALBURG_WOODS"])
leg(0, "Roxanne", "fight", "PetalburgWoods Route104 RustboroCity RustboroCity_Gym", ("by", "RustboroCity_Gym", 5, 2), scripted=["BOSS"], flag="FLAG_BADGE01_GET")
# ---- to Brawly
leg(1, "Stolen goods (Rustboro street)", "walk", "RustboroCity_Gym RustboroCity", ("on", "RustboroCity", 23, 22), flag="VAR_RUSTBORO_CITY_STATE")
leg(1, "Grunt in Rusturf Tunnel", "fight", "RustboroCity Route116 RusturfTunnel", ("by", "RusturfTunnel", 14, 5), scripted=["GRUNT_RUSTURF_TUNNEL"], flag="FLAG_RECOVERED_DEVON_GOODS")
leg(1, "Goods back; Mr. Stone's letter", "item", "RusturfTunnel Route116 RustboroCity", ("on", "RustboroCity", 30, 10), flag="FLAG_RECEIVED_POKENAV")
leg(1, "Briney's cottage (boat to Dewford)", "talk", "RustboroCity PetalburgWoods Route104 Route104_MrBrineysHouse", ("by", "Route104_MrBrineysHouse", 5, 3), start=("RustboroCity", 11, 16), flag="FLAG_VISITED_DEWFORD_TOWN")
leg(1, "Brawly", "fight", "DewfordTown DewfordTown_Gym", ("by", "DewfordTown_Gym", 4, 3), start=("DewfordTown", 12, 10), scripted=["BOSS"], flag="FLAG_BADGE02_GET")
# ---- to Wattson
leg(2, "Steven, Granite Cave (letter)", "talk", "DewfordTown_Gym DewfordTown Route106 GraniteCave_1F GraniteCave_B1F GraniteCave_B2F GraniteCave_StevensRoom", ("by", "GraniteCave_StevensRoom", 7, 8), flag="FLAG_DELIVERED_STEVEN_LETTER")
leg(2, "Briney at Dewford (boat to Slateport)", "talk", "GraniteCave_StevensRoom GraniteCave_1F GraniteCave_B1F GraniteCave_B2F Route106 DewfordTown", ("by", "DewfordTown", 12, 9), flag="FLAG_VISITED_SLATEPORT_CITY")
leg(2, "Dock, Stern's shipyard", "talk", "Route109 SlateportCity SlateportCity_SternsShipyard_1F", ("by", "SlateportCity_SternsShipyard_1F", 5, 5), start=("Route109", 21, 25), flag="FLAG_DOCK_REJECTED_DEVON_GOODS")
leg(2, "Stern in the Museum (2 grunts)", "fight", "SlateportCity_SternsShipyard_1F SlateportCity SlateportCity_OceanicMuseum_1F SlateportCity_OceanicMuseum_2F", ("by", "SlateportCity_OceanicMuseum_2F", 13, 6), scripted=["GRUNT_MUSEUM_1", "GRUNT_MUSEUM_2"], flag="FLAG_DELIVERED_DEVON_GOODS")
leg(2, "Rival, Route 110", "fight", "SlateportCity_OceanicMuseum_2F SlateportCity_OceanicMuseum_1F SlateportCity Route110", ("on", "Route110", 34, 56), scripted=["rival 3"])
leg(2, "Wally at the Mauville Gym door", "fight", "Route110 MauvilleCity", ("by", "MauvilleCity", 8, 6), scripted=["wally 1"], flag="FLAG_DEFEATED_WALLY_MAUVILLE")
leg(2, "Wattson", "fight", "MauvilleCity MauvilleCity_Gym", ("by", "MauvilleCity_Gym", 5, 2), scripted=["BOSS"], flag="FLAG_BADGE03_GET")
# ---- to Flannery
ROAD = "Route111 Route112 FieryPath Route113 FallarborTown Route114 MeteorFalls_1F_1R"
leg(3, "Magma takes the meteorite, Meteor Falls", "talk", "MauvilleCity_Gym MauvilleCity " + ROAD, ("on", "MeteorFalls_1F_1R", 14, 18), flag="FLAG_MET_ARCHIE_METEOR_FALLS")
leg(3, "Cable car up Mt. Chimney", "talk", "MauvilleCity Route112_CableCarStation " + ROAD, ("by", "Route112_CableCarStation", 6, 6))
leg(3, "Maxie on Mt. Chimney", "fight", "MtChimney_CableCarStation MtChimney", ("by", "MtChimney", 13, 6), start=("MtChimney", 17, 37), scripted=["MAXIE_MT_CHIMNEY"], flag="FLAG_DEFEATED_EVIL_TEAM_MT_CHIMNEY")
leg(3, "Flannery", "fight", "MtChimney JaggedPass Route112 LavaridgeTown LavaridgeTown_Gym_1F LavaridgeTown_Gym_B1F", ("by", "LavaridgeTown_Gym_1F", 13, 9), scripted=["BOSS"], flag="FLAG_BADGE04_GET", fly=False)
# ---- to Norman
leg(4, "Go-Goggles from the rival (Lavaridge)", "item", "LavaridgeTown_Gym_1F LavaridgeTown_Gym_B1F LavaridgeTown", ("on", "LavaridgeTown", 9, 8), flag="FLAG_RECEIVED_GO_GOGGLES")
leg(4, "Norman", "fight", "PetalburgCity PetalburgCity_Gym", ("by", "PetalburgCity_Gym", 4, 2), start=("PetalburgCity", 20, 17), scripted=["BOSS"], flag="FLAG_BADGE05_GET")
# ---- to Winona
leg(5, "Surf from Wally's father", "item", "PetalburgCity PetalburgCity_WallysHouse", ("by", "PetalburgCity_WallysHouse", 3, 4), start=("PetalburgCity_WallysHouse", 3, 6), flag="FLAG_RECEIVED_HM_SURF")
leg(5, "Steven on Route 118", "talk", "MauvilleCity Route118", ("on", "Route118", 44, 11), start=("MauvilleCity", 22, 6))
leg(5, "Shelly, Weather Institute", "fight", "Route118 Route119 Route119_WeatherInstitute_1F Route119_WeatherInstitute_2F", ("by", "Route119_WeatherInstitute_2F", 4, 6), scripted=["SHELLY_WEATHER_INSTITUTE"], flag="FLAG_HIDE_ROUTE_119_TEAM_AQUA")
leg(5, "Rival, Route 119 (Fly HM)", "fight", "Route119_WeatherInstitute_2F Route119_WeatherInstitute_1F Route119", ("on", "Route119", 25, 31), scripted=["rival 4"])
leg(5, "Fortree: the unseen thing", "walk", "Route119 FortreeCity", ("by", "FortreeCity", 25, 8), flag="FLAG_VISITED_FORTREE_CITY")
leg(5, "Steven, Route 120 (Devon Scope, wild Kecleon)", "fight", "FortreeCity Route120", ("by", "Route120", 13, 15), flag="FLAG_RECEIVED_DEVON_SCOPE")
leg(5, "Use the Scope in Fortree (wild Kecleon)", "fight", "Route120 FortreeCity", ("by", "FortreeCity", 25, 8), flag="FLAG_KECLEON_FLED_FORTREE")
leg(5, "Winona", "fight", "FortreeCity FortreeCity_Gym", ("by", "FortreeCity_Gym", 15, 2), scripted=["BOSS"], flag="FLAG_BADGE06_GET")
# ---- to Tate and Liza
PYRE = "Route122 MtPyre_1F MtPyre_2F MtPyre_3F MtPyre_4F MtPyre_5F MtPyre_6F MtPyre_Exterior MtPyre_Summit"
leg(6, "Mt. Pyre summit (Magma Emblem)", "item", "FortreeCity_Gym FortreeCity Route120 Route121 " + PYRE, ("by", "MtPyre_Summit", 23, 5), flag="FLAG_RECEIVED_RED_OR_BLUE_ORB")
leg(6, "Cable car up (to Jagged Pass)", "talk", "MtPyre_Summit Route121 LilycoveCity LavaridgeTown MauvilleCity Route111 Route112 Route112_CableCarStation " + PYRE, ("by", "Route112_CableCarStation", 6, 6))
HIDE = ["MagmaHideout_%s" % s for s in "1F 2F_1R 2F_2R 2F_3R 3F_1R 3F_2R 3F_3R 4F".split()]
leg(6, "Guard at the hideout door, Jagged Pass", "fight", "MtChimney JaggedPass", ("on", "JaggedPass", 16, 19), start=("MtChimney", 17, 37), scripted=["GRUNT_JAGGED_PASS"], fly=False)
leg(6, "Maxie, Magma Hideout", "fight", "JaggedPass " + " ".join(HIDE), ("by", "MagmaHideout_4F", 16, 21), scripted=["MAXIE_MAGMA_HIDEOUT"], flag="FLAG_GROUDON_AWAKENED_MAGMA_HIDEOUT", fly=False)
leg(6, "Harbor scene, Slateport", "walk", "SlateportCity SlateportCity_Harbor", ("on", "SlateportCity_Harbor", 8, 12), start=("SlateportCity", 19, 20), flag="FLAG_MET_TEAM_AQUA_HARBOR")
AQUA = "AquaHideout_1F AquaHideout_B1F AquaHideout_B2F"
leg(6, "Matt, Aqua Hideout", "fight", "LilycoveCity " + AQUA, ("by", "AquaHideout_B2F", 23, 19), start=("LilycoveCity", 24, 15), scripted=["MATT"], flag="FLAG_TEAM_AQUA_ESCAPED_IN_SUBMARINE")
leg(6, "Reach Mossdeep", "walk", AQUA + " LilycoveCity Route124 MossdeepCity", ("on", "MossdeepCity", 28, 17), flag="FLAG_VISITED_MOSSDEEP_CITY")
leg(6, "Tate and Liza", "fight", "MossdeepCity MossdeepCity_Gym", ("by", "MossdeepCity_Gym", 23, 7), scripted=["BOSS"], flag="FLAG_BADGE07_GET")
# ---- to Juan
SPACE = "MossdeepCity MossdeepCity_SpaceCenter_1F MossdeepCity_SpaceCenter_2F"
leg(7, "Space Center: Maxie and Tabitha (with Steven)", "fight", "MossdeepCity_Gym " + SPACE, ("by", "MossdeepCity_SpaceCenter_2F", 1, 9), scripted=["GRUNT_SPACE_CENTER_5", "GRUNT_SPACE_CENTER_6", "GRUNT_SPACE_CENTER_7", "MAXIE_MOSSDEEP", "TABITHA_MOSSDEEP"], flag="VAR_MOSSDEEP_CITY_STATE")
leg(7, "Dive from Steven", "item", SPACE + " MossdeepCity_StevensHouse", ("by", "MossdeepCity_StevensHouse", 9, 6), flag="FLAG_RECEIVED_HM_DIVE")
SEA = ["SeafloorCavern_Room%d" % i for i in range(1, 10)] + ["SeafloorCavern_Entrance"]
leg(7, "Archie, Seafloor Cavern", "fight", "MossdeepCity_StevensHouse MossdeepCity Route127 Route128 Underwater_Route128 Underwater_SeafloorCavern " + " ".join(SEA), ("on", "SeafloorCavern_Room9", 17, 42), scripted=["ARCHIE"], flag="FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN")
leg(7, "Sootopolis: the clash (dive on Route 126)", "walk", "MossdeepCity Route124 Route126 Route127 Route128 Underwater_Route126 Underwater_SootopolisCity SootopolisCity", ("on", "SootopolisCity", 29, 54), start=("Route128", 60, 20), flag="FLAG_VISITED_SOOTOPOLIS_CITY")
leg(7, "Steven in Sootopolis", "talk", "SootopolisCity", ("by", "SootopolisCity", 20, 36), flag="FLAG_STEVEN_GUIDES_TO_CAVE_OF_ORIGIN")
leg(7, "Wallace, Cave of Origin", "talk", "SootopolisCity CaveOfOrigin_Entrance CaveOfOrigin_1F CaveOfOrigin_B1F", ("by", "CaveOfOrigin_B1F", 9, 13), start=("SootopolisCity", 31, 17), flag="FLAG_WALLACE_GOES_TO_SKY_PILLAR")
PILLAR = "Route131 SkyPillar_Entrance SkyPillar_Outside SkyPillar_1F SkyPillar_2F SkyPillar_3F SkyPillar_4F SkyPillar_5F SkyPillar_Top"
leg(7, "Sky Pillar top (after three trials)", "talk", "MossdeepCity Route127 Route128 Route129 Route130 " + PILLAR, ("on", "SkyPillar_Top", 14, 9), start=("MossdeepCity", 28, 17), flag="VAR_SKY_PILLAR_STATE")
leg(7, "Maxie and Archie at the Gym door", "talk", "SootopolisCity", ("by", "SootopolisCity", 29, 33), start=("SootopolisCity", 43, 32), flag="FLAG_SOOTOPOLIS_ARCHIE_MAXIE_LEAVE")
leg(7, "Waterfall from Wallace", "item", "SootopolisCity", ("by", "SootopolisCity", 31, 18), flag="FLAG_RECEIVED_HM_WATERFALL")
leg(7, "Juan", "fight", "SootopolisCity SootopolisCity_Gym_1F SootopolisCity_Gym_B1F", ("by", "SootopolisCity_Gym_1F", 8, 2), scripted=["BOSS"], flag="FLAG_BADGE08_GET")
# ---- to the League (spots and rematches are Fly errands in any order; not walked)
leg(8, "League gate, Ever Grande", "talk", "MossdeepCity Route127 Route128 EverGrandeCity", ("on", "EverGrandeCity", 18, 42), start=("MossdeepCity", 28, 17), flag="FLAG_LEAGUE_GATE_OPEN", fly=False)
VR = "VictoryRoad_1F VictoryRoad_B1F VictoryRoad_B2F"
leg(8, "Wally, inside Victory Road", "fight", "EverGrandeCity " + VR, ("on", "VictoryRoad_1F", 2, 23), scripted=["wally 2"], fly=False)
leg(8, "Rival before the League", "fight", VR + " EverGrandeCity", ("on", "EverGrandeCity", 18, 27), scripted=["rival 6"], flag="FLAG_HIDE_EVER_GRANDE_CITY_RIVAL", fly=False)
leg(8, "League hall", "walk", "EverGrandeCity EverGrandeCity_PokemonLeague_1F", ("on", "EverGrandeCity_PokemonLeague_1F", 9, 2), fly=False)
```

## `run.py`: the search over every leg

```python
"""Walk the legs and count the trainers no way goes round: python3 -B run.py solid|passable

solid:    a standing trainer's square is a wall, beaten or not (the trainer is at home when the player comes back to a map).
          Where that leaves no way at all, the trainer in the way is reopened and counts as fought.
passable: a standing trainer's square is walked through by fighting it (a trainer who sees the player walks up and leaves it).
Walking trainers block nothing in either. "strict": turners and walkers see every way they turn or walk; "sure": only a
trainer that stands and faces one way sees (every turner is slipped past). Writes result-<setting>.json beside itself."""
import collections
import itertools
import json
import re
import sys
from pathlib import Path

from world import W, M, Graph, map_objects, STEPS
from legs import L
import level_curve as lc

HERE = Path(__file__).parent
FLY_FROM = {"LittlerootTown": (5, 9), "OldaleTown": (6, 17), "PetalburgCity": (20, 17), "RustboroCity": (16, 39),
            "DewfordTown": (2, 11), "SlateportCity": (19, 20), "MauvilleCity": (22, 6), "LavaridgeTown": (9, 7),
            "FallarborTown": (14, 8), "FortreeCity": (5, 7), "LilycoveCity": (24, 15), "MossdeepCity": (28, 17),
            "SootopolisCity": (43, 32)}
# Teams that leave after their scene: the flag, and the leg after which they are gone.
GONE_AFTER = {"FLAG_HIDE_MT_CHIMNEY_TEAM_MAGMA": "Maxie on Mt. Chimney", "FLAG_HIDE_ROUTE_119_TEAM_AQUA": "Shelly",
              "FLAG_HIDE_MT_PYRE_SUMMIT_TEAM_AQUA": "Mt. Pyre summit", "FLAG_HIDE_MAGMA_HIDEOUT_GRUNTS": "Maxie, Magma",
              "FLAG_HIDE_AQUA_HIDEOUT_GRUNTS": "Matt", "FLAG_HIDE_MOSSDEEP_CITY_SPACE_CENTER_1F_TEAM_MAGMA": "Space Center"}
LEG_AT = {flag: next(i for i, l in enumerate(L) if l["name"].startswith(name)) for flag, name in GONE_AFTER.items()}
# Petalburg Gym: talk trainers behind locked doors, one of each layer of rooms (one taken for each).
PETALBURG = ["RANDALL", "ALEXIA", "JODY"]
# Route 131 has the Sky Pillar layout when the player climbs it (Route131_EventScript_SetLayout).
W.layouts["LAYOUT_ROUTE131"] = W.layouts["LAYOUT_ROUTE131_SKY_PILLAR"]
W.grids.pop("Route131", None)
SHUT_DESERT = [("Route111", t["x"], t["y"]) for t in M("Route111").triggers if "ViciousSandstorm" in str(t.get("script"))]
STANDS = lambda t: t.kind not in ("walks", "walks-loop")  # noqa: E731


class Slopes(Graph):
    def passable(self, name, here, level, at, way):
        c = self.cell(name, at)
        if c and (c[2] == "MB_BUMPY_SLOPE" or c[2] == "MB_MUDDY_SLOPE" and way != "SOUTH"):
            return None
        return super().passable(name, here, level, at, way)


def moves(badges):
    needs = {"Cut": 1, "Rock Smash": 3, "Strength": 4, "Surf": 5, "Dive": 7, "Waterfall": 8}
    return {m for m, n in needs.items() if badges >= n}


def script_opens(name):
    found = re.findall(r"^\s*setmetatile (\d+), (\d+), \w+, (TRUE|FALSE|\d)", M(name).scripts, re.M)
    return [(name, int(x), int(y)) for x, y, solid in found if solid in ("FALSE", "0")]


def graph(leg):
    links = []
    if "Underwater_SeafloorCavern" in leg["maps"]:
        links.append((("Underwater_SeafloorCavern", 6, 5), ("SeafloorCavern_Entrance", 10, 17)))
    if "Underwater_SootopolisCity" in leg["maps"]:
        under = M("Underwater_SootopolisCity")
        links += [(("Underwater_SootopolisCity", x, y), ("SootopolisCity", 29, 53)) for (x, y), c in under.cells.items() if not c[0]]
    for up, down in (("SkyPillar_4F", "SkyPillar_3F"), ("SkyPillar_2F", "SkyPillar_1F")):
        if up in leg["maps"]:  # a cracked floor or a hole drops the player one floor
            links += [((up, x, y), (down, x, y)) for (x, y), c in M(up).cells.items()
                      if c[2].startswith("MB_CRACKED_FLOOR") and (x, y) in M(down).cells and not M(down).cells[x, y][0]]
    opened = [c for n in leg["maps"] if n.startswith(("SootopolisCity_Gym", "PetalburgCity_Gym", "MauvilleCity_Gym")) for c in script_opens(n)]
    have = moves(leg["badges"])
    if leg["name"] in ("Surf from Wally's father", "Norman"):
        have.discard("Surf")
    return Slopes(leg["maps"], have, shut=SHUT_DESERT if leg["badges"] < 4 else [], links=links, open_cells=opened)


def goals_of(leg, g):
    how, name, x, y = leg["goal"]
    if how == "on":
        return {(name, (x, y))}
    out = set()
    for dx, dy in STEPS.values():
        for d in (1, 2):  # 2: across a counter
            at = (x + dx * d, y + dy * d)
            c = M(name).cells.get(at)
            if c and not c[0] and at not in g.solid[name]:
                if d == 1 or M(name).cells[x + dx, y + dy][0] or (x + dx, y + dy) in g.solid[name]:
                    out.add((name, at))
    return out


def present(leg, i, name):
    """The map's sight trainers that are there on leg i."""
    if name.startswith("PetalburgCity_Gym"):
        return []
    return [t for t in map_objects(name)[0]
            if not (t.id.startswith("GRUNT_SPOT_") or leg["badges"] <= 3 and t.flag == "FLAG_HIDE_MT_CHIMNEY_TRAINERS"
                    or t.flag in LEG_AT and i > LEG_AT[t.flag])]


def sights(leg, i, strict, gone, walls):
    """{(map, square): ids} of the trainers not yet fought. `walls`: the bodies that are closed."""
    seeing = {}
    for name in leg["maps"]:
        trainers = present(leg, i, name)
        occupied = {t.home for t in trainers if STANDS(t)}
        for t in trainers:
            if t.id in gone:
                continue
            cells = t.seen(occupied, strict)
            if STANDS(t) and (name, t.home) not in walls:
                cells = cells | {t.home}
            for at in cells:
                seeing.setdefault((name, at), set()).add(t.id)
    return seeing


def mauville(strict, solid):
    """The Mauville Gym with its barriers: a switch other than the last one stepped on swaps them. Returns (forced, picked)."""
    m = M("MauvilleCity_Gym")
    alt = {(int(x), int(y)): c == "TRUE" for x, y, c in re.findall(
        r"setmetatile (\d+), (\d+), \w+, (TRUE|FALSE)", m.scripts.split("SetAltBarriers::")[1].split("end")[0])}
    switch = {(t["x"], t["y"]): i for i, t in enumerate(m.triggers)}
    g = graph(next(l for l in L if l["name"] == "Wattson"))
    trainers = map_objects("MauvilleCity_Gym")[0]
    homes = {t.home for t in trainers}
    seeing = {}
    for t in trainers:
        for at in t.seen(homes, strict) | (set() if solid else {t.home}):
            seeing.setdefault(at, set()).add(t.id)
    closed = g.solid["MauvilleCity_Gym"] | (homes if solid else set())

    def way(allowed):
        start = ((4, 19), False, None)
        seen, todo = {start}, [start]
        while todo:
            at, state, last = todo.pop()
            if abs(at[0] - 5) + abs(at[1] - 2) == 1:
                return True
            for dx, dy in STEPS.values():
                to = (at[0] + dx, at[1] + dy)
                if to not in m.cells or to in closed or seeing.get(to, set()) - allowed:
                    continue
                if alt[to] if state and to in alt else m.cells[to][0]:
                    continue
                new = (to, not state, switch[to]) if to in switch and switch[to] != last else (to, state, last)
                if new not in seen:
                    seen.add(new)
                    todo.append(new)
        return False

    ids = [t.id for t in trainers]
    forced = [i for i in ids if not way(set(ids) - {i})]
    for k in range(len(ids) + 1):
        for some in itertools.combinations(sorted(set(ids) - set(forced), reverse=True), k):  # BEN first: the shorter walk
            if way(set(forced) | set(some)):
                return forced, list(some)
    raise SystemExit("no way through the Mauville Gym")


def walk(strict, solid):
    gone, pos, rows, visited, reopened = set(), None, [], set(), []
    for i, leg in enumerate(L):
        g = graph(leg)
        walls = {}
        if solid:
            walls = {(n, t.home): t.id for n in leg["maps"] for t in present(leg, i, n) if STANDS(t)}
            for n, at in walls:
                g.solid[n].add(at)

        def starts(fly):
            where = leg["start"]
            out = [g.node(where[0], (where[1], where[2])) if where else pos]
            if fly and leg["fly"] and leg["badges"] >= 3:
                out += [g.node(n, at) for n, at in FLY_FROM.items() if n in g.maps and n in visited]
            return out

        # no way at all with bodies closed: reopen the fewest that give one
        if walls and g.search(starts(True), goals_of(leg, g)) is None:
            for k in (1, 2, 3):
                found = None
                for some in itertools.combinations(sorted(walls), k):
                    for n, at in some:
                        g.solid[n].discard(at)
                    if g.search(starts(True), goals_of(leg, g)) is not None:
                        found = some
                        break
                    for n, at in some:
                        g.solid[n].add(at)
                if found:
                    for key in found:
                        reopened.append((leg["name"], walls.pop(key)))
                    break
        goals = goals_of(leg, g)
        walk_starts, fly_starts = starts(False), starts(True)
        foot, flown = g.search(walk_starts, goals), g.search(fly_starts, goals)
        best = foot or flown
        if best is None:
            raise SystemExit(f"no way: {leg['name']}")
        seeing = sights(leg, i, strict, gone, walls)
        first = g.search(fly_starts, goals, seeing)
        forced = [t for t in sorted(first[0]) if g.search(fly_starts, goals, seeing, frozenset([t])) is None]
        free = {k: v - set(forced) for k, v in seeing.items()}
        either = sorted(g.search(fly_starts, goals, free)[0])
        if leg["name"] == "Wattson":
            forced, either = mauville(strict, solid)
        if leg["name"] == "Norman":
            either = PETALBURG
        want = set(forced) | set(either)
        full = g.search(walk_starts, goals, seeing) or g.search(fly_starts, goals, seeing)
        path, met, marks = full[2], set(), []
        for step, (n, at, _) in enumerate(path):
            for t in sorted((seeing.get((n, at), set()) & want) - met):
                met.add(t)
                marks.append((step, t, n))
        cuts = [0] + [s for s, _, _ in marks] + [len(path) - 1]
        rows.append(dict(badges=leg["badges"], name=leg["name"], kind=leg["kind"], map=leg["goal"][1], scripted=leg["scripted"],
                         forced=forced, either=either, order=[(t, n) for _, t, n in marks],
                         segments=[b - a for a, b in zip(cuts, cuts[1:])], steps=best[1],
                         water=sum(M(n).cells[at][2] in W.surfable for n, at, _ in best[2][1:]),
                         flown=flown[1] if flown else best[1]))
        visited |= {p[0] for p in best[2]} | {leg["goal"][1]} | ({leg["start"][0]} if leg["start"] else set())
        gone |= want
        pos = full[2][-1]
    return rows, reopened


# ---------------------------------------------------------------- the counts
STRETCH = ["to Roxanne", "to Brawly", "to Wattson", "to Flannery", "to Norman", "to Winona", "to Tate and Liza", "to Juan", "to Sidney"]
PUZZLE = ("MossdeepCity_Gym", "FortreeCity_Gym", "SeafloorCavern", "MagmaHideout", "VictoryRoad")


def count(solid):
    game, table = lc.Game(lc.REPO), lc.growth_table(lc.REPO, "medium-fast")
    original = lc.trainers_of
    base = original(game)
    info = {n: team for rows in base for n, team, _ in rows}
    mapof = {}
    for n in W.by_name:
        trainers, others = map_objects(n)
        for t in trainers:
            mapof.setdefault(t.id, n)
        for _, ids in others:
            for i in ids:
                mapof.setdefault(i, n)
    out = {}
    for mode, strict in (("strict", True), ("sure", False)):
        rows, reopened = walk(strict, solid)
        fought = [dict() for _ in range(9)]  # stretch -> id: why

        def add(k, i, why):
            if not any(i in f for f in fought):
                fought[k][i] = why
        for r in rows:
            for i in r["scripted"]:
                if i != "BOSS":
                    add(r["badges"], i, "script")
            for i in r["forced"]:
                add(r["badges"], i, "sight")
            for i in r["either"]:
                add(r["badges"], i, "either")
        for n in [n for n, _, _ in base[8] if n.endswith("_5")][:4]:  # the gate: four rematches and three spots
            add(8, n, "gate")
        for n in sorted(n for n, _, _ in base[8] if n.startswith("GRUNT_SPOT_"))[:6]:
            add(8, n, "gate")
        out[mode] = dict(rows=rows, reopened=reopened, fought=fought)

    def levels(fought):
        taken = {i for f in fought for i in f}
        made = [[(i, info[i], 1.0) for i in fought[k]] + [(n, team, 0.0) for n, team, _ in rows if n not in taken]
                for k, rows in enumerate(base)]
        lc.trainers_of = lambda g: made
        try:
            return [o["level"] for o in lc.curve(game, table, share=0.0, size=6)[0]]
        finally:
            lc.trainers_of = original

    def stats(ids):
        return [len(ids), sum(len(info[i]) for i in ids), max([lv for i in ids for _, lv in info[i]] or [0])]

    for mode, o in out.items():
        fought = o["fought"]
        taken = {i for f in fought for i in f}
        rest = [[n for n, _, _ in rows if n not in taken] for rows in base]
        unsettled = [[n for n in r if mapof.get(n, "").startswith(PUZZLE)] for r in rest]
        both = [dict(f) for f in fought]
        for k in range(9):
            both[k].update(dict.fromkeys(unsettled[k], "not settled"))
        o["forced"] = [stats(list(f)) for f in fought]
        o["avoidable"] = [stats([n for n in r if n not in u]) for r, u in zip(rest, unsettled)]
        o["unsettled"] = [stats(u) for u in unsettled]
        o["total"] = stats([i for f in fought for i in f])
        o["total_avoidable"] = stats([n for r, u in zip(rest, unsettled) for n in r if n not in u])
        o["total_unsettled"] = stats([n for u in unsettled for n in u])
        o["levels"] = levels(fought)
        o["levels_with_unsettled"] = levels(both)
        route = lambda why: sorted(i for f in fought for i, w in f.items() if w == why and re.fullmatch(r"Route\d+", mapof.get(i, "")))  # noqa: E731
        o["route_forced"], o["route_either"] = route("sight"), route("either")
        events = []
        for r in o["rows"]:
            if r["name"] == "Norman":
                events += [("fight", t) for t in PETALBURG]
            events += [("fight", t) for t, _ in r["order"] if t != r["name"]]
            if r["name"] not in ("Reach Mossdeep", "League hall"):
                events.append((r["kind"], r["name"]))
        for key, fights in (("fight_runs", True), ("quiet_runs", False)):
            found, run = [], []
            for e in events + [(None, "")]:
                if e[0] is not None and (e[0] == "fight") == fights:
                    run.append(e[1])
                else:
                    if len(run) >= 3:
                        found.append((len(run), run))
                    run = []
            o[key] = sorted(found, key=lambda f: -f[0])
        walks, carry, last = [], 0, "start"
        for r in o["rows"]:
            names = [t for t, _ in r["order"]] + [r["name"]]
            for j, s in enumerate(r["segments"]):
                carry += s
                if j == len(r["segments"]) - 1 and r["name"] in ("Reach Mossdeep", "League hall"):
                    break
                name = names[j] if j < len(names) else r["name"]
                walks.append((carry, last, name))
                carry, last = 0, name
        o["walks"] = sorted(walks, key=lambda w: -w[0])[:6]
        o["route_ids"] = len({t.id for n in W.by_name if re.fullmatch(r"Route\d+", n) for t in map_objects(n)[0] if t.sight and not t.id.startswith("?")})
        o["mapof"] = {i: mapof.get(i) for f in fought for i in f}
    return out


def main():
    if sys.argv[1:] not in (["solid"], ["passable"]):
        raise SystemExit(__doc__)
    out = count(sys.argv[1] == "solid")
    (HERE / f"result-{sys.argv[1]}.json").write_text(json.dumps(out))
    for mode, o in out.items():
        print(f"===== {sys.argv[1]} {mode}: forced {o['total']} avoidable {o['total_avoidable']} not settled {o['total_unsettled']}")
        print("levels", o["levels"], "with not settled", o["levels_with_unsettled"])
        print("forced by stretch", o["forced"])
        print("route", len(o["route_forced"]), "one of a group", len(o["route_either"]), "of", o["route_ids"])
        print("reopened bodies", o["reopened"])
        print("fight runs", [(n, r[0], r[-1]) for n, r in o["fight_runs"]])
        print("quiet runs", [(n, r[0], r[-1]) for n, r in o["quiet_runs"]])
        print("walks", o["walks"])
        print("steps", sum(r["steps"] for r in o["rows"]), "water", sum(r["water"] for r in o["rows"]), "fly", sum(r["flown"] for r in o["rows"]))


if __name__ == "__main__":
    main()
```
