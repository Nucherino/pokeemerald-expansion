#!/usr/bin/env python3
"""Cuts named parts out of the game's pictures and lays out the sheet a map figure walks with:
    python3 agents/orchestrator/sprite_parts.py cut OUT [NAME...]
    python3 agents/orchestrator/sprite_parts.py walk FIGURE.png --like PATTERN --out FILE.png [--frames 3]

cut writes each part that agents/teams/art-parts.csv names (or only each NAME) to the folder OUT as NAME.png, indexed with
the picture's own palette, and parts.png, one sheet with all of them at 4x and their names. The cut pictures stay out of
git: the table makes them again. A row of the table is a name, a picture, a box (x, y, width, height, counted from the
upper left corner), a kind (head, eyes, hand or pose) and, in leave_out, the palette entries that become clear in the cut.

walk makes the 144x32 sheet the game walks with, nine frames of 16x32: 0 down, 1 up, 2 left, 3 and 4 steps down, 5 and 6
steps up, 7 and 8 steps left (right is left, mirrored by the game). Frame 0 is the artist's figure, the first frame of
FIGURE. Frames 3 and 4 are that figure, moved as the pattern's body moves between its frame 0 and that step, with the
pattern's legs: the rows from 28 down, where the game's people have them in a step. Arms do not swing by themselves, and a robe or a prop below row 28 is lost there: both are drawn by hand. The
rest are the pattern's frames in the figure's palette, each colour as the nearest one there. It prints which frames are
still the pattern's and have to be drawn. --frames 3 makes the short sheet that only stands and turns (48x32), for which a
pattern of three frames is enough. PATTERN is a picture, or the name of one of the game's people (norman, juan, wallace).

Both read the game and write only where OUT and --out say, never under app/. Ends with 0, or with 2 when it refuses.
"""
import argparse
import sys
from pathlib import Path

import style_kit
from digest import No
from map_table import REPO
from style_kit import GAP, LARGE, Canvas, Picture, indexed, opened, text_width, writable, write

WIDTH, HEIGHT, LEGS, REACH = 16, 32, 28, 2
NAMES = ("down", "up", "left", "step down", "step down", "step up", "step up", "step left", "step left")
ACROSS = 1200  # the widest the sheet of parts gets, unless one part is wider


def cut_out(root: Path, part: dict) -> tuple:
    """(rows, palette) of one part."""
    picture = opened(root / part["picture"])
    x, y, width, height = style_kit.inside(part["box"], picture.width, picture.height, part["name"])
    if len(picture.palette) > 16 or any(not 0 < entry < 16 for entry in part["leave_out"]):
        raise No(f"{part['name']}: only entries 1 to 15 of a palette of 16 can be left out")
    rows = [[0 if entry in part["leave_out"] else entry for entry in row[x:x + width]] for row in picture.rows[y:y + height]]
    if not any(map(any, rows)):
        raise No(f"{part['name']}: nothing of the picture lies in the box")
    return rows, picture.palette


def cut(out: Path, names: list, root: Path) -> int:
    known = {part["name"]: part for part in style_kit.parts(root)}
    for name in names:
        if name not in known:
            raise No(f"{style_kit.PARTS} has no part '{name}'")
    chosen = [known[name] for name in dict.fromkeys(names)] or list(known.values())
    sources = [root / part["picture"] for part in chosen]
    for name in [part["name"] for part in chosen] + ["parts"]:
        writable(out / f"{name}.png", root, sources)
    made = [(part, *cut_out(root, part)) for part in sorted(chosen, key=lambda part: style_kit.KINDS.index(part["kind"]))]
    places, x, y, tall, widest = [], GAP, GAP, 0, 0
    for n, (part, rows, palette) in enumerate(made):
        wide = max(len(rows[0]) * LARGE, text_width(part["name"]))
        if n and (x + wide + GAP > ACROSS or part["kind"] != made[n - 1][0]["kind"]):
            x, y, tall = GAP, y + tall + 3 * GAP, 0
        places.append((x, y))
        x, tall = x + wide + 2 * GAP, max(tall, len(rows) * LARGE + GAP + 14)
        widest = max(widest, x)
    canvas = Canvas(widest, y + tall + GAP)
    for (part, rows, palette), (x, y) in zip(made, places):
        canvas.put(rows, palette, x, y, LARGE)
        canvas.text(part["name"], x, y + len(rows) * LARGE + GAP)
        write(out / f"{part['name']}.png", indexed(rows, palette))
    write(out / "parts.png", canvas.png())
    print(f"{out}: {len(made)} parts and parts.png, {canvas.width}x{canvas.height} pixels")
    return 0


def pattern_of(name: str, root: Path) -> Path:
    for person, _, figures in style_kit.PEOPLE:
        for figure in figures:
            if name.lower() in (person, Path(figure).stem):
                return root / figure
    return Path(name)


def figure_of(path: Path) -> Picture:
    picture = opened(path)
    if style_kit.kind_of(picture) != "map":
        raise No(f"{path} is no map figure: 16x32, 48x32 or 144x32")
    if len(picture.palette) > 16:
        raise No(f"{path}: the palette holds {len(picture.palette)} colours, and the game keeps 16")
    return picture


def moved(rows: list, dx: int, dy: int) -> list:
    return [[rows[y - dy][x - dx] if 0 <= y - dy < HEIGHT and 0 <= x - dx < WIDTH else 0 for x in range(WIDTH)] for y in range(HEIGHT)]


def movement(stand: list, step: list) -> tuple:
    """(dx, dy) of the body above the legs from one frame to the other: the move after which the fewest pixels differ."""
    tries = [(dx, dy) for dx in range(-REACH, REACH + 1) for dy in range(-REACH, REACH + 1)]
    return min(tries, key=lambda by: (sum(a != b for old, new in zip(moved(stand, *by)[:LEGS], step) for a, b in zip(old, new)), abs(by[0]) + abs(by[1]), by))


def recolour(pattern: list, figure: list) -> list:
    """For each entry of the pattern's palette the figure's entry of that colour, else the nearest."""
    far = lambda a, b: sum((x - y) ** 2 for x, y in zip(a, b))  # noqa: E731
    return [0, *(min(range(1, len(figure)), key=lambda e: (far(figure[e], colour), e != entry, e)) for entry, colour in enumerate(pattern[1:], 1))]


def walk(figure: Path, like: str, out: Path, count: int, root: Path) -> int:
    path = pattern_of(like, root)
    writable(out, root, [figure, path])
    own, pattern = figure_of(figure), figure_of(path)
    if pattern.width < count * WIDTH:
        raise No(f"{path} has {pattern.width // WIDTH} frames, and a sheet of {count} needs a pattern with as many; of the game's people here "
                 "norman, juan and wallace have nine")
    if len(own.palette) < 2 or not any(map(any, own.frame(0))):
        raise No(f"{figure}: its first frame is empty")
    colours = recolour(pattern.palette, own.palette)
    frames = [[[colours[entry] for entry in row] for row in pattern.frame(n)] for n in range(count)]
    frames[0] = own.frame(0)
    print(f"{out}: {count * WIDTH}x{HEIGHT}, {count} frames like {path.stem}")
    if own.width > WIDTH:
        print(f"{figure} has {own.width // WIDTH} frames: only its first, down, is used")
    print("the figure's own: 0 down")
    for n in (3, 4) if count == 9 else ():
        dx, dy = movement(pattern.frame(0), pattern.frame(n))
        frames[n] = [*moved(own.frame(0), dx, dy)[:LEGS], *frames[n][LEGS:]]
        print(f"the figure's, moved {dx} across and {dy} down, with the pattern's legs: {n} {NAMES[n]}")
    print(f"still the pattern's, to be drawn: {', '.join(f'{n} {NAMES[n]}' for n in range(count) if n not in (0, 3, 4))}")
    write(out, indexed([[entry for frame in frames for entry in frame[y]] for y in range(HEIGHT)], own.palette))
    return 0


def main(arguments: list[str] | None = None, root: Path = REPO) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    does = parser.add_subparsers(dest="does", required=True)
    one = does.add_parser("cut", help="cut the parts of the table")
    one.add_argument("out", type=Path, metavar="OUT")
    one.add_argument("names", nargs="*", metavar="NAME")
    one = does.add_parser("walk", help="lay out a walking sheet")
    one.add_argument("figure", type=Path, metavar="FIGURE.png")
    one.add_argument("--like", required=True, metavar="PATTERN")
    one.add_argument("--out", type=Path, required=True, metavar="FILE.png")
    one.add_argument("--frames", type=int, choices=(3, 9), default=9)
    a = parser.parse_args(arguments)
    try:
        return cut(a.out, a.names, root) if a.does == "cut" else walk(a.figure, a.like, a.out, a.frames, root)
    except No as why:
        print(f"refused: {why}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
