"""Two Gyms whose way changes as you walk it, solved from the map's files and the game's memory before a step is taken
(way): Fortree's turning gates (src/rotating_gate.c) and Mossdeep's statues, floor switches and warp pads
(src/rotating_tile_puzzle.c). walking.search found the same ways by walking them, up to 90 seconds a call and from the
start again after every fight (TLS-068). Presses no button.
Needs common, maps and Game."""

import re
import struct
from collections import deque
from functools import lru_cache

from .common import MAP_IDS, STEPS, source
from .maps import Area, area, same_level

GATES, STATUES = "FortreeCity_Gym", "MossdeepCity_Gym"
TEMPLATES, TEMPLATE_SIZE = 64, 24  # gSaveBlock1Ptr->objectEventTemplates, just before the flags
ARROWS = tuple(STEPS[letter][:2] for letter in "RDLU")  # the order of a colour's four arrow tiles


@lru_cache(maxsize=None)
def gates() -> list[tuple[int, int, tuple]]:
    """Fortree's gates in the order of their bytes in memory: (x, y, its arms' lengths north, east, south, west when unturned)."""
    code = source("src/rotating_gate.c")
    shapes = re.findall(r"GATE_SHAPE_\w+", re.sub(r"/\*.*?\*/", "", re.search(r"enum\n\{(.*?)\};", code, re.S)[1], flags=re.S))
    layout = re.search(r"sRotatingGate_ArmLayout\[\]\[4 \* 2\] =\n\{(.*?)\n\};", code, re.S)[1]
    arms = [[int(n) for n in re.findall(r"\d", row)] for row in re.findall(r"\{(.*?)\}", layout, re.S)]
    lengths = {shape: tuple(row[i] + row[i + 1] for i in range(0, 8, 2)) for shape, row in zip(shapes, arms, strict=True)}
    table = re.search(r"sRotatingGate_FortreePuzzleConfig\[\] =\n\{(.*?)\n\};", code, re.S)[1]
    found = [(int(x), int(y), lengths[shape]) for x, y, shape in re.findall(r"\{\s*(\d+),\s*(\d+), (GATE_SHAPE_\w+)", table)]
    assert len(found) == 8, found
    return found


# What an arm sweeps when its gate turns, by where it points now (north, east, south, west), its near half and its far
# one: tiles from the gate's own, which lies below and to the right of the point it turns on (sRotatingGate_ArmPositions*).
SWEEPS = {1: (((0, -1), (1, -2)), ((0, 0), (1, 0)), ((-1, 0), (-1, 1)), ((-1, -1), (-2, -1))),
          -1: (((-1, -1), (-1, -2)), ((0, -1), (1, -1)), ((0, 0), (0, 1)), ((-1, 0), (-2, 0)))}


def pushed(letter: str, dx: int, dy: int) -> tuple[int, int, int] | None:
    """The arm met by a step onto the tile (dx, dy) from a gate's own: (where it points, how long it must be to reach
    here, the way it turns: 1 clockwise, -1 not); None if a step there meets none (sRotatingGate_RotationInfo*)."""
    if letter in "UD" and dy == (-1 if letter == "U" else 0):
        east = dx >= 0
        return 1 if east else 3, (dx + 1 if east else -dx), (-1 if east else 1) * (1 if letter == "U" else -1)
    if letter in "LR" and dx == (-1 if letter == "L" else 0):
        south = dy >= 0
        return 2 if south else 0, (dy + 1 if south else -dy), (1 if south else -1) * (1 if letter == "L" else -1)
    return None


def turned(a: Area, state: tuple, letter: str, x: int, y: int) -> tuple | None:
    """The gates' turns after a step onto (x, y), or None where a gate stops it (CheckForRotatingGatePuzzleCollision)."""
    for i, (gx, gy, arms) in enumerate(gates()):
        if not (-2 <= x - gx <= 1 and -2 <= y - gy <= 1):
            continue
        met = pushed(letter, x - gx, y - gy)
        if not met or arms[(met[0] - state[i]) % 4] < met[1]:
            continue
        for arm, length in enumerate(arms):
            for dx, dy in SWEEPS[met[2]][(state[i] + arm) % 4][:length]:
                if a.inside(gx + dx, gy + dy) and a.tile(gx + dx, gy + dy)[0]:
                    return None
        return state[:i] + ((state[i] + met[2]) % 4,) + state[i + 1:]
    return state


@lru_cache(maxsize=None)
def switches() -> dict[tuple[int, int], int]:
    """Mossdeep's floor switches: {tile: the colour of arrows whose statues it moves}."""
    script = source(f"data/maps/{STATUES}/scripts.inc")
    colours = {label: int(n) for label, n in re.findall(r"^(\w+)::\n(?:\t.*\n)*?\tmoverotatingtileobjects (\d)", script, re.M)}
    return {(x, y): colours[label] for x, y, label in triggers() if label in colours}


@lru_cache(maxsize=None)
def triggers() -> list[tuple[int, int, str]]:
    return [(c["x"], c["y"], c["script"]) for c in area(STATUES).json["coord_events"]]


@lru_cache(maxsize=None)
def pads() -> dict[tuple[int, int], tuple[int, int]]:
    """Mossdeep's warp pads: {tile: where it takes you}; one of them is a trigger, back to the entrance."""
    warps = area(STATUES).json["warp_events"]
    out = {(w["x"], w["y"]): (warps[int(w["dest_warp_id"])]["x"], warps[int(w["dest_warp_id"])]["y"])
           for w in warps if MAP_IDS.get(w["dest_map"]) == STATUES}
    x, y = re.search(r"warpmossdeepgym \w+, (\d+), (\d+)", source(f"data/maps/{STATUES}/scripts.inc")).groups()
    return out | {(tx, ty): (int(x), int(y)) for tx, ty, label in triggers() if label.endswith("WarpToEntrance")}


FIRST_ARROW = int(re.search(r"METATILE_MossdeepGym_YellowArrow_Right\s+(0x\w+)", source("include/constants/metatile_labels.h"))[1], 16)


def arrow(a: Area, x: int, y: int) -> tuple[int, tuple[int, int]] | None:
    """(colour, the step a statue here makes) of an arrow tile."""
    tile = struct.unpack_from("<H", a.blocks, 2 * (y * a.width + x))[0] & 0x3FF
    colour, way = divmod(tile - FIRST_ARROW, 8)
    return (colour, ARROWS[way]) if 0 <= colour < 5 and way < 4 else None


def standing(g, a: Area, me: dict) -> list[tuple[int, int]]:
    """Where everybody and everything on this map stands now: from the map's list in the save, which has those off
    screen too, and for those on screen from where they are."""
    base = g.save1() + g.flags_at - TEMPLATES * TEMPLATE_SIZE
    raw = g.e.read(base, TEMPLATE_SIZE * len(a.json["object_events"]))
    spots = {i + 1: struct.unpack_from("<hh", raw, i * TEMPLATE_SIZE + 4) for i in range(len(a.json["object_events"]))}
    spots |= {o["local"]: (o["x"], o["y"]) for o in g.objects() if o["here"] and o["local"] in spots and o["index"] != me["index"]}
    return list(spots.values())


def way(g, a: Area, me: dict, target: tuple[int, int], level: int = 0, avoid: set = frozenset()) -> tuple | None:
    """The shortest way from where you stand to `target`, or beside it if someone or a wall is on it, with the room as
    it is now: (the steps up to the first switch or pad, or all of them; the way to face at the end; that switch's or
    pad's tile, or None). None if this is neither room, or there is no way. avoid: steps the game refused on an earlier try."""
    if a.folder not in (GATES, STATUES):
        return None
    people = standing(g, a, me)
    if a.folder == GATES:
        start = tuple(g.e.read(g.save1() + g.vars_at, len(gates())))  # the first temporary variables, a byte a gate
        fixed = frozenset(people)
    else:
        start = tuple(sorted(spot for spot in people if arrow(a, *spot)))  # those a switch can move
        fixed = frozenset(people) - set(start)
    known: dict = {}  # {(place, letter): where the step leads on the bare map}
    first = (me["x"], me["y"], me["elevation"], start)
    came, queue = {first: None}, deque([first])
    while queue:
        here = queue.popleft()
        x, y, elevation, state = here
        blocked = fixed | set(state) if a.folder == STATUES else fixed
        if same_level(elevation, level):
            face = "" if (x, y) == target else next(
                (letter for letter, (dx, dy, _) in STEPS.items() if (x + dx, y + dy) == target
                 and (target in blocked or a.tile(*target)[0])), None)
            if face is not None:
                steps, first_event = "", None
                while came[here]:
                    here, letter, starts = came[here]
                    if starts:  # the walk is sent up to this switch or pad: what comes after it is asked again there
                        steps, face, first_event = "", "", starts
                    steps = letter + steps
                return steps, face, first_event
        for letter in STEPS:
            if (x, y, letter) in avoid:
                continue
            if (x, y, elevation, letter) not in known:
                known[x, y, elevation, letter] = a.step(x, y, elevation, False, letter, fixed, frozenset())
            moved = known[x, y, elevation, letter]
            if not moved or moved[0][:2] in blocked:
                continue
            nx, ny, level_there, _ = moved[0]
            after, starts = state, None
            if a.folder == GATES:
                if abs(nx - x) + abs(ny - y) == 1:  # (a ledge is jumped without asking the gates)
                    after = turned(a, state, letter, nx, ny)
                    if after is None:
                        continue
            elif (nx, ny) in switches():
                colour, starts = switches()[nx, ny], (nx, ny)
                shifts = [(spot, arrow(a, *spot)) for spot in state]
                after = tuple(sorted((spot[0] + step[0], spot[1] + step[1]) if of == colour else spot for spot, (of, step) in shifts))
            elif (nx, ny) in pads():
                starts, (nx, ny) = (nx, ny), pads()[nx, ny]
                level_there = a.tile(nx, ny)[1]
            there = (nx, ny, level_there, after)
            if there not in came:
                came[there] = (here, letter, starts)
                queue.append(there)
    return None
