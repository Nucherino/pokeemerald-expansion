#!/usr/bin/env python3
"""The MIRAGE BADGE (the fifth Gym, Brandon's): three designs to pick from. Pictures only; nothing under app/ is written.

Every pixel of the three Badges is drawn here, in the text grids below. The card around them is put together from the
repository's own files by ../trainer-card/cardlib.py.

Writes, beside this script: badge-a.png, badge-b.png, badge-c.png (16x16, the Badges' own palette, no new colour),
sheet.png and in-card.png.

Run from the repository's root:  python3 -B agents/work/ideas-1/mirage-badge/make_mirage_badge.py   (needs Pillow)"""
import os
import sys

from PIL import Image

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "trainer-card"))
from cardlib import APP, FONTS, CHARMAP, Card, check, text_width  # noqa: E402

# '.' see-through, '#' black (entry 15), 'W' 248 (1), 'l' 208 (2), 'g' 176 (3), 'd' 120 (4). One light, top left.
DESIGNS = {
    "a": ("A. STEPPED PYRAMID", """
.......##.......
......#WW#......
.....#WWgg#.....
....##Wlgg##....
....#WWllgg#....
....#Wlllgg#....
..###Wlllgg###..
..#WWWllggggg#..
..#Wllllllggg#..
###Wllllllggg###
#WWWlll##llgggg#
#Wlllll##lggggd#
#Wlllll##lggggd#
#llllll##gggddd#
################
................
"""),
    "b": ("B. THE FOSSIL CLAW", """
.........#####..
.......##WWll##.
.....##WWlllWlg#
....#WWllllWllg#
...#WWllllWdlgg#
..#WWllllWddggg#
..#Wlllldd#####.
.#WWlllld#......
.#Wllllg#.......
.#Wlllg#........
.#Wllg#.........
.#Wlgg#.........
..#lg#..........
..#gg#..........
...#g#..........
....#...........
"""),
    "c": ("C. THE SAND HAS RUN", """
.##############.
.#WWllllllllgg#.
.#llllllllgggg#.
.##############.
..#WWlllllllg#..
..#Wllllllllg#..
...##llllgg##...
.....#llgg#.....
......#dd#......
.....#lddl#.....
...##lddddl##...
..#lddddddddl#..
..#dddddddddd#..
.##############.
.#WWllllllllgg#.
.##############.
"""),
}

INDEX = {".": 0, "W": 1, "l": 2, "g": 3, "d": 4, "#": 15}

badges = Image.open(os.path.join(APP, "graphics/trainer_card/badges.png"))
PALETTE = badges.getpalette()[:48]


def draw(grid):
    rows = grid.split()
    assert len(rows) == 16 and all(len(r) == 16 for r in rows), "a Badge is 16x16"
    image = Image.new("P", (16, 16), 0)
    image.putpalette(PALETTE)
    for y, row in enumerate(rows):
        for x, c in enumerate(row):
            image.putpixel((x, y), INDEX[c])
    return image


def open_outline(image):
    """Fill pixels that touch the see-through entry: the eight Hoenn Badges have none (checked below)."""
    at = lambda x, y: image.getpixel((x, y)) if 0 <= x < image.width and 0 <= y < image.height else 0
    return [(x, y) for y in range(image.height) for x in range(image.width) if at(x, y) not in (0, 15)
            and 0 in (at(x - 1, y), at(x + 1, y), at(x, y - 1), at(x, y + 1))]


# ---- the card ----

NINE = ".####. ##..## ##..## .##### ....## .####."  # stand-in: the count's sheet stops at 8


def words(image, text, x, y, color=(40, 40, 48), scale=4, font="normal"):
    """A line in the game's own letters, `scale` times, on an RGB picture."""
    sheet, widths = FONTS[font]
    for c in text:
        code = CHARMAP[c]
        for j in range(16):
            for i in range(widths[code]):
                if sheet.getpixel((16 * (code % 16) + i, 16 * (code // 16) + j)) == 1:
                    image.paste(color, (x + scale * i, y + scale * j, x + scale * (i + 1), y + scale * (j + 1)))
        x += scale * widths[code]
    return x


def new_card():
    return Card("FIRE")


def band(width):
    """A strip of the card's Badge band, 24 rows high and `width` wide, with the card's own stripes, cut out of the card."""
    card = new_card()
    tilemap = list(card.front)
    for row in range(13, 19):
        for col in range(2, 28):
            tilemap[30 * row + col] = 0x0004
    card.tilemap(card.bg)
    card.tilemap(tilemap)
    strip = card.image().crop((16, 112, 216, 136))
    out = Image.new("RGB", (width, 24))
    for x in range(0, width, 200):
        out.paste(strip, (x, 0))
    return out


def slot(out, image, x):
    """A Badge in its white frame with its left edge `x` pixels along the band `out` (all in the game's pixels)."""
    card = new_card()
    for entry, col, row in ((0x415, 0, 0), (0x015, 1, 0), (0xC15, 0, 1), (0x815, 1, 1)):
        card.tile(entry, col, row, who=("frame",))
    frame = card.image()
    for j in range(16):
        for i in range(16):
            if card.owner[j][i] is not None:
                out.putpixel((x + i, 4 + j), frame.getpixel((i, j)))
    for j in range(16):
        for i in range(16):
            v = image.getpixel((i, j))
            if v:
                out.putpixel((x + i, 4 + j), tuple((c << 3) | (c >> 2) for c in card.pal[3 * 16 + v]))


def sheet(designs):
    scale, head = 8, 72
    out = Image.new("RGB", (192 * scale, 2 * (head + 24 * scale)), (255, 255, 255))
    rows = (("Hoenn's eight Badges", None),
            ("The MIRAGE BADGE, three ideas, in the same silver", designs))
    for n, (title, arts) in enumerate(rows):
        top = n * (head + 24 * scale)
        words(out, title, 8, top + 4)
        strip = band(192)
        if arts is None:
            for i in range(8):
                slot(strip, badges.crop((16 * i, 0, 16 * i + 16, 16)), 4 + 24 * i)
        else:
            for i, art in enumerate(arts.values()):
                slot(strip, art, 28 + 64 * i)
        out.paste(strip.resize((192 * scale, 24 * scale), Image.NEAREST), (0, top + head))
        for i, key in enumerate(arts or {}):
            words(out, key.upper(), (10 + 64 * i) * scale, top + head + 8 * scale)
    return out


def card_with(art):
    """The front with nine Badges won. The eight stand one tile further left than today, so the ninth fits."""
    card = new_card()
    tilemap = list(card.front)
    for row in (15, 16):
        for col in range(2, 28):
            tilemap[30 * row + col] = 0x0004
    for i in range(9):
        col = 2 + 3 * i
        tilemap[30 * 15 + col], tilemap[30 * 15 + col + 1] = 0x415, 0x015
        tilemap[30 * 16 + col], tilemap[30 * 16 + col + 1] = 0xC15, 0x815  # the corner without the faint number
    card.tilemap(card.bg)
    card.tilemap(tilemap)
    sheet9 = Image.new("P", (144, 16), 0)
    sheet9.paste(badges, (0, 0))
    sheet9.paste(art, (128, 0))
    for i in range(9):
        card.blit(sheet9, (16 * i, 0, 16, 16), 16 + 24 * i, 120, 3, ("badge", i))
    # The count, "9/9", from the count's own glyphs (badge_slots.png) and a stand-in 9.
    card.load(16 * 5 + 1, [card.pal[6]])
    for place, glyph in enumerate((None, 9, None)):
        x0 = 72 + 7 * place
        for j in range(6):
            for i in range(7):
                on = NINE.split()[j][i:i + 1] == "#" if glyph is None else \
                    card.slots.getpixel((8 * (glyph % 3) + i, 128 + 8 * (glyph // 3) + j)) != 0
                if on:
                    card.put(x0 + i, 114 + j, 16 * 5 + 1, ("count",))
    pic = Image.open(os.path.join(APP, "graphics/trainers/front_pics/brendan.png"))
    card.blit(pic, (0, 0, 64, 64), 153, 40, 8, ("picture",))
    card.text("normal", "IDNo.01234", 128 + (96 - text_width("normal", "IDNo.01234")) // 2, 17)
    x = card.text("normal", "NAME: ", 24, 41)
    card.text("normal", "BRENDAN", x, 41)
    for i, (word, value) in enumerate((("MONEY", "¥48250"), ("POKéDEX", "57/386"), ("TIME", "31:07"))):
        card.text("normal", word, 24, 65 + 16 * i)
        card.text_right("normal", value, 136, 65 + 16 * i)
    card.text_right("small", "Fire Master", 216, 108)
    assert not card.clashes, card.clashes
    check(card, "card")
    return card


def in_card(designs):
    head = 48
    out = Image.new("RGB", (720, 3 * (head + 480) + head + 160), (255, 255, 255))
    for n, (key, art) in enumerate(designs.items()):
        top = n * (head + 480)
        words(out, DESIGNS[key][0], 8, top, scale=3)
        out.paste(card_with(art).image(3), (0, top + head))
    top = 3 * (head + 480)
    words(out, "Real size: A, B, C", 8, top, scale=3)
    for n, art in enumerate(designs.values()):
        out.paste(card_with(art).image(1), (240 * n, top + head))
    return out


def main():
    for i in range(8):
        assert not open_outline(badges.crop((16 * i, 0, 16 * i + 16, 16))), i
    designs = {}
    for key, (title, grid) in DESIGNS.items():
        designs[key], name = draw(grid), f"badge-{key}"
        assert not open_outline(designs[key]), (name, open_outline(designs[key]))
        designs[key].save(os.path.join(HERE, name + ".png"), transparency=0)
        used = sorted({designs[key].getpixel((x, y)) for y in range(16) for x in range(16)})
        print(name, designs[key].size, "entries used:", used)
        assert set(used) <= {0, 1, 2, 3, 4, 15}, "only entries the eight use"
    sheet(designs).save(os.path.join(HERE, "sheet.png"))
    in_card(designs).save(os.path.join(HERE, "in-card.png"))


if __name__ == "__main__":
    main()
