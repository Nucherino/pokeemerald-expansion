#!/usr/bin/env python3
"""Monotype: the battle screen's flat look (design A, IDEAS.md "Decided (user, Dec 18)"). The health boxes
become white cards: their art keeps its shape, so every text and bar position in src/battle_interface.c still
fits, and takes its colours from two palettes of its own (the Poké Ball bar keeps the old ones). The HP bar
gets four rows of colour where it had two, and a plain "HP" where the orange label was.
Reads the original art from git at BASE, so it can be rerun.
Run from the repo root: uv run --with pillow dev_scripts/monotype_battle_gfx.py"""
import io, subprocess
from PIL import Image

BASE = "528c55fdcf"
G = "graphics/battle_interface/"
# Health box sprite: 1 text, 2 card, 3 text shadow and inner shade, 4 EXP track, 5-8 edge and base, 9 "EXP",
# 11 EXP fill; 12-15 are written by the game (status colours).
BOX = {1: (48, 56, 72), 2: (255, 255, 255), 3: (216, 220, 230), 4: (72, 80, 100), 5: (176, 184, 200), 6: (120, 128, 148),
       7: (72, 80, 100), 8: (104, 112, 132), 9: (255, 255, 255), 11: (64, 128, 224)}
# HP bar sprite: 4 "HP", 5 empty track, 6 frame, then main and light green, yellow, red.
BAR = {1: (48, 56, 72), 2: (255, 255, 255), 3: (216, 220, 230), 4: (120, 128, 148), 5: (56, 64, 80), 6: (96, 104, 120),
       10: (72, 200, 104), 11: (136, 228, 156), 12: (232, 192, 48), 13: (248, 220, 112), 14: (232, 80, 72), 15: (248, 136, 120)}
HP = ["4..4.444.", "4..4.4..4", "4444.444.", "4..4.4...", "4..4.4..."]   # the label, drawn at (4, 2) of its two tiles


def original(name):
    return Image.open(io.BytesIO(subprocess.run(["git", "show", f"{BASE}:{G}{name}"], capture_output=True, check=True).stdout))


def palette(source, changes, name):
    pal = original(source).getpalette()[:48]
    colors = [changes.get(i, tuple(pal[i * 3:i * 3 + 3])) for i in range(16)]
    with open(G + name, "w", newline="\r\n") as f:
        f.write("JASC-PAL\n0100\n16\n" + "".join("%d %d %d\n" % c for c in colors))


def bar(name, first, pairs):
    """Bar tiles from x=first on, nine per colour: (main, light) index pairs; a filled pixel is any index >= 10."""
    im = original(name); px = im.load()
    for n, (main, light) in enumerate(pairs):
        for x in range(first + n * 72, first + n * 72 + 72):
            full = px[x, 3] >= 10
            for y in range(8):
                px[x, y] = 0 if y in (0, 7) else 6 if y in (1, 6) else (light if y == 2 else main) if full else 5
    return im


def main():
    palette("ball_status_bar.png", BOX, "monotype_healthbox.pal")
    palette("ball_display.png", BAR, "monotype_healthbar.pal")
    im = bar("hpbar.png", 24, [(10, 11)]); px = im.load()
    for x in range(8, 24):
        for y in range(8):
            px[x, y] = 0
    for y, row in enumerate(HP):
        for x, c in enumerate(row):
            if c != ".":
                px[12 + x, 2 + y] = int(c)
    im.save(G + "hpbar.png")
    bar("hpbar_anim.png", 0, [(12, 13), (14, 15)]).save(G + "hpbar_anim.png")
    im = original("expbar.png"); px = im.load()   # a solid track where the dots were
    for x in range(im.width):
        for y in (3, 4):
            px[x, y] = 11 if px[x, y] == 11 else 4
    im.save(G + "expbar.png")


if __name__ == "__main__":
    main()
