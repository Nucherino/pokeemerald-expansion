#!/usr/bin/env python3
"""Monotype: the PokéNav menu's lines as the flat cards of the other menus (user, Dec 24). Rebuilds
graphics/pokenav/options/*.png from the originals (read from git at BASE, so this can be rerun): the words stay, the
yellow and purple bars become one card with a thin edge and a square before the words. src/pokenav_menu_handler_gfx.c
colours it twice (LoadMonotypeMenuColors): white, and the player's type colour for the line the cursor is on.
Run from the repo root: uv run --with pillow app/dev_scripts/monotype_pokenav_gfx.py"""
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))  # paths are from app/
import io, subprocess
from PIL import Image

BASE = "862dc88b99"
FOLDER = "graphics/pokenav/options"
NAMES = "beauty cancel condition cool cute hoenn_map match_call party ribbons search smart switch_off tough".split()
WORDS, SHADOW, CARD, EDGE, RING, SQUARE = 1, 2, 4, 5, 6, 8
SQUARES = "cancel condition hoenn_map match_call party ribbons search switch_off".split()  # the contest types have none


def main():
    for name in NAMES:
        path = f"{FOLDER}/{name}.png"
        old = Image.open(io.BytesIO(subprocess.run(["git", "show", f"{BASE}:{path}"], capture_output=True, check=True).stdout))
        new = old.copy()
        at = lambda x, y: (x % 32, y + x // 32 * 16)   # a line is 128x16, kept as four 32x16 pieces under one another
        for y in range(16):
            for x in range(128):
                was = old.getpixel(at(x, y)) % 16
                square = name in SQUARES and 8 <= x <= 14 and 4 <= y <= 12
                corner = x + min(y, 15 - y)
                if was in (WORDS, SHADOW) and not square:
                    color = was
                elif corner < 2:
                    color = 0
                elif corner == 2 and x < 2 or y in (0, 15) or x == 0:
                    color = EDGE
                elif y in (1, 14) or x == 1:
                    color = RING
                elif square and x <= 13 and 5 <= y <= 10:
                    color = SQUARE
                else:
                    color = CARD
                new.putpixel(at(x, y), color)
        new.save(path)


if __name__ == "__main__":
    main()
