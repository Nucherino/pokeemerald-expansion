#!/usr/bin/env python3
"""Monotype: other looks for single Pokemon's battle pictures (tickets SPR-004 to SPR-012).

Each look is data below: a few colours of normal.pal, and where a recolour is not enough, a few pixel touches.

    python3 app/dev_scripts/monotype_sprite_looks.py --sheet OUT [species ...]   comparison sheets; overview.png of
                                                                                 all, or of the two or more named
    python3 app/dev_scripts/monotype_sprite_looks.py --apply SPECIES VARIANT     write one look into the game

The sheet draws what the game draws: the palette through monotype_rich_palettes.py (as the build does), 5 bits a
channel, and on the back the rim of src/monotype/rim.c, on the real tall grass background. The front has
no rim, as in the summary. No battle boxes, and no screen filter.

--apply writes normal.pal and the touched pictures (a female's own pictures take the same touches). shiny.pal is
only changed in the colour slots named in "shiny" (a copy of another shiny colour, or a colour), but the
touches show on shiny ones too, since the pictures are shared. Apply to a clean tree: the touches are written for today's pixels.

The owner's picks of Dec 26 are in the game (IN_GAME below): those eight are no longer drawn or applied, since
their looks were written for the pictures as they were before. The other 24 stay as they are in the game; their
looks stay here.

Alolan Dugtrio (SPR-012) waits for the owner's pick: `--apply dugtrio_alola A`, `B` or `C` writes it. Its sheet is
wider: the plain picture, two battlefields with the rim of each type that fields it, and the ordinary Dugtrio beside.

Needs Pillow. The build does not run this.
"""
import re
import struct
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import monotype_rich_palettes as rich  # noqa: E402

APP = rich.APP

# --- the looks --------------------------------------------------------------
# "palette": index -> new colour in normal.pal. "back"/"front": pixel touches, done in order:
#   ("poly", index, over, points)   fill a polygon        ("line", index, over, points)   a one pixel line
#   ("px", index, over, points)     single pixels         ("stamp", x, y, rows)           rows of hex indices, . keeps
# over: the hex indices that may be painted over ("*": any pixel of the Pokemon, "" also the empty ones).
# "shiny": the slots of shiny.pal that change too: the index whose shiny colour it takes, or a colour.


def stamps(rows, *places):
    return [("stamp", x, y, rows) for x, y in places]


# Dugtrio's soil: the colours of the rubble its own front picture stands on (6 7 8 light to dark, 9 the edge)
ROCK_BIG = ["..999..", ".96679.", "9667789", "9677889", ".99999."]
ROCK_MID = [".999.", "96779", "96788", ".999."]
ROCK_SMALL = [".99.", "9679", ".99."]
SOIL = (stamps(ROCK_MID, (13, 41), (25, 42), (42, 41)) + stamps(ROCK_BIG, (4, 42), (33, 42), (51, 42))
        + stamps(ROCK_BIG, (18, 43), (45, 43)) + stamps(ROCK_SMALL, (1, 45), (11, 44), (30, 44), (40, 44), (57, 45)))

DUG_LIGHT = [
    # a lit cap on each head
    ("poly", 12, "DE", [(11, 24), (14, 21), (17, 20), (22, 20), (23, 21), (18, 22), (15, 24), (13, 27), (11, 31), (10, 31), (10, 27)]),
    ("poly", 12, "DE", [(30, 21), (34, 19), (40, 19), (41, 20), (35, 20), (32, 22), (30, 24), (29, 23)]),
    ("poly", 12, "DE", [(36, 30), (39, 28), (46, 28), (48, 29), (42, 29), (39, 31), (37, 34), (36, 34)]),
    ("px", 6, "C", [(13, 23), (14, 23), (13, 24), (32, 20), (33, 20), (38, 29), (39, 29)]),
    # a wider light side, so the heads are round
    ("poly", 13, "E", [(15, 33), (17, 29), (19, 26), (19, 46), (16, 46), (15, 40)]),
    # dark seams between the heads
    ("line", 15, "DE", [(27, 23), (29, 27), (31, 30), (31, 33), (32, 37), (33, 41), (34, 45), (34, 46)]),
    ("line", 15, "DE", [(34, 28), (36, 27), (39, 25), (47, 25), (50, 27), (52, 28)]),
    ("poly", 13, "E", [(35, 36), (38, 36), (37, 40), (37, 46), (36, 46), (35, 42)]),
]
DUG_WARM = {12: (248, 200, 128), 13: (224, 152, 80), 14: (168, 104, 56), 15: (80, 40, 16)}
NOSE = ["555.", "2235", "3345", "3445", "555."]

# Alolan Dugtrio (SPR-012). Its colours: 2 gold, 11 (B) hair in shade, 6 white, 5 dark brown, 8 9 10 the nose, and the
# grey rubble of its front picture, 14 (E) light, 13 (D) dark, 12 (C) the edge. 15 (F) is a second copy of 3 which only
# the back picture uses, so looks B and C can make it the deep shade of the hair without a change to the front.
ALOLA_DEEP = {15: (144, 88, 16)}
ALOLA_NOSE = ["888.", "99A8", "9AA8", "AAA8", "888."]
RUBBLE_BIG = ["..CCC..", ".CEEDC.", "CEEEDDC", "CEEDDDC", ".CCCCC."]
RUBBLE_MID = [".CCC.", "CEEDC", "CEDDC", ".CCC."]
RUBBLE_SMALL = [".CC.", "CEDC", ".CC."]
RUBBLE = (stamps(RUBBLE_MID, (13, 41), (26, 42), (42, 41)) + stamps(RUBBLE_BIG, (4, 42), (34, 42), (52, 42))
          + stamps(RUBBLE_BIG, (18, 42), (45, 43)) + stamps(RUBBLE_SMALL, (0, 44), (11, 44), (31, 44), (41, 44), (59, 44))
          + [("line", 12, "12567BF", [(1, 46), (61, 46)]), ("line", 12, "B", [(14, 45), (17, 45)])])
ALOLA_LIGHT = [
    # the flat white bars become short glints that follow the round of each head
    ("line", 2, "6F", [(5, 24), (6, 25), (16, 25)]),
    ("line", 2, "F6", [(17, 25), (27, 22)]),
    ("px", 6, "2", [(8, 23), (9, 22), (10, 21), (11, 21), (8, 24), (9, 23)]),
    # the light runs down the hair in locks
    ("poly", 2, "BF", [(16, 24), (21, 21), (20, 24), (19, 29), (17, 34), (16, 30), (14, 37), (13, 34)]),
    ("line", 11, "2", [(8, 30), (7, 37)]),
    ("line", 11, "2", [(12, 28), (11, 37)]),
    # a stray thin line of light in the shade of the left head goes
    ("poly", 11, "2F", [(21, 23), (26, 21), (26, 24), (21, 25)]), ("line", 2, "B", [(17, 24), (20, 23)]),
    ("line", 11, "1", [(25, 40), (25, 44)]),
    # dark seams between the heads
    ("line", 5, "*", [(26, 20), (28, 23), (30, 27)]),
    ("line", 5, "*", [(31, 30), (32, 33), (32, 37), (34, 40), (36, 43), (37, 46)]),
    ("line", 5, "*", [(35, 26), (37, 24), (40, 23), (46, 22), (50, 23)]),
    ("line", 2, "1F", [(36, 27), (38, 25), (40, 24), (44, 23)]), ("px", 2, "1BF", [(47, 25), (48, 25), (47, 24)]),
    # the ragged hem of the light on the right head, and two locks in its shade
    ("poly", 2, "BF", [(36, 31), (40, 30), (38, 36)]),
    ("poly", 2, "BF", [(45, 28), (50, 29), (48, 35)]),
    ("poly", 2, "BF", [(54, 28), (57, 29), (56, 33)]),
]
# look B: slot 15 is now the deep shade, so its old soft edges turn gold first
WHOLE = [(0, 0), (63, 0), (63, 63), (0, 63)]
ALOLA_EDGE = [(12, 17), (21, 17), (33, 17), (41, 17), (10, 18), (23, 18), (29, 19), (45, 19), (47, 20), (53, 24), (55, 25), (4, 27), (59, 29), (1, 44), (0, 45)]
ALOLA_THIRD = [
    # one dark edge all round, in place of the rosy one with its soft corners
    ("px", 5, "F", ALOLA_EDGE), ("px", 5, "B", [(3, 36), (13, 17)]), ("line", 11, "1", [(25, 40), (25, 44)]), ("px", 2, "1BF", [(47, 25), (48, 25), (47, 24)]), ("px", 5, "*", [(37, 24), (38, 24), (36, 25), (37, 25)]),
    ("line", 2, "1F", [(36, 27), (38, 25), (40, 24), (44, 23)]),
    ("poly", 5, "17", WHOLE), ("poly", 2, "F", WHOLE), ("line", 11, "2", [(55, 34), (60, 34)]), ("line", 11, "2", [(55, 35), (60, 35)]),
    # the third head stands four pixels taller, with a lit cap and its own shade
    ("poly", 11, "*", [(29, 24), (29, 17), (31, 15), (34, 13), (43, 13), (46, 15), (48, 18), (49, 22), (40, 23), (36, 25), (34, 27), (31, 27)]),
    ("poly", 11, "", [(29, 21), (29, 17), (31, 15), (34, 13), (43, 13), (46, 15), (48, 18), (49, 22), (40, 23)]),
    ("poly", 2, "B", [(30, 22), (30, 17), (34, 14), (41, 14), (39, 16), (38, 20), (36, 18), (35, 22), (33, 19), (32, 23)]),
    ("poly", 15, "B", [(43, 14), (46, 16), (48, 21), (44, 21), (45, 18)]),
    ("poly", 15, "2B", [(31, 26), (32, 24), (36, 22), (40, 21), (44, 21), (40, 23), (36, 24), (33, 27)]),
    ("line", 5, "", [(29, 20), (29, 17), (31, 15), (34, 13), (43, 13), (46, 15), (48, 18), (49, 22)]),
    ("line", 5, "*", [(29, 20), (29, 17), (31, 15), (34, 13), (43, 13), (46, 15), (48, 18), (49, 22)]),
    ("px", 6, "2B", [(32, 17), (33, 16), (34, 16), (32, 18)]),
    ("poly", 15, "2B", [(29, 25), (32, 25), (33, 27), (30, 27)]),
] + stamps(ALOLA_NOSE, (47, 16)) + ALOLA_LIGHT + [
    # the shaded side of the two heads in front, in locks
    ("poly", 15, "B", [(26, 22), (28, 25), (31, 32), (32, 38), (36, 46), (29, 46), (29, 38), (27, 42), (27, 33), (25, 36), (26, 28)]),
    ("poly", 15, "B", [(60, 31), (60, 46), (52, 46), (54, 39), (55, 43), (57, 35), (58, 38)]),
    ("line", 15, "B", [(22, 29), (21, 36), (21, 42)]),
    ("line", 15, "B", [(43, 33), (42, 41)]),
    ("line", 15, "B", [(49, 36), (48, 42)]),
    # the seam between them, two pixels wide at the foot
    ("line", 5, "*", [(33, 34), (33, 37), (35, 40), (37, 43), (38, 46)]),
    # specks left where the old edge was
    ("px", 2, "5", [(39, 25)]), ("px", 5, "B", [(38, 24)]), ("px", 15, "2B", [(33, 27), (34, 27), (33, 28)]),
]
# look C: the same three heads drawn again as three manes, in the order the eye meets them from the back
MANE_REAR = [(24, 30), (24, 17), (26, 13), (29, 10), (33, 8), (40, 8), (44, 10), (47, 13), (49, 17), (50, 23), (50, 30)]
MANE_RIGHT = [(33, 46), (32, 34), (34, 29), (37, 25), (41, 22), (49, 22), (53, 24), (56, 27), (58, 31), (59, 36), (60, 40), (62, 43), (60, 46)]
MANE_LEFT = [(0, 46), (2, 43), (4, 39), (4, 26), (6, 22), (9, 19), (13, 16), (21, 16), (25, 18), (28, 21), (30, 25), (31, 30), (32, 35),
             (34, 41), (36, 46)]
ALOLA_MANES = [
    ("poly", 0, "*", WHOLE),
    # the third head
    ("poly", 11, "", MANE_REAR),
    ("poly", 2, "B", [(25, 24), (25, 17), (28, 12), (33, 9), (39, 9), (41, 12), (39, 18), (37, 14), (36, 21), (33, 15), (31, 24), (28, 17), (27, 25)]),
    ("poly", 15, "B", [(45, 11), (48, 16), (49, 23), (43, 23), (44, 19), (46, 21), (46, 14)]),
    ("poly", 15, "2B", [(31, 28), (30, 24), (34, 26), (37, 23), (41, 20), (49, 20), (49, 24), (40, 24), (36, 30)]),
    ("line", 6, "2", [(27, 17), (29, 14), (31, 12)]), ("line", 6, "2", [(28, 17), (30, 14)]), ("line", 6, "2", [(33, 11), (35, 11)]),
    ("line", 11, "2", [(35, 10), (33, 14), (32, 18)]), ("line", 15, "B", [(42, 13), (41, 19)]), ("line", 15, "B", [(39, 17), (38, 21)]),
    ("line", 5, "*", MANE_REAR),
    *stamps(ALOLA_NOSE, (48, 15)),
    # the right head
    ("poly", 11, "*", MANE_RIGHT), ("poly", 11, "", MANE_RIGHT),
    ("poly", 2, "B", [(34, 38), (34, 30), (38, 25), (42, 23), (48, 23), (50, 26), (48, 31), (46, 27), (45, 36), (42, 30), (40, 40), (38, 32), (36, 41)]),
    ("poly", 15, "B", [(54, 25), (57, 31), (58, 36), (60, 42), (59, 46), (47, 46), (48, 38), (50, 43), (51, 33), (53, 39), (54, 30)]),
    ("line", 6, "2", [(35, 31), (37, 28), (39, 26)]), ("line", 6, "2", [(36, 31), (38, 28)]), ("line", 6, "2", [(41, 25), (43, 25)]),
    ("line", 11, "2", [(43, 24), (41, 28), (40, 33)]), ("line", 15, "B", [(47, 32), (45, 38), (44, 45)]), ("line", 15, "B", [(51, 26), (51, 32)]),
    ("line", 5, "F", [(56, 33), (56, 38), (55, 45)]), ("line", 5, "F", [(53, 40), (51, 45)]),
    ("line", 5, "*", MANE_RIGHT),
    *stamps(ALOLA_NOSE, (58, 31), (30, 28)),
    # the left head, nearest
    ("poly", 11, "*", MANE_LEFT), ("poly", 11, "", MANE_LEFT),
    ("poly", 2, "B", [(5, 38), (5, 26), (8, 21), (14, 17), (20, 17), (23, 20), (22, 24), (20, 30), (18, 25), (17, 36), (15, 29), (13, 42), (11, 33), (9, 43), (7, 34)]),
    ("poly", 2, "B", [(1, 45), (4, 41), (5, 37), (6, 42), (4, 46)]),
    ("poly", 15, "B", [(27, 21), (30, 26), (31, 32), (33, 40), (35, 46), (20, 46), (21, 38), (23, 43), (24, 32), (26, 39), (26, 27)]),
    ("line", 6, "2", [(6, 27), (8, 23), (11, 20)]), ("line", 6, "2", [(7, 27), (9, 23), (11, 21)]), ("line", 6, "2", [(13, 19), (16, 18)]),
    ("line", 11, "2", [(16, 18), (13, 22), (11, 28), (11, 36)]), ("line", 11, "2", [(7, 29), (7, 38)]),
    ("line", 15, "B", [(22, 27), (20, 33), (18, 44)]), ("line", 15, "B", [(24, 21), (25, 28)]),
    ("line", 5, "F", [(28, 26), (29, 33), (31, 44)]), ("line", 5, "F", [(26, 38), (27, 45)]),
    ("line", 5, "*", MANE_LEFT),
]
RUBBLE_SLAB = ["...CCCC..", ".CCE6EDC.", "CEEEEDDDC", "CEEEDDDDC", "CEEDDDCC.", ".CCCCC..."]
RUBBLE_SHARD = ["..CC..", ".CEEC.", "CEEDC.", "CEEDDC", "CEDDDC", "CCCCCC"]
RUBBLE_BANK = (stamps(RUBBLE_SHARD, (26, 40), (47, 40)) + stamps(RUBBLE_MID, (17, 42), (38, 42), (59, 42))
               + stamps(RUBBLE_SLAB, (8, 41), (30, 42), (51, 41)) + stamps(RUBBLE_BIG, (14, 43), (21, 42), (41, 43))
               + stamps(RUBBLE_SMALL, (38, 44), (27, 44), (48, 44), (59, 44))
               + [("poly", 12, "25BF", [(6, 45), (62, 45), (62, 46), (6, 46)])]
               # the ends of the hair lie over the stones
               + [("poly", 2, "*", [(5, 37), (3, 42), (1, 45), (5, 45), (8, 42), (8, 37)]),
                  ("line", 11, "2", [(6, 39), (5, 43), (3, 45)]),
                  ("line", 5, "", [(4, 37), (3, 41), (0, 45), (1, 46), (6, 46), (9, 42), (9, 40)])])

# Beartic's ice: 7 dark, 8 mid, 9 light, 5 the glint
CREST = [
    # three shards swept back from the top of the head
    ("poly", 9, "", [(31, 7), (26, 2), (33, 4), (31, 0), (37, 3), (38, 0), (41, 3), (40, 6), (35, 5)]),
    ("line", 7, "", [(31, 8), (26, 2), (33, 4), (31, 0), (37, 3), (38, 0), (41, 4), (40, 6), (35, 6), (31, 8)]),
    ("line", 5, "9", [(29, 4), (32, 6)]),
    ("line", 5, "9", [(32, 2), (35, 4)]),
    ("line", 5, "9", [(38, 2), (39, 4)]),
]

# Noctowl: a feather tip, its dark lower edge with light above it
FEATHER = ["7....7", "27..72", ".2772.", "..22.."]
NOCTOWL_FEATHERS = stamps(FEATHER, (24, 27), (31, 27), (38, 27), (20, 32), (27, 32), (34, 32), (41, 32),
                          (24, 37), (31, 37), (38, 37), (27, 42), (34, 42))
# Azumarill: a water bubble with a white glint, and the white spot the front wears on its belly
BUBBLE = [".333.", "39..3", "3...3", "3..33", ".333."]
BUBBLE_SMALL = [".33.", "39.3", ".33."]
BUBBLE_BIG = ["..333..", ".3999.3", "39....3", "39....3", "3.....3", ".3...3.", "..333.."]
SPOT = [".BB.", "B99B", "B99B", ".BB."]
# Banette: a seam sewn down the back of the hood
STITCH = ["6...6", ".666."]
# Nidorina: a poison spot
TOXIN = [".66.", "6456", "6556", ".66."]
# Liepard: a gold rosette with a dark middle
ROSETTE = [".999.", "92229", "92229", "72227", ".777."]

# Emolga: a light edge on the fur, and the yellow membrane along both sides
EMOLGA_EDGE = [
    ("line", 2, "13", [(19, 25), (19, 17), (21, 15), (25, 15)]),
    ("line", 2, "13", [(36, 24), (35, 22), (36, 18), (39, 14), (43, 13)]),
    ("line", 2, "13", [(23, 37), (20, 33), (20, 28), (23, 26)]),
    ("line", 2, "13", [(21, 28), (21, 33)]),
    ("line", 2, "13", [(9, 45), (12, 42), (17, 45)]),
    ("line", 2, "13", [(48, 40), (51, 38), (52, 39)]),
]
EMOLGA_MEMBRANE = [
    ("poly", 9, "13", [(21, 30), (23, 34), (23, 39), (20, 43), (15, 47), (8, 47), (9, 44), (14, 44), (18, 41), (20, 36)]),
    ("line", 5, "9", [(21, 35), (20, 40), (17, 43), (12, 45)]),
    ("line", 4, "13", [(22, 30), (24, 34), (24, 40), (21, 44), (17, 47)]),
    ("poly", 9, "13", [(45, 30), (43, 34), (43, 39), (46, 43), (50, 47), (53, 47), (53, 44), (49, 41), (46, 36)]),
    ("line", 5, "9", [(45, 35), (46, 40), (49, 43), (52, 45)]),
    ("line", 4, "13", [(44, 30), (42, 34), (42, 40), (45, 44), (48, 47)]),
]

# Grumpig: a lit upper left and a shaded right side
GRUMPIG_ROUND = [
    ("poly", 10, "6", [(46, 28), (50, 30), (46, 36), (40, 42), (39, 50), (37, 61), (26, 61), (31, 55), (33, 46), (37, 38), (43, 33)]),
    ("poly", 8, "6", [(27, 21), (31, 19), (30, 26), (27, 32), (23, 38), (20, 42), (21, 34), (24, 27)]),
    ("line", 9, "8", [(27, 23), (25, 28), (23, 33)]),
    ("line", 10, "6", [(28, 44), (26, 50), (27, 56)]),
]

# Graveler: the rock faces standing out of its flat back, and the cracks between them
GRAVEL_FACES = [
    [(18, 39), (26, 34), (33, 34), (30, 38), (31, 40), (23, 42)],
    [(40, 36), (44, 36), (52, 39), (55, 43), (49, 42), (45, 44), (39, 40)],
    [(7, 41), (14, 40), (12, 43), (15, 46), (9, 51), (6, 45)],
    [(24, 45), (33, 43), (38, 47), (30, 48), (26, 52), (21, 49)],
    [(44, 48), (50, 46), (58, 49), (60, 52), (48, 52)],
    [(10, 23), (18, 21), (22, 25), (17, 25), (13, 30)],
]
GRAVEL_CRACKS = [
    [(34, 35), (37, 38), (36, 42), (39, 45), (38, 49), (41, 53)],
    [(36, 42), (32, 41)],
    [(17, 43), (20, 45), (18, 49), (19, 53)],
    [(55, 43), (58, 44), (60, 47)],
    [(30, 49), (33, 50), (34, 53)],
    [(20, 17), (23, 19), (26, 19), (28, 22)],
    [(6, 36), (10, 39), (14, 39)],
]
# Cubchoo: a four-pointed glint
GLINT = ["..9..", "..9..", "99D99", "..9..", "..9.."]
GLINT_SMALL = [".9.", "9D9", ".9."]

# In the game since the owner's picks of Dec 26: species -> the look that was applied.
IN_GAME = {"dugtrio": "C", "beartic": "B", "dusclops": "B", "abomasnow": "A", "snover": "A", "avalugg": "A", "graveler": "A", "duskull": "A"}

LOOKS = {
    "dugtrio": {"name": "Dugtrio", "type": "GROUND", "best": "B", "variants": [
        {"key": "A", "label": "warm light brown, lit tops, dark seams", "palette": DUG_WARM, "back": DUG_LIGHT},
        {"key": "B", "label": "A, and broken soil along the bottom", "palette": DUG_WARM, "back": DUG_LIGHT + SOIL},
        {"key": "C", "label": "B, and a nose tip on two heads", "palette": DUG_WARM,
         "back": DUG_LIGHT + stamps(NOSE, (46, 21), (55, 34)) + SOIL},
    ]},
    "dugtrio_alola": {"name": "Alolan Dugtrio", "folder": "dugtrio/alola", "type": "STEEL", "best": "C",
                      "beside": "dugtrio", "variants": [
        {"key": "A", "label": "light: lit locks, dark seams, broken rock along the bottom", "palette": {}, "back": ALOLA_LIGHT + RUBBLE},
        {"key": "B", "label": "A, the third head taller with its nose, strong seams and edge",
         "palette": ALOLA_DEEP, "shiny": ALOLA_DEEP, "back": ALOLA_THIRD + RUBBLE},
        {"key": "C", "label": "drawn again: three glossy manes, hair and noses over a bank of rock",
         "palette": ALOLA_DEEP, "shiny": ALOLA_DEEP, "back": ALOLA_MANES + RUBBLE_BANK},
    ]},
    "beartic": {"name": "Beartic", "type": "ICE", "best": "A", "variants": [
        {"key": "A", "label": "deep blue shadow planes, white edge light",
         "palette": {2: (136, 176, 232), 1: (48, 72, 120), 11: (88, 120, 192)}, "shiny": {11: 2},
         "back": [
             # the back edge in shade, broad at the hip
             ("poly", 11, "2", [(31, 6), (32, 12), (28, 20), (24, 28), (20, 36), (17, 46), (16, 58), (4, 58), (10, 46), (22, 22), (30, 7)]),
             # under the ear, the jaw and the beard
             ("poly", 11, "2", [(24, 10), (27, 12), (29, 11), (28, 14), (25, 13)]),
             ("poly", 11, "2", [(48, 40), (44, 42), (38, 40), (35, 36), (38, 44), (43, 47), (48, 46)]),
             ("line", 11, "2", [(37, 46), (39, 52), (40, 58)]),
             ("line", 5, "3", [(38, 4), (40, 7), (41, 11), (42, 13)]),
             ("line", 5, "3", [(45, 9), (47, 10), (47, 12)]),
             ("line", 5, "3", [(48, 45), (50, 49), (51, 53), (54, 57)]),
             ("line", 5, "3", [(47, 46), (49, 50), (50, 54), (52, 57)]),
         ]},
        {"key": "B", "label": "bright cyan ice beard and crest",
         "palette": {9: (64, 232, 248), 8: (16, 168, 232), 7: (16, 88, 176)}, "back": CREST},
        {"key": "C", "label": "whiter fur, dark blue outline",
         "palette": {3: (248, 248, 248), 2: (176, 200, 240), 1: (32, 56, 128), 4: (8, 16, 56)}},
    ]},
    "dusclops": {"name": "Dusclops", "type": "GHOST", "best": "B", "variants": [
        {"key": "A", "label": "violet-grey body, darker bands",
         "palette": {7: (112, 88, 152), 9: (152, 128, 192), 8: (176, 160, 216), 10: (56, 32, 96)}},
        {"key": "B", "label": "darker body, seams glowing pink",
         "palette": {7: (80, 72, 104), 9: (112, 104, 136), 8: (144, 136, 168), 10: (224, 48, 120)},
         "back": [
             # the brightest middle of each seam
             ("line", 13, "A", [(29, 17), (32, 17)]),
             ("line", 13, "A", [(27, 21), (31, 21)]),
             ("line", 13, "A", [(26, 27), (31, 27)]),
             ("line", 13, "A", [(25, 32), (30, 32)]),
             ("line", 13, "A", [(25, 41), (30, 41)]),
             ("line", 13, "A", [(24, 51), (31, 51)]),
         ]},
        {"key": "C", "label": "lit right side, near-black gaps",
         "palette": {8: (200, 200, 184), 9: (168, 168, 144), 7: (80, 80, 72), 10: (32, 32, 40),
                     2: (176, 160, 136), 5: (216, 208, 184), 1: (104, 80, 64)},
         "back": [
             ("poly", 9, "7", [(31, 20), (37, 21), (39, 25), (40, 30), (41, 36), (39, 38), (35, 34), (33, 28)]),
             ("line", 8, "9", [(37, 22), (39, 26), (40, 30), (43, 33), (44, 36)]),
             ("poly", 6, "7A", [(36, 37), (39, 37), (39, 61), (33, 61), (36, 52)]),
             ("line", 6, "279A", [(47, 39), (47, 60)]),
             ("line", 6, "7", [(7, 61), (9, 52), (12, 44), (15, 38), (16, 34)]),
         ]},
    ]},
    "mightyena": {"name": "Mightyena", "type": "DARK", "best": "B", "variants": [
        {"key": "A", "label": "blue-grey lights on the back fur",
         "palette": {5: (72, 80, 112), 15: (128, 144, 176)}, "shiny": {15: 3},
         "back": [
             ("poly", 5, "6", [(9, 58), (16, 50), (21, 46), (26, 48), (35, 49), (38, 53), (37, 59), (6, 59)]),
             ("line", 15, "5", [(13, 55), (17, 50), (21, 48)]),
             ("line", 15, "5", [(19, 57), (23, 52), (27, 50)]),
             ("line", 15, "5", [(27, 58), (30, 54), (35, 51)]),
             ("line", 15, "5", [(33, 57), (36, 54)]),
             ("line", 5, "6", [(21, 41), (25, 37), (28, 32), (29, 28)]),
             ("line", 5, "6", [(14, 41), (20, 39), (24, 35)]),
             ("line", 5, "6", [(17, 32), (23, 31), (28, 27), (30, 23)]),
             ("line", 15, "5", [(31, 22), (34, 19), (38, 18)]),
         ]},
        {"key": "B", "label": "silver back coat under the black mane",
         "palette": {3: (160, 168, 192), 4: (208, 216, 232), 2: (96, 104, 128)},
         "back": [
             ("poly", 3, "56", [(7, 59), (11, 55), (13, 56), (16, 50), (18, 52), (21, 46), (24, 50), (28, 47), (30, 51), (35, 48), (36, 52), (39, 50), (38, 55), (38, 59)]),
             ("line", 4, "3", [(14, 57), (18, 52), (21, 49)]),
             ("line", 4, "3", [(23, 58), (26, 52), (29, 50)]),
             ("line", 4, "3", [(31, 58), (34, 52), (36, 51)]),
             ("line", 2, "3", [(12, 59), (19, 55)]),
             ("line", 2, "3", [(24, 59), (30, 55)]),
             ("line", 2, "3", [(34, 59), (37, 56)]),
         ]},
        {"key": "C", "label": "A, and fiercer red eye and muzzle",
         "palette": {5: (72, 80, 112), 15: (128, 144, 176), 7: (255, 48, 32), 10: (184, 0, 24),
                     8: (255, 240, 48), 9: (248, 128, 16)}, "shiny": {15: 3},
         "back": [
             ("poly", 5, "6", [(9, 58), (16, 50), (21, 46), (26, 48), (35, 49), (38, 53), (37, 59), (6, 59)]),
             ("line", 15, "5", [(13, 55), (17, 50), (21, 48)]),
             ("line", 15, "5", [(19, 57), (23, 52), (27, 50)]),
             ("line", 15, "5", [(27, 58), (30, 54), (35, 51)]),
             ("line", 5, "6", [(21, 41), (25, 37), (28, 32), (29, 28)]),
             ("line", 5, "6", [(17, 32), (23, 31), (28, 27), (30, 23)]),
             ("stamp", 54, 27, ["A7.", "788", "78A", ".A."]),
             ("px", 7, "4A", [(57, 33), (58, 32)]),
         ]},
    ]},
    "abomasnow": {"name": "Abomasnow", "type": "ICE", "best": "C", "variants": [
        {"key": "A", "label": "white snow coat, blue shading",
         "palette": {8: (184, 208, 248), 12: (128, 160, 224), 5: (72, 104, 176), 7: (216, 232, 248)},
         "back": "SNOW"},
        {"key": "B", "label": "bright green spikes", "palette": {1: (16, 120, 64), 4: (40, 184, 72), 2: (152, 240, 96)},
         "back": "SPIKES"},
        {"key": "C", "label": "both: white coat and bright green",
         "palette": {8: (184, 208, 248), 12: (128, 160, 224), 5: (72, 104, 176), 7: (216, 232, 248),
                     1: (16, 120, 64), 4: (40, 184, 72), 2: (152, 240, 96)}, "back": "SNOW+SPIKES"},
    ]},
    "cyclizar": {"name": "Cyclizar", "type": "DRAGON", "best": "B", "variants": [
        {"key": "A", "label": "bright emerald green",
         "palette": {3: (8, 64, 40), 1: (16, 112, 72), 2: (32, 168, 96), 4: (112, 224, 136), 13: (16, 80, 64),
                     9: (48, 152, 112), 10: (136, 232, 152)}},
        {"key": "B", "label": "black-green, orange and gold crest and spine",
         "palette": {3: (8, 24, 16), 1: (24, 48, 40), 2: (40, 72, 56), 13: (24, 48, 40), 9: (56, 96, 80),
                     10: (112, 184, 128), 4: (255, 200, 32), 6: (255, 104, 16)},
         "back": [
             ("line", 6, "123", [(20, 17), (25, 16), (33, 16), (39, 17), (45, 17), (48, 19), (52, 21)]),
             ("line", 6, "123", [(24, 17), (33, 17), (39, 18), (45, 18), (48, 20)]),
             ("line", 4, "9A", [(16, 37), (14, 40), (12, 44), (10, 47), (8, 51), (6, 54)]),
             ("line", 6, "9A", [(17, 37), (15, 40), (13, 44), (11, 47), (9, 51), (7, 54)]),
             ("line", 6, "9A", [(18, 37), (16, 40), (14, 44)]),
         ],
         "front": "UNDER4"},
        {"key": "C", "label": "light back plate against a dark neck",
         "palette": {3: (8, 24, 8), 1: (32, 48, 32), 2: (56, 80, 56), 13: (24, 40, 32), 9: (96, 160, 120),
                     10: (160, 232, 168)},
         "back": [
             ("line", 10, "9", [(33, 39), (31, 37), (26, 36), (22, 36), (18, 37)]),
             ("line", 13, "9", [(9, 52), (16, 49), (25, 49), (33, 52), (36, 54)]),
             ("poly", 13, "9", [(30, 40), (34, 45), (35, 54), (32, 54), (31, 46)]),
         ]},
    ]},
    "goodra": {"name": "Goodra", "type": "DRAGON", "best": "A", "variants": [
        {"key": "A", "label": "deep violet shadows, pink-white lights",
         "palette": {3: (192, 144, 216), 4: (248, 232, 248), 5: (128, 80, 176), 2: (72, 32, 104)},
         "back": [
             ("poly", 5, "3", [(40, 44), (43, 48), (44, 55), (45, 63), (41, 63), (41, 52)]),
             ("poly", 5, "3", [(55, 12), (60, 16), (60, 22), (57, 25), (50, 26), (54, 22), (56, 18)]),
             ("poly", 5, "3", [(37, 14), (37, 20), (40, 25), (37, 24), (34, 19), (34, 15)]),
             ("poly", 5, "3", [(8, 21), (14, 22), (19, 24), (16, 24), (9, 23)]),
             ("poly", 5, "3", [(19, 26), (26, 27), (33, 26), (32, 28), (22, 28)]),
         ]},
        {"key": "B", "label": "rich purple belly and horn tips, green spots",
         "palette": {11: (144, 80, 232), 9: (104, 48, 184), 10: (56, 16, 112), 6: (96, 240, 32),
                     3: (200, 160, 216)},
         "back": [
             ("poly", 11, "34", [(1, 12), (8, 12), (9, 18), (6, 20), (1, 19)]),
             ("poly", 9, "B", [(1, 17), (8, 17), (6, 20), (1, 19)]),
             ("poly", 11, "34", [(57, 11), (63, 11), (63, 17), (59, 17)]),
             ("poly", 11, "34", [(17, 24), (20, 27), (26, 30), (31, 29), (30, 31), (24, 31), (19, 29)]),
         ] + stamps([".E.", "E6E", "E6E", ".E."], (42, 43), (43, 50), (44, 57))},
        {"key": "C", "label": "glossy slime highlights",
         "palette": {3: (184, 144, 200), 4: (224, 200, 240), 5: (128, 88, 152)},
         "back": [
             ("line", 8, "34", [(31, 7), (34, 5), (38, 4)]),
             ("line", 8, "34", [(45, 3), (50, 3), (54, 5), (56, 7)]),
             ("line", 8, "34", [(57, 9), (59, 13), (59, 16)]),
             ("line", 8, "34", [(3, 14), (5, 13), (6, 14)]),
             ("line", 8, "34", [(21, 17), (24, 13), (26, 10)]),
             ("line", 8, "34", [(41, 30), (41, 39)]),
             ("line", 8, "34", [(42, 43), (42, 52)]),
             ("px", 8, "34", [(41, 26), (35, 5), (48, 4), (57, 8), (58, 11), (42, 55), (30, 9)]),
         ]},
    ]},
    "granbull": {"name": "Granbull", "type": "FAIRY", "best": "B", "variants": [
        {"key": "A", "label": "bright pink-magenta",
         "palette": {1: (112, 24, 96), 3: (176, 48, 136), 4: (232, 96, 184), 12: (240, 128, 208), 2: (248, 176, 224)}},
        {"key": "B", "label": "magenta, with a gold studded collar",
         "palette": {1: (112, 32, 96), 3: (160, 64, 136), 4: (208, 112, 184), 2: (248, 184, 224),
                     8: (248, 208, 48), 9: (176, 104, 8)},
         "front": "DARKNOSE",
         "back": [
             ("poly", 8, "89", [(21, 35), (30, 35), (34, 36), (38, 37), (39, 38), (32, 38), (21, 37)]),
             ("stamp", 21, 34, ["76", "69"]), ("stamp", 25, 35, ["76", "69"]),
             ("stamp", 29, 36, ["76", "69"]), ("stamp", 34, 37, ["76", "69"]),
             ("line", 5, "*", [(21, 33), (28, 33), (31, 34)]),
         ]},
        {"key": "C", "label": "darker shadow side, dark ear insides",
         "palette": {1: (80, 24, 72), 3: (120, 56, 112), 4: (184, 120, 176), 2: (240, 192, 232)},
         "back": [
             ("poly", 3, "4C", [(8, 19), (12, 19), (16, 22), (12, 23), (9, 22)]),
             ("poly", 1, "3", [(10, 20), (13, 22), (10, 22)]),
             ("poly", 3, "4C", [(16, 27), (20, 31), (19, 33), (17, 31)]),
             ("poly", 3, "4C", [(17, 43), (20, 44), (19, 50), (20, 55), (11, 55), (13, 46)]),
             ("poly", 3, "4", [(17, 25), (22, 29), (30, 32), (40, 32), (48, 29), (46, 32), (38, 34), (24, 34), (18, 31)]),
         ]},
    ]},
    "roggenrola": {"name": "Roggenrola", "type": "ROCK", "best": "A", "variants": [
        {"key": "A", "label": "lighter blue-grey rock, sharp facets",
         "palette": {5: (64, 88, 120), 7: (104, 136, 176), 6: (152, 184, 216), 11: (224, 240, 248)},
         "shiny": {11: 6},
         "back": [
             ("line", 11, "67", [(37, 31), (40, 32), (43, 35)]),
             ("line", 11, "67", [(31, 33), (34, 31), (36, 29)]),
             ("line", 11, "6", [(36, 39), (36, 42)]),
             ("line", 6, "7", [(19, 34), (22, 31), (27, 30)]),
             ("line", 6, "7", [(17, 39), (20, 36), (22, 35)]),
             ("line", 5, "67", [(22, 36), (25, 39), (25, 44)]),
             ("px", 11, "67", [(38, 32), (39, 33), (20, 33), (33, 32)]),
         ]},
        {"key": "B", "label": "brighter stone on top",
         "palette": {3: (208, 152, 104), 4: (152, 96, 64), 1: (88, 40, 24), 11: (248, 208, 152)}, "shiny": {11: 3},
         "back": [
             ("line", 11, "34", [(29, 10), (31, 10), (32, 12), (32, 18), (31, 21), (30, 22)]),
             ("line", 11, "34", [(27, 14), (27, 16)]),
             ("px", 11, "34", [(30, 11), (31, 11), (31, 15)]),
         ]},
    ]},
    "arbok": {"name": "Arbok", "type": "POISON", "best": "A", "variants": [
        {"key": "A", "label": "the hood pattern, faint",
         "palette": {},
         "back": [
             # the two "eyes" of the front's hood, mirrored: dim rim, red ring, a small yellow middle
             ("poly", 12, "ABC", [(10, 19), (16, 19), (23, 24), (27, 31), (25, 35), (19, 34), (13, 29), (10, 23)]),
             ("poly", 12, "ABC", [(51, 19), (45, 19), (38, 24), (34, 31), (36, 35), (42, 34), (48, 29), (51, 23)]),
             ("poly", 7, "C", [(13, 22), (17, 22), (22, 26), (24, 31), (20, 31), (15, 27), (13, 24)]),
             ("poly", 7, "C", [(48, 22), (44, 22), (39, 26), (37, 31), (41, 31), (46, 27), (48, 24)]),
             ("poly", 2, "7", [(18, 26), (21, 28), (21, 29), (18, 28)]),
             ("poly", 2, "7", [(43, 26), (40, 28), (40, 29), (43, 28)]),
             # and the mouth under them
             ("line", 12, "ABC", [(16, 40), (21, 44), (27, 45), (34, 45), (40, 44), (45, 40)]),
             ("line", 12, "ABC", [(19, 43), (24, 46), (37, 46), (42, 43)]),
         ]},
        {"key": "B", "label": "dark bands across the hood",
         "palette": {},
         "back": [
             ("poly", 12, "AB", [(5, 23), (14, 27), (23, 29), (38, 29), (47, 27), (56, 23), (57, 27), (48, 31), (38, 33), (23, 33), (13, 31), (4, 27)]),
             ("poly", 8, "C", [(14, 29), (23, 31), (38, 31), (47, 29), (38, 32), (23, 32)]),
             ("poly", 12, "AB", [(5, 37), (14, 41), (24, 43), (37, 43), (47, 41), (58, 37), (57, 41), (47, 45), (37, 47), (24, 47), (13, 45), (6, 41)]),
             ("poly", 12, "AB", [(17, 52), (26, 54), (36, 54), (45, 52), (42, 56), (36, 57), (26, 57), (20, 55)]),
             ("poly", 12, "A", [(15, 14), (23, 17), (32, 18), (42, 16), (47, 17), (42, 19), (32, 21), (22, 20), (13, 16)]),
         ]},
        {"key": "C", "label": "deeper shadow and a gloss stripe",
         "palette": {10: (184, 144, 224), 11: (112, 72, 168), 12: (64, 32, 112)},
         "back": [
             ("poly", 12, "B", [(58, 32), (58, 42), (51, 51), (43, 57), (41, 62), (33, 62), (34, 56), (44, 50), (52, 42), (55, 34)]),
             ("poly", 12, "B", [(18, 49), (28, 52), (40, 51), (34, 55), (25, 56), (20, 52)]),
             ("poly", 9, "A", [(8, 22), (10, 17), (15, 13), (22, 9), (30, 6), (33, 6), (25, 9), (18, 13), (13, 18), (10, 23)]),
             ("line", 9, "B", [(5, 27), (6, 34), (9, 40)]),
             ("px", 15, "9", [(12, 17), (13, 16), (20, 11), (21, 10)]),
         ]},
    ]},
    "poliwhirl": {"name": "Poliwhirl", "type": "WATER", "best": "A", "variants": [
        {"key": "A", "label": "brighter blue, wet gloss",
         "palette": {15: (8, 24, 72), 14: (16, 56, 152), 13: (32, 112, 208), 12: (72, 160, 248), 11: (152, 208, 255)},
         "back": [
             ("poly", 1, "B", [(10, 29), (13, 26), (16, 25), (17, 26), (14, 28), (12, 30), (10, 31)]),
             ("px", 1, "B", [(19, 24), (20, 24), (8, 32), (30, 18), (31, 18), (30, 19)]),
             ("line", 12, "D", [(9, 45), (20, 47), (32, 47)]),
             ("line", 12, "D", [(36, 21), (37, 26)]),
         ]},
        {"key": "B", "label": "stronger light-to-dark shading",
         "palette": {15: (0, 16, 40), 14: (16, 32, 88), 13: (48, 88, 152), 12: (80, 144, 216), 11: (160, 200, 248)},
         "back": [
             ("line", 12, "D", [(10, 32), (16, 32), (21, 30), (26, 28), (27, 25)]),
             ("line", 12, "D", [(8, 33), (15, 33), (22, 31), (27, 29), (28, 27)]),
             ("line", 12, "D", [(9, 34), (15, 34), (21, 32)]),
             ("poly", 14, "D", [(1, 46), (12, 47), (24, 46), (34, 42), (40, 36), (43, 34), (44, 46), (46, 48), (43, 51), (2, 51)]),
         ]},
    ]},
    "dubwool": {"name": "Dubwool", "type": "NORMAL", "best": "A", "variants": [
        {"key": "A", "label": "clean white fleece, blue-grey shade", "palette": {
            10: (176, 192, 224), 8: (216, 224, 240), 7: (248, 248, 248), 5: (104, 128, 176)},
         "back": "FLEECE"},
        {"key": "B", "label": "black patches, red-brown horns",
         "palette": {12: (16, 16, 24), 11: (40, 32, 56), 1: (112, 32, 8), 3: (192, 80, 32), 10: (184, 168, 184),
                     8: (216, 208, 224)}},
        {"key": "C", "label": "warm cream fleece",
         "palette": {7: (248, 240, 208), 8: (248, 224, 176), 10: (232, 196, 144), 5: (176, 128, 96)},
         "back": "FLEECE"},
    ]},
    "noctowl": {"name": "Noctowl", "type": "FLYING", "best": "A", "variants": [
        {"key": "A", "label": "rows of feathers, warmer brown",
         "palette": {1: (184, 112, 56), 7: (240, 176, 104), 2: (88, 48, 32), 4: (120, 72, 48)},
         "back": NOCTOWL_FEATHERS},
        {"key": "B", "label": "a dark speckled cap, barred tail",
         "palette": {1: (184, 136, 80), 4: (112, 72, 56), 2: (72, 40, 32)},
         "back": [
             ("poly", 4, "17", [(19, 30), (22, 25), (28, 22), (39, 21), (46, 24), (49, 30), (48, 37), (45, 34), (42, 38), (38, 34),
                                (34, 39), (30, 34), (26, 38), (23, 33), (19, 36)]),
             ("line", 2, "1", [(19, 37), (23, 34), (26, 39), (30, 35), (34, 40), (38, 35), (42, 39), (45, 35), (48, 38)]),
         ] + stamps(["77", "7."], (26, 26), (34, 24), (41, 27), (30, 30), (38, 30), (22, 30), (45, 31))
         + [
             ("line", 2, "1", [(27, 51), (32, 53), (37, 51)]),
             ("line", 2, "1", [(27, 52), (32, 54), (37, 52)]),
             ("line", 2, "1", [(27, 56), (32, 58), (37, 56)]),
             ("line", 2, "1", [(27, 57), (32, 59), (37, 57)]),
             ("line", 7, "1", [(27, 49), (32, 51), (37, 49)]),
             ("line", 7, "1", [(27, 54), (32, 56), (37, 54)]),
         ]},
        {"key": "C", "label": "mahogany, lit left edge, deep shade",
         "palette": {1: (152, 80, 48), 7: (240, 168, 88), 4: (104, 56, 48), 2: (72, 32, 32), 6: (48, 24, 24),
                     5: (240, 192, 48), 3: (255, 248, 184)},
         "back": [
             ("poly", 7, "1", [(18, 30), (23, 25), (30, 23), (26, 27), (22, 32), (21, 39), (23, 44), (18, 38)]),
             ("poly", 4, "1", [(49, 27), (49, 38), (45, 44), (39, 47), (37, 58), (34, 58), (35, 45), (42, 40), (46, 34)]),
         ]},
    ]},
    "azumarill": {"name": "Azumarill", "type": "WATER", "best": "A", "variants": [
        {"key": "A", "label": "wet gloss and a deep shadow side",
         "palette": {1: (8, 40, 104), 2: (16, 104, 192), 3: (104, 184, 248)},
         "back": [
             ("poly", 1, "28", [(44, 32), (46, 37), (46, 48), (42, 52), (33, 54), (23, 52), (32, 51), (39, 47), (43, 41)]),
             ("poly", 3, "2", [(19, 42), (21, 36), (25, 32), (31, 30), (37, 31), (31, 33), (26, 36), (23, 41), (22, 45)]),
             ("line", 9, "3", [(22, 38), (24, 35), (27, 33)]),
             ("px", 9, "23", [(21, 41), (30, 32), (31, 32), (30, 33)]),
             ("line", 9, "3", [(31, 6), (31, 13)]),
             ("line", 9, "3", [(13, 16), (15, 13)]),
         ]},
        {"key": "B", "label": "bubbles and white spots, as on its front",
         "palette": {},
         "back": stamps(BUBBLE_BIG, (20, 34), (36, 39)) + stamps(BUBBLE, (33, 29), (27, 44))
         + stamps(BUBBLE_SMALL, (29, 37), (42, 33), (33, 4), (14, 14)) + stamps(SPOT, (16, 47), (23, 50), (36, 50), (43, 46))},
        {"key": "C", "label": "brighter aqua-blue, white rim of light",
         "palette": {1: (8, 56, 128), 2: (8, 136, 216), 3: (112, 216, 255), 8: (48, 176, 240), 13: (232, 240, 255)},
         "back": [
             ("line", 3, "2", [(17, 45), (17, 39), (19, 35), (23, 31), (28, 29)]),
             ("line", 3, "2", [(18, 45), (18, 39), (20, 36), (23, 33)]),
             ("line", 3, "2", [(12, 24), (15, 28), (20, 29)]),
             ("line", 3, "2", [(44, 43), (50, 42), (57, 43)]),
         ]},
    ]},
    "banette": {"name": "Banette", "type": "GHOST", "best": "B", "variants": [
        {"key": "A", "label": "violet body, lit edge on the hood",
         "palette": {1: (80, 64, 112), 2: (48, 32, 80), 4: (136, 112, 200)},
         "back": [
             ("poly", 4, "1", [(17, 42), (16, 28), (19, 18), (25, 12), (28, 5), (30, 3), (29, 10), (24, 17), (21, 25), (20, 36)]),
             ("line", 6, "4", [(17, 27), (19, 20), (22, 16), (26, 12), (28, 7), (30, 4)]),
             ("line", 4, "1", [(15, 44), (8, 46), (3, 45)]),
             ("line", 4, "1", [(31, 45), (29, 52), (28, 57)]),
         ]},
        {"key": "B", "label": "glowing eye, the gold zipper wraps round",
         "palette": {1: (80, 68, 100), 7: (232, 24, 80), 10: (255, 112, 176), 11: (96, 56, 0), 12: (200, 144, 8),
                     13: (248, 200, 40), 14: (152, 104, 16), 15: (255, 240, 128)},
         "back": "ZIPPER"},
        {"key": "C", "label": "near-black doll with a sewn seam",
         "palette": {1: (56, 48, 72), 2: (32, 24, 48), 4: (112, 96, 152), 6: (184, 168, 216)},
         "back": [("line", 6, "124", [(32, 4), (32, 14), (31, 22), (29, 30), (27, 35)])]
         + stamps(["66666"], (30, 8), (30, 13), (29, 18), (28, 23), (27, 28), (25, 33))},
    ]},
    "emolga": {"name": "Emolga", "type": "ELECTRIC", "best": "B", "variants": [
        {"key": "A", "label": "blue-black fur with a light edge",
         "palette": {1: (56, 64, 112), 3: (32, 40, 80), 2: (88, 104, 160)},
         "back": EMOLGA_EDGE},
        {"key": "B", "label": "the yellow gliding membrane shows",
         "palette": {},
         "back": EMOLGA_MEMBRANE},
        {"key": "C", "label": "both, and yellow in both ears",
         "palette": {1: (56, 64, 112), 3: (32, 40, 80), 2: (88, 104, 160)},
         "back": EMOLGA_EDGE + EMOLGA_MEMBRANE + [
             ("poly", 5, "123", [(21, 17), (24, 17), (27, 20), (28, 24), (25, 23), (22, 20)]),
             ("line", 9, "5", [(22, 18), (25, 20), (27, 23)]),
         ]},
    ]},
    "nidorina": {"name": "Nidorina", "type": "POISON", "best": "A", "variants": [
        {"key": "A", "label": "deeper blue, darker spots",
         "palette": {11: (168, 216, 248), 12: (88, 160, 216), 13: (56, 112, 184), 14: (32, 56, 112),
                     4: (80, 104, 240), 5: (40, 56, 176), 6: (24, 24, 104)},
         "back": []},
        {"key": "B", "label": "A, and more poison spots, dark spikes",
         "palette": {11: (168, 216, 248), 12: (96, 168, 216), 13: (56, 112, 184), 14: (32, 56, 112),
                     4: (112, 96, 232), 5: (64, 48, 168), 6: (40, 16, 96)},
         "back": stamps(TOXIN, (19, 37), (29, 50), (45, 52), (14, 53), (25, 24))
         + stamps(["66", "66"], (27, 40), (17, 46), (40, 49), (22, 17))
         + [("px", 6, "BCD", [(7, 17), (8, 17), (9, 17), (15, 9), (16, 9), (17, 9), (15, 10), (28, 6), (29, 6), (28, 7),
                              (32, 6), (33, 6), (33, 7)])]},
        {"key": "C", "label": "strong light and shade on the body",
         "palette": {11: (200, 240, 248), 12: (112, 184, 208), 13: (64, 128, 176), 14: (40, 72, 112)},
         "back": [
             ("poly", 13, "C", [(14, 21), (22, 29), (30, 30), (26, 31), (19, 28)]),
             ("poly", 13, "C", [(11, 39), (17, 44), (26, 47), (38, 45), (47, 41), (55, 36), (54, 41), (45, 48), (34, 52), (22, 52), (14, 46)]),
             ("poly", 13, "C", [(6, 51), (12, 55), (22, 57), (34, 55), (43, 56), (49, 53), (49, 59), (6, 59)]),
             ("poly", 11, "C", [(24, 36), (30, 34), (40, 34), (46, 36), (38, 38), (30, 39), (24, 42)]),
         ]},
    ]},
    "liepard": {"name": "Liepard", "type": "DARK", "best": "C", "variants": [
        {"key": "A", "label": "golden rosettes on the neck and back",
         "palette": {7: (232, 176, 24), 9: (255, 232, 96)},
         "back": stamps(ROSETTE, (29, 34), (24, 45), (15, 47), (33, 22))},
        {"key": "B", "label": "lit edge along the neck, brighter eye",
         "palette": {3: (168, 128, 208), 1: (88, 56, 120), 7: (240, 184, 24), 11: (16, 168, 88), 14: (64, 255, 144),
                     8: (176, 144, 8)},
         "back": [
             ("line", 3, "1", [(25, 25), (26, 35), (25, 40), (22, 43), (18, 47), (13, 50), (8, 53)]),
             ("line", 3, "1", [(26, 26), (27, 35), (26, 40), (23, 44), (19, 48), (15, 50)]),
             ("line", 3, "1", [(22, 13), (24, 17), (25, 23)]),
             ("line", 3, "1", [(46, 10), (43, 13), (42, 16)]),
         ]},
        {"key": "C", "label": "deep plum fur, rosettes and lit edge",
         "palette": {1: (64, 32, 104), 2: (32, 16, 56), 3: (152, 96, 200), 7: (240, 184, 24), 9: (255, 232, 96)},
         "back": stamps(ROSETTE, (29, 34), (24, 45), (15, 47), (33, 22))
         + [("line", 3, "1", [(25, 25), (26, 35), (25, 40), (22, 43), (18, 47), (13, 50), (8, 53)]),
            ("line", 3, "1", [(22, 13), (24, 17), (25, 23)])]},
    ]},
    "grumpig": {"name": "Grumpig", "type": "PSYCHIC", "best": "A", "variants": [
        {"key": "A", "label": "round: deep shade and a bright top",
         "palette": {10: (112, 56, 128), 6: (184, 88, 168), 8: (216, 128, 208), 9: (240, 176, 232)},
         "back": GRUMPIG_ROUND},
        {"key": "B", "label": "rich plum, hot pink tail, glossy black",
         "palette": {6: (152, 56, 152), 9: (240, 144, 232), 8: (200, 96, 200), 10: (88, 40, 112),
                     11: (240, 48, 88), 13: (255, 128, 152), 7: (144, 16, 64), 1: (40, 32, 56), 3: (80, 72, 112),
                     5: (128, 120, 168)},
         "back": [
             ("line", 5, "1", [(43, 43), (48, 41), (54, 42), (59, 45)]),
             ("line", 3, "1", [(44, 45), (50, 43), (56, 45)]),
             ("line", 12, "13", [(52, 41), (55, 42)]),
         ]},
        {"key": "C", "label": "both: rich colours and the round shade",
         "palette": {6: (168, 64, 160), 9: (248, 168, 232), 8: (208, 112, 200), 10: (88, 32, 112),
                     11: (240, 48, 88), 13: (255, 128, 152), 7: (144, 16, 64), 1: (40, 32, 56), 3: (80, 72, 112),
                     5: (128, 120, 168)},
         "back": GRUMPIG_ROUND},
    ]},
    "machamp": {"name": "Machamp", "type": "FIGHTING", "best": "C", "variants": [
        {"key": "A", "label": "blue skin, muscles cut in",
         "palette": {3: (48, 64, 128), 4: (96, 128, 192), 5: (136, 176, 232), 6: (192, 224, 255)},
         "back": "MUSCLE"},
        {"key": "B", "label": "warm tan-grey skin, muscles cut in",
         "palette": {3: (112, 64, 64), 4: (176, 128, 112), 5: (216, 176, 144), 6: (248, 224, 192),
                     2: (96, 56, 72)},
         "back": "MUSCLE"},
        {"key": "C", "label": "A, and a champion's gold belt",
         "palette": {3: (48, 64, 128), 4: (96, 128, 192), 5: (136, 176, 232), 6: (192, 224, 255)},
         "back": "MUSCLE+BELT"},
    ]},
    "golduck": {"name": "Golduck", "type": "WATER", "best": "B", "variants": [
        {"key": "A", "label": "richer blue, light down the spines",
         "palette": {13: (64, 96, 192), 12: (104, 160, 232), 11: (184, 224, 255), 14: (32, 56, 120)},
         "back": "SPINE"},
        {"key": "B", "label": "A, and the red gem glints",
         "palette": {13: (64, 96, 192), 12: (104, 160, 232), 11: (184, 224, 255), 14: (32, 56, 120),
                     4: (248, 24, 40), 5: (144, 0, 16), 3: (255, 136, 136)},
         "back": [("stamp", 43, 22, [".FF.", "F14F", "F44F", "F45F", ".FF."])], "after": "SPINE"},
        {"key": "C", "label": "teal-blue, shaded side, yellow claws up",
         "palette": {13: (64, 128, 184), 12: (120, 192, 232), 14: (24, 72, 112), 7: (248, 232, 72),
                     6: (255, 255, 168), 9: (168, 128, 0)},
         "back": [
             ("poly", 14, "D", [(43, 22), (43, 28), (38, 36), (36, 44), (38, 56), (45, 61), (32, 61), (30, 48), (32, 38), (38, 30)]),
             ("poly", 12, "D", [(23, 22), (27, 17), (33, 16), (28, 20), (25, 26), (24, 31)]),
         ]},
    ]},
    "snover": {"name": "Snover", "type": "ICE", "best": "A", "variants": [
        {"key": "A", "label": "white snow cap, stronger green",
         "palette": {8: (24, 120, 88), 7: (72, 184, 112), 6: (16, 72, 64), 5: (200, 224, 248)},
         "back": "CAP"},
        {"key": "B", "label": "frosty blue coat, bright green",
         "palette": {1: (152, 184, 232), 2: (88, 120, 192), 5: (208, 232, 255), 8: (16, 136, 96),
                     7: (88, 208, 120), 6: (8, 80, 72)},
         "back": []},
        {"key": "C", "label": "pine fronds at the foot, warm bark",
         "palette": {8: (32, 128, 72), 7: (112, 208, 96), 6: (16, 80, 56), 11: (144, 88, 56), 10: (96, 56, 40)},
         "back": [
             ("poly", 3, "125", [(29, 14), (32, 8), (35, 13), (36, 18), (33, 16), (31, 19), (30, 15), (27, 18)]),
             ("poly", 8, "15", [(10, 52), (11, 45), (14, 49), (17, 41), (18, 48), (22, 44), (20, 52), (14, 55)]),
             ("poly", 8, "135", [(50, 54), (44, 50), (47, 49), (43, 43), (49, 46), (49, 41), (53, 47), (54, 53)]),
             ("line", 7, "8", [(12, 52), (11, 46)]),
             ("line", 7, "8", [(15, 52), (17, 43)]),
             ("line", 7, "8", [(19, 51), (21, 46)]),
             ("line", 7, "8", [(50, 51), (45, 45)]),
             ("line", 7, "8", [(52, 50), (50, 43)]),
         ]},
    ]},
    "coalossal": {"name": "Coalossal", "type": "ROCK", "best": "B", "variants": [
        {"key": "A", "label": "ember seams glowing through",
         "palette": {10: (176, 40, 24), 11: (255, 80, 32), 12: (255, 184, 64)},
         "back": "SEAMS"},
        {"key": "B", "label": "lit coal blocks and glowing seams",
         "palette": {10: (176, 40, 24), 11: (255, 80, 32), 12: (255, 184, 64), 4: (48, 40, 48), 2: (128, 112, 120),
                     3: (88, 72, 80)},
         "back": "BLOCKS+SEAMS"},
        {"key": "C", "label": "slate-grey lit blocks, no glow added",
         "palette": {4: (56, 52, 64), 1: (24, 20, 32), 2: (152, 144, 152), 3: (104, 96, 112), 7: (120, 120, 112),
                     14: (152, 152, 136)},
         "back": "BLOCKS"},
    ]},
    "avalugg": {"name": "Avalugg", "type": "ICE", "best": "C", "variants": [
        {"key": "A", "label": "deep blue ice shadows, dark outline",
         "palette": {2: (168, 216, 248), 3: (80, 152, 224), 4: (40, 88, 168), 13: (16, 24, 72)},
         "back": []},
        {"key": "B", "label": "sharp white facets cut into the slope",
         "palette": {},
         "back": "FACETS"},
        {"key": "C", "label": "both: deep blue and white facets",
         "palette": {2: (168, 216, 248), 3: (80, 152, 224), 4: (40, 88, 168), 13: (16, 24, 72)},
         "back": "FACETS"},
    ]},
    "golem": {"name": "Golem", "type": "GROUND", "best": "A", "variants": [
        {"key": "A", "label": "lit plates, deeper olive",
         "palette": {6: (200, 216, 104), 7: (152, 168, 56), 8: (104, 120, 32), 9: (64, 76, 16)},
         "back": "PLATES"},
        {"key": "B", "label": "grey mountain stone, lit plates",
         "palette": {6: (200, 200, 184), 7: (152, 152, 136), 8: (104, 104, 96), 9: (56, 56, 56)},
         "back": "PLATES"},
        {"key": "C", "label": "earth-brown shell, lit plates",
         "palette": {6: (208, 160, 128), 7: (160, 112, 88), 8: (112, 72, 56), 9: (64, 40, 32)},
         "back": "PLATES"},
    ]},
    "graveler": {"name": "Graveler", "type": "GROUND", "best": "B", "variants": [
        {"key": "A", "label": "rock faces standing out, more contrast",
         "palette": {2: (56, 48, 32), 3: (104, 104, 80), 4: (144, 136, 112), 5: (184, 184, 152)},
         "back": "FACES"},
        {"key": "B", "label": "A in a warm brown-grey",
         "palette": {2: (72, 48, 40), 3: (120, 96, 80), 4: (160, 136, 112), 5: (200, 176, 152),
                     6: (232, 216, 184)},
         "back": "FACES"},
        {"key": "C", "label": "slate stone lit from the left, cracked",
         "palette": {2: (52, 52, 60), 3: (100, 100, 108), 4: (144, 144, 148), 5: (188, 188, 188),
                     6: (224, 224, 216)},
         "back": [
             ("poly", 4, "3", [(5, 40), (16, 38), (24, 36), (33, 34), (26, 39), (19, 42), (13, 47), (11, 53),
                               (9, 49), (5, 43)]),
             ("poly", 2, "3", [(61, 46), (62, 53), (30, 53), (42, 51), (52, 48)]),
             ("line", 1, "2345", [(35, 34), (37, 39), (34, 43), (37, 47), (35, 53)]),
             ("line", 4, "34", [(34, 35), (36, 39), (33, 43), (36, 47), (34, 52)]),
             ("line", 1, "2345", [(37, 43), (43, 45), (47, 43), (53, 45), (58, 44)]),
             ("line", 4, "34", [(43, 46), (47, 44), (53, 46)]),
             ("line", 1, "2345", [(33, 43), (26, 46), (21, 45), (16, 49), (15, 53)]),
             ("line", 4, "34", [(26, 47), (21, 46), (17, 49)]),
             ("line", 1, "2345", [(19, 22), (16, 26), (18, 30), (14, 33)]),
             ("line", 4, "34", [(18, 22), (15, 26), (17, 30)]),
         ]},
    ]},
    "noibat": {"name": "Noibat", "type": "DRAGON", "best": "B", "variants": [
        {"key": "A", "label": "brighter violet, a lit edge on the ears",
         "palette": {1: (80, 24, 96), 4: (136, 48, 168), 2: (184, 88, 208), 5: (216, 144, 232),
                     7: (240, 200, 255)},
         "back": "EARLIGHT"},
        {"key": "B", "label": "the inner ears, as its front wears them",
         "palette": {4: (112, 48, 136), 2: (168, 80, 168), 5: (216, 128, 192), 7: (248, 184, 224)},
         "back": [
             ("poly", 2, "14", [(12, 12), (17, 15), (22, 19), (25, 24), (25, 30), (21, 31), (17, 26), (14, 19)]),
             ("poly", 5, "2", [(14, 15), (19, 18), (23, 23), (23, 28), (20, 28), (17, 23), (15, 18)]),
             ("line", 7, "5", [(16, 17), (19, 20), (22, 24), (22, 27)]),
             ("poly", 2, "14", [(36, 7), (40, 13), (43, 19), (43, 26), (39, 31), (34, 29), (32, 23), (33, 15)]),
             ("poly", 5, "2", [(36, 11), (39, 15), (41, 20), (41, 25), (38, 28), (35, 26), (34, 22), (34, 16)]),
             ("line", 7, "5", [(36, 13), (38, 17), (39, 21), (39, 25)]),
         ]},
        {"key": "C", "label": "deep violet, pink edge light, pale neck fur",
         "palette": {1: (48, 16, 72), 4: (88, 32, 128), 2: (136, 56, 168), 5: (232, 136, 224),
                     7: (255, 200, 248), 8: (120, 96, 144), 12: (48, 40, 64), 13: (24, 16, 40)},
         "back": [
             ("line", 5, "124", [(9, 9), (12, 12), (12, 14), (14, 16), (14, 21), (15, 24), (16, 27), (18, 30),
                                 (19, 31)]),
             ("line", 5, "124", [(35, 2), (35, 6), (34, 9), (34, 13), (32, 15), (31, 18), (30, 21), (29, 26),
                                 (29, 29)]),
             # lighter fur low on the neck, with a ragged upper edge
             ("poly", 8, "C", [(21, 42), (24, 45), (26, 42), (29, 46), (32, 43), (35, 47), (38, 43), (40, 46),
                               (43, 44), (43, 56), (21, 56)]),
         ]},
    ]},
    "shuppet": {"name": "Shuppet", "type": "GHOST", "best": "B", "variants": [
        {"key": "A", "label": "round: deep shade and a lit rim",
         "palette": {1: (104, 80, 160), 5: (64, 48, 120), 7: (32, 24, 72), 4: (152, 128, 208),
                     6: (120, 104, 176), 3: (208, 200, 255)},
         "back": [
             ("poly", 5, "1", [(55, 26), (53, 34), (49, 40), (44, 45), (38, 48), (24, 50), (28, 45), (35, 43),
                               (42, 39), (47, 33), (50, 26)]),
             ("poly", 4, "16", [(20, 37), (19, 31), (21, 26), (25, 23), (32, 22), (40, 22), (33, 24), (27, 27),
                                (24, 30), (22, 34)]),
             ("line", 3, "4", [(21, 30), (23, 26), (26, 24), (32, 23)]),
             ("line", 3, "46", [(42, 9), (39, 15), (33, 19), (28, 20)]),
         ]},
        {"key": "B", "label": "glowing eye and horn tip, darker violet",
         "palette": {1: (80, 56, 128), 6: (112, 88, 160), 4: (144, 120, 192), 8: (32, 168, 216),
                     10: (96, 232, 255), 11: (232, 255, 255)},
         "back": [
             ("poly", 5, "1", [(55, 26), (53, 34), (49, 40), (44, 45), (38, 48), (24, 50), (28, 45), (35, 43),
                               (42, 39), (47, 33), (50, 26)]),
             ("stamp", 47, 28, ["..2222.", ".288882", "28AAAA8", "28ABBA8", "28ABBA8", "28AAAA8", "28AAA82",
                                ".28882.", "..222.."]),
             ("stamp", 40, 3, ["..8..", ".8A8.", "8ABA8", ".8A8.", "..8.."]),
         ]},
        {"key": "C", "label": "cursed wisps rising from the hem",
         "palette": {1: (96, 64, 136), 6: (152, 104, 216), 4: (168, 136, 224), 5: (64, 40, 104)},
         "back": [
             ("poly", 6, "12", [(13, 55), (12, 50), (15, 45), (14, 49), (17, 52), (16, 56)]),
             ("poly", 6, "12", [(23, 55), (20, 50), (21, 45), (25, 40), (23, 45), (24, 48), (27, 51), (26, 55)]),
             ("poly", 6, "12", [(34, 57), (32, 52), (36, 45), (35, 50), (38, 53), (37, 57)]),
             ("poly", 6, "12", [(44, 57), (43, 54), (45, 50), (45, 53), (47, 56)]),
             ("line", 4, "6", [(14, 54), (14, 52)]),
             ("line", 4, "6", [(24, 54), (22, 50), (23, 45)]),
             ("line", 4, "6", [(35, 55), (34, 52), (35, 49)]),
             ("px", 4, "12", [(18, 41), (19, 39), (30, 47), (31, 45), (41, 49), (27, 37)]),
         ]},
    ]},
    "duskull": {"name": "Duskull", "type": "GHOST", "best": "B", "variants": [
        {"key": "A", "label": "cool violet-grey body, white bone",
         "palette": {1: (112, 96, 144), 2: (48, 36, 72), 3: (80, 64, 112), 4: (152, 136, 184),
                     6: (255, 255, 248), 7: (232, 224, 216), 9: (168, 152, 176)},
         "back": []},
        {"key": "B", "label": "A, and the skull mask with its red eye",
         "palette": {1: (112, 96, 144), 2: (48, 36, 72), 3: (80, 64, 112), 4: (152, 136, 184),
                     6: (255, 255, 248), 7: (232, 224, 216), 9: (168, 152, 176), 11: (255, 40, 24),
                     13: (255, 144, 48), 12: (168, 16, 64)},
         "back": [
             ("poly", 7, "1235", [(39, 23), (43, 24), (45, 27), (46, 32), (45, 37), (46, 41), (48, 44), (43, 43),
                                  (39, 40), (37, 35), (36, 28)]),
             ("line", 5, "1235", [(39, 22), (36, 25), (35, 29), (36, 36), (39, 41), (43, 44), (48, 45)]),
             ("line", 6, "7", [(40, 24), (43, 25), (44, 28), (45, 32)]),
             ("line", 9, "7", [(38, 34), (40, 39), (43, 42), (47, 43)]),
             ("stamp", 39, 28, [".555.", "5CBC5", "5BDB5", "5CBC5", ".555."]),
             ("line", 5, "79", [(42, 36), (45, 36)]),
             ("line", 5, "79", [(43, 39), (43, 40)]),
         ]},
        {"key": "C", "label": "near-black body under violet ghost light",
         "palette": {1: (72, 56, 112), 2: (24, 16, 48), 3: (40, 32, 64), 4: (168, 128, 240),
                     6: (248, 248, 255), 7: (216, 208, 240), 9: (136, 112, 184)},
         "back": "GHOSTLIGHT"},
    ]},
    "cubchoo": {"name": "Cubchoo", "type": "ICE", "best": "A", "variants": [
        {"key": "A", "label": "deep blue shade, dark outline",
         "palette": {1: (64, 136, 216), 2: (24, 48, 112), 3: (152, 224, 255), 6: (40, 88, 168), 4: (8, 16, 48),
                     8: (32, 40, 72), 12: (168, 184, 224)},
         "back": [
             ("poly", 6, "1", [(17, 33), (20, 37), (27, 40), (34, 40), (39, 37), (39, 40), (34, 43), (27, 43),
                               (21, 41)]),
             ("poly", 6, "1", [(15, 22), (17, 25), (18, 30), (17, 33), (16, 28), (14, 25)]),
             ("poly", 6, "1", [(42, 23), (41, 27), (38, 31), (37, 36), (40, 32), (43, 28)]),
             ("line", 6, "13", [(20, 20), (21, 23), (25, 25)]),
             ("line", 3, "1", [(20, 29), (22, 27), (26, 26), (30, 26)]),
         ]},
        {"key": "B", "label": "a bright icicle and frosty glints",
         "palette": {14: (32, 232, 248), 13: (248, 255, 255), 2: (32, 72, 136)},
         "back": [("line", 9, "E", [(45, 33), (45, 41)]), ("line", 13, "E", [(46, 37), (46, 47)])]
         + stamps(GLINT, (43, 40), (19, 19)) + stamps(GLINT_SMALL, (44, 31))},
        {"key": "C", "label": "a frosted head, specks of snow",
         "palette": {1: (80, 144, 216), 3: (184, 240, 255), 13: (240, 250, 255), 6: (56, 104, 176)},
         "back": [
             ("poly", 3, "1", [(14, 19), (43, 19), (43, 29), (40, 27), (37, 31), (34, 27), (30, 30), (27, 26),
                               (23, 31), (20, 27), (17, 30), (14, 25)]),
             ("line", 13, "3", [(22, 19), (27, 17), (32, 17), (36, 19)]),
             ("line", 13, "3", [(23, 20), (27, 18), (31, 18)]),
             ("line", 6, "1", [(17, 34), (22, 39), (28, 41), (34, 39), (39, 35)]),
             ("px", 13, "136", [(19, 34), (25, 35), (32, 33), (37, 36), (22, 44), (30, 45), (41, 25), (29, 23)]),
         ]},
    ]},
    "swellow": {"name": "Swellow", "type": "FLYING", "best": "A", "variants": [
        {"key": "A", "label": "rows of lit blue feathers, bright red",
         "palette": {1: (24, 24, 72), 5: (32, 56, 120), 4: (80, 136, 224), 3: (208, 32, 64), 2: (248, 96, 112),
                     6: (112, 16, 48)},
         "after": "FEATHERS",
         "back": [
             ("line", 4, "5", [(31, 17), (37, 14), (43, 14)]),
             ("line", 4, "5", [(16, 20), (21, 21), (27, 22), (32, 21)]),
             ("line", 4, "5", [(23, 16), (29, 16), (33, 13), (38, 11)]),
         ]},
        {"key": "B", "label": "glossy wing: a lit sweep and deep shade",
         "palette": {1: (16, 16, 56), 4: (88, 128, 208), 10: (184, 208, 255), 3: (200, 32, 64)},
         "back": [
             ("poly", 4, "5", [(17, 50), (19, 43), (24, 38), (30, 35), (35, 34), (30, 39), (25, 43), (22, 49),
                               (21, 56)]),
             ("line", 10, "4", [(20, 46), (23, 41), (27, 38), (32, 35)]),
             ("poly", 4, "5", [(32, 16), (37, 13), (43, 13), (46, 15), (41, 15), (36, 17)]),
             ("line", 10, "45", [(37, 12), (42, 12)]),
             ("poly", 1, "5", [(46, 24), (44, 32), (45, 40), (47, 48), (46, 57), (35, 57), (40, 50), (39, 40),
                               (41, 31)]),
             ("line", 1, "5", [(22, 57), (28, 47), (37, 40)]),
             ("line", 1, "5", [(30, 57), (33, 50), (39, 45)]),
         ]},
        {"key": "C", "label": "royal blue and scarlet, colours only",
         "palette": {1: (24, 40, 112), 5: (40, 80, 176), 4: (88, 152, 240), 3: (232, 24, 48), 2: (255, 112, 112),
                     6: (128, 8, 40), 11: (255, 184, 32)},
         "back": []},
    ]},
    "perrserker": {"name": "Perrserker", "type": "STEEL", "best": "A", "variants": [
        {"key": "A", "label": "steel shine on the horns and the cap",
         "palette": {1: (88, 112, 128), 2: (192, 216, 232), 5: (136, 160, 168)},
         "back": [
             # the horns: a white glint down each
             ("line", 10, "25", [(57, 7), (56, 10), (54, 12), (53, 16), (53, 20)]),
             ("line", 10, "25", [(56, 7), (55, 9), (53, 12), (52, 16)]),
             ("line", 10, "25", [(10, 12), (12, 14), (13, 17), (13, 20)]),
             ("stamp", 55, 4, [".A.", "AAA", ".A."]),
             # the cap: a band of light over its top, broken like polished metal
             ("poly", 5, "67", [(23, 20), (27, 17), (32, 16), (38, 16), (43, 18), (38, 18), (32, 19), (27, 20),
                                (24, 23)]),
             ("line", 2, "567", [(27, 18), (31, 17), (35, 17)]),
             ("line", 5, "67", [(46, 20), (49, 22), (51, 25)]),
             ("stamp", 25, 17, ["..A..", ".2A2.", "AAAAA", ".2A2.", "..A.."]),
         ]},
        {"key": "B", "label": "warmer, deeper ruff with lit tufts",
         "palette": {1: (104, 84, 72), 2: (224, 208, 184), 5: (168, 148, 124), 11: (176, 160, 136),
                     12: (80, 48, 40), 13: (136, 88, 64), 14: (192, 144, 104)},
         "back": "RUFF"},
        {"key": "C", "label": "a riveted blue-steel helmet",
         "palette": {4: (24, 28, 40), 7: (48, 64, 96), 6: (88, 112, 152), 1: (88, 108, 128), 2: (208, 232, 248),
                     5: (144, 164, 184)},
         "back": [
             ("line", 10, "25", [(57, 7), (56, 10), (54, 12), (53, 16), (53, 20)]),
             ("line", 10, "25", [(10, 12), (12, 14), (13, 17), (13, 20)]),
             ("poly", 6, "7", [(21, 21), (26, 17), (32, 16), (40, 16), (34, 18), (28, 20), (23, 25)]),
             ("line", 2, "67", [(25, 19), (29, 17), (34, 17)]),
             # the helmet's rim band and its rivets
             ("line", 4, "567", [(17, 27), (24, 28), (33, 29), (43, 28), (52, 27)]),
             ("line", 5, "67", [(17, 28), (24, 29), (33, 30), (43, 29), (52, 28)]),
         ] + stamps(["2A", "54"], (19, 24), (27, 25), (35, 26), (43, 25), (50, 23))},
    ]},
}


# Touches that are a rule over the picture rather than a list of points.
def snow(pix):
    """Abomasnow's back coat: white where the light falls (the upper right), pale blue between, blue at the lower
    left and along the outline. Only the flat coat colour 8 changes, so the drawn fur lines stay."""
    edge = [[pix[y][x] == 8 and any(pix[b][a] in (0, 13) for a, b in near(x, y, 2)) for x in range(64)]
            for y in range(64)]
    for y in range(64):
        for x in range(64):
            if pix[y][x] == 8 and not edge[y][x]:
                light = (x - 32) - (y - 36) * 0.9          # larger towards the upper right
                pix[y][x] = 6 if light > -8 else 7 if light > -22 else 8


SPIKE_TIPS = [(14, 23), (30, 26), (10, 35), (26, 37)]


def spikes(pix):
    """Abomasnow's back spikes: a light tip and a lit right face on each of the four."""
    for x0, y0 in SPIKE_TIPS:
        for dx, dy, index in ((0, -2, 2), (0, -1, 2), (1, -1, 2), (1, 0, 2), (2, 0, 2), (2, 1, 2), (3, 2, 2),
                              (3, 3, 4), (4, 3, 2), (4, 4, 4), (4, 5, 4), (4, 6, 4),
                              (-1, -2, 13), (0, -3, 13), (1, -2, 13), (-1, -1, 13)):
            x, y = x0 + dx, y0 + dy
            if pix[y][x] in (1, 4, 8, 13, 5):
                pix[y][x] = index


def dark_nose(pix):
    """Granbull's front, both frames: the nose and the fangs' shade share the collar's two colours; they do not turn
    gold."""
    for x, y in ((23, 20), (33, 20), (19, 86), (29, 86)):
        pix[y][x] = 6
    for x0, y0 in ((26, 15), (22, 81)):
        for y in range(y0, y0 + 3):
            for x in range(x0, x0 + 4):
                pix[y][x] = {8: 1, 9: 5}.get(pix[y][x], pix[y][x])


def under4(pix):
    """Cyclizar's front: an orange line under the gold crest light, on the head only."""
    crest = [(x, y) for y in range(26) for x in range(64) if pix[y][x] == 4]
    for x, y in crest:
        if pix[y + 1][x] in (1, 2, 3):
            pix[y + 1][x] = 6


def fleece(pix):
    """Dubwool's back: the dark patches in the fleece become its shade, with a lit curl on each."""
    # everything left of the head; the line between them runs down and to the right
    patch = [[pix[y][x] in (11, 12) and x < 34 + max(0, y - 22) * 0.8 and x < 47 for x in range(64)] for y in range(64)]
    for y in range(64):
        for x in range(64):
            if patch[y][x]:
                under = y > 1 and patch[y - 1][x] and patch[y - 2][x]
                pix[y][x] = 10 if under else 8
    for x, y in ((14, 33), (33, 24), (30, 45), (12, 44), (42, 33)):   # curls of the fleece
        for dx, dy, index in ((0, 1, 7), (1, 0, 7), (2, 0, 7), (3, 1, 7), (4, 2, 5), (0, 2, 5), (1, 3, 5)):
            if pix[y + dy][x + dx] in (8, 10, 7):
                pix[y + dy][x + dx] = index


def lines(pix, index, over, *paths):
    """One pixel lines, as a list of ops would draw them."""
    pix[:] = touch(pix, [("line", index, over, path) for path in paths])


def muscle(pix):
    """Machamp's back: the spine, the shoulder blades and the arm muscles, each a dark cut with light beside it."""
    lines(pix, 3, "45", [(31, 25), (29, 31), (27, 38), (25, 46), (25, 55)],
          [(29, 31), (24, 29), (19, 30), (16, 33)], [(29, 32), (33, 36), (38, 37), (42, 35)],
          [(8, 40), (11, 43), (13, 48), (13, 52)], [(27, 45), (31, 49), (38, 51), (43, 49)])
    lines(pix, 5, "4", [(30, 27), (28, 32), (26, 39), (24, 46)], [(27, 29), (22, 28), (18, 29)],
          [(30, 35), (33, 38), (38, 39), (42, 37)], [(7, 38), (10, 40), (12, 43)], [(46, 39), (49, 37), (54, 38)])


def belt(pix):
    """Machamp's black belt with a gold plate, across the bottom of the back."""
    for x in range(64):
        for y in range(48, 56):
            if pix[y][x] in (3, 4, 5, 6) and 12 <= x <= 40:
                pix[y][x] = 9 if y in (49, 54) else 1
    pix[:] = touch(pix, [("stamp", 20, 48, [".1111111.", "17BBBBB71", "1BAAAAAB1", "1BA999AB1", "1BA9D9AB1",
                                          "1BA999AB1", "17AAAAA71", ".1111111."])])


def spine(pix):
    """Golduck's back: a lit ridge of small plates down the spine, and light along the crest points."""
    pix[:] = touch(pix, [("poly", 12, "D", [(x, y), (x + 1, y), (x, y + h), (x - 1, y + h), (x - 2, y + 2)])
                         for x, y, h in ((33, 17, 5), (33, 25, 5), (32, 33, 4), (31, 40, 4), (31, 47, 3), (30, 53, 3))])
    lines(pix, 12, "D", [(26, 14), (29, 18), (31, 19)], [(43, 15), (40, 18), (36, 20)], [(17, 14), (20, 17), (24, 19)])


def cap(pix):
    """Snover's cone as snow: white where the light falls (the right), pale blue to the left, a ragged lower edge."""
    edge = [30, 31, 33, 35, 33, 31, 30, 30, 31, 33, 35, 34, 32, 30, 30, 32, 34, 35, 33, 31]
    for y in range(37):
        for x in range(64):
            if pix[y][x] in (1, 2, 5) and y <= edge[x % len(edge)]:
                light = x - 32 + (20 - y) * 0.3
                if pix[y][x] == 2:                        # the drawn creases stay, lighter
                    pix[y][x] = 1 if light < 0 else 5
                else:
                    pix[y][x] = 3 if light > -7 else 5


COAL = ((29, 15, 9), (38, 22, 8), (23, 24, 9), (28, 37, 10), (40, 29, 7), (17, 33, 8), (42, 42, 10), (14, 46, 9),
        (30, 50, 8), (49, 50, 7))


def seams(pix):
    """Coalossal: the fire inside shows in the joints under and beside the coal blocks."""
    for n, (x, y, w) in enumerate(COAL):
        joint = [(x - 1, y + 5), (x + 1, y + 7), (x + w // 2, y + 8), (x + w - 1, y + 7), (x + w + 1, y + 4)]
        lines(pix, 10, "123469A", joint)
        lines(pix, 11, "12346A", joint[1:4] if n % 2 else joint[2:])
        x1, y1 = joint[2]
        if 0 <= y1 < 64 and pix[y1][x1] == 11:
            pix[y1][x1] = 12
    for path in ([(34, 20), (32, 24), (34, 29), (32, 35)], [(38, 36), (40, 40), (39, 45)], [(24, 40), (26, 45), (24, 50)]):
        lines(pix, 11, "12346A", path)


def blocks(pix):
    """Coalossal: the heap as separate coal blocks, each lit on top and on its right."""
    for x, y, w in COAL:
        pix[:] = touch(pix, [("poly", 3, "146", [(x, y + 2), (x + 2, y), (x + w - 2, y), (x + w, y + 3), (x + w - 2, y + 2),
                                                 (x + 3, y + 2), (x + 1, y + 4)]),
                             ("line", 2, "3", [(x + 2, y), (x + w - 2, y), (x + w, y + 3)]),
                             ("line", 1, "46", [(x + 1, y + 7), (x + w - 1, y + 7), (x + w + 1, y + 4)])])


def facets(pix):
    """Avalugg's slope: cut ice, long shade planes with a white edge along each."""
    pix[:] = touch(pix, [
        ("poly", 3, "12", [(16, 41), (22, 37), (20, 44), (10, 50), (6, 50)]),
        ("poly", 3, "12", [(29, 32), (36, 26), (32, 35), (24, 43), (23, 40)]),
        ("poly", 3, "12", [(42, 19), (47, 17), (44, 23), (37, 29), (38, 25)]),
        ("poly", 4, "3", [(19, 41), (12, 49), (20, 44)]),
        ("poly", 4, "3", [(32, 32), (26, 40), (32, 36)]),
        ("poly", 4, "3", [(45, 20), (40, 27), (44, 23)]),
        ("line", 1, "234", [(23, 37), (21, 44), (14, 50)]),
        ("line", 1, "234", [(37, 26), (33, 35), (27, 42)]),
        ("line", 1, "234", [(48, 17), (45, 23), (40, 28)]),
        ("line", 4, "3", [(8, 51), (30, 51)]),
    ])


def zipper(pix):
    """Banette: the mouth's zipper carried round the back of the head, two rows of teeth and a pull, and the eye."""
    path = [(52, 30), (49, 32), (46, 34), (42, 35), (38, 36), (34, 37), (30, 36), (26, 36), (22, 35), (19, 34)]
    mask = Image.new("1", (64, 64))
    ImageDraw.Draw(mask).line(path, fill=1)
    for x in range(64):
        for y in range(64):
            if mask.getpixel((x, y)):
                for dy, index in ((-2, 11), (-1, 13 if x % 3 != 2 else 11), (0, 11), (1, 12 if x % 3 != 0 else 11), (2, 11)):
                    if pix[y + dy][x]:
                        pix[y + dy][x] = index
    pix[:] = touch(pix, [("stamp", 14, 32, [".BBBB.", "BFFDDB", "BFBBDB", ".BDDB.", "..BB..", "..BDB.", "..BFB.", "..BBB."]),
                         ("stamp", 48, 21, ["..77..", ".7AA7.", "7A99A7", "7A9AA7", ".7AA7.", "..77.."])])


def plates(pix):
    """Golem's shell: each plate lit along its top and left seam and shaded along its bottom and right one."""
    old = [row[:64] for row in pix[:64]]
    tones = [6, 7, 8, 9]
    at = lambda x, y: old[y][x] if 0 <= x < 64 and 0 <= y < 64 else 0
    seam = lambda x, y: at(x, y) in (0, 15)
    for y in range(64):
        for x in range(64):
            if old[y][x] in (6, 7, 8):
                n = tones.index(old[y][x])
                if seam(x, y - 1):
                    n -= 2
                elif seam(x - 1, y) or seam(x, y - 2) or seam(x - 1, y - 1):
                    n -= 1
                elif seam(x, y + 1) or seam(x + 1, y) or seam(x, y + 2):
                    n += 1
                pix[y][x] = tones[max(0, min(3, n))]


def faces(pix):
    """Graveler: rock faces (light, a lighter upper left edge, a shadow below) and the cracks between them."""
    for points in GRAVEL_FACES:
        mask = Image.new("1", (64, 64))
        ImageDraw.Draw(mask).polygon(points, fill=1, outline=1)
        inside = {(x, y) for y in range(64) for x in range(64) if mask.getpixel((x, y))}
        for x, y in inside:
            if pix[y][x] in (3, 4):
                pix[y][x] = 5 if (x, y - 1) not in inside else 4
        for x, y in inside:
            for dx, dy, index in ((0, 1, 1), (1, 0, 2), (0, 2, 2), (1, 1, 2)):
                if (x + dx, y + dy) not in inside and pix[y + dy][x + dx] == 3:
                    pix[y + dy][x + dx] = index
    for path in GRAVEL_CRACKS:
        lines(pix, 2, "34", path)


def lit_edge(pix, index, over, edge, steps):
    """Paint `index` on the pixels of `over` that have an edge colour at one of the steps (dx, dy) from them."""
    old = [row[:64] for row in pix[:64]]
    for y in range(64):
        for x in range(64):
            if old[y][x] in over and any(0 <= x + dx < 64 and 0 <= y + dy < 64 and old[y + dy][x + dx] in edge
                                         for dx, dy in steps):
                pix[y][x] = index


def ear_light(pix):
    """Noibat's back: a lit edge up the left side of both ears and over their tops."""
    head = [row[:] for row in pix[32:]]                                       # the neck and body stay as they are
    lit_edge(pix, 5, (4, 2), (0, 1, 3), ((-1, 0), (-2, 0), (0, -1)))
    pix[32:] = head


def ghost_light(pix):
    """Duskull's back: a violet light round the upper left of the body, and on the top of each fold."""
    lit_edge(pix, 4, (1, 2, 3), (0, 5), ((-1, 0), (0, -1), (-2, 0), (0, -2)))


RUFF_LOCKS = ((15, 35), (21, 37), (27, 34), (33, 37), (39, 35), (45, 37), (51, 36), (18, 41), (30, 42), (42, 42),
              (24, 44), (36, 45), (48, 43))


def ruff(pix):
    """Perrserker's ruff: hanging locks of fur, each a light strand with its shadow beside it."""
    for x, y in RUFF_LOCKS:
        lines(pix, 2, "5", [(x, y), (x + 1, y + 2), (x + 1, y + 4)])
        lines(pix, 1, "5", [(x + 1, y), (x + 2, y + 2), (x + 2, y + 4)])
    lit_edge(pix, 2, (5,), (0, 3), ((-1, 0), (0, -1)))


SWALLOW_FEATHERS = ((31, 25), (41, 26), (27, 32), (37, 33), (45, 34), (20, 39), (31, 40), (41, 41), (17, 47), (26, 47),
                    (36, 48), (44, 49), (31, 54))


def feathers(pix):
    """Swellow's back: rows of feather tips, lit, each with its shadow below; only the plain blue takes them."""
    for x, y in SWALLOW_FEATHERS:
        lines(pix, 4, "5", [(x, y), (x + 1, y + 2), (x + 3, y + 3), (x + 5, y + 2), (x + 6, y)])
        lines(pix, 1, "5", [(x, y + 1), (x + 1, y + 3), (x + 3, y + 4), (x + 5, y + 3), (x + 6, y + 1)])


RULES = {"PLATES": [plates], "FACES": [faces], "EARLIGHT": [ear_light], "GHOSTLIGHT": [ghost_light], "RUFF": [ruff],
         "FEATHERS": [feathers],
         "SNOW": [snow], "SPIKES": [spikes], "SNOW+SPIKES": [snow, spikes], "UNDER4": [under4], "FLEECE": [fleece], 
         "DARKNOSE": [dark_nose],
         "MUSCLE": [muscle], "MUSCLE+BELT": [muscle, belt], "SPINE": [spine], "CAP": [cap], "SEAMS": [seams],
         "BLOCKS": [blocks], "BLOCKS+SEAMS": [blocks, seams], "FACETS": [facets],
         "ZIPPER": [zipper]}


def near(x, y, reach):
    for dy in range(-reach, reach + 1):
        for dx in range(-reach, reach + 1):
            if abs(dx) + abs(dy) <= reach and 0 <= x + dx < 64 and 0 <= y + dy < 64:
                yield x + dx, y + dy


def touch(rows, ops):
    """A copy of the picture with the ops done (ops draw in the first 64x64 frame; a rule may also draw below)."""
    pix = [list(r) for r in rows]
    if isinstance(ops, str):
        for rule in RULES[ops]:
            rule(pix)
        return pix
    for op in ops:
        kind = op[0]
        if kind == "stamp":
            _, x0, y0, stamp = op
            for dy, line in enumerate(stamp):
                for dx, ch in enumerate(line):
                    if ch != "." and 0 <= x0 + dx < 64 and 0 <= y0 + dy < 64:
                        pix[y0 + dy][x0 + dx] = int(ch, 16)
            continue
        _, index, over, points = op
        mask = Image.new("1", (64, 64))
        draw = ImageDraw.Draw(mask)
        if kind == "poly":
            draw.polygon(points, fill=1, outline=1)
        elif kind == "line":
            draw.line(points, fill=1)
        else:
            draw.point(points, fill=1)
        allowed = range(16) if over == "" else range(1, 16) if over == "*" else {int(c, 16) for c in over}
        for y in range(64):
            for x in range(64):
                if mask.getpixel((x, y)) and pix[y][x] in allowed:
                    pix[y][x] = index
    return pix


def back_of(rows, variant):
    """The back picture of a look: the rule named in "after" first, then the look's own "back"."""
    if "after" in variant:
        rows = touch(rows, variant["after"])
    return touch(rows, variant.get("back", []))


# --- a species and its looks ------------------------------------------------
def files(species):
    folder = rich.GFX / LOOKS[species].get("folder", species)
    front = folder / ("anim_front.png" if (folder / "anim_front.png").exists() else "front.png")
    return folder, front, folder / "back.png"


def look(species, key):
    if key == "Now":
        return {"key": "Now", "label": "as it is today", "palette": {}}
    for variant in LOOKS[species]["variants"]:
        if variant["key"] == key:
            return variant
    sys.exit(f"{species}: no look {key}")


def made(species, key):
    """(normal.pal of the look, its front rows, its back rows, the palette the game would load)."""
    folder, front_file, back_file = files(species)
    variant = look(species, key)
    old = rich.read_pal(folder / "normal.pal")
    pal = old + [(0, 0, 0)] * (16 - len(old))
    for index, colour in variant["palette"].items():
        pal[index] = colour
    front = touch(rich.pixels(front_file), variant.get("front", []))
    back = back_of(rich.pixels(back_file), variant)

    pictures = [front, back] + [rich.pixels(p) for p in (folder / "anim_frontf.png", folder / "backf.png") if p.exists()]
    today = {i for p in (front_file, back_file) for row in rich.pixels(p) for i in row}
    for index in {i for rows in pictures for row in rows for i in row} - today:
        # a slot the pictures start to use must have a colour of this look and, for shiny ones, a named one
        if index and index in variant["palette"] and index not in variant.get("shiny", {}):
            sys.exit(f"{species} {key}: colour {index} is new and has no shiny entry")

    count = [0] * 16
    for rows in (front, back):
        for row in rows[:64]:
            for i in row[:64]:
                count[i] += 1
    count[0] = 0
    used = {i for rows in pictures for row in rows for i in row if i}
    return pal, front, back, rich.richer(pal, count, used)[0]


# --- what the game draws ----------------------------------------------------
def rim_colour(type_name):
    text = (APP / "src/monotype/data/rim_colors.h").read_text()
    found = re.search(r"\[TYPE_%s\]\s*=\s*RIM_RGB\((\d+), (\d+), (\d+)\)" % type_name, text)
    return tuple(int(v) for v in found.groups())


def five(colour):
    return tuple(v >> 3 for v in colour)


def with_rim(back, palette, colour):
    """rim.c: take a palette entry the picture does not use (or merge the closest two), draw the rim with it."""
    pix = [row[:64] for row in back[:64]]
    pal = list(palette) + [(0, 0, 0)] * (16 - len(palette))
    count = [sum(row.count(i) for row in pix) for i in range(16)]
    free = [a for a in range(15, 0, -1) if not count[a]]
    if free:
        index = free[0]
    else:
        cost = lambda a, b: sum((p - q) ** 2 for p, q in zip(five(pal[a]), five(pal[b]))) * count[a]
        index, to = min(((a, b) for a in range(1, 16) for b in range(1, 16) if a != b), key=lambda ab: cost(*ab))
        pix = [[to if i == index else i for i in row] for row in pix]
    out = [row[:] for row in pix]
    for y in range(64):
        for x in range(64):
            if not pix[y][x]:
                if any(0 <= a < 64 and 0 <= b < 64 and pix[b][a] for a, b in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))):
                    out[y][x] = index
            elif y == 0 or x == 0 or x == 63:
                out[y][x] = index
    pal[index] = colour
    return out, pal


def sprite(rows, palette):
    img = Image.new("RGBA", (64, 64))
    for y in range(64):
        for x in range(64):
            if rows[y][x]:
                img.putpixel((x, y), rich.screen(palette[rows[y][x]]) + (255,))
    return img


def background(name):
    folder = APP / "graphics/battle_environment" / name
    pal = rich.read_pal(folder / "palette.pal")
    tiles = rich.pixels(folder / "tiles.png")
    across = len(tiles[0]) // 8
    data = (folder / "map.bin").read_bytes()
    img = Image.new("RGB", (240, 160))
    for row in range(20):
        for col in range(30):
            entry = struct.unpack_from("<H", data, (row * 32 + col) * 2)[0]
            tile, bank = entry & 0x3FF, (entry >> 12) - 2
            for y in range(8):
                for x in range(8):
                    sx = 7 - x if entry & 0x400 else x
                    sy = 7 - y if entry & 0x800 else y
                    index = tiles[tile // across * 8 + sy][tile % across * 8 + sx]
                    if 0 <= bank < len(pal) // 16:
                        img.putpixel((col * 8 + x, row * 8 + y), rich.screen(pal[bank * 16 + index]))
    return img


def back_offset(species):
    name = species.upper()
    for path in sorted((APP / "src/data/pokemon/species_info").glob("gen_*_families.h")):
        text = path.read_text()
        start = re.search(r"\[SPECIES_%s\]\s*=" % name, text)
        if start:
            line = re.compile(r"\.backPicYOffset = (?:P_GBA_STYLE_SPECIES_GFX \? \d+ : )?(\d+)").search(text, start.end())
            return int(line.group(1))
    sys.exit(f"{species}: no backPicYOffset")


BACKGROUNDS = {}


def scene(species, key, ground, type_name=None):
    """The player's side of the battle screen: x 36-108, y 48-112 (the text box starts at 112). No ground: dark."""
    if ground not in BACKGROUNDS:
        BACKGROUNDS[ground] = background(ground) if ground else Image.new("RGB", (240, 160), (40, 40, 56))
    pal, _, back, loaded = made(species, key)
    rows, rimmed = with_rim(back, loaded, rim_colour(type_name or LOOKS[species]["type"]))
    screen = BACKGROUNDS[ground].copy()
    pic = sprite(rows, rimmed)
    screen.paste(pic, (40, 48 + back_offset(species)), pic)
    return screen.crop((36, 48, 108, 112))


def front_card(species, key):
    _, front, _, loaded = made(species, key)
    card = Image.new("RGB", (64, 64), (236, 236, 228))
    pic = sprite(front, loaded)
    card.paste(pic, (0, 0), pic)
    return card


# --- the sheets -------------------------------------------------------------
def font(size):
    for name in ("DejaVuSansCondensed-Bold.ttf", "DejaVuSans-Bold.ttf"):
        for folder in ("/usr/share/fonts/truetype/dejavu/", ""):
            try:
                return ImageFont.truetype(folder + name, size)
            except OSError:
                pass
    return ImageFont.load_default(size)


def wrap(draw, text, face, width):
    lines = [""]
    for word in text.split():
        tried = (lines[-1] + " " + word).strip()
        if draw.textlength(tried, font=face) <= width or not lines[-1]:
            lines[-1] = tried
        else:
            lines.append(word)
    return lines


def big(img, scale):
    return img.resize((img.width * scale, img.height * scale), Image.NEAREST)


INK, PAPER, COLUMN, EDGE = (24, 24, 32), (255, 255, 255), 304, 16
CAPTION = ("Back: as in battle (the build's richer colours and the type rim, drawn by the game's own rules), on the "
           "real tall grass background and a flat dark one, without battle boxes. Front: as in the summary (no rim). "
           "Shiny colours stay; pixel touches would show on shiny ones too (not drawn).")


def sheet(species):
    keys = ["Now"] + [v["key"] for v in LOOKS[species]["variants"]]
    width = COLUMN * len(keys) + EDGE
    probe = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    text = font(32)
    labels = [wrap(probe, look(species, k)["label"], text, COLUMN - EDGE) for k in keys]
    label_height = max(len(lines) for lines in labels) * 38 + 12
    caption = wrap(probe, CAPTION, font(28), width - 2 * EDGE)
    height = 90 + 52 + 256 + label_height + 40 + 128 + 40 + 256 + 24 + len(caption) * 34 + 16
    img = Image.new("RGB", (width, height), PAPER)
    draw = ImageDraw.Draw(img)
    draw.text((EDGE, 16), f"{LOOKS[species]['name']}  ({LOOKS[species]['type'].title()} team)", font=font(52), fill=INK)
    for n, key in enumerate(keys):
        x, y = EDGE + n * COLUMN, 90
        draw.text((x + 144, y + 24), key, font=font(40), fill=INK, anchor="mm")
        y += 52
        img.paste(big(scene(species, key, "tall_grass"), 4), (x, y))
        y += 256 + 8
        for i, line in enumerate(labels[n]):
            draw.text((x, y + i * 38), line, font=text, fill=INK)
        y += label_height - 8
        draw.text((x + 144, y + 18), "on dark", font=font(26), fill=(100, 100, 110), anchor="mm")
        y += 40
        img.paste(big(scene(species, key, None), 2), (x + 72, y))
        y += 128
        draw.text((x + 144, y + 22), "front", font=font(26), fill=(100, 100, 110), anchor="mm")
        y += 40
        img.paste(big(front_card(species, key), 4), (x + 16, y))
    for i, line in enumerate(caption):
        draw.text((EDGE, height - 16 - (len(caption) - i) * 34), line, font=font(28), fill=(70, 70, 80))
    return img


def sheet_beside(species):
    """For a look that must go with another Pokemon: every back plain and on two battlefields, and the other's own."""
    entry, other = LOOKS[species], LOOKS[species]["beside"]
    columns = [(species, key) for key in ["Now"] + [v["key"] for v in entry["variants"]]] + [(other, "Now")]
    width = COLUMN * len(columns) + 2 * EDGE
    probe = ImageDraw.Draw(Image.new("RGB", (1, 1)))
    text = font(26)
    labels = [wrap(probe, look(s, k)["label"], text, COLUMN - 2 * EDGE) for s, k in columns]
    labels[-1] = wrap(probe, "for comparison: the look picked before, in the game", text, COLUMN - 2 * EDGE)
    caption = wrap(probe, "Backs with the build's richer colours. In battle: put together from the game's own backgrounds "
                   "and its rules for the place and the type rim, down to the text box; not a screenshot. The front "
                   "does not change in any look.", font(24), width - 2 * EDGE)
    top = 140 + max(len(lines) for lines in labels) * 32 + 12
    rows = [("back picture", 256), ("battle: Steel team, grass", 256), ("battle: Ground team, cave", 256), ("front", 256)]
    img = Image.new("RGB", (width, top + sum(h + 44 for _, h in rows) + len(caption) * 30 + 24), PAPER)
    draw = ImageDraw.Draw(img)
    draw.text((EDGE, 14), entry["name"] + ": back picture", font=font(46), fill=INK)
    draw.rectangle((EDGE + COLUMN * (len(columns) - 1) - 8, 76, width - 1, img.height - len(caption) * 30 - 24), fill=(232, 236, 244))
    for n, (name, key) in enumerate(columns):
        x, y = EDGE + n * COLUMN, top
        draw.text((x + 144, 108), key if name == species else "Ordinary", font=font(40), fill=INK, anchor="mm")
        for i, line in enumerate(labels[n]):
            draw.text((x + 4, 140 + i * 32), line, font=text, fill=INK)
        _, _, back, loaded = made(name, key)
        plain = Image.new("RGB", (72, 64), (200, 208, 200))
        pic = sprite(back, loaded)
        plain.paste(pic, (4, 8), pic)
        own = "GROUND" if name == other else "STEEL"
        front = Image.new("RGB", (72, 64), (236, 236, 228))
        front.paste(front_card(name, key), (4, 0))
        for (title, height), pane in zip(rows, (plain, scene(name, key, "tall_grass", own), scene(name, key, "cave", "GROUND"), front)):
            if name == other:
                title = title.replace("Steel", "Ground")
            draw.text((x + 4, y + 8), title, font=font(18), fill=(80, 80, 96))
            img.paste(big(pane, 4), (x, y + 34))
            y += height + 44
    for i, line in enumerate(caption):
        draw.text((EDGE, img.height - 14 - (len(caption) - i) * 30), line, font=font(24), fill=(70, 70, 80))
    return img


def overview(names):
    cell_w, cell_h = 216 * 2 + 40, 192 + 110
    species = list(names or LOOKS)
    img = Image.new("RGB", (cell_w * 4 + EDGE, cell_h * ((len(species) + 3) // 4) + EDGE), PAPER)
    draw = ImageDraw.Draw(img)
    for n, name in enumerate(species):
        x, y = EDGE + n % 4 * cell_w, EDGE + n // 4 * cell_h
        best = LOOKS[name]["best"]
        draw.text((x, y), LOOKS[name]["name"], font=font(46), fill=INK)
        for i, key in enumerate(("Now", best)):
            img.paste(big(scene(name, key, "tall_grass"), 3), (x + i * 224, y + 58))
            draw.text((x + i * 224 + 108, y + 58 + 192 + 20), key, font=font(34), fill=INK, anchor="mm")
    return img


def sheets(out, names):
    for name in names:
        if name in IN_GAME:
            sys.exit(f"{name}: look {IN_GAME[name]} is in the game already; its other looks were written for the old pictures")
    names = names or [name for name in LOOKS if name not in IN_GAME]
    out.mkdir(parents=True, exist_ok=True)
    for name in names:
        (sheet_beside if "beside" in LOOKS[name] else sheet)(name).save(out / f"{name}.png")
        print(out / f"{name}.png")
    if len(names) != 1:
        overview(names).save(out / "overview.png")
        print(out / "overview.png")


# --- writing a look into the game -------------------------------------------
def write_pal(path, colours):
    newline = "\r\n" if b"\r\n" in path.read_bytes() else "\n"
    lines = ["JASC-PAL", "0100", str(len(colours))] + ["%d %d %d" % c for c in colours]
    path.write_bytes((newline.join(lines) + newline).encode())


def write_png(path, rows, palette):
    """The pixels and the palette into an indexed PNG, keeping its size and bit depth."""
    depth = path.read_bytes()[24]
    with Image.open(path) as old:
        img = old.copy()
        keep = {"transparency": old.info["transparency"]} if "transparency" in old.info else {}
    for y, row in enumerate(rows):
        for x, index in enumerate(row):
            img.putpixel((x, y), index)
    img.putpalette([v for colour in palette for v in colour])
    img.save(path, bits=depth, **keep)


def apply(species, key):
    if species not in LOOKS or key == "Now":
        sys.exit(__doc__)
    if species in IN_GAME:
        sys.exit(f"{species}: look {IN_GAME[species]} is in the game already")
    variant = look(species, key)
    folder, front_file, back_file = files(species)
    pal, front, back, _ = made(species, key)
    old = rich.read_pal(folder / "normal.pal")
    size = max([len(old)] + [i + 1 for i in variant["palette"]])
    shiny = rich.read_pal(folder / "shiny.pal")
    shiny += [(0, 0, 0)] * (size - len(shiny))
    for index, like in variant.get("shiny", {}).items():
        shiny[index] = like if isinstance(like, tuple) else shiny[like]
    pictures = [(front_file, front, "front"), (back_file, back, "back")]
    # a female with pictures of her own takes the same touches
    female_front, female_back = folder / "anim_frontf.png", folder / "backf.png"
    if female_front.exists():
        pictures.append((female_front, touch(rich.pixels(female_front), variant.get("front", [])), "front"))
    if female_back.exists():
        pictures.append((female_back, back_of(rich.pixels(female_back), variant), "back"))
    for path, rows, ops in pictures:
        if ops in variant:
            write_png(path, rows, pal[:size])
            print("wrote", path)
    write_pal(folder / "normal.pal", pal[:size])
    print("wrote", folder / "normal.pal")
    if "shiny" in variant:
        write_pal(folder / "shiny.pal", shiny)
        print("wrote", folder / "shiny.pal")


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--sheet":
        sheets(Path(sys.argv[2]), sys.argv[3:])
    elif len(sys.argv) == 4 and sys.argv[1] == "--apply":
        apply(sys.argv[2].lower(), sys.argv[3].upper())
    else:
        sys.exit(__doc__)
