#!/usr/bin/env python3
"""Monotype: the Trainer Card's own pictures, all in graphics/trainer_card/.
- tiles.png: the BADGES label (user, Dec 24), redrawn whole (the original's S loses its lower right corner on the pale
  band), one pixel lower, clear of the TIME row above it. Read from the original in git at BASE, so this can be rerun.
  Behind the original's tiles the label once more, higher, for the card with two rows of Badges (UI-034).
- two_rows.bin, two_rows_back.bin, two_rows_link.bin: that card's front, its back and a friend's card, one tile row
  taller than front.bin, back.bin and front_link.bin, which they are put together from. More than eight Badges use them.
- badge_slots.png (src/monotype/trainer_card.c draws from it): three letters for each type's chip, the count's figures,
  the word SEALS, a seal mark held and not, and a plain disc with small figures for a Badge without a picture.
  The game sets the colours.
Run from the repo root: uv run --with pillow app/dev_scripts/monotype_card_gfx.py"""
import os; os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))  # paths are from app/
import io, struct, subprocess
from PIL import Image
from monotype_type_chips import FONT as CHIP_FONT, SHEETS as CHIP_TYPES  # the party's type chips: their tiny letters

BASE = "862dc88b99"
PATH = "graphics/trainer_card/tiles.png"
X, WIDTH, BAND, LETTER = 48, 48, 10, 6   # the label's tiles in the sheet, the band's index and the letters'
FONT = {"B": "#####. ##..## #####. ##..## ##..## #####.", "A": ".####. ##..## ##..## ###### ##..## ##..##",
        "D": "#####. ##..## ##..## ##..## ##..## #####.", "G": ".##### ##.... ##.### ##..## ##..## .#####",
        "E": "###### ##.... #####. ##.... ##.... ######", "S": ".##### ##.... .####. ....## ....## #####.",
        "L": "##.... ##.... ##.... ##.... ##.... ######"}
DIGITS = [".####. ##..## ##..## ##..## ##..## .####.", "..##.. .###.. ..##.. ..##.. ..##.. ######",
          ".####. ##..## ...##. ..##.. .##... ######", "#####. ....## .####. ....## ....## #####.",
          "..###. .####. ##.##. ##.##. ###### ...##.", "###### ##.... #####. ....## ....## #####.",
          ".####. ##.... #####. ##..## ##..## .####.", "###### ....## ...##. ..##.. .##... .##...",
          ".####. ##..## .####. ##..## ##..## .####.", ".####. ##..## ##..## .##### ....## .####.",
          "....## ....## ...##. ..##.. .##... ##...."]  # the last is "/"


SMALL_DIGITS = ["### #.# #.# #.# ###", ".#. ##. .#. .#. ###", "### ..# ### #.. ###", "### ..# ### ..# ###", "#.# #.# ### ..# ..#",
                "### #.. ### ..# ###", "### #.. ### #.# ###", "### ..# ..# ..# ..#", "### #.# ### #.# ###", "### #.# ### ..# ###"]
SEAL = "..###.. .#ooo#. #oo+oo# #o+++o# #oo+oo# .#ooo#. ..###.. .##.##."  # a round seal, two ribbon ends
WHITE, LABEL, ACCENT, DISC, DISC_EDGE, DISC_NUMBER = range(1, 7)  # the inks of src/monotype/trainer_card.c
TWO_ROW_LABEL = 160  # the first tile behind the original's


def put(sheet, rows, x, y, inks):
    for dy, row in enumerate(rows.split()):
        for dx, dot in enumerate(row):
            if dot in inks:
                sheet.putpixel((x + dx, y + dy), inks[dot])


def badge_slots():
    sheet = Image.new("P", (40, 160), 0)
    pal = [(120, 152, 128), (255, 255, 255), (40, 56, 64), (232, 112, 40), (208, 208, 208), (152, 152, 152), (16, 16, 16)]  # to look at
    sheet.putpalette([c for color in pal + [(0, 0, 0)] * (16 - len(pal)) for c in color])
    for first, types in zip((1, 11), CHIP_TYPES):  # left: a line a type, in the order of the TYPE_ constants
        for i, (word, _) in enumerate(types):
            letters = [CHIP_FONT[c] for c in word]
            x = (19 - sum(len(rows.split()[0]) + 1 for rows in letters)) // 2
            for rows in letters:
                put(sheet, rows, x, 8 * (first + i - 1), {"#": WHITE})
                x += len(rows.split()[0]) + 1
    for i, glyph in enumerate(DIGITS):  # right: 0 to 9 and "/"
        put(sheet, glyph, 24 + 8 * (i % 2), 8 * (i // 2), {"#": LABEL})
    put(sheet, SEAL, 24, 48, {"#": LABEL, "o": ACCENT, "+": WHITE})
    put(sheet, SEAL, 32, 48, {"#": ACCENT})
    for y in range(16):
        for x in range(16):
            away = ((x - 7.5) ** 2 + (y - 7.5) ** 2) ** 0.5
            if away <= 7.2:
                sheet.putpixel((24 + x, 56 + y), DISC_EDGE if away > 6.1 else DISC)
    for i, glyph in enumerate(SMALL_DIGITS):
        put(sheet, glyph, 24 + 4 * (i % 4), 72 + 8 * (i // 4), {"#": DISC_NUMBER})
    for i, letter in enumerate("SEALS"):
        put(sheet, FONT[letter], 7 * i, 152, {"#": LABEL})
    sheet.save("graphics/trainer_card/badge_slots.png", bits=4)


def tilemap(name):
    entries = struct.unpack("<600H", open(f"graphics/trainer_card/{name}.bin", "rb").read())
    return [list(entries[30 * r:30 * r + 30]) for r in range(20)]


def save_tilemap(name, rows):
    assert len(rows) == 20 and all(len(row) == 30 for row in rows)
    open(f"graphics/trainer_card/{name}.bin", "wb").write(struct.pack("<600H", *[entry for row in rows for entry in row]))


def two_rows():
    """The owner's drawing B3a (agents/work/ideas-1/trainer-card/): the empty row under the header and the line under the
    name go, the Badges' band has six rows, and the card ends one row lower. The game adds the won Badges' frames."""
    front = tilemap("front")
    band = front[14][:3] + [0x0004] * 25 + front[14][28:]
    label = front[14][:3] + [TWO_ROW_LABEL + i for i in range(6)] + band[9:]
    lines = [front[left][:19] + front[right][19:] for left, right in zip((5, 6, 8, 9, 10, 11, 12, 13), range(5, 13))]
    save_tilemap("two_rows", front[:4] + lines + [label] + [band] * 5 + front[17:19])
    back = tilemap("back")
    save_tilemap("two_rows_back", back[:17] + [back[15][:2] + [0x0001] * 26 + back[15][28:]] + back[17:19])
    link = tilemap("front_link")
    save_tilemap("two_rows_link", link[:17] + [link[16]] + link[17:19])


def draw_label(sheet, x, y, top):
    for dy in range(8):
        for dx in range(WIDTH):
            sheet.putpixel((x + dx, y + dy), BAND)
    for i, letter in enumerate("BADGES"):
        put(sheet, FONT[letter], x + 1 + 7 * i, y + top, {"#": LETTER})


def main():
    original = Image.open(io.BytesIO(subprocess.run(["git", "show", f"{BASE}:{PATH}"], capture_output=True, check=True).stdout))
    assert original.size == (128, 80)
    sheet = Image.new("P", (128, 88), 0)
    sheet.putpalette(original.getpalette())
    sheet.paste(original, (0, 0))
    draw_label(sheet, X, 0, 2)
    draw_label(sheet, 0, 80, 0)
    sheet.save(PATH)
    badge_slots()
    two_rows()


if __name__ == "__main__":
    main()
