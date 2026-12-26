#!/usr/bin/env python3
"""Monotype: the party menu's flat look: the cards of its two columns of three (docs/DESIGN.md, "Look"). Rebuilds
graphics/party_menu/bg.png from the original (read from git at BASE, so this can be rerun): the striped page
becomes one flat colour, the box colours of every state become white cards and tints, and nine tiles are added
for the cards that src/monotype/party_grid.c lays on BG1 (PARTY_CARD_TILE), and three colours of theirs.
Palette ids are row * 16 + index, as in the "Palette ids" lists of src/data/party_menu.h; ids 97, 103, 104,
116-118, 132-134 and 149 are replaced in the game by the player's type colour.
Run from the repo root: uv run --with pillow app/dev_scripts/monotype_party_gfx.py"""
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))  # paths are from app/
import io, subprocess
from PIL import Image, ImageDraw

BASE = "528c55fdcf"
PATH = "graphics/party_menu/bg.png"
PAGE, EDGE, INK, WHITE = (238, 240, 245), (178, 184, 198), (48, 56, 72), (255, 255, 255)
ACCENT, PALE, RED, ORANGE = (64, 128, 224), (212, 226, 250), (253, 234, 232), (255, 240, 216)
PAL = {0: PAGE}
for row in (1, 2):   # the page's stripes and the old Cancel button
    PAL.update({row * 16 + i: PAGE for i in (0, 1, 3, 4, 5, 15)})
for row in range(3, 9):   # the six slots' palettes start as rows 3-8: words, the empty part of the HP bar, the page
    PAL.update({row * 16 + 2: INK, row * 16 + 13: (88, 96, 112), row * 16 + 14: PAGE})
# index 1 edge, 4 card, 5 ring inside the edge, 6 the words' shadow, 7 and 8 the old art's outlines
STATES = {  # (edge, card, ring, shadow): ids of index 1, 4, 5, 6 (7 and 8 follow index 1)
    "usual": ((49, 52, 53, 54, 55, 56), (EDGE, WHITE, WHITE, (216, 220, 230))),
    "partner": ((65, 68, 69, 70, 71, 72), (EDGE, (236, 240, 248), (236, 240, 248), (212, 218, 232))),
    "fainted": ((81, 84, 85, 86, 87, 88), ((224, 160, 156), RED, RED, (244, 208, 204))),
    "chosen": ((97, 116, 117, 118, 103, 104), ((48, 96, 176), PALE, ACCENT, (184, 206, 244))),
    "chosen partner": ((97, 132, 133, 134, 103, 104), ((48, 96, 176), PALE, ACCENT, (184, 206, 244))),
    "chosen fainted": ((97, 148, 149, 150, 103, 104), ((48, 96, 176), RED, ACCENT, (244, 208, 204))),
    "to swap": ((161, 100, 101, 102, 167, 168), ((200, 110, 20), ORANGE, (240, 150, 40), (248, 220, 180))),
}
for ids, (edge, card, ring, shadow) in STATES.values():
    PAL.update(dict(zip(ids, (edge, card, ring, shadow, edge, edge))))
PAL.update({57: (72, 200, 104), 58: (136, 228, 156), 73: (232, 192, 48), 74: (248, 220, 112), 89: (232, 80, 72), 90: (248, 136, 120),   # HP bar
            59: (64, 128, 232), 60: (190, 214, 248), 75: (232, 88, 120), 76: (248, 200, 212),                                              # ♂ ♀
            164: (56, 152, 232), 165: EDGE, 166: (214, 216, 224)})   # EXP, the rest of its bar, the edge of a card without a Pokémon
# The empty box of a tag battle's screen, which keeps the base's layout: the two sides of its outline (indices 11 and 12
# of the slot's palette, loaded from these ids) are as pale as an empty card's edge, not the old art's yellow and olive.
PAL.update({27: PAL[166], 28: PAL[166]})
CARD_TILE = 62   # PARTY_CARD_TILE in include/monotype_party_grid.h


def main():
    old = Image.open(io.BytesIO(subprocess.run(["git", "show", f"{BASE}:{PATH}"], capture_output=True, check=True).stdout))
    pal = old.getpalette()
    pal += [0] * (768 - len(pal))
    for i, color in PAL.items():
        pal[i * 3:i * 3 + 3] = color
    sheet = Image.new("P", (64, 80), 0); sheet.paste(old, (0, 0)); sheet.putpalette(pal)
    # A card's cell is 15x6 tiles, the card a pixel smaller on each side: its corners, sides and middle are nine tiles.
    card = Image.new("P", (120, 48), 14); d = ImageDraw.Draw(card)
    d.rounded_rectangle((1, 1, 118, 46), 3, fill=5, outline=1)
    d.rounded_rectangle((3, 3, 116, 44), 2, fill=4)
    for i, (x, y) in enumerate((x, y) for y in (0, 8, 40) for x in (0, 8, 112)):
        n = CARD_TILE + i
        sheet.paste(card.crop((x, y, x + 8, y + 8)), (n % 8 * 8, n // 8 * 8))
    sheet.save(PATH)


if __name__ == "__main__":
    main()
