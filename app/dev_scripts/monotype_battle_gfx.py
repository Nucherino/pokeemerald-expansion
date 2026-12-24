#!/usr/bin/env python3
"""Monotype: the battle screen's flat look (design A, docs/DESIGN.md "Decided (user, Dec 18)"). The health boxes
become white cards: their art keeps its shape, so every text and bar position in src/battle_interface.c still
fits, and takes its colours from two palettes of its own (the Poké Ball bar keeps the old ones). The HP bar
gets four rows of colour where it had two, and a plain "HP" where the orange label was.
Reads the original art from git at BASE, so it can be rerun.
Run from the repo root: uv run --with pillow app/dev_scripts/monotype_battle_gfx.py"""
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))  # paths are from app/
import io, struct, subprocess
from PIL import Image, ImageDraw

BASE = "528c55fdcf"
G = "graphics/battle_interface/"
# Health box sprite: 1 text, 2 card, 3 text shadow and inner shade, 4 EXP track, 5-8 edge and base, 9 "EXP",
# 11 EXP fill; 12-15 are written by the game (status colours).
BOX = {1: (48, 56, 72), 2: (255, 255, 255), 3: (216, 220, 230), 4: (72, 80, 100), 5: (176, 184, 200), 6: (120, 128, 148),
       7: (72, 80, 100), 8: (104, 112, 132), 9: (255, 255, 255), 11: (64, 128, 224)}
# HP bar sprite: 4 "HP", 5 empty track, 6 frame, then main and light green, yellow, red.
BAR = {1: (48, 56, 72), 2: (255, 255, 255), 3: (216, 220, 230), 4: (120, 128, 148), 5: (56, 64, 80), 6: (96, 104, 120),
       10: (72, 200, 104), 11: (136, 228, 156), 12: (232, 192, 48), 13: (248, 220, 112), 14: (232, 80, 72), 15: (248, 136, 120)}
# The text box's first palette: 15 the cards, 10 the page, 8 card edges, 9 the words, 7 their shadow.
TEXTBOX = {15: (255, 255, 255), 10: (238, 240, 245), 8: (178, 184, 198), 9: (48, 56, 72), 7: (216, 220, 230)}
# The battle windows' palette (text.pal): the four action buttons. 2 and 4 are written by the game (the
# player's type colour for the chosen move, the move's type colour for its chip).
WINDOWS = {5: (216, 72, 64), 8: (224, 136, 40), 9: (64, 160, 88), 10: (72, 128, 216)}
# Tile row in textbox_map.bin of each panel (message; prompt and actions; moves and PP), with its cards.
PANELS = {14: [(5, 3, 234, 44)], 34: [(3, 3, 123, 44), (130, 3, 236, 44)], 54: [(5, 3, 157, 44), (162, 3, 236, 44)]}
HP = ["4..4.444.", "4..4.4..4", "4444.444.", "4..4.4...", "4..4.4..."]   # the label, drawn at (4, 2) of its two tiles


def original(name):
    return Image.open(io.BytesIO(subprocess.run(["git", "show", f"{BASE}:{G}{name}"], capture_output=True, check=True).stdout))


def palette(source, changes, name):
    pal = original(source).getpalette()[:48]
    colors = [changes.get(i, tuple(pal[i * 3:i * 3 + 3])) for i in range(16)]
    with open(G + name, "w", newline="\r\n") as f:
        f.write("JASC-PAL\n0100\n16\n" + "".join("%d %d %d\n" % c for c in colors))


def text_palette(name, changes):
    lines = subprocess.run(["git", "show", f"{BASE}:{G}{name}"], capture_output=True, check=True).stdout.decode().split()
    colors = [tuple(map(int, lines[3 + i * 3:6 + i * 3])) for i in range(16)]
    with open(G + name, "w", newline="\r\n") as f:
        f.write("JASC-PAL\n0100\n16\n" + "".join("%d %d %d\n" % changes.get(i, c) for i, c in enumerate(colors)))


def panels():
    """White cards on a flat page where the red and purple frames were: new tiles after the old ones, which
    stay (the cursor arrows and the Yes/No box use them), and the three panels of the tile map redrawn."""
    sheet = original("textbox.png"); px = sheet.load()
    tile = lambda im, tx, ty: bytes(im.getpixel((tx * 8 + x, ty * 8 + y)) for y in range(8) for x in range(8))
    old = [tile(sheet, i % 16, i // 16) for i in range(256)]
    count = 0x50   # past the old tiles and the window frames the game loads over tiles 0x12-0x4F
    assert not any(any(t) for t in old[count:])
    known = {}
    data = subprocess.run(["git", "show", f"{BASE}:{G}textbox_map.bin"], capture_output=True, check=True).stdout
    entries = list(struct.unpack(f"<{len(data) // 2}H", data))
    for row, cards in PANELS.items():
        im = Image.new("P", (240, 48), 10); d = ImageDraw.Draw(im)
        d.line((0, 0, 239, 0), fill=8)
        for card in cards:
            d.rounded_rectangle(card, 3, fill=15, outline=8)
        for ty in range(6):
            for tx in range(30):
                t = tile(im, tx, ty)
                if t not in known:
                    known[t] = count
                    for i, v in enumerate(t):
                        px[count % 16 * 8 + i % 8, count // 16 * 8 + i // 8] = v
                    count += 1
                entries[(row + ty) * 32 + tx] = known[t]
    assert count <= 0x90, "the battle windows' own tiles start at 0x90"
    sheet.save(G + "textbox.png")
    open(G + "textbox_map.bin", "wb").write(struct.pack(f"<{len(entries)}H", *entries))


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
                px[13 + x, 2 + y] = int(c)
    for y in range(2, 6):   # the bar's left end, right after the label (it began flat, three pixels on)
        px[23, y] = 6
    im.save(G + "hpbar.png")
    bar("hpbar_anim.png", 0, [(12, 13), (14, 15)]).save(G + "hpbar_anim.png")
    im = original("expbar.png"); px = im.load()   # a solid track where the dots were
    for x in range(im.width):
        for y in (3, 4):
            px[x, y] = 11 if px[x, y] == 11 else 4
    im.save(G + "expbar.png")
    im = original("healthbox_singles_player.png"); px = im.load()   # the three-pixel "EXP" label was a smear: the bar is enough
    for y in (34, 35, 36):
        for x in range(18, 29):
            px[x, y] = 6
    im.save(G + "healthbox_singles_player.png")
    text_palette("textbox_0.pal", TEXTBOX)
    text_palette("text.pal", WINDOWS)
    panels()


if __name__ == "__main__":
    main()
