#!/usr/bin/env python3
"""Draws and checks the three Ember Dig plans (CAMP-15). Pictures only: nothing in app/ is written.

    uv run --with pillow agents/work/ideas-1/ember-dig/build.py

Writes beside itself: one map_sketch.py plan a map (*.txt), plan-a.png, plan-b.png, plan-c.png,
route-111-entrance.png, and prints the checks. The checks are map_check.py's own check() run on each sketch,
plus what it does not do: people block the way, no one-way square, no walkable square cut off.
"""
import json
import string
import struct
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
sys.path.insert(0, str(ROOT / "agents/orchestrator"))
import map_check  # noqa: E402
import map_sketch  # noqa: E402
import map_table  # noqa: E402

WALL, FLOOR = (1, 0), (0, 3)
PEOPLE = ROOT / "app/graphics/object_events/pics/people"


# ---------------------------------------------------------------- helpers

def source(name):
    maps, layouts = map_table.read_maps(ROOT)
    data = next(d for _, n, d in maps if n == name)
    layout = layouts[data["layout"]] if name is not None else None
    cells = map_table.words(ROOT / "app" / layout["blockdata_filepath"])
    w = layout["width"]
    return [[(c & 0x3FF, (c >> 10 & 3, c >> 12)) for c in cells[y * w:(y + 1) * w]] for y in range(layout["height"])]


def layout_grid(layout_name):
    layouts = json.load(open(ROOT / "app/data/layouts/layouts.json"))["layouts"]
    layout = next(l for l in layouts if l.get("name") == layout_name)
    cells = map_table.words(ROOT / "app" / layout["blockdata_filepath"])
    w = layout["width"]
    return [[(c & 0x3FF, (c >> 10 & 3, c >> 12)) for c in cells[y * w:(y + 1) * w]] for y in range(layout["height"])]


def stamp(grid, x, y, rows, pair=WALL):
    for j, row in enumerate(rows):
        for i, n in enumerate(row):
            if n is not None:
                grid[y + j][x + i] = (n, pair)


def write_plan(name, tilesets, grid, about):
    """The grid as a plan of map_sketch.py: one sign a (metatile, collision, elevation)."""
    signs = [c for c in string.ascii_letters + string.digits + "!#$%&'()*+,-.:;<=>?@[]^_`{|}~"]
    legend = {}
    for row in grid:
        for cell in row:
            if cell not in legend:
                legend[cell] = signs[len(legend)]
    lines = [f"// {about}", "// Written by build.py: change it there.", f"tilesets: {tilesets}",
             f"size: {len(grid[0])} {len(grid)}", "legend:"]
    lines += [f"{sign} = {n} {c},{e}" for (n, (c, e)), sign in legend.items()]
    lines += ["rows:"] + ["".join(legend[cell] for cell in row) for row in grid]
    path = HERE / f"{name}.txt"
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return path


def draw_plan(path):
    tiles, w, h, cells, _ = map_sketch.build(ROOT, path)
    pw, ph, rgb = map_sketch.picture(tiles, w, h, cells)
    return tiles, w, h, cells, Image.frombytes("RGB", (pw, ph), bytes(rgb)).convert("RGBA")


def sprite(name):
    """The standing, facing-south frame of a person, colour 0 clear."""
    im = Image.open(PEOPLE / f"{name}.png")
    frame = im.crop((0, 0, 16, 32))
    rgba = frame.convert("RGBA")
    rgba.putdata([(r, g, b, 0 if i == 0 else 255) for i, (r, g, b, a) in zip(frame.tobytes(), rgba.get_flattened_data())])
    return rgba


def font(size):
    return ImageFont.load_default(size=size)


def badge(d, cx, cy, text, colour, size=34):
    f = font(size - 4)
    r = size // 2 + 4
    half = max(r, int(d.textlength(text, font=f)) // 2 + 10)
    d.rounded_rectangle((cx - half, cy - r, cx + half, cy + r), radius=r, fill=colour, outline=(255, 255, 255), width=3)
    d.text((cx, cy), text, fill=(255, 255, 255), font=f, anchor="mm")


RED, BLUE, GRUNT, BOSS = (220, 30, 30), (30, 90, 220), (40, 40, 40), (150, 20, 20)


def key(width, items):
    """The key under a picture: (kind, mark, words) with kind badge, square or dots."""
    f, line = font(34), 58
    places, x, y = [], 16, 0
    for kind, mark, words in items:
        need = 70 + int(ImageDraw.Draw(Image.new("RGB", (1, 1))).textlength(words, font=f)) + 34
        if x + need > width and x > 16:
            x, y = 16, y + line
        places.append((x, y, kind, mark, words))
        x += need
    out = Image.new("RGB", (width, y + line + 10), (20, 20, 20))
    d = ImageDraw.Draw(out)
    for x, y, kind, mark, words in places:
        cx, cy = x + 30, y + line // 2 + 4
        if kind == "badge":
            badge(d, cx, cy, mark, BOSS if mark == "T" else GRUNT)
        elif kind == "watched":
            d.rectangle((cx - 22, cy - 22, cx + 22, cy + 22), fill=(185, 125, 180), outline=SEEN, width=5)
        elif kind == "square":
            d.rectangle((cx - 20, cy - 20, cx + 20, cy + 20), outline=mark, width=6)
        else:
            for dx in (-22, 0, 22):
                d.ellipse((cx + dx - 8, cy - 8, cx + dx + 8, cy + 8), fill=RED, outline=(255, 255, 255), width=2)
        d.text((x + 70, cy), words, fill=(255, 255, 255), font=f, anchor="lm")
    return out


def path_between(cells, w, h, start, goals, blocked):
    """A shortest walk from start to one of goals."""
    seen, todo = {start: None}, [start]
    while todo:
        at = todo.pop(0)
        if at in goals:
            walk = []
            while at:
                walk.append(at)
                at = seen[at]
            return walk[::-1]
        for dx, dy in ((0, -1), (1, 0), (-1, 0), (0, 1)):
            n = (at[0] + dx, at[1] + dy)
            if 0 <= n[0] < w and 0 <= n[1] < h and n not in seen and n not in blocked and not cells[n[1] * w + n[0]] >> 10 & 3:
                seen[n] = at
                todo.append(n)
    raise SystemExit(f"no way from {start} to {goals}")


def dotted(d, walk, scale):
    pts = [((x + .5) * 16 * scale, (y + .5) * 16 * scale) for x, y in walk]
    for a, b in zip(pts, pts[1:]):
        for t in (.25, .75):
            x, y = a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t
            d.ellipse((x - 8, y - 8, x + 8, y + 8), fill=RED, outline=(255, 255, 255), width=2)


def square(d, at, scale, colour, text=None, where="below"):
    x, y = at[0] * 16 * scale, at[1] * 16 * scale
    d.rectangle((x + 1, y + 1, x + 16 * scale - 2, y + 16 * scale - 2), outline=colour, width=6)
    if text:
        f = font(32)
        tx, ty, anchor = x + 8 * scale, (y - 26) if where == "above" else (y + 16 * scale + 26), "mm"
        if where == "right":  # beside it, on a short line
            tx, ty, anchor = x + 16 * scale + 110, y + 8 * scale, "lm"
            d.line((x + 16 * scale, ty, tx, ty), fill=colour, width=6)
        box = d.textbbox((tx, ty), text, font=f, anchor=anchor)
        d.rounded_rectangle((box[0] - 10, box[1] - 8, box[2] + 10, box[3] + 8), radius=8, fill=(20, 20, 20),
                            outline=colour, width=3)
        d.text((tx, ty), text, fill=(255, 255, 255), font=f, anchor=anchor)


def marked(image, cells, w, h, people, walks, marks, scale=3):
    big = image.resize((image.width * scale, image.height * scale), Image.NEAREST)
    d = ImageDraw.Draw(big)
    for walk in walks:
        dotted(d, walk, scale)
    for at, who, _ in sorted(people, key=lambda p: p[0][1]):
        art = sprite(who).resize((16 * scale, 32 * scale), Image.NEAREST)
        big.alpha_composite(art, (at[0] * 16 * scale, (at[1] - 1) * 16 * scale))
    for at, _, text in people:
        badge(d, (at[0] + 1) * 16 * scale, at[1] * 16 * scale - 6, text, BOSS if text == "T" else GRUNT)
    for at, colour, text, where in marks:
        square(d, at, scale, colour, text, where)
    return big


def titled(parts, title, keys):
    """Pictures one under another, each with its own heading, and the key at the foot."""
    width = max([p.width for _, p in parts] + [768])
    foot = key(width, keys)
    bar, sub = 76, 56
    out = Image.new("RGB", (width, bar + sum(sub + p.height for _, p in parts) + foot.height), (20, 20, 20))
    d = ImageDraw.Draw(out)
    d.text((16, bar // 2), title, fill=(255, 220, 120), font=font(46), anchor="lm")
    y = bar
    for heading, p in parts:
        d.text((16, y + sub // 2), heading, fill=(255, 255, 255), font=font(34), anchor="lm")
        y += sub
        out.paste(p.convert("RGB"), ((width - p.width) // 2, y))
        y += p.height
    out.paste(foot, (0, y))
    return out


# ---------------------------------------------------------------- checks

def check(sketches):
    with tempfile.TemporaryDirectory() as folder:
        return check_in(sketches, Path(folder))


def check_in(sketches, tmp):
    """sketches: name -> (path, people, warps); warps: [((x, y), dest map id, dest door)]."""
    world = map_check.World(ROOT)
    for name, (path, people, warps) in sketches.items():
        tiles, w, h, cells, _ = map_sketch.build(ROOT, path)
        blocks = tmp / f"{name}.bin"
        blocks.write_bytes(struct.pack(f"<{len(cells)}H", *cells))
        world.layouts[name] = {"width": w, "height": h, "primary_tileset": tiles.names[0],
                               "secondary_tileset": tiles.names[1], "layout_version": tiles.version,
                               "blockdata_filepath": str(blocks)}
        data = {"id": f"MAP_{name}", "layout": name,
                "warp_events": [{"x": at[0], "y": at[1], "elevation": 0, "dest_map": dest, "dest_warp_id": str(n)}
                                for at, dest, n in warps],
                "object_events": [{"graphics_id": "OBJ_EVENT_GFX_MAGMA_MEMBER_M", "x": at[0], "y": at[1]}
                                  for at, _, _ in people]}
        world.by_name[name] = data
        world.by_id[data["id"]] = name
    total_ok = True
    for name, (path, people, warps) in sketches.items():
        faults, notes = map_check.check(world, name)
        w, h, grid = world.grid(name)
        blocked = {at: "person" for at, _, _ in people}
        walkable = {at for at, (c, _, _) in grid.items() if not c}
        bad = [line for _, line in faults]
        bad += [f"one-way square {at}" for at in walkable if "JUMP" in grid[at][2]]
        for at, _, _ in warps:
            reached = map_check.flood(grid, world.surfable, [at], blocked, "person")
            bad += [f"from door {at}: door {o} not reached" for o, _, _ in warps if o not in reached]
            bad += [f"from door {at}: person {p} cannot be reached"
                    for p in blocked if not (map_check.around(p) - {p}) & reached]
            cut = walkable - reached - set(blocked)
            if cut:
                bad.append(f"from door {at}: {len(cut)} walkable squares cut off: {sorted(cut)[:12]}")
        print(f"{name}: {w}x{h}, {len(people)} people, map_check: {len(faults)} faults; notes: {notes or 'none'}")
        for line in bad:
            print("   FAULT", line)
        total_ok &= not bad
    return total_ok


# ---------------------------------------------------------------- plan A: one Magma dig room

def plan_a():
    # The machines of MagmaHideout_3F_2R (24 by 17) in a plain room of its wall pieces, 22 by 17.
    src = source("MagmaHideout_3F_2R")
    machine = {}
    for name, (x, y, w, h) in {"drill_point": (3, 9, 2, 2), "drill_round": (20, 8, 2, 2), "computer": (3, 6, 2, 3),
                               "crate": (20, 3, 2, 3), "console": (10, 6, 7, 3)}.items():
        machine[name] = [row[x:x + w] for row in src[y:y + h]]
    w, h = 22, 17
    grid = [[(625, WALL)] * w for _ in range(h)]
    for y in range(2, 15):
        for x in range(2, 20):
            grid[y][x] = (776, FLOOR)
    for x in range(2, 20):
        grid[1][x], grid[15][x] = (628, WALL), (780, WALL)
    for y in range(2, 15):
        grid[y][1], grid[y][20] = (626, WALL), (774, WALL)
    grid[1][1], grid[1][20], grid[15][1], grid[15][20] = (635, WALL), (636, WALL), (638, WALL), (639, WALL)
    stamp(grid, 10, 15, [[525, 526, 527]])  # the way out, as the base room draws it
    stamp(grid, 11, 14, [[777]], FLOOR)
    for x, y in ((3, 13), (7, 6), (16, 13), (6, 14), (18, 9)):
        grid[y][x] = (784, FLOOR)

    def put(x, y, name):
        for j, row in enumerate(machine[name]):
            grid[y + j][x:x + len(row)] = row

    for x, name in ((5, "drill_point"), (7, "drill_point"), (9, "drill_round"), (11, "drill_round"),
                    (13, "drill_point"), (15, "drill_point")):
        put(x, 2, name)
    put(8, 7, "console")
    put(3, 10, "computer")
    put(5, 10, "computer")
    put(3, 6, "drill_point")
    put(18, 3, "crate")
    put(15, 11, "drill_round")
    put(17, 11, "drill_round")
    path = write_plan("plan-a", "General Lavaridge", grid, "Ember Dig, plan A: one room")
    m, f = "team_magma/magma_member_m", "team_magma/magma_member_f"
    people = [((9, 12), m, "1"), ((4, 8), f, "2"), ((17, 8), m, "3"), ((6, 4), m, "4"), ((15, 4), f, "5"), ((11, 4), m, "T")]
    warps = [((11, 14), "MAP_ROUTE111", 3)]
    return path, people, warps


# ---------------------------------------------------------------- plan B: two sandstone rooms

def sandstone(mask):
    """Walls round a floor mask ('.'), as the Mirage Tower draws them."""
    h, w = len(mask), len(mask[0])

    def f(x, y):
        return 0 <= x < w and 0 <= y < h and mask[y][x] == "."

    grid = []
    for y in range(h):
        row = []
        for x in range(w):
            if f(x, y):
                row.append((529, FLOOR))
                continue
            n, s, e, west = f(x, y - 1), f(x, y + 1), f(x + 1, y), f(x - 1, y)
            if s and e:
                t = 538
            elif s and west:
                t = 536
            elif n and e:
                t = 546
            elif n and west:
                t = 544
            elif s:
                t = 537
            elif n:
                t = 521
            elif e:
                t = 530
            elif west:
                t = 528
            elif f(x + 1, y + 1):
                t = 539
            elif f(x - 1, y + 1):
                t = 540
            elif f(x + 1, y - 1) or f(x - 1, y - 1):
                t = 521
            else:
                t = 581
            row.append((t, WALL))
        grid.append(row)
    return grid


def north_wall(grid):
    """The second row of the north wall, as MirageTower_1F has it: ladders stand against it."""
    w = len(grid[0])
    grid[0] = [(539, WALL)] + [(537, WALL)] * (w - 2) + [(540, WALL)]
    grid[1][0], grid[1][w - 1] = (530, WALL), (528, WALL)


def plan_b1():
    # the buried floor of the tower: a fallen wall between the ladder and the hole
    mask = ["################",
            "################",
            "#.....##.......#",
            "#.....##.......#",
            "#.....##.......#",
            "#.....##.......#",
            "#.....##.......#",
            "#..............#",
            "#..............#",
            "#..............#",
            "################"]
    grid = sandstone(mask)
    north_wall(grid)
    stamp(grid, 2, 1, [[527]])
    stamp(grid, 2, 2, [[535]], FLOOR)
    stamp(grid, 13, 2, [[575]], FLOOR)
    for x, y, n in ((5, 2, 514), (4, 2, 515), (8, 6, 515), (14, 5, 514), (14, 6, 515), (13, 6, 514), (1, 9, 515),
                    (11, 9, 514)):
        stamp(grid, x, y, [[n]])
    path = write_plan("plan-b-room1", "General MirageTower", grid, "Ember Dig, plan B, room 1: the buried floor")
    people = [((3, 5), "team_magma/magma_member_m", "1"), ((9, 8), "team_magma/magma_member_f", "2"), ((11, 4), "team_magma/magma_member_m", "3")]
    warps = [((2, 2), "MAP_ROUTE111", 3), ((13, 2), "MAP_PLAN_B2", 0)]
    return path, people, warps


def plan_b2():
    # the seal room: the lock under the tower, a wall of braille stone
    mask = ["###############",
            "###############",
            "#...##........#",
            "#...##........#",
            "#...##........#",
            "#...##........#",
            "#.............#",
            "#.............#",
            "###############"]
    grid = sandstone(mask)
    north_wall(grid)
    stamp(grid, 8, 0, [[565, 565, 565], [565, 565, 565]])  # the seal: braille stone, flush in the wall
    stamp(grid, 2, 1, [[527]])
    stamp(grid, 2, 2, [[535]], FLOOR)
    for x, y, n in ((7, 2, 515), (11, 2, 515), (6, 2, 514), (13, 7, 514), (13, 6, 515), (1, 7, 514)):
        stamp(grid, x, y, [[n]])
    path = write_plan("plan-b-room2", "General MirageTower", grid, "Ember Dig, plan B, room 2: the seal")
    people = [((5, 6), "team_magma/magma_member_f", "4"), ((12, 4), "team_magma/magma_member_m", "5"), ((9, 3), "team_magma/magma_member_m", "T")]
    warps = [((2, 2), "MAP_PLAN_B1", 1)]
    return path, people, warps


# ---------------------------------------------------------------- plan C: a trench open to the desert

def cliffs(w, h, floor):
    def f(x, y):
        return (x, y) in floor

    grid = []
    for y in range(h):
        row = []
        for x in range(w):
            if f(x, y):
                row.append((289, FLOOR))
                continue
            n, s, e, west = f(x, y - 1), f(x, y + 1), f(x + 1, y), f(x - 1, y)
            if s and e:
                t = 146
            elif s and west:
                t = 144
            elif n and e:
                t = 130
            elif n and west:
                t = 128
            elif s:
                t = 145
            elif n:
                t = 129
            elif e:
                t = 138
            elif west:
                t = 136
            elif f(x + 1, y + 1):
                t = 125
            elif f(x - 1, y + 1):
                t = 123
            else:
                t = 113
            row.append((t, WALL))
        grid.append(row)
    return grid


DUNE = [[584, 585, 586], [592, 593, 594], [600, 601, 602]]


def plan_c():
    w, h = 15, 24
    floor = {(x, y) for x in range(3, 12) for y in range(2, 22)}
    grid = cliffs(w, h, floor)
    for x, y in ((3, 2), (9, 6), (3, 12), (9, 10), (4, 19)):  # ripples in the sand
        stamp(grid, x, y, DUNE, FLOOR)
    for y, stair in ((9, 8), (15, 4)):  # two steps across the trench, each with a stair two wide
        stamp(grid, 3, y, [[145] * 9])
        stamp(grid, stair, y, [[175, 175]], FLOOR)
    # the old mound: Route 111's Desert Ruins mound, its doorway filled by the game's shut stone door (416)
    mound = layout_grid("Route111_Layout")
    for j, y in enumerate(range(84, 88)):
        for i, x in enumerate(range(27, 32)):
            if mound[y][x][0] != 289:
                grid[2 + j][5 + i] = (mound[y][x][0], WALL)
    stamp(grid, 7, 4, [[124], [416]])
    # the way out: a small cave mouth on the lowest level
    stamp(grid, 8, 17, [[128, 129, 130]])
    stamp(grid, 8, 18, [[144, None, 146]])
    stamp(grid, 9, 18, [[167]], FLOOR)
    for x, y in ((11, 2), (11, 7), (11, 13), (3, 14), (7, 11), (3, 21), (11, 21)):
        grid[y][x] = (226, WALL)
    path = write_plan("plan-c", "General Mauville", grid, "Ember Dig, plan C: a trench open to the sky")
    m, f = "team_magma/magma_member_m", "team_magma/magma_member_f"
    people = [((6, 20), m, "1"), ((5, 17), f, "2"), ((8, 13), m, "3"), ((5, 11), f, "4"), ((4, 6), m, "5"), ((6, 7), m, "T")]
    warps = [((9, 18), "MAP_ROUTE111", 3)]
    return path, people, warps


# ---------------------------------------------------------------- the pictures

def picture_of(plan, ends, marks):
    """ends: where the dotted walks start and what they lead to: [(start, goals)]."""
    path, people, _ = plan
    _, w, h, cells, image = draw_plan(path)
    blocked = {at for at, _, _ in people}
    walks = [path_between(cells, w, h, start, goals, blocked) for start, goals in ends]
    print(f"   {path.stem}: walk of {', '.join(str(len(walk) - 1) for walk in walks)} steps")
    return marked(image, cells, w, h, people, walks, marks), (w, h)


def beside(people, who="T"):
    at = next(at for at, _, text in people if text == who)
    return map_check.around(at) - {at}


def dashed(d, box, colour, dash=30, gap=18, width=10):
    x0, y0, x1, y1 = box
    for a, b in (((x0, y0), (x1, y0)), ((x1, y0), (x1, y1)), ((x1, y1), (x0, y1)), ((x0, y1), (x0, y0))):
        long = abs(b[0] - a[0]) + abs(b[1] - a[1])
        for at in range(0, long, dash + gap):
            p, q = (at / long, min(at + dash, long) / long)
            d.line([(a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t) for t in (p, q)], fill=colour, width=width)


def route():
    # the game's own Route 111 after the fall, untouched: the pit needs a new tile, so only its place is marked
    grid = layout_grid("Route111_NoMirageTower_Layout")
    x0, y0, x1, y1 = 9, 45, 31, 67
    part = [row[x0:x1] for row in grid[y0:y1]]
    path = write_plan("route-111-part", "General Mauville", part,
                      "Route 111, squares 9,45 to 30,66, after the fall, as the game has it")
    _, w, h, cells, image = draw_plan(path)
    scale = 3
    big = image.resize((image.width * scale, image.height * scale), Image.NEAREST)
    d = ImageDraw.Draw(big)
    mentor = (22 - x0, 58 - y0)
    big.alpha_composite(sprite("gentleman").resize((48, 96), Image.NEAREST), (mentor[0] * 48, (mentor[1] - 1) * 48))
    square(d, mentor, scale, BLUE, "Mentor waits here")
    place = ((17 - x0) * 48, (53 - y0) * 48, (22 - x0) * 48, (58 - y0) * 48)
    dashed(d, place, RED)
    middle = (place[0] + place[2]) // 2
    d.line((middle, place[1] - 110, middle, place[1]), fill=RED, width=6)
    for n, text in enumerate(("Pit into the dig", "(its tile is drawn after you pick)")):
        at = (middle, place[1] - 184 + n * 50)  # above the rocks beside the pit
        box = d.textbbox(at, text, font=font(36), anchor="mm")
        d.rectangle((box[0] - 12, box[1] - 10, box[2] + 12, box[3] + 10), fill=(20, 20, 20))
        d.text(at, text, fill=(255, 255, 255), font=font(36), anchor="mm")
    walkable = lambda p: not cells[p[1] * w + p[0]] >> 10 & 3  # noqa: E731
    inside = (19 - x0, 57 - y0)
    assert walkable(inside) and walkable(mentor)
    path_between(cells, w, h, (19 - x0, 59 - y0), {inside}, {mentor})  # the mentor does not bar the way to the pit
    return titled([("After the Mirage Tower has fallen (A, B and C)", big)], "Route 111, the desert",
                  [("square", RED, "where the pit will be"), ("square", BLUE, "the mentor, outside")])


def labelled(picture, text, x):
    """A band above a picture with a label and a line down to what it names, at x."""
    out = Image.new("RGB", (picture.width, picture.height + 56), (20, 20, 20))
    out.paste(picture.convert("RGB"), (0, 56))
    d = ImageDraw.Draw(out)
    box = d.textbbox((x, 26), text, font=font(32), anchor="mm")
    d.rounded_rectangle((box[0] - 10, box[1] - 8, box[2] + 10, box[3] + 8), radius=8, outline=(255, 220, 120), width=3)
    d.text((x, 26), text, fill=(255, 220, 120), font=font(32), anchor="mm")
    d.line((x, box[3] + 8, x, 64), fill=(255, 220, 120), width=6)
    return out


# ---------------------------------------------------------------- plan B, second drawing: five fights nobody walks past

# who faces where and how far he sees; in map.json: movement_type FACE_*, trainer_type NORMAL and this sight number
SIGHT = {"1": ("right", 4), "2": ("down", 1), "3": ("left", 6), "4": ("down", 1), "5": ("left", 7)}
STEP = {"up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0)}


def tower_room(mask):
    grid = sandstone(mask)
    north_wall(grid)
    return grid


def plan_b1_v2():
    mask = ["################",
            "################",
            "#.....##.......#",
            "#.....##.......#",
            "#.....##.......#",
            "#.....##.......#",
            "#.....##.......#",
            "#.....##.......#",
            "#..............#",
            "#..............#",
            "################"]
    grid = tower_room(mask)
    stamp(grid, 2, 1, [[527]])
    stamp(grid, 2, 2, [[535]], FLOOR)
    stamp(grid, 13, 2, [[575]], FLOOR)
    for x, y, n in ((4, 2, 515), (5, 2, 514), (14, 6, 514), (14, 7, 515), (1, 9, 515), (11, 9, 514)):
        stamp(grid, x, y, [[n]])
    path = write_plan("plan-b-v2-room1", "General MirageTower", grid, "Ember Dig, plan B second drawing, room 1")
    m, f = "team_magma/magma_member_m", "team_magma/magma_member_f"
    people = [((1, 5), m, "1"), ((7, 8), f, "2"), ((14, 5), m, "3")]
    warps = [((2, 2), "MAP_ROUTE111", 3), ((13, 2), "MAP_PLAN_B2V", 0)]
    return path, people, warps


def plan_b2_v2():
    mask = ["###############",
            "###############",
            "#...##........#",
            "#...##........#",
            "#...##........#",
            "#...##........#",
            "#.............#",
            "#.............#",
            "###############"]
    grid = tower_room(mask)
    stamp(grid, 8, 0, [[565, 565, 565], [565, 565, 565]])
    stamp(grid, 2, 1, [[527]])
    stamp(grid, 2, 2, [[535]], FLOOR)
    for x, y, n in ((6, 2, 514), (7, 2, 515), (11, 2, 515), (13, 7, 514), (13, 6, 515), (1, 7, 514)):
        stamp(grid, x, y, [[n]])
    path = write_plan("plan-b-v2-room2", "General MirageTower", grid, "Ember Dig, plan B second drawing, room 2")
    m, f = "team_magma/magma_member_m", "team_magma/magma_member_f"
    people = [((5, 6), f, "4"), ((13, 5), m, "5"), ((9, 3), m, "T")]
    warps = [((2, 2), "MAP_PLAN_B1V", 1)]
    return path, people, warps


def watched(grid, people, who):
    """The squares a grunt sees: straight ahead up to his range, stopped by a wall or a person."""
    at = next(a for a, _, t in people if t == who)
    (dx, dy), far = STEP[SIGHT[who][0]], SIGHT[who][1]
    bodies, seen = {a for a, _, _ in people}, []
    for n in range(1, far + 1):
        p = (at[0] + dx * n, at[1] + dy * n)
        if p not in grid or grid[p][0] or p in bodies:
            break
        seen.append(p)
    return seen


def walk_states(grid, people, start, goals, doors):
    """Plays every walk: where the player stands, which grunts are beaten and where each one stands now.

    A grunt who sees the player walks up to the square before him and stays there; one spoken to from beside stays put.
    Returns (states, faults). A fault: the goal reached with a grunt unbeaten, two grunts seeing at once, or a state
    from which the goal or the way out can no longer be reached (also after leaving, when every grunt stands at home)."""
    grunts = [t for _, _, t in people if t in SIGHT]
    home = tuple(next(a for a, _, t in people if t == g) for g in grunts)
    boss = {a for a, _, t in people if t not in SIGHT}
    floor = {p for p, (c, _, _) in grid.items() if not c}
    everyone = (1 << len(grunts)) - 1
    faults = set()

    def sees(i, spots, player):
        (dx, dy), far = STEP[SIGHT[grunts[i]][0]], SIGHT[grunts[i]][1]
        for n in range(1, far + 1):
            p = (spots[i][0] + dx * n, spots[i][1] + dy * n)
            if p == player:
                return n
            if p not in floor or p in spots or p in boss:
                return 0
        return 0

    def moves(state):
        player, spots, beaten = state
        if player == "out":  # back in by the first door: positions are as map.json has them, the beaten stay beaten
            yield start, home, beaten
            return
        if player in doors and player != start:
            return
        for dx, dy in STEP.values():
            p = (player[0] + dx, player[1] + dy)
            if p in spots:  # speaking to him starts the fight where he stands
                i = spots.index(p)
                if not beaten >> i & 1:
                    yield player, spots, beaten | 1 << i
                continue
            if p not in floor or p in boss:
                continue
            if p == start:
                yield "out", home, beaten
            seen = [(i, n) for i in range(len(grunts)) if not beaten >> i & 1 and (n := sees(i, spots, p))]
            if len(seen) > 1:
                faults.add(f"two grunts see {p} at once")
            if not seen:
                yield p, spots, beaten
                continue
            i, n = seen[0]
            ex, ey = STEP[SIGHT[grunts[i]][0]]
            stands = (spots[i][0] + ex * (n - 1), spots[i][1] + ey * (n - 1))
            yield p, spots[:i] + (stands,) + spots[i + 1:], beaten | 1 << i

    first = (start, home, 0)
    back = {first: []}
    todo = [first]
    while todo:
        state = todo.pop()
        for nxt in moves(state):
            if nxt not in back:
                back[nxt] = []
                todo.append(nxt)
            back[nxt].append(state)
    for player, spots, beaten in back:
        if player in goals and beaten != everyone:
            faults.add(f"goal reached at {player} with grunts unbeaten (mask {beaten})")

    def can_reach(test):
        good = {st for st in back if test(st)}
        todo = list(good)
        while todo:
            for prev in back[todo.pop()]:
                if prev not in good:
                    good.add(prev)
                    todo.append(prev)
        return good

    for what, good in (("the goal", can_reach(lambda st: st[0] in goals)), ("the way out", can_reach(lambda st: st[0] == "out"))):
        stuck = [st for st in back if st not in good and not (st[0] in doors and st[0] != start)]
        if stuck:
            faults.add(f"{len(stuck)} states from which {what} cannot be reached, e.g. {stuck[0]}")
    return len(back), sorted(faults)


def prove(rooms):
    """rooms: [(plan, start door, goal squares, goal's name)]. Reads the built plans, not the masks.

    1. For every set of grunts already fought (all subsets), the squares the others watch are walls: the goal must be out
       of reach unless the set is all of the room's grunts. The fought ones are taken off the map, which only adds ways.
    2. walk_states() plays every walk, with the grunts moving as the game moves them."""
    ok = True
    for (path, people, warps), start, goals, name in rooms:
        _, w, h, cells, _ = map_sketch.build(ROOT, path)
        grid = {(i % w, i // w): (c >> 10 & 3, c >> 12, "") for i, c in enumerate(cells)}
        grunts = [t for _, _, t in people if t in SIGHT]
        eyes = {g: set(watched(grid, people, g)) for g in grunts}
        bad = [f"grunt {g} sees nothing" for g in grunts if not eyes[g]]
        tried = 0
        for bits in range(2 ** len(grunts)):
            fought = {g for i, g in enumerate(grunts) if bits >> i & 1}
            shut = set().union(*(eyes[g] for g in grunts if g not in fought), set())
            bodies = {a for a, _, t in people if t not in fought}
            reached = map_check.flood(grid, set(), [start], {p: "x" for p in bodies | shut}, "x")
            tried += 1
            if bool(reached & goals) != (len(fought) == len(grunts)):
                bad.append(f"fought {sorted(fought)}: {name} {'reached' if len(fought) < len(grunts) else 'not reached'}")
        states, faults = walk_states(grid, people, start, goals, {d for d, _, _ in warps})
        bad += faults
        free = sum(not c for c, _, _ in grid.values())
        print(f"{path.stem}: {free} walkable squares; {tried} sets of fought grunts tried, {states} states walked; "
              f"{'every grunt must be fought, no state is stuck' if not bad else 'FAILED'}")
        for line in bad:
            print("   FAULT", line)
        ok &= not bad
    return ok


def facing_sprite(name, way):
    im = Image.open(PEOPLE / f"{name}.png")
    frame = {"down": 0, "up": 1, "left": 2, "right": 2}[way]
    part = im.crop((frame * 16, 0, frame * 16 + 16, 32))
    rgba = part.convert("RGBA")
    rgba.putdata([(r, g, b, 0 if i == 0 else 255) for i, (r, g, b, a) in zip(part.tobytes(), rgba.get_flattened_data())])
    return rgba.transpose(Image.Transpose.FLIP_LEFT_RIGHT) if way == "right" else rgba


SEEN = (165, 45, 215)  # a purple: nothing on the sand or the walls is near it


def picture_v2(plan, start, goals, marks, scale=3):
    path, people, _ = plan
    _, w, h, cells, image = draw_plan(path)
    grid = {(i % w, i // w): (c >> 10 & 3, c >> 12, "") for i, c in enumerate(cells)}
    side = 16 * scale
    big = image.resize((image.width * scale, image.height * scale), Image.NEAREST)
    light = Image.new("RGBA", big.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(light)
    for at, _, t in people:
        if t in SIGHT:
            for x, y in watched(grid, people, t):
                ld.rectangle((x * side + 2, y * side + 2, (x + 1) * side - 3, (y + 1) * side - 3),
                             fill=SEEN + (135,), outline=SEEN + (255,), width=5)
    big.alpha_composite(light)
    d = ImageDraw.Draw(big)
    dotted(d, path_between(cells, w, h, start, goals, {a for a, _, _ in people}), scale)
    for at, who, t in sorted(people, key=lambda p: p[0][1]):
        way = SIGHT.get(t, ("down", 0))[0]
        art = facing_sprite(who, way).resize((side, 2 * side), Image.NEAREST)
        big.alpha_composite(art, (at[0] * side, (at[1] - 1) * side))
    for at, _, t in people:
        if t in SIGHT:  # a small arrow on the edge of the grunt's square, the way he faces
            dx, dy = STEP[SIGHT[t][0]]
            cx, cy = at[0] * side + side / 2 + dx * side / 2, at[1] * side + side / 2 + dy * side / 2
            tip = (cx + dx * 20, cy + dy * 20)
            base = [(cx - dy * 13, cy + dx * 13), (cx + dy * 13, cy - dx * 13)]
            d.polygon([tip] + base, fill=SEEN, outline=(255, 255, 255))
    for at, _, t in people:  # the number stands away from the way he looks
        dx = STEP[SIGHT[t][0]][0] if t in SIGHT else 0
        badge(d, at[0] * side + (0 if dx > 0 else side), at[1] * side - 6, t, BOSS if t == "T" else GRUNT)
    for at, colour, text, where in marks:
        square(d, at, scale, colour, text, where)
    return big, (w, h)


def plan_b_v2():
    one, two = plan_b1_v2(), plan_b2_v2()
    ok = check({"PLAN_B1V": one, "PLAN_B2V": two})
    ok &= prove([(one, (2, 2), {(13, 2)}, "the ladder down"), (two, (2, 2), beside(two[1]), "Tabitha")])
    a, (w1, h1) = picture_v2(one, (2, 2), {(13, 2)}, [((2, 2), RED, "in / out", "below"), ((13, 2), BLUE, "down", "below")])
    b, (w2, h2) = picture_v2(two, (2, 2), beside(two[1]), [((2, 2), BLUE, "up", "below")])
    ImageDraw.Draw(b).rectangle((8 * 48 - 3, 0, 11 * 48 + 2, 2 * 48 + 2), outline=(255, 220, 120), width=5)
    b = labelled(b, "braille seal, stays shut", 9 * 48 + 24)
    titled([(f"Room 1: {w1} x {h1} squares", a), (f"Room 2: {w2} x {h2} squares", b)], "Plan B: every grunt must be fought",
           [("badge", "1-5", "Magma grunts"), ("badge", "T", "Tabitha"), ("watched", None, "what a grunt sees"),
            ("square", RED, "in / out"), ("square", BLUE, "ladder between rooms"), ("dots", None, "way to Tabitha")]
           ).save(HERE / "plan-b-v2.png")
    return ok


def main():
    a, b1, b2, c = plan_a(), plan_b1(), plan_b2(), plan_c()
    ok = check({"PLAN_A": a, "PLAN_B1": b1, "PLAN_B2": b2, "PLAN_C": c})
    people = [("badge", "1-5", "Magma grunts"), ("badge", "T", "Tabitha")]
    way = [("dots", None, "way to Tabitha")]
    out = [("square", RED, "in / out")]

    pic, (w, h) = picture_of(a, [((11, 14), beside(a[1]))], [((11, 14), RED, "in / out", "above")])
    titled([(f"{w} x {h} squares, Magma Hideout tiles", pic)], "Plan A: one room", people + out + way).save(HERE / "plan-a.png")

    one, (w1, h1) = picture_of(b1, [((2, 2), {(13, 2)})], [((2, 2), RED, "in / out", "below"), ((13, 2), BLUE, "down", "below")])
    two, (w2, h2) = picture_of(b2, [((2, 2), beside(b2[1]))], [((2, 2), BLUE, "up", "below")])
    ImageDraw.Draw(two).rectangle((8 * 48 - 3, 0, 11 * 48 + 2, 2 * 48 + 2), outline=(255, 220, 120), width=5)
    two = labelled(two, "braille seal, stays shut", 9 * 48 + 24)
    titled([(f"Room 1, the buried floor: {w1} x {h1} squares", one), (f"Room 2, the seal: {w2} x {h2} squares", two)],
           "Plan B: two rooms", people + out + [("square", BLUE, "ladder between rooms")] + way).save(HERE / "plan-b.png")

    pic, (w, h) = picture_of(c, [((9, 18), beside(c[1]))], [((9, 18), RED, "in / out", "below"), ((7, 5), (255, 220, 120), "shut door", "right")])
    titled([(f"{w} x {h} squares, Route 111's own tiles", pic)], "Plan C: a trench", people + out + way).save(HERE / "plan-c.png")

    route().save(HERE / "route-111-entrance.png")
    ok &= plan_b_v2()
    print("all checks passed" if ok else "CHECKS FAILED")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
