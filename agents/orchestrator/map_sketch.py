#!/usr/bin/env python3
"""Sketches a map that does not exist yet with the game's own tiles:
    python3 agents/orchestrator/map_sketch.py --tiles PRIMARY SECONDARY --out FILE.png
    python3 agents/orchestrator/map_sketch.py --plan PLAN [--out FILE.png] [--layout DIR]

--tiles draws every metatile (a square of the map) of the two tilesets with its number, eight to a strip as the tileset is
made, so trees and houses keep their shape. A red frame and number: a wall in most places where a map uses it. A grey
number: no map uses it. --plan draws a plan; --layout writes its map.bin and border.bin, as the game reads them, to DIR,
which may not lie under app/. Tilesets are named as map_table.py prints them, maps as map_groups.json names them.

A plan is a text file. A line that starts with // is a comment. This one is a whole plan, 16 squares by 12:

// begin example
tilesets: General Petalburg
size: 16 12
legend:
. = 1 floor
, = 4 floor
T = 468 469 / 476 477 wall
W = 368 wall
H = copy LittlerootTown 2 4 5 5
P = 289 floor
rows:
TTTTTTTTTTTTTTTT
TTTTTTTTTTTTTTTT
TT...,,.....WWTT
TT.HHHHH..,.WWTT
TT.HHHHH....WWTT
TT.HHHHH....WWTT
TT.HHHHH....WWTT
TT.HHHHH.,,.WWTT
TT....P.........
TT..PPPPPPPPPPPP
TTTTTTTTTTTTTTTT
TTTTTTTTTTTTTTTT
// end example

The head: `tilesets: PRIMARY SECONDARY`, `size: WIDTH HEIGHT`, and if wanted `border:` with four metatile numbers or
`copy MAP`; without it the border is that of the first map copied from with the same two tilesets, else the usual one of
the tilesets. The game holds (WIDTH + 15) x (HEIGHT + 14) of at most 10,240 squares; a larger size is refused. A piece
or border copied from a map may only use metatiles of the plan's two tilesets. After `legend:`, one line a sign (any one character but a space):
    S = 468                     one metatile
    S = 468 469 / 476 477       a small block, its rows separated by /
    S = copy MAP X Y WIDTH HEIGHT   that piece of a map; X Y is its upper left corner, counted from 0
A metatile or block may end with `wall`, `floor` or `COLLISION,ELEVATION` (two numbers, as `1,3`); without that, each
metatile takes the pair that most squares of the maps with these tilesets give it. A copied piece keeps its own. After `rows:`, one line a row.
A block or piece is written as a full rectangle of its own sign, so the rows look like the map: the first free square of
the sign in reading order is a copy's upper left corner, and every square the copy covers must hold that sign. A larger
area of the sign repeats it.

It reads only, and writes nothing but --out and --layout, neither under app/ nor over the plan. It starts nothing and costs
nothing.
"""
import argparse
import contextlib
import struct
import sys
import tempfile
from collections import Counter
from pathlib import Path

import map_table
from digest import No
from map_table import REPO

WIDEST = 1024  # the metatile number has 10 bits
ROOM, AROUND = 10240, (15, 14)  # MAX_MAP_DATA_SIZE, and MAP_OFFSET_W and _H of app/include/fieldmap.h: more is not loaded
PAIRS = {"wall": (1, 0), "floor": (0, 3)}  # collision and elevation as nearly all walls and most floors have them
FRAME, INK, UNUSED, PAPER = (220, 0, 0), (0, 0, 0), (150, 150, 150), (235, 235, 235)
DIGITS = ("75557", "26227", "71747", "71717", "55711", "74717", "74757", "71111", "75757", "75717")  # 3 by 5 points, a row a digit
STRIP, STRIPS, CELL, LINE, GAP = 8, 4, 34, 48, 12  # the sheet of --tiles: 4 * 8 * 34 + 3 * 12 = 1,124 pixels wide


def layouts_of(root: Path) -> list:
    return list(map_table.read_maps(root)[1].values())


def cells_of(root: Path, layout: dict, key: str = "blockdata_filepath") -> tuple:
    try:
        return map_table.words(root / "app" / layout[key])
    except (KeyError, OSError) as why:
        raise No(f"the layout {layout.get('name', layout.get('id'))} cannot be read: {why}") from None


class Set:
    """The plan's two tilesets, and how the maps that use them use their metatiles."""

    def __init__(self, root: Path, primary: str, secondary: str):
        self.root, self.layouts = root, layouts_of(root)
        self.names = tuple("gTileset_" + name.removeprefix("gTileset_") for name in (primary, secondary))
        tilesets = map_table.Tilesets(root)
        for name, kind, second in zip(self.names, ("primary", "secondary"), ("FALSE", "TRUE")):
            if name not in tilesets.headers:
                raise No(f"'{name.removeprefix('gTileset_')}' is not a tileset of app/src/data/tilesets/headers.h")
            if tilesets.headers[name].get("isSecondary", second) != second:
                raise No(f"'{name.removeprefix('gTileset_')}' is not a {kind} tileset")
        self.version = next((l.get("layout_version") for l in self.layouts if l.get("primary_tileset") == self.names[0]), "emerald")
        self.split = 640 if self.version == "frlg" else 512
        first, second = (len(tilesets.read(name)[2]) // 8 for name in self.names)
        self.numbers = [*range(min(first, self.split)), *range(self.split, min(self.split + second, WIDEST))]
        self.counted = None

    def usual(self, number: int) -> tuple | None:
        """(collision, elevation) most cells give the metatile: on the maps with both tilesets, else with its own one."""
        if self.counted is None:
            keys = ("primary_tileset", "secondary_tileset")
            both, own = Counter(), (Counter(), Counter())
            for layout in self.layouts:
                same = [layout.get(key) == name for key, name in zip(keys, self.names)]
                if not any(same):
                    continue
                count = Counter(cells_of(self.root, layout))
                if all(same):
                    both.update(count)
                for part in (0, 1):
                    if same[part]:
                        own[part].update({cell: n for cell, n in count.items() if (cell & 0x3FF >= self.split) == bool(part)})
            self.counted = [self.by_number(both), self.by_number(own[0] + own[1])]
        for tier in self.counted:
            if number in tier:
                return tier[number].most_common(1)[0][0]
        return None

    @staticmethod
    def by_number(cells: Counter) -> dict:
        found = {}
        for cell, n in cells.items():
            found.setdefault(cell & 0x3FF, Counter())[(cell >> 10 & 3, cell >> 12)] += n
        return found


@contextlib.contextmanager
def as_a_map(layout: dict):
    """map_table.draw() draws maps by name, so for its time the only map is this layout: its drawing is used, not copied."""
    real = map_table.read_maps
    map_table.read_maps = lambda root: ([("", "sketch", {"layout": "sketch"})], {"sketch": layout})
    try:
        yield
    finally:
        map_table.read_maps = real


def picture(tiles: Set, width: int, height: int, cells: list) -> tuple:
    with tempfile.TemporaryDirectory() as folder:
        blocks = Path(folder) / "map.bin"
        blocks.write_bytes(struct.pack(f"<{len(cells)}H", *cells))
        layout = {"width": width, "height": height, "primary_tileset": tiles.names[0], "secondary_tileset": tiles.names[1],
                  "layout_version": tiles.version, "blockdata_filepath": str(blocks)}
        with as_a_map(layout):
            return map_table.draw(tiles.root, "sketch")


def sheet(tiles: Set) -> tuple:
    """(width, height, RGB bytes) of every metatile with its number."""
    numbers = tiles.numbers
    _, _, drawn = picture(tiles, STRIP, -(-len(numbers) // STRIP), [*numbers, *[0] * (-len(numbers) % STRIP)])
    # Eight to a row as in the tileset (the number's last three bits are its column), the second tileset from a new row.
    first = sum(number < tiles.split for number in numbers)
    rows = [number // STRIP if number < tiles.split else -(-first // STRIP) + (number - tiles.split) // STRIP for number in numbers]
    down = -(-(rows[-1] + 1) // STRIPS)  # the rows go down one strip and go on at the top of the next
    width, height = STRIPS * STRIP * CELL + (STRIPS - 1) * GAP, down * LINE
    image = bytearray(bytes(PAPER) * (width * height))

    def box(x: int, y: int, w: int, h: int, colour: tuple) -> None:
        for row in range(y, y + h):
            image[(row * width + x) * 3:(row * width + x + w) * 3] = bytes(colour) * w

    for i, number in enumerate(numbers):
        x = (rows[i] // down * STRIP + number % STRIP) * CELL + rows[i] // down * GAP
        y = rows[i] % down * LINE
        pair = tiles.usual(number)
        wall = pair is not None and pair[0] != 0
        if wall:
            box(x, y, CELL, CELL, FRAME)
        for row in range(32):
            for column in range(32):
                at = ((i // STRIP * 16 + row // 2) * STRIP * 16 + i % STRIP * 16 + column // 2) * 3
                if not wall or (1 <= row < 31 and 1 <= column < 31):
                    box(x + 1 + column, y + 1 + row, 1, 1, drawn[at:at + 3])
        text = str(number)
        left = x + (CELL - (len(text) * 8 - 2)) // 2
        ink = UNUSED if pair is None else FRAME if wall else INK
        for place, digit in enumerate(text):
            for row, bits in enumerate(DIGITS[int(digit)]):
                for column in range(3):
                    if int(bits) & 4 >> column:
                        box(left + place * 8 + column * 2, y + CELL + 2 + row * 2, 2, 2, ink)
    return width, height, bytes(image)


def read_plan(file: Path) -> tuple:
    """(head, legend, rows): the head's keys, each sign's line number and words, the rows."""
    try:
        lines = file.read_text(encoding="utf-8-sig").split("\n")  # some editors put a mark before the first line
    except (OSError, ValueError) as why:
        raise No(f"the plan {file} cannot be read: {why}") from None
    head, legend, rows, part = {}, {}, [], "head"
    for n, line in enumerate(lines, 1):
        line = line.rstrip()
        if line.startswith("//") or (not line and part != "rows"):
            continue
        if part == "rows":
            rows.append(line)
        elif line in ("legend:", "rows:"):
            part = line[:-1]
        elif part == "head":
            key, colon, value = line.partition(":")
            if not colon or key not in ("tilesets", "size", "border") or key in head:
                raise No(f"line {n}: the head has one line each of `tilesets:`, `size:` and `border:`, not '{line}'")
            head[key] = value.split()
        else:
            sign, equals, value = line.partition(" = ")
            if not equals or len(sign) != 1 or sign == " " or not value.split():
                raise No(f"line {n}: a legend line is `S = ...` with one character S, not '{line}'")
            if sign in legend:
                raise No(f"line {n}: the sign '{sign}' is in the legend twice")
            legend[sign] = (n, value.split())
    while rows and not rows[-1]:
        rows.pop()
    return head, legend, rows


def whole(word: str, where: str) -> int:
    if not (word.isascii() and word.isdigit()):
        raise No(f"{where}: '{word}' is not a whole number from 0")
    if len(word) > 9:  # far more than any size or number here; int() itself fails on thousands of digits
        raise No(f"{where}: a number of {len(word)} digits is too long")
    return int(word)


def source(maps: list, layouts: dict, name: str, where: str) -> dict:
    """The layout of a map that pieces are copied from."""
    if not (data := next((data for _, other, data in maps if other == name), None)):
        raise No(f"{where}: '{name}' is not a map of {map_table.MAP_GROUPS}")
    return layouts[data["layout"]]


def of_the_plan(tiles: Set, layout: dict, cells: list, where: str, what: str) -> None:
    """Refuses cells of a map whose metatiles come from a tileset the plan does not have: they would draw as others."""
    theirs = (layout["primary_tileset"], layout["secondary_tileset"])
    if any(theirs[part] != tiles.names[part] for part in {int(cell & 0x3FF >= tiles.split) for cell in cells}):
        raise No(f"{where}: {what} is drawn with {' and '.join(t.removeprefix('gTileset_') for t in theirs)}, not the plan's tilesets")


def stamp(tiles: Set, maps: list, layouts: dict, words: list, where: str) -> tuple:
    """A legend entry as rows of map cells, and the layout it is copied from, if it is."""
    if words[0] == "copy":
        if len(words) != 6:
            raise No(f"{where}: a piece is `copy MAP X Y WIDTH HEIGHT`")
        layout = source(maps, layouts, words[1], where)
        x, y, w, h = (whole(word, where) for word in words[2:])
        if not (w and h and x + w <= layout["width"] and y + h <= layout["height"]):
            raise No(f"{where}: the piece leaves {words[1]}, which is {layout['width']} by {layout['height']}")
        cells = cells_of(tiles.root, layout)
        piece = [list(cells[row * layout["width"] + x:row * layout["width"] + x + w]) for row in range(y, y + h)]
        of_the_plan(tiles, layout, [cell for row in piece for cell in row], where, "the piece")
        return piece, layout
    pair = None
    if words[-1] in PAIRS:
        words, pair = words[:-1], PAIRS[words[-1]]
    elif "," in words[-1]:
        collision, _, elevation = words[-1].partition(",")
        words, pair = words[:-1], (whole(collision, where), whole(elevation, where))
        if pair[0] > 3 or pair[1] > 15:
            raise No(f"{where}: a collision is 0 to 3, an elevation 0 to 15")
    piece = [[whole(word, where) for word in row.split()] for row in " ".join(words).split("/")]
    if not piece[0] or any(len(row) != len(piece[0]) for row in piece):
        raise No(f"{where}: the rows of a block have the same length")
    for row in piece:
        for i, number in enumerate(row):
            if number not in tiles.numbers:
                raise No(f"{where}: {number} is not a metatile of these tilesets (see --tiles)")
            collision, elevation = pair or tiles.usual(number) or (None, None)
            if collision is None:
                raise No(f"{where}: no map uses metatile {number}; end the line with `wall` or `floor`")
            row[i] = number | collision << 10 | elevation << 12
    return piece, None


def build(root: Path, file: Path) -> tuple:
    """(tilesets, width, height, cells, border) of a plan."""
    head, legend, rows = read_plan(file)
    if len(head.get("tilesets", ())) != 2 or len(head.get("size", ())) != 2:
        raise No("the head needs `tilesets: PRIMARY SECONDARY` and `size: WIDTH HEIGHT`")
    width, height = (whole(word, "size") for word in head["size"])
    if not (width and height):
        raise No("size: a width and a height are at least 1")
    if (held := (width + AROUND[0]) * (height + AROUND[1])) > ROOM:
        raise No(f"size: {width} by {height} takes {held} squares, (width + {AROUND[0]}) x (height + {AROUND[1]}), and the game holds at most {ROOM}")
    tiles = Set(root, *head["tilesets"])
    maps, layouts = map_table.read_maps(root)
    stamps, border_from = {}, None
    for sign, (n, words) in legend.items():
        stamps[sign], layout = stamp(tiles, maps, layouts, words, f"line {n}")
        if border_from is None and layout and (layout["primary_tileset"], layout["secondary_tileset"]) == tiles.names:
            border_from = layout
    if len(rows) != height:
        raise No(f"{len(rows)} rows, and the size says {height}")
    for y, row in enumerate(rows):
        if len(row) != width:
            raise No(f"row {y + 1} has {len(row)} signs, and the size says {width}")
        for x, sign in enumerate(row):
            if sign not in stamps:
                raise No(f"row {y + 1}, sign {x + 1}: '{sign}' is not in the legend")
    cells = [None] * (width * height)
    for y in range(height):
        for x in range(width):
            if cells[y * width + x] is not None:
                continue
            sign = rows[y][x]
            piece = stamps[sign]
            for dy, line in enumerate(piece):
                for dx, cell in enumerate(line):
                    across, down = x + dx, y + dy
                    if across >= width or down >= height or rows[down][across] != sign or cells[down * width + across] is not None:
                        raise No(f"row {y + 1}, sign {x + 1}: '{sign}' is {len(line)} by {len(piece)} and needs that rectangle of its sign, "
                                 "inside the plan and not taken by another")
                    cells[down * width + across] = cell
    return tiles, width, height, cells, border(tiles, maps, layouts, head.get("border"), border_from)


def border(tiles: Set, maps: list, layouts: dict, words: list | None, copied: dict | None) -> list:
    """The four cells the game draws around the map."""
    if words is not None and words[:1] != ["copy"]:
        if len(words) != 4 or any(whole(word, "border") not in tiles.numbers for word in words):
            raise No("border: four metatiles of these tilesets, or `copy MAP`")
        return [int(word) for word in words]
    if words:
        if len(words) != 2:
            raise No("border: four metatiles of these tilesets, or `copy MAP`")
        copied = source(maps, layouts, words[1], "border")
        of_the_plan(tiles, copied, cells_of(tiles.root, copied, "border_filepath"), "border", f"the border of {words[1]}")
    if copied:
        return list(cells_of(tiles.root, copied, "border_filepath"))
    for wanted in (slice(0, 2), slice(0, 1)):
        count = Counter(cells_of(tiles.root, layout, "border_filepath") for layout in tiles.layouts
                        if (layout.get("primary_tileset"), layout.get("secondary_tileset"))[wanted] == tiles.names[wanted])
        if count:
            return list(count.most_common(1)[0][0])
    raise No("no map uses these tilesets, so there is no usual border: give `border:`")


def write(path: Path, made: bytes) -> None:
    try:
        path.write_bytes(made)
    except OSError as why:
        raise No(f"{path} cannot be written: {why.strerror}") from None


def main(arguments: list[str] | None = None, root: Path = REPO) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    what = parser.add_mutually_exclusive_group(required=True)
    what.add_argument("--tiles", nargs=2, metavar=("PRIMARY", "SECONDARY"))
    what.add_argument("--plan", type=Path, metavar="PLAN")
    parser.add_argument("--out", type=Path, metavar="FILE.png")
    parser.add_argument("--layout", type=Path, metavar="DIR")
    a = parser.parse_args(arguments)
    try:
        for path in (a.out, a.layout and a.layout / "map.bin", a.layout and a.layout / "border.bin"):
            if path is not None and map_table.under_app(path, root):
                raise No(f"{path} is under app/: the game is only read; name another place")
            if path is not None and a.plan is not None and path.exists() and a.plan.exists() and path.samefile(a.plan):
                raise No(f"{path} is the plan itself: name another file")
        if a.tiles:
            if a.out is None or a.layout is not None:
                raise No("--tiles needs --out FILE.png and takes no --layout")
            tiles = Set(root, *a.tiles)
            width, height, image = sheet(tiles)
            write(a.out, map_table.png(width, height, image))
            print(f"{a.out}: {width}x{height} pixels, {len(tiles.numbers)} metatiles; red: a wall where used; grey number: not used")
            return 0
        if a.out is None and a.layout is None:
            raise No("--plan needs --out FILE.png, --layout DIR or both")
        tiles, width, height, cells, around = build(root, a.plan)
        if a.out is not None:
            across, down, image = picture(tiles, width, height, cells)
            write(a.out, map_table.png(across, down, image))
            print(f"{a.out}: {across}x{down} pixels")
        if a.layout is not None:
            try:
                a.layout.mkdir(parents=True, exist_ok=True)
            except OSError as why:
                raise No(f"{a.layout} cannot be made: {why.strerror}") from None
            write(a.layout / "map.bin", struct.pack(f"<{len(cells)}H", *cells))
            write(a.layout / "border.bin", struct.pack(f"<{len(around)}H", *around))
            print(f"{a.layout}: map.bin and border.bin of {width} by {height} squares")
    except No as why:
        print(f"refused: {why}", file=sys.stderr)
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
