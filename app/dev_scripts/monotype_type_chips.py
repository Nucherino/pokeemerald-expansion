#!/usr/bin/env python3
"""Monotype: the party menu's type chips (user, Dec 24): 16x8 boxes in the type's colour with three letters.
Writes graphics/types/type_chips1.png (types 1-9) and type_chips2.png (11-19), one 16x8 frame per type in the order
of the TYPE_ constants, each sheet with its own palette. The colours are sMonotypeDexColors' (src/pokedex_plus_hgss.c).
Also type_symbols1.png and type_symbols2.png, for a look not decided yet (include/monotype_looks.h): the 9x9 type
symbols of graphics/bxpy/types.png in the same colours, in the corner of 16x16 frames.
Run from the repo root: uv run --with pillow app/dev_scripts/monotype_type_chips.py"""
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))  # paths are from app/
from PIL import Image

SHEETS = [
    [("NOR", (128, 128, 104)), ("FIG", (192, 64, 48)), ("FLY", (120, 144, 232)), ("POI", (152, 72, 168)), ("GRO", (176, 132, 48)),
     ("ROC", (152, 128, 64)), ("BUG", (112, 140, 24)), ("GHO", (104, 88, 152)), ("STE", (136, 144, 176))],
    [("FIR", (232, 112, 40)), ("WAT", (64, 128, 224)), ("GRA", (64, 152, 56)), ("ELE", (200, 148, 0)), ("PSY", (232, 80, 128)),
     ("ICE", (56, 152, 168)), ("DRA", (104, 72, 232)), ("DAR", (104, 88, 80)), ("FAI", (208, 104, 152))]]
FONT = {
    "A": ".##. #..# #### #..# #..#", "B": "###. #..# ###. #..# ###.", "C": ".### #... #... #... .###", "D": "###. #..# #..# #..# ###.",
    "E": "#### #... ###. #... ####", "F": "#### #... ###. #... #...", "G": ".### #... #.## #..# .###", "H": "#..# #..# #### #..# #..#",
    "I": "### .#. .#. .#. ###", "L": "#... #... #... #... ####", "N": "#..# ##.# #.## #..# #..#", "O": ".##. #..# #..# #..# .##.",
    "P": "###. #..# ###. #... #...", "R": "###. #..# ###. #.#. #..#", "S": ".### #... .##. ...# ###.", "T": "### .#. .#. .#. .#.",
    "U": "#..# #..# #..# #..# .##.", "W": "#...# #...# #.#.# ##.## #...#", "Y": "#.# #.# .#. .#. .#."}


def main():
    for number, types in enumerate(SHEETS, 1):
        sheet = Image.new("P", (16, 8 * len(types)), 0)
        pal = [(120, 152, 128), (255, 255, 255)] + [color for _, color in types]
        sheet.putpalette([c for color in pal + [(0, 0, 0)] * (16 - len(pal)) for c in color])
        for i, (text, _) in enumerate(types):
            top = i * 8
            for y in range(8):
                for x in range(16):
                    if (x, y) not in ((0, 0), (15, 0), (0, 7), (15, 7)):
                        sheet.putpixel((x, top + y), i + 2)
            letters = [FONT[c].split() for c in text]
            x = (17 - sum(len(rows[0]) + 1 for rows in letters)) // 2
            for rows in letters:
                for y, row in enumerate(rows):
                    for dx, dot in enumerate(row):
                        if dot == "#":
                            sheet.putpixel((x + dx, top + 2 + y - (1 if y > 9 else 0)), 1)
                x += len(rows[0]) + 1
        sheet.save(f"graphics/types/type_chips{number}.png", bits=4)
        save_symbols(number, types, pal)


def save_symbols(number, types, pal):
    source = Image.open("graphics/bxpy/types.png")  # a 16x16 frame per TYPE_ constant, the symbol at (4, 3)
    sheet = Image.new("P", (16, 16 * len(types)), 0)
    sheet.putpalette([c for color in pal + [(0, 0, 0)] * (16 - len(pal)) for c in color])
    for i in range(len(types)):
        constant = i + (1 if number == 1 else 11)  # TYPE_NORMAL, TYPE_FIRE
        for y in range(9):
            for x in range(9):
                dot = source.getpixel((4 + x, constant * 16 + 3 + y))
                if dot:
                    sheet.putpixel((x, i * 16 + y), 1 if dot % 16 == 15 else i + 2)  # 15: the white of the symbol
    sheet.save(f"graphics/types/type_symbols{number}.png", bits=4)


if __name__ == "__main__":
    main()
