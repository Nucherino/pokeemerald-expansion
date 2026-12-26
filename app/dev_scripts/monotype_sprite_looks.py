#!/usr/bin/env python3
"""Monotype: other looks for twelve Pokemon's battle pictures (tickets SPR-004, SPR-005, SPR-006).

Each look is data below: a few colours of normal.pal, and where a recolour is not enough, a few pixel touches.

    python3 app/dev_scripts/monotype_sprite_looks.py --sheet OUT [species ...]   comparison sheets and overview.png
    python3 app/dev_scripts/monotype_sprite_looks.py --apply SPECIES VARIANT     write one look into the game

The sheet draws what the game draws: the palette through monotype_rich_palettes.py (as the build does), 5 bits a
channel, and on the back the rim of src/monotype/rim.c, on the real tall grass background. The front has
no rim, as in the summary. No battle boxes, and no screen filter.

--apply writes normal.pal and the touched pictures. shiny.pal is only given a value for a colour slot the look
starts to use (a copy of the shiny colour named in "shiny"), but the touches show on shiny ones too, since the
pictures are shared. Apply to a clean tree: the touches are written for today's pixels.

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
# "shiny": for a slot no picture uses today, the index whose shiny colour it takes.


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

# Beartic's ice: 7 dark, 8 mid, 9 light, 5 the glint
CREST = [
    # three shards swept back from the top of the head
    ("poly", 9, "", [(31, 7), (26, 2), (33, 4), (31, 0), (37, 3), (38, 0), (41, 3), (40, 6), (35, 5)]),
    ("line", 7, "", [(31, 8), (26, 2), (33, 4), (31, 0), (37, 3), (38, 0), (41, 4), (40, 6), (35, 6), (31, 8)]),
    ("line", 5, "9", [(29, 4), (32, 6)]),
    ("line", 5, "9", [(32, 2), (35, 4)]),
    ("line", 5, "9", [(38, 2), (39, 4)]),
]

LOOKS = {
    "dugtrio": {"name": "Dugtrio", "type": "GROUND", "best": "B", "variants": [
        {"key": "A", "label": "warm light brown, lit tops, dark seams", "palette": DUG_WARM, "back": DUG_LIGHT},
        {"key": "B", "label": "A, and broken soil along the bottom", "palette": DUG_WARM, "back": DUG_LIGHT + SOIL},
        {"key": "C", "label": "B, and a nose tip on two heads", "palette": DUG_WARM,
         "back": DUG_LIGHT + stamps(NOSE, (46, 21), (55, 34)) + SOIL},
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


RULES = {"SNOW": [snow], "SPIKES": [spikes], "SNOW+SPIKES": [snow, spikes], "UNDER4": [under4], "FLEECE": [fleece], "DARKNOSE": [dark_nose]}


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


# --- a species and its looks ------------------------------------------------
def files(species):
    folder = rich.GFX / species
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
    back = touch(rich.pixels(back_file), variant.get("back", []))

    pictures = [front, back] + [rich.pixels(p) for p in (folder / "anim_frontf.png",) if p.exists()]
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


def scene(species, key, ground):
    """The player's side of the battle screen: x 36-108, y 48-112 (the text box starts at 112). No ground: dark."""
    if ground not in BACKGROUNDS:
        BACKGROUNDS[ground] = background(ground) if ground else Image.new("RGB", (240, 160), (40, 40, 56))
    pal, _, back, loaded = made(species, key)
    rows, rimmed = with_rim(back, loaded, rim_colour(LOOKS[species]["type"]))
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


def overview():
    cell_w, cell_h = 216 * 2 + 40, 192 + 110
    species = list(LOOKS)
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
    out.mkdir(parents=True, exist_ok=True)
    for name in names or LOOKS:
        sheet(name).save(out / f"{name}.png")
        print(out / f"{name}.png")
    if not names:
        overview().save(out / "overview.png")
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
    variant = look(species, key)
    folder, front_file, back_file = files(species)
    pal, front, back, _ = made(species, key)
    old = rich.read_pal(folder / "normal.pal")
    size = max([len(old)] + [i + 1 for i in variant["palette"]])
    shiny = rich.read_pal(folder / "shiny.pal")
    shiny += [(0, 0, 0)] * (size - len(shiny))
    for index, like in variant.get("shiny", {}).items():
        shiny[index] = shiny[like]
    for path, rows, ops in ((front_file, front, "front"), (back_file, back, "back")):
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
