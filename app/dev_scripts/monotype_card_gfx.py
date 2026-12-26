#!/usr/bin/env python3
"""Monotype: the Trainer Card's BADGES label (user, Dec 24): redrawn whole (the original's S loses its lower right corner
on the pale band), one pixel lower, clear of the TIME row above it. Rebuilds graphics/trainer_card/tiles.png from the
original (read from git at BASE, so this can be rerun).
Also draws graphics/trainer_card/badge_slots.png (UI-022, src/monotype/trainer_card.c): a chip per Gym with three letters
of its type, 18x16 in a 24x16 frame each, then the count's "012345678/" in 8x8 cells. The game sets the colours.
Run from the repo root: uv run --with pillow app/dev_scripts/monotype_card_gfx.py"""
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))  # paths are from app/
import io, subprocess
from PIL import Image
from monotype_type_chips import FONT as CHIP_FONT  # the party's type chips: their tiny letters

BASE = "862dc88b99"
PATH = "graphics/trainer_card/tiles.png"
X, WIDTH, BAND, LETTER = 48, 48, 10, 6   # the label's tiles in the sheet, the band's index and the letters'
FONT = {"B": "#####. ##..## #####. ##..## ##..## #####.", "A": ".####. ##..## ##..## ###### ##..## ##..##",
        "D": "#####. ##..## ##..## ##..## ##..## #####.", "G": ".##### ##.... ##.### ##..## ##..## .#####",
        "E": "###### ##.... #####. ##.... ##.... ######", "S": ".##### ##.... .####. ....## ....## #####."}
GYMS = ["ROC", "FIG", "ELE", "FIR", "NOR", "FLY", "PSY", "WAT"]  # gMonotypeGymTypes (src/monotype/mentor.c)
DIGITS = [".####. ##..## ##..## ##..## ##..## .####.", "..##.. .###.. ..##.. ..##.. ..##.. ######",
          ".####. ##..## ...##. ..##.. .##... ######", "#####. ....## .####. ....## ....## #####.",
          "..###. .####. ##.##. ##.##. ###### ...##.", "###### ##.... #####. ....## ....## #####.",
          ".####. ##.... #####. ##..## ##..## .####.", "###### ....## ...##. ..##.. .##... .##...",
          ".####. ##..## .####. ##..## ##..## .####.", "....## ....## ...##. ..##.. .##... ##...."]  # the last is "/"


def badge_slots():
    sheet = Image.new("P", (24, 16 * len(GYMS) + 8 * 4), 0)
    pal = [(120, 152, 128), (255, 255, 255)] + [(104, 104, 104)] * len(GYMS) + [(40, 56, 64)]  # the game's own colours
    sheet.putpalette([c for color in pal + [(0, 0, 0)] * (16 - len(pal)) for c in color])
    for i, word in enumerate(GYMS):
        top = 16 * i
        for y in range(16):
            for x in range(18):
                if (x, y) not in ((0, 0), (17, 0), (0, 15), (17, 15)):
                    sheet.putpixel((x, top + y), 2 + i)
        letters = [CHIP_FONT[c].split() for c in word]
        x = (19 - sum(len(rows[0]) + 1 for rows in letters)) // 2
        for rows in letters:
            for y, row in enumerate(rows):
                for dx, dot in enumerate(row):
                    if dot == "#":
                        sheet.putpixel((x + dx, top + 6 + y), 1)
            x += len(rows[0]) + 1
    for i, glyph in enumerate(DIGITS):
        for y, line in enumerate(glyph.split()):
            for x, dot in enumerate(line):
                if dot == "#":
                    sheet.putpixel((8 * (i % 3) + x, 16 * len(GYMS) + 8 * (i // 3) + y), 2 + len(GYMS))
    sheet.save("graphics/trainer_card/badge_slots.png", bits=4)


def main():
    sheet = Image.open(io.BytesIO(subprocess.run(["git", "show", f"{BASE}:{PATH}"], capture_output=True, check=True).stdout))
    for y in range(8):
        for x in range(X, X + WIDTH):
            sheet.putpixel((x, y), BAND)
    for i, letter in enumerate("BADGES"):
        for y, line in enumerate(FONT[letter].split()):
            for x, dot in enumerate(line):
                if dot == "#":
                    sheet.putpixel((X + 1 + 7 * i + x, 2 + y), LETTER)
    sheet.save(PATH)
    badge_slots()


if __name__ == "__main__":
    main()
