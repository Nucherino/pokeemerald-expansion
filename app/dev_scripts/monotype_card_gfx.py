#!/usr/bin/env python3
"""Monotype: the Trainer Card's BADGES label (user, Dec 24): redrawn whole (the original's S loses its lower right corner
on the pale band), one pixel lower, clear of the TIME row above it. Rebuilds graphics/trainer_card/tiles.png from the
original (read from git at BASE, so this can be rerun).
Run from the repo root: uv run --with pillow app/dev_scripts/monotype_card_gfx.py"""
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))  # paths are from app/
import io, subprocess
from PIL import Image

BASE = "862dc88b99"
PATH = "graphics/trainer_card/tiles.png"
X, WIDTH, BAND, LETTER = 48, 48, 10, 6   # the label's tiles in the sheet, the band's index and the letters'
FONT = {"B": "#####. ##..## #####. ##..## ##..## #####.", "A": ".####. ##..## ##..## ###### ##..## ##..##",
        "D": "#####. ##..## ##..## ##..## ##..## #####.", "G": ".##### ##.... ##.### ##..## ##..## .#####",
        "E": "###### ##.... #####. ##.... ##.... ######", "S": ".##### ##.... .####. ....## ....## #####."}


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


if __name__ == "__main__":
    main()
