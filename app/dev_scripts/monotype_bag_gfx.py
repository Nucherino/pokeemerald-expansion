#!/usr/bin/env python3
"""Monotype: a picture for each pocket under the Bag's title, in place of five dots (user, Dec 24). Adds twenty 16x16
cells' worth of tiles to graphics/bag/menu.png, from tile 64 on: five pockets, first pale (another pocket), then lit in
the player's type colour (the open one). DrawPocketIndicatorSquare in src/item_menu.c lays them with palette 0.
Tile 74 is the description card's left corner without the foot of the disc's frame, for the TM pocket (ShowDiscFrame).
Reads the original from git at BASE, so this can be rerun.
Run from the repo root: uv run --with pillow app/dev_scripts/monotype_bag_gfx.py"""
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))  # paths are from app/
import io, subprocess
from PIL import Image

BASE = "862dc88b99"
PATH = "graphics/bag/menu.png"
PALE, DARK, ACCENT, WHITE = 10, 5, 7, 9   # entries of the Bag's palette 0 (LoadMonotypeBagColors)
STRIPES = "CDDCCDDC"                      # the page behind, by row: tile 2
CORNER, PLAIN_CORNER = 0x18, 74           # tiles
ICONS = {
    "items": """..####..
                ...##...
                ..####..
                .##..##.
                ##....##
                ########
                ########
                ########
                .######.""",
    "balls": """..#####..
                .#.....#.
                #.......#
                #...#...#
                ####.####
                ####.####
                #########
                .#######.
                ..#####..""",
    "tms": """..#####..
              .#######.
              ####.####
              ###...###
              ##.....##
              ###...###
              ####.####
              .#######.
              ..#####..""",
    "berries": """....##...
                  ...##....
                  .##.#.##.
                  #########
                  #########
                  #########
                  .#######.
                  ..#####..
                  ...###...""",
    "keys": """.###.....
               #...#....
               #...#....
               #...#####
               .###...##
               ........#
               .........""",
}


def main():
    old = Image.open(io.BytesIO(subprocess.run(["git", "show", f"{BASE}:{PATH}"], capture_output=True, check=True).stdout))
    sheet = Image.new("P", (128, 64), 0)
    sheet.putpalette(old.getpalette())
    sheet.paste(old, (0, 0))
    x, y = CORNER % 16 * 8, CORNER // 16 * 8
    corner = old.crop((x, y, x + 8, y + 8))
    for row in (0, 1):  # the frame's foot
        for column in range(8):
            corner.putpixel((column, row), int(STRIPES[row], 16))
    sheet.paste(corner, (PLAIN_CORNER % 16 * 8, PLAIN_CORNER // 16 * 8))
    for lit in (0, 1):
        for n, icon in enumerate(ICONS.values()):
            left, top = n * 16, 32 + lit * 16
            back, ink = (ACCENT, WHITE) if lit else (PALE, DARK)
            for y in range(16):
                for x in range(16):
                    round_corner = y == 11 and (n == 0 and x == 0 or n == 4 and x == 15)
                    sheet.putpixel((left + x, top + y), back if y < 12 and not round_corner else int(STRIPES[y % 8], 16))
            lines = [line.strip() for line in icon.splitlines()]
            x0, y0 = left + (16 - len(lines[0])) // 2, top + 1 + (9 - len(lines)) // 2
            for y, line in enumerate(lines):
                for x, dot in enumerate(line):
                    if dot == "#":
                        sheet.putpixel((x0 + x, y0 + y), ink)
    sheet.save(PATH)


if __name__ == "__main__":
    main()
