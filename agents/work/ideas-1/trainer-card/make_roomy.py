#!/usr/bin/env python3
"""CAMP-6, after the owner's word "B, but it is too cramped": three roomier drawings of option B.
Pictures only; nothing under app/ is written. The arrangement is B's in all three: Hoenn's eight keep their row, the
six reopened Gyms stand in a second row, the seal marks are with them, and no Badge ever moves.

  b1  the card grows to the screen's full height (its page margin above and below goes into the card)
  b2  the words BADGES and SEALS and the count are dropped
  b3  the upper half gives a row: the title moves into the header, the ID number to the back of the card

  b3a  the owner's pick, b3, with the word SEALS over the marks; the marks end beside the first new Badge

Each in the states 9 (part 1), partly (six of fourteen) and 14, and once with the longest values the fields allow.
Every thing drawn is measured against every other: 4 clear pixels at least between two that do not belong together.

Run from the repository's root:  uv run --with pillow python3 -B agents/work/ideas-1/trainer-card/make_roomy.py"""
import os
import sys

from PIL import Image

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from cardlib import APP, Card, check, room, text_width  # noqa: E402
import make_cards as mc  # noqa: E402
from make_cards import HOENN, NEW, ROAD, STATES, Inks, badge, chip, count, dots, frame, labelled, seals  # noqa: E402

LABEL_L = "##.... ##.... ##.... ##.... ##.... ######"  # stand-in: the label's lettering has no L
SEAL_8 = mc.SEAL[:8]  # the mark with one row of ribbon: 8 high, so that 4 pixels stay clear in a 16-pixel line
BAND = [0x0002, 0x0014] + [0x0004] * 26 + [0x0414, 0x0402]
EDGE = (160, 161, 162)  # b1's three new tiles, put after the sheet's last
LONG = dict(name="WWWWWWW", money="¥999999", dex="1025/1025", time="999:59", title="Electric Master", stars=4)
USUAL = dict(name="BRENDAN", money="¥48250", dex="57/386", time="31:07", title=None, stars=0)


def edge_sheet(card, top=1, left=1):
    """tiles.png with the word BADGES redrawn, and for b1 three new tiles: the card's outline and rim in one tile row
    in place of two (the outline, then four of the rim's six rows, then the band), its corner, and the piece left of it."""
    sheet = mc.label_sheet(card, top, left)
    wide = Image.new("P", (128, 88), 0)
    wide.putpalette(sheet.getpalette())
    wide.paste(sheet, (0, 0))

    def rows(tile):
        return [[sheet.getpixel((8 * (tile % 16) + x, 8 * (tile // 16) + y)) for x in range(8)] for y in range(8)]

    rim, corner, side, line, bend = rows(0x37), rows(0x36), rows(0x38), rows(0x0C), rows(0x39)
    new = [
        [[0] * 8, [0] * 8] + [side[y] for y in (0, 1, 2, 3, 6, 7)],   # left of the corner
        [bend[6], bend[7]] + [corner[y] for y in (0, 1, 2, 3, 6, 7)],  # the corner
        [line[0], line[1]] + [rim[y] for y in (0, 1, 2, 3, 6, 7)],     # the edge
    ]
    for tile, pixels in zip(EDGE, new):
        for y in range(8):
            for x in range(8):
                wide.putpixel((8 * (tile % 16) + x, 8 * (tile // 16) + y), pixels[y][x])
    return wide


def label_word(card, word, x, y, entry, who):
    for c in word:
        dots(card, LABEL_L if c == "L" else mc.label_gfx.FONT[c], x, y, entry, who)
        x += 7


CAPS_OFF = False  # a trial for b3a, b3b: the circle behind the trainer without its upper cap too (see README)


def roomy(variant, state, values=USUAL):
    """variant: b1, b2, b3, or the owner's pick drawn again with a word for the seal marks: b3a (the word over the
    marks) and b3b (under them)."""
    variant, sub = variant[:2], variant[2:]
    card = Card("ELECTRIC" if values is LONG else mc.PLAYER_TYPE)
    places, won = sorted(state["places"]), state["won"]
    old = card.front

    def row(r):
        return list(old[30 * r:30 * r + 30])

    if variant == "b1":  # the outline on the screen's first and last rows; header, nine rows of text, seven of band
        top = [EDGE[0], EDGE[1]] + [EDGE[2]] * 26 + [EDGE[1] | 0x400, EDGE[0] | 0x400]
        rows = [top, row(2), row(3)] + [row(r) for r in range(5, 14)] + [list(BAND) for _ in range(7)] \
            + [[entry | 0x800 for entry in top]]
        text_top, band_top, lines = 24, 12, "label eight seals six"
    elif variant == "b2":  # as the first B: one row taller, the empty row under the header gone; five rows of band
        rows = [row(r) for r in (0, 1, 2, 3)] + [row(r) for r in range(5, 14)] + [list(BAND) for _ in range(5)] \
            + [row(17), row(18)]
        text_top, band_top, lines = 31, 13, "eight air six"
    else:  # b3: as b2, and the row of the title goes too (left of the picture; the picture's circle keeps its rows)
        body = [row(a)[:19] + row(b)[19:] for a, b in zip((5, 6, 8, 9, 10, 11, 12, 13), range(5, 13))]
        if sub and CAPS_OFF:
            body[0] = body[0][:19] + [0x0001] * 9 + body[0][28:]
        rows = [row(r) for r in (0, 1, 2, 3)] + body + [list(BAND) for _ in range(6)] + [row(17), row(18)]
        text_top, band_top, lines = 32, 12, "label eight air six"
    tilemap = [entry for line in rows for entry in line]
    body_top = 3 if variant == "b1" else 4
    if variant != "b3":
        for col in range(3, 15):  # the thin line under the name: the title stands there
            tilemap[30 * (body_top + 2) + col] = 0x0001

    # The band's lines, from its top.
    at, where = band_top, {}
    for line in lines.split():
        where[line] = at
        at += 1 if line in ("label", "air") else 2
    hoenn = [g for g in places if g in HOENN]
    new = [g for g in places if g in NEW]
    six_col = 4 if variant == "b1" else 10  # b2, b3: the marks stand at the row's left, the Gyms under Hoenn's third on
    spots = {g: (4 + 3 * hoenn.index(g), where["eight"]) if g in hoenn else (six_col + 3 * new.index(g), where["six"])
             for g in places}
    label_top = 0 if sub else 1  # b3a, b3b: the word at the top of its line, 2 pixels over its row
    if "label" in where:
        for i in range(6):
            tilemap[30 * where["label"] + 3 + i] = 0x0006 + i
        card.claim(("label",), 25, 8 * where["label"] + label_top, 41, 6)
    for gym, (col, r) in spots.items():
        if gym in won:
            frame(tilemap, col, r)
            card.claim(("place", gym), 8 * col, 8 * r, 16, 16)
    card.tilemap(card.bg)
    card.tilemap(tilemap, edge_sheet(card, label_top))
    windows = {where["eight"]: Inks(card, 5), where["six"]: Inks(card, 6)}
    for gym, (col, r) in spots.items():
        if gym in won:
            badge(card, gym, col, r)
            card.things.pop(("badge", gym + 1), None)  # measured as its frame
        else:
            chip(card, windows[r], gym, 8 * col - 1, 8 * r, 14)
            card.things[("place", gym)] = card.things.pop(("chip", gym))
    have, held = state["seals"]
    if "label" in where:
        count(card, windows[where["eight"]], len(won), len(places), 72, 8 * where["label"] + label_top)
    if variant == "b1":  # a line of their own between the rows, with their word
        inks = windows[where["eight"]]
        y = 8 * where["seals"]
        label_word(card, "SEALS", 25, y + 5, inks.label, ("word", "SEALS"))
        seals(card, inks, SEAL_8, 64, y + 4, 12, have, held)
    elif sub:  # at the left of the second row, ending beside the first Badge; earned marks fill from the left
        inks, y = windows[where["six"]], 8 * where["six"] - 2  # word, 2 clear, marks: 16 high, 2 clear above the rim
        label_word(card, "SEALS", 37, y + (0 if sub == "a" else 10), inks.label, ("word", "SEALS"))
        seals(card, inks, SEAL_8, 64 - 8 * (have - 1), y + (8 if sub == "a" else 0), 8, have, held)
    else:  # at the left of the second row
        seals(card, windows[where["six"]], mc.SEAL, 24, 8 * where["six"] + 4, 8, have, held)

    # The upper half.
    pic = Image.open(os.path.join(APP, "graphics/trainers/front_pics/brendan.png"))
    pic_top = 8 * body_top
    card.blit(pic, (0, 0, 64, 64), 153, pic_top, 8, ("picture",))
    title = values["title"] or mc.aura_title(len(won))
    header_y = 9 if variant == "b1" else 17
    if variant == "b3":  # the title where the ID number was; the number goes to the card's back
        card.text("normal", title, 128 + (96 - text_width("normal", title)) // 2, header_y, who=("line", "header"))
    else:
        idno = "IDNo.01234"
        card.text("normal", idno, 128 + (96 - text_width("normal", idno)) // 2, header_y, who=("line", "header"))
    x = card.text("normal", "NAME: ", 24, text_top, who=("line", "name"))
    card.text("normal", values["name"], x, text_top, who=("line", "name"))
    stats_top = text_top + (16 if variant == "b3" else 24)
    if variant != "b3":
        card.text("small", title, 24, text_top + 11, who=("line", "name"))
    for i, (word, value) in enumerate((("MONEY", values["money"]), ("POKéDEX", values["dex"]), ("TIME", values["time"]))):
        y = stats_top + 16 * i - (1 if sub and word == "TIME" else 0)  # b3a, b3b: TIME one pixel up, for the word BADGES
        card.text("normal", word, 24, y, who=("line", word))
        card.text_right("normal", value, 136, y, who=("line", word))
    star_col, star_row = (15, body_top + 2) if variant == "b1" else (14, body_top + 1)  # b2, b3: after the name
    for i in range(values["stars"]):
        card.tile(0x4000 | 143, star_col + i, star_row, who=("star", i))
    return card, windows, where


def group(who):
    if who[0] == "place":
        return "Hoenn's row" if who[1] in HOENN else "the reopened row"
    if who[0] in ("label", "count"):
        return "BADGES"
    if who[0] in ("seal", "word"):
        return "the seal marks"
    if who[0] == "star":
        return "the stars"
    if who[0] == "line":
        return who[1]
    return who[0]


OLD, REOPENED, LIST = "Hoenn's row", "the reopened row", ("name", "MONEY", "POKéDEX", "TIME")
# Not held to the 4 pixels: the word and count over the row they count, and the lines of the one list at the left
# (their distance is the game's own line height; the title's is reported).
TOGETHER = {frozenset(("BADGES", OLD))} | {frozenset((a, b)) for a in LIST for b in LIST if a != b}


def measure(card, where, name):
    """The least room between any two things that do not belong together, and the gaps the owner asked about."""
    boxes = {}
    for who, box in card.things.items():
        g = boxes.setdefault(group(who), list(box))
        g[0], g[1], g[2], g[3] = min(g[0], box[0]), min(g[1], box[1]), max(g[2], box[2]), max(g[3], box[3])
    least, pair = 99, None
    names = sorted(boxes)
    for i, a in enumerate(names):
        for b in names[i + 1:]:
            if frozenset((a, b)) not in TOGETHER and room(boxes[a], boxes[b]) < least:
                least, pair = room(boxes[a], boxes[b]), (a, b)
    assert least >= 4, (name, least, pair)
    assert not card.clashes, (name, sorted(card.clashes, key=str)[:4])
    colors = check(card, name)

    def gap(a, b):
        return room(boxes[a], boxes[b]) if a in boxes and b in boxes else "-"

    under = min(room(boxes["TIME"], boxes[g]) for g in ("BADGES", OLD) if g in boxes)
    word = card.things.get(("word", "SEALS"))
    marks = [box for who, box in card.things.items() if who[0] == "seal"]
    if word and marks:
        name += f": SEALS to its marks {min(room(word, m) for m in marks)}"
    return f"{name}: least {least} ({pair[0]} / {pair[1]}); TIME to what is under it {under}; BADGES to its row " \
        f"{gap('BADGES', OLD)}; row to row {gap(OLD, REOPENED)}; marks to Hoenn's row {gap('the seal marks', OLD)}, to the " \
        f"reopened row {gap('the seal marks', REOPENED)}; name and title to MONEY {gap('name', 'MONEY')}; {colors} colours"


def main():
    report = []

    def save(image_of, name):
        for scale, suffix in ((1, ""), (3, "-3x")):
            image_of(scale).save(os.path.join(HERE, f"{name}{suffix}.png"))

    for variant in ("b1", "b2", "b3", "b3a"):  # b3b (the word under the marks) was drawn and dropped
        for key in ("9", "partly", "14"):
            card, windows, where = roomy(variant, STATES[key])
            report.append(measure(card, where, f"{variant}-{key}"))
            assert all(w.used <= 16 for w in windows.values())
            save(card.image, f"{variant}-{key}")
        card, windows, where = roomy(variant, STATES["14"], LONG)
        report.append(measure(card, where, f"{variant}-long"))
        save(card.image, f"{variant}-long")
    print("\n".join(report))
    return report


PICK = "b3a"  # the owner's: "Option B3 for the badges, but add text for the seals"


def side_question():
    nine, _, where = roomy(PICK, STATES["9"])
    fourteen, _, _ = roomy(PICK, STATES["part1-14places"])
    print(measure(fourteen, where, "side-question (lower half)"))
    for scale, suffix in ((1, ""), (3, "-3x")):
        labelled([("Top: nine places.", nine), ("Bottom: fourteen places, five empty.", fourteen)], scale) \
            .save(os.path.join(HERE, f"side-question{suffix}.png"))


if __name__ == "__main__":
    main()
    side_question()
