#!/usr/bin/env python3
"""Monotype: the summary screen's section labels (user, Dec 24). In the original each label's letters are seven pixels
high and touch the top of their eight-pixel bar; here they are six high, one pixel clear at the top and bottom.
Rebuilds graphics/summary_screen/tiles.png from the original (read from git at BASE, so this can be rerun).
Run from the repo root: uv run --with pillow app/dev_scripts/monotype_summary_gfx.py"""
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))  # paths are from app/
import io, subprocess
from PIL import Image

BASE = "862dc88b99"
PATH = "graphics/summary_screen/tiles.png"
STRIP, LETTER, SHADOW = 7, 2, 6   # indices in the page's palette (LoadMonotypeSummaryColors)
LABELS = {  # (left tile, tile row) in the sheet: the words, all starting two pixels in
    (0, 8): "PROFILE", (0, 9): "ABILITY", (0, 11): "STATE", (0, 12): "MOVES", (0, 13): "DESCRIPTION", (0, 14): "TRAINER MEMO",
    (9, 8): "ITEM", (9, 9): "RIBBON", (9, 10): "STATS", (9, 11): "EXP.", (10, 12): "EFFECT"}
FONT = {
    "A": ".###. #...# #...# ##### #...# #...#", "B": "####. #...# ####. #...# #...# ####.", "C": ".#### #.... #.... #.... #.... .####",
    "D": "####. #...# #...# #...# #...# ####.", "E": "##### #.... ####. #.... #.... #####", "F": "##### #.... ####. #.... #.... #....",
    "I": "##### ..#.. ..#.. ..#.. ..#.. #####", "L": "#.... #.... #.... #.... #.... #####", "M": "#...# ##.## #.#.# #...# #...# #...#",
    "N": "#...# ##..# #.#.# #..## #...# #...#", "O": ".###. #...# #...# #...# #...# .###.", "P": "####. #...# #...# ####. #.... #....",
    "R": "####. #...# #...# ####. #..#. #...#", "S": ".#### #.... .###. ....# ....# ####.", "T": "##### ..#.. ..#.. ..#.. ..#.. ..#..",
    "V": "#...# #...# #...# #...# .#.#. ..#..", "X": "#...# .#.#. ..#.. ..#.. .#.#. #...#", "Y": "#...# #...# .#.#. ..#.. ..#.. ..#..",
    ".": "..... ..... ..... ..... ..... ..#.."}


def main():
    sheet = Image.open(io.BytesIO(subprocess.run(["git", "show", f"{BASE}:{PATH}"], capture_output=True, check=True).stdout))
    for (left, row), text in LABELS.items():
        x0, y0 = left * 8, row * 8
        base = sheet.getpixel((x0, y0)) // 16 * 16   # the sheet stores palette row * 16 + index
        starts, x = [], x0 + 2
        for letter in text:
            starts.append(x)
            x += 3 if letter == " " else 6
        for y in range(8):
            for x in range(x0, x):
                sheet.putpixel((x, y0 + y), base + STRIP)
        pixels = [(start + x, y0 + 1 + y) for start, letter in zip(starts, text) if letter != " "
                  for y, line in enumerate(FONT[letter].split()) for x, dot in enumerate(line) if dot == "#"]
        for color, shifts in ((SHADOW, ((1, 0), (0, 1), (1, 1))), (LETTER, ((0, 0),))):
            for dx, dy in shifts:
                for x, y in pixels:
                    if x + dx < sheet.width:
                        sheet.putpixel((x + dx, y + dy), base + color)
    sheet.save(PATH)


if __name__ == "__main__":
    main()
