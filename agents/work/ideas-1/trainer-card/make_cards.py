#!/usr/bin/env python3
"""CAMP-6, the owner's decision D: three ways to show fourteen Badges and six seal marks on the Trainer Card.
Pictures only; nothing under app/ is written. Every picture is built from the repository's own card graphics
(cardlib.py says which files) and the lettering of app/dev_scripts/monotype_card_gfx.py and monotype_type_chips.py.

  A  two rows of seven, in road order
  B  Hoenn's eight, then the six reopened Gyms with the seal marks beside them
  C  two pages: the front as today, the reopened Gyms and the seal marks on a page of their own

Stand-ins, drawn here and nowhere else: the grey discs with a number (the six new Badges), the seal marks, the figure 9
of the count, and the words REOPENED GYMS, SEALS and SEAL MARKS.

Run from the repository's root:  uv run --with pillow python3 -B agents/work/ideas-1/trainer-card/make_cards.py"""
import os
import struct
import sys

from PIL import Image

sys.dont_write_bytecode = True  # importing the two dev scripts must leave nothing in app/dev_scripts
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cardlib import APP, Card, check, shade, text_width, type_color  # noqa: E402

_cwd = os.getcwd()
sys.path.insert(0, os.path.join(APP, "dev_scripts"))
import monotype_card_gfx as label_gfx    # noqa: E402  (its import only changes the folder; main() is not called)
import monotype_type_chips as chip_gfx   # noqa: E402
os.chdir(_cwd)

PLAYER_TYPE = "FIRE"
NAME = "BRENDAN"

# The road at fourteen (agents/work/ideas-1/story-for-the-owner.md, "The road"): leader, type, the chip's letters, the
# Badge's picture in badges.png (None: no art yet), the seal mark this Gym gives.
ROAD = [
    ("ROXANNE", "ROCK", "ROC", 0, None), ("BRAWLY", "FIGHTING", "FIG", 1, None), ("WATTSON", "ELECTRIC", "ELE", 2, None),
    ("FLANNERY", "FIRE", "FIR", 3, None), ("BRANDON", "GROUND", "GRO", None, 1), ("NORMAN", "NORMAL", "NOR", 4, None),
    ("KOGA", "POISON", "POI", None, 2), ("WINONA", "FLYING", "FLY", 5, None), ("SORREL", "GRASS", "GRA", None, 3),
    ("LUMI", "FAIRY", "FAI", None, 4), ("TATE&LIZA", "PSYCHIC", "PSY", 6, 5), ("MOTE", "BUG", "BUG", None, None),
    ("JUAN", "WATER", "WAT", 7, 6), ("STEVEN", "STEEL", "STE", None, None),
]
HOENN = [i for i, gym in enumerate(ROAD) if gym[3] is not None]
NEW = [i for i, gym in enumerate(ROAD) if gym[3] is None]
SEAL_PLACES = ["DESERT RUINS", "ISLAND CAVE", "ANCIENT TOMB", None, None, "CAVE OF ORIGIN"]  # as far as the story names them

# The states. places: the Gyms the game has; won: the Badges held; seals: (places, held).
STATES = {
    "9": dict(places=HOENN + [4], won=HOENN + [4], seals=(1, 1)),           # part 1: nine Gyms, all beaten
    "14": dict(places=list(range(14)), won=list(range(14)), seals=(6, 6)),  # the end
    "partly": dict(places=list(range(14)), won=[0, 1, 2, 3, 4, 5], seals=(6, 1)),  # the whole road, six Badges in
    "part1-14places": dict(places=list(range(14)), won=HOENN + [4], seals=(6, 1)),  # the side question's other answer
}

NINE = ".####. ##..## ##..## .##### ....## .####."  # stand-in: the count's sheet stops at 8
DIGITS = label_gfx.DIGITS[:9] + [NINE]
SLASH = label_gfx.DIGITS[9]
SMALL_DIGITS = ["### #.# #.# #.# ###", ".#. ##. .#. .#. ###", "### ..# ### #.. ###", "### ..# ### ..# ###", "#.# #.# ### ..# ..#",
                "### #.. ### ..# ###", "### #.. ### #.# ###", "### ..# ..# ..# ..#", "### #.# ### #.# ###", "### #.# ### ..# ###"]
# Stand-in for a seal mark: a round seal with two ribbon ends. # its edge, o its colour, + its white heart.
SEAL = ["..###..", ".#ooo#.", "#oo+oo#", "#o+++o#", "#oo+oo#", ".#ooo#.", "..###..", ".##.##.", ".#...#."]
SEAL_BIG = ["...#####...", "..#ooooo#..", ".#ooooooo#.", "#oooo+oooo#", "#ooo+++ooo#", "#oo+++++oo#", "#ooo+++ooo#",
            "#oooo+oooo#", ".#ooooooo#.", "..#ooooo#..", "...#####...", "..###.###..", "..##...##.."]


class Inks:
    """One window's 16 colours, as monotype/trainer_card.c fills them: white, a colour a Gym, the label's ink."""

    def __init__(self, card, pal):
        self.card, self.pal, self.used = card, pal, 1  # entry 0 is see-through
        self.white = self.add((31, 31, 31))
        self.label = self.add(card.pal[6])            # as the word BADGES
        self.held = self.add(card.pal[12])            # a seal mark: the player's type colour (its outline alone: not held)

    def add(self, color):
        assert self.used < 16, "a window has 15 inks"
        self.card.load(16 * self.pal + self.used, [color])
        self.used += 1
        return 16 * self.pal + self.used - 1

    def chip(self, gym_type):  # ChipColor: seven parts of the type's colour, three of the band's
        band = self.card.pal[11]
        return self.add(tuple((7 * c + 3 * b + 5) // 10 for c, b in zip(type_color(gym_type), band)))


def dots(card, rows, x, y, entry, who=None):
    for j, row in enumerate(rows.split()):
        for i, dot in enumerate(row):
            if dot == "#":
                card.put(x + i, y + j, entry, who)
    return x + len(rows.split()[0])


def chip(card, inks, gym, x, y, height=16, top=None):
    """badge_slots.png's chip, 18x16 with three letters; `y` is its place's top. Between two rows it is 14 high, one
    pixel in at the top and at the bottom, so that the word BADGES has two pixels of band above and below it. On
    option C's page it is 14 high from the top (`top` 0), which leaves the ruled line under it to be seen."""
    word, color = ROAD[gym][2], inks.chip(ROAD[gym][1])
    top = (16 - height) // 2 if top is None else top
    for j in range(top, top + height):
        for i in range(18):
            if (i, j) not in ((0, top), (17, top), (0, top + height - 1), (17, top + height - 1)):
                card.put(x + i, y + j, color, ("chip", gym))
    letters = [chip_gfx.FONT[c] for c in word]
    lx = x + (19 - sum(len(rows.split()[0]) + 1 for rows in letters)) // 2
    for rows in letters:
        lx = dots(card, rows, lx, y + top + (height - 4) // 2, inks.white) + 1


def small_word(card, word, x, y, entry, who):
    for c in word:
        x = dots(card, chip_gfx.FONT[c], x, y, entry, who) + 1
    return x - 1


def count(card, inks, won, places, x, y):
    for c in f"{won}/{places}":
        dots(card, SLASH if c == "/" else DIGITS[int(c)], x, y, inks.label, ("count",))
        x += 7
    return x - 1


def disc(card, number, x, y):
    """Stand-in for a Badge without art: a plain grey disc with the Gym's number on the road. The Badges' palette."""
    for j in range(16):
        for i in range(16):
            d = ((i - 7.5) ** 2 + (j - 7.5) ** 2) ** 0.5
            if d <= 7.2:
                card.put(x + i, y + j, 3 * 16 + (4 if d > 6.1 else 2), ("badge", number))
    text = str(number)
    tx = x + (17 - 4 * len(text)) // 2
    for c in text:
        tx = dots(card, SMALL_DIGITS[int(c)], tx, y + 5, 3 * 16 + 15) + 1


def badge(card, gym, col, row):
    assert isinstance(col, int) and isinstance(row, int), "Badges are tiles: they stand on the 8-pixel grid"
    art = ROAD[gym][3]
    if art is None:
        disc(card, gym + 1, 8 * col, 8 * row)
    else:
        card.blit(card.badges, (16 * art, 0, 16, 16), 8 * col, 8 * row, 3, ("badge", gym + 1))


def seals(card, inks, shape, x, y, pitch, places, held, per_row=6, line=0):
    """`places` marks from (x, y), `per_row` in a row; a mark not yet held is its edge alone, in the type's colour."""
    for k in range(places):
        left, top = x + pitch * (k % per_row), y + line * (k // per_row)
        for j, row in enumerate(shape):
            for i, dot in enumerate(row):
                if k < held and dot != ".":
                    card.put(left + i, top + j, {"#": inks.label, "o": inks.held, "+": inks.white}[dot], ("seal", k))
                elif dot == "#":
                    card.put(left + i, top + j, inks.held, ("seal", k))


FRAME = (0x415, 0x015, 0xC15, 0x815)  # the slot's frame; its fourth corner without the faint number (0x16 and on)


def frame(tilemap, col, row):
    """A won Badge's frame. Today's fourth corner holds a faint 1 to 8; with new Gyms on the road those numbers are
    wrong, so every option uses the corner without one (the same tile turned over: no tile is redrawn)."""
    tilemap[30 * row + col], tilemap[30 * row + col + 1] = FRAME[0], FRAME[1]
    tilemap[30 * (row + 1) + col], tilemap[30 * (row + 1) + col + 1] = FRAME[2], FRAME[3]


def label_sheet(card, top, left=1):
    """tiles.png with the word BADGES `top` pixels down and `left` pixels in, in its six tiles, as monotype_card_gfx.py
    draws it (there: 2 and 1)."""
    sheet = card.tiles.copy()
    for y in range(8):
        for x in range(label_gfx.X, label_gfx.X + label_gfx.WIDTH):
            sheet.putpixel((x, y), label_gfx.BAND)
    for i, letter in enumerate("BADGES"):
        for y, line in enumerate(label_gfx.FONT[letter].split()):
            for x, dot in enumerate(line):
                if dot == "#":
                    sheet.putpixel((label_gfx.X + left + 7 * i + x, top + y), label_gfx.LETTER)
    return sheet


def front_text(card, up, title_under_name, aura):
    """The front's lines where trainer_card.c prints them; `up` pixels higher on the taller card."""
    pic = Image.open(os.path.join(APP, "graphics/trainers/front_pics/brendan.png"))
    card.blit(pic, (0, 0, 64, 64), 153, 40 - up, 8, ("picture",))
    idno = "IDNo.01234"
    card.text("normal", idno, 128 + (96 - text_width("normal", idno)) // 2, 17)
    x = card.text("normal", "NAME: ", 24, 41 - up)
    card.text("normal", NAME, x, 41 - up)
    for i, (word, value) in enumerate((("MONEY", "¥48250"), ("POKéDEX", "57/386"), ("TIME", "31:07"))):
        card.text("normal", word, 24, 65 + 16 * i - up)
        card.text_right("normal", value, 136, 65 + 16 * i - up)
    if title_under_name:  # in the place of the thin line under the name; the longest, "Electric Master", ends at x=97,
        card.text("small", aura, 24, 51 - up)  # and the card's stars begin at x=120 in the same row
    else:
        card.text_right("small", aura, 216, 108)  # today's place


def aura_title(won):
    return "Fire " + ("Master" if won >= 6 else "Expert" if won >= 3 else "Rookie")  # aura.c counts so today


def tall_front(option, state):
    """Options A and B. The card is one tile row taller (it ends 6 pixels above the screen's lower edge, as it begins 6
    below the upper one), and the empty row under the header is gone: the Badge band grows from 3 rows to 5."""
    card = Card(PLAYER_TYPE)
    places, won = sorted(state["places"]), state["won"]  # in road order
    old = card.front
    band = [0x0002, 0x0014] + [0x0004] * 26 + [0x0414, 0x0402]
    rows = [old[30 * r:30 * r + 30] for r in (0, 1, 2, 3, 5, 6, 7, 8, 9, 10, 11, 12, 13)] + [list(band) for _ in range(5)] \
        + [old[30 * r:30 * r + 30] for r in (17, 18)]
    tilemap = [entry for row in rows for entry in row]
    for col in range(3, 15):  # the thin line under the name: the title stands there now
        tilemap[30 * 6 + col] = 0x0001
    if option == "a":  # the rows begin at the band's left, under the word's first letter; the marks stand at their right
        spots = [(3 + 3 * (k % 7), 13 if k < 7 else 16) for k in range(len(places))]
        label_left = 0
    else:  # the reopened Gyms under Hoenn's third to eighth; the marks at the row's left, under the word
        hoenn = [g for g in places if g in HOENN]
        new = [g for g in places if g in NEW]
        spots = [(4 + 3 * hoenn.index(g), 13) if g in hoenn else (10 + 3 * new.index(g), 16) for g in places]
        label_left = 1
    label_col = 3
    for i in range(6):
        tilemap[30 * 15 + label_col + i] = 0x0006 + i
    for gym, (col, row) in zip(places, spots):
        if gym in won:
            frame(tilemap, col, row)
    card.tilemap(card.bg)
    card.tilemap(tilemap, label_sheet(card, 1, label_left))  # the word one pixel higher: it stands between two rows now
    windows = {13: Inks(card, 5), 16: Inks(card, 6)}  # a window and sixteen colours a row
    for gym, (col, row) in zip(places, spots):
        if gym in won:
            badge(card, gym, col, row)
        else:
            chip(card, windows[row], gym, 8 * col - 1, 8 * row, 14)
    strip = windows[13]
    count(card, strip, len(won), len(places), 8 * label_col + 47 + label_left, 121)
    have, held = state["seals"]
    if option == "a":  # a block of its own at the right of both rows: the word, then two rows of three
        small_word(card, "SEALS", 192, 110, strip.label, ("word", "SEALS"))
        seals(card, strip, SEAL, 191, 118, 9, have, held, per_row=3, line=11)
    else:
        inks = windows[16]
        small_word(card, "SEALS", 25, 129, inks.label, ("word", "SEALS"))
        seals(card, inks, SEAL, 25, 135, 8, have, held)
    front_text(card, 8, True, aura_title(len(won)))
    return card, windows


def todays_front(state, as_today=False):
    """Option C's front: today's card. The eight places are Hoenn's; the count is of all the Badges."""
    card = Card(PLAYER_TYPE)
    places, won = state["places"], state["won"]
    tilemap = list(card.front)
    for i, gym in enumerate(HOENN):
        if gym in won:
            if not as_today:
                frame(tilemap, 4 + 3 * i, 15)
        else:  # ClearMonotypeBadgeSlots
            for row in (15, 16):
                tilemap[30 * row + 4 + 3 * i] = tilemap[30 * row + 5 + 3 * i] = tilemap[30 * row + 3 + 3 * i]
    card.tilemap(card.bg)
    card.tilemap(tilemap)
    inks = Inks(card, 5)
    for i, gym in enumerate(HOENN):
        if gym in won:
            badge(card, gym, 4 + 3 * i, 15)
        else:
            chip(card, inks, gym, 31 + 24 * i, 121)
    count(card, inks, len(won), len(places), 72, 114)
    front_text(card, 0, False, aura_title(len(won)))
    return card, {15: inks}


def reopened_page(state):
    """Option C's new page, on the back's own frame (back.bin): six lines, so three for the Gyms and two for the marks."""
    card = Card(PLAYER_TYPE)
    places, won = state["places"], state["won"]
    back = list(struct.unpack("<600H", open(os.path.join(APP, "graphics/trainer_card/back.bin"), "rb").read()))
    card.tilemap(card.bg)
    card.tilemap(back)
    inks = Inks(card, 5)
    new = [g for g in places if g in NEW]
    card.text_right("normal", "REOPENED GYMS", 224, 17)
    for k, gym in enumerate(new):
        col, row = 4 + 13 * (k % 2), 5 + 2 * (k // 2)
        if gym in won:
            badge(card, gym, col, row)
            card.text("normal", ROAD[gym][0], 8 * col + 20, 8 * row + 1)
        else:
            chip(card, inks, gym, 8 * col - 1, 8 * row, 14, 0)
    have, held = state["seals"]
    card.text("normal", "SEAL MARKS", 32, 8 * 13 + 1)
    card.text_right("normal", f"{held}/{have}", 224, 8 * 13 + 1)
    seals(card, inks, SEAL_BIG, 34, 8 * 15 + 1, 32, have, held)
    return card, {5: inks}


def verify(card, windows, name):
    colors = check(card, name)
    assert not card.clashes, (name, sorted(card.clashes, key=str)[:6])
    return f"{name}: {colors} colours, all of the loaded palettes; inks a window: " \
        + ", ".join(str(w.used - 1) for w in windows.values()) + " of 15; nothing drawn over a Badge, a chip or a word"


def stack(cards, scale=1):
    out = Image.new("RGB", (240 * scale, 160 * scale * len(cards)))
    for i, card in enumerate(cards):
        out.paste(card.image(scale), (0, 160 * scale * i))
    return out


def caption(words, scale=1):
    """A white bar of 16 rows with a line in the game's own letters, to name a picture on the picture."""
    card = Card(PLAYER_TYPE)
    for y in range(16):
        for x in range(240):
            card.put(x, y, 15 * 16 + 1)
    card.text("normal", words, 4, 0)
    return card.image(scale).crop((0, 0, 240 * scale, 16 * scale))


def labelled(parts, scale=1):
    """[(words, card), ...], one under another, each under its caption."""
    out = Image.new("RGB", (240 * scale, 176 * scale * len(parts)))
    for i, (words, card) in enumerate(parts):
        out.paste(caption(words, scale), (0, 176 * scale * i))
        out.paste(card.image(scale), (0, (176 * i + 16) * scale))
    return out


def main():
    report = []

    def save(image_of, name):
        for scale, suffix in ((1, ""), (3, "-3x")):
            image_of(scale).save(os.path.join(HERE, f"{name}{suffix}.png"))

    for option in "ab":
        for key in ("9", "14", "partly"):
            card, windows = tall_front(option, STATES[key])
            report.append(verify(card, windows, f"{option}-{key}"))
            save(card.image, f"{option}-{key}")
    for key in ("9", "14", "partly"):
        front, w1 = todays_front(STATES[key])
        page, w2 = reopened_page(STATES[key])
        report.append(verify(front, w1, f"c-{key}-front"))
        report.append(verify(page, w2, f"c-{key}-page"))
        save(front.image, f"c-{key}-front")
        save(page.image, f"c-{key}-page")
        save(lambda scale: stack([front, page], scale), f"c-{key}")  # both pages, the front above
    # The side question, on option B: part 1 with nine places, and with fourteen of which five are empty.
    nine, w1 = tall_front("b", STATES["9"])
    fourteen, w2 = tall_front("b", STATES["part1-14places"])
    report.append(verify(fourteen, w2, "side-question (lower half)"))
    save(lambda scale: labelled([("Top: nine places.", nine), ("Bottom: fourteen places, five empty.", fourteen)], scale),
         "b-side-question")  # make_roomy.py draws side-question.png, on the owner's later pick
    # Today's card, to compare with.
    today, w = todays_front(dict(places=HOENN, won=HOENN, seals=(0, 0)), as_today=True)
    report.append(verify(today, w, "today"))
    save(today.image, "today")
    print("\n".join(report))


if __name__ == "__main__":
    main()
