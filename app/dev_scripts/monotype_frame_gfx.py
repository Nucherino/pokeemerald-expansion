#!/usr/bin/env python3
"""Monotype: one text frame everywhere (user, Dec 18): a flat white box with a thin border. The border's
palette entry is replaced by the player's type colour when the game loads the frame (src/text_window.c).
The dialogue box and the signpost keep their tiles' shapes, so the code that lays them out still fits.
Reads the original art from git at BASE, so it can be rerun.
Run from the repo root: uv run --with pillow app/dev_scripts/monotype_frame_gfx.py"""
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))  # paths are from app/
import io, subprocess
from PIL import Image

BASE = "528c55fdcf"
G = "graphics/text_window/"
BORDER = (72, 80, 100)  # shown only where no save is loaded


def original(name):
    return Image.open(io.BytesIO(subprocess.run(["git", "show", f"{BASE}:{G}{name}"], capture_output=True, check=True).stdout))


def recolour(name, swaps, border):
    image = original(name)
    image.putdata([swaps.get(p, p) for p in image.tobytes()])
    palette = image.getpalette()
    palette[border * 3:border * 3 + 3] = BORDER
    image.putpalette(palette)
    image.save(G + name)


# Dialogue: 13 the two-pixel edge (kept), 14 and 11 its inner bands, 12 the page.
recolour("message_box.png", {14: 12, 11: 12}, 13)
# Signpost: 15 the edge (kept), 11 its inner band, 1 the page.
recolour("signpost.png", {11: 1}, 15)

# Menu windows: a 3x3 set of tiles around the window. 1 the edge, 14 the page; three clear pixels outside.
frame = original("1.png")
edge = lambda x, y: min(x, y, 23 - x, 23 - y)
corner = {(3, 3), (3, 4), (4, 3)}  # cut from each corner of the box; (4, 4) and (5, 5) round it
for y in range(24):
    for x in range(24):
        cx, cy = min(x, 23 - x), min(y, 23 - y)
        depth = edge(x, y)
        if depth < 3 or (cx, cy) in corner:
            pixel = 0
        elif depth < 5 or (cx, cy) in {(5, 5), (5, 3), (3, 5)}:
            pixel = 1
        else:
            pixel = 14
        frame.putpixel((x, y), pixel)
palette = frame.getpalette()
palette[3:6] = BORDER
frame.putpalette(palette)
frame.save(G + "1.png")
