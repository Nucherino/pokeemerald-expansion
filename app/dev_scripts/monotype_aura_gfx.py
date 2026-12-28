#!/usr/bin/env python3
"""Monotype (UI-027): the art of the aura behind the player's own Pokemon from Badge 6 on (src/monotype/aura.c).
Writes src/monotype/data/aura_gfx.h: the small pictures, the three colours of each type, and the number tables of the
three auras that follow the outline (Fire, Ghost, Electric). Dark's smoke (ANI-031) rises with the little clouds here.
The look was the owner's pick, from drawings.
Run from the repo root: python3 app/dev_scripts/monotype_aura_gfx.py     (no packages needed)
--show prints every picture as text and writes nothing.

A picture is at most 16 pixels wide. '.' is transparent, a the light colour, b the middle one, c the dark one."""
import math
import os
import random
import sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))  # paths are from app/
OUT = "src/monotype/data/aura_gfx.h"

# Light, middle, dark; 5 bits a channel.
COLORS = {
    "NORMAL":   ((31, 31, 26), (31, 26, 15), (25, 18, 9)),
    "FIGHTING": ((31, 25, 10), (31, 9, 4), (18, 2, 2)),
    "FLYING":   ((31, 31, 31), (18, 24, 31), (8, 12, 24)),
    "POISON":   ((23, 31, 4), (26, 9, 29), (11, 1, 16)),
    "GROUND":   ((29, 21, 9), (20, 12, 3), (12, 7, 2)),
    "ROCK":     ((26, 24, 20), (18, 15, 11), (8, 6, 5)),
    "BUG":      ((31, 31, 18), (23, 29, 0), (4, 8, 0)),
    "GHOST":    ((31, 28, 31), (21, 12, 29), (9, 4, 16)),
    "STEEL":    ((31, 31, 31), (16, 19, 23), (5, 7, 12)),
    "FIRE":     ((31, 28, 4), (31, 19, 2), (31, 7, 0)),
    "WATER":    ((28, 31, 31), (7, 21, 31), (1, 9, 22)),
    "GRASS":    ((24, 31, 8), (12, 24, 3), (3, 13, 2)),
    "ELECTRIC": ((31, 31, 27), (31, 28, 0), (14, 8, 0)),
    "PSYCHIC":  ((31, 27, 29), (31, 11, 20), (18, 3, 11)),
    "ICE":      ((31, 31, 31), (11, 28, 31), (2, 13, 23)),
    "DRAGON":   ((31, 26, 6), (15, 11, 31), (6, 3, 18)),
    "DARK":     ((21, 17, 27), (10, 7, 14), (4, 3, 7)),
    "FAIRY":    ((31, 31, 31), (31, 17, 26), (23, 5, 16)),
}

PICTURES = {
    # Normal: soft light
    "ORB_FULL": "..ccc.. .cbbbc. cbaaabc cbaaabc cbaaabc .cbbbc. ..ccc..",
    "ORB_SMALL": ".cc. cbbc cbbc .cc.",
    "ORB_BRIGHT": "...cc... .ccbbcc. .cbaabc. cbaaaabc cbaaaabc .cbaabc. .ccbbcc. ...cc...",
    # Fighting: heat lines
    "HEAT_LEFT": "..cc. .cbc. .cbc. cbc.. cac.. cac.. .cac. .cbc. .cbc. .cbc. cbc.. cc...",
    "HEAT_RIGHT": ".cc.. .cbc. .cbc. ..cbc ..cac ..cac .cac. .cbc. .cbc. .cbc. ..cbc ...cc",
    "HEAT_SMALL": ".cc. cbc. cac. .cac .cbc cbc. cc..",
    # Flying: wind streaks
    "WIND_CURL": "..........cccc.. ..cccccccc.aaac. ccaaaaaaaac..cac .cccccccccaccac. ...........ccc..",
    "WIND_LONG": "...cccccccc. ccaaaaaaaaac .cccbbbbbcc. ....ccccc...",
    "WIND_SMALL": "..ccccc. ccaaaaac ..ccccc.",
    # ANI-032: the two streaks rippling, their tails down
    "WIND_CURL_RIPPLE": "..........cccc.. .....ccccc.aaac. ..cccaaaaac..cac ccaaacccccaccac. .ccc.......ccc..",
    "WIND_LONG_RIPPLE": ".......cccc. ...cccaaaaac ccaaabbbbcc. .ccccccc....",
    # Poison: stingers up, up-left and left; mirrored for the other side
    "STING_UP": "..c.. ..a.. .cac. .cac. .cbc. cbbbc cbbbc .ccc.",
    "STING_DIAGONAL": "c....... .a...... ..aac... ..caac.. ...cbbc. ...cbbbc ....cbbc .....cc.",
    "STING_SIDE": "......cc. ...cccbbc caaaabbbc ...cccbbc ......cc.",
    "VENOM": ".cc. caac caac .cc.",  # ANI-032: the drop that leaves a stinger's tip
    # Ground: rising dust
    "DUST_SMALL": "...b.b... ..babab.. .baaaaab. babaaabab .b.bbb.b. ..c...c..",
    "DUST_CLOUD": "....b.b.b.... ..bbababab... .baaaaaaaabb. babaaabaaaaab .baabbbaaaab. b.bbbbbbbbb.b .b.b.b.b.b.b. ..c...c...c..",
    "DUST_THIN": ".b.b.....b. bab.b...... .b.b..b.b.. ...c.bab... .....b.b..c",
    # Rock: floating stones
    "STONE_LARGE": "...cccc.. ..caaaac. .caaaabbc caaabbbbc cabbbbbbc cbbbcbbbc .cbbbcbc. ..cccccc.",
    "STONE": "..ccc.. .caaac. caaabbc cabbbbc cbbbbc. .cccc..",
    "STONE_SMALL": ".cc. caac cbbc .cc.",
    # ANI-032: the same three tumbled, in the same order
    "STONE_LARGE_TURNED": "..cccc.. .caaacc. caaaaabc caaabbbc caabbbbc cabbcbbc cbbbbcbc .cbbbbc. ..cccc..",
    "STONE_TURNED": ".ccc.. caaac. caabbc cabcbc cbbbbc .cbbc. ..cc..",
    "STONE_SMALL_TURNED": ".c.. cac. cabc .cc.",
    # Bug: butterflies, wings open and shut
    "BUTTERFLY_OPEN": "...c.....c... ....c...c.... .ccc.c.c.ccc. cbbbc.c.cbbbc cbaabcccbaabc cbaabcccbaabc .cbbbbcbbbbc. "
                      "..cccbcbccc.. ..cbbbcbbbc.. ..cbabcbabc.. ...cc...cc...",
    "BUTTERFLY_SHUT": "...c...c... ....c.c.... ...cc.cc... ..cbbcbbc.. ..cbacabc.. ..cbacabc.. ...cbcbc... ...cbcbc... ....c.c....",
    # Steel: nuts; the gleam in two places, and on edge
    "NUT": "...ccccc... ..caabbbc.. .caabbbbbc. cabbcccbbbc cbbc...cbbc cbbbcccbbbc .cbbbbbbbc. ..cbbbbbc.. ...ccccc...",
    "NUT_GLEAM": "...ccccc... ..cbbaabc.. .cbbbaabbc. cbbbcccaabc cbbc...cbbc cbbbcccbbbc .cbbbbbbbc. ..cbbbbbc.. ...ccccc...",
    "NUT_TURNED": "..ccc.. .cabbc. cabbbbc cbc.cbc cbc.cbc cbc.cbc cbbcbbc .cbbbc. ..ccc..",
    # Water: rising drops
    "DROP": "...c... ...c... ..cbc.. .cbbbc. cbabbbc cbabbbc cbbbbbc .cbbbc. ..ccc..",
    "DROP_SMALL": "..c.. .cbc. cbabc cbbbc .ccc.",
    # ANI-032: the two drops squashed, as they wobble on the way up
    "DROP_WOBBLE": "....c.... ...cbc... .ccbbbcc. cbabbbbbc cbaabbbbc .cbbbbbc. ..ccccc..",
    "DROP_SMALL_WOBBLE": "...c... .ccbcc. cbabbbc .ccccc.",
    # Grass: drifting leaves
    "LEAF_UP": ".....ccc ...ccaac ..caaabc .caabbac caabbbc. cabbbc.. cbbcc... c.......",
    "LEAF_FLAT": "........ ..ccccc. .caaaaac cabbbbbc cccccccc .cbbbbc. ..cccc.. ........",
    "LEAF_DOWN": "cc...... caac.... cabaac.. .cbbaac. ..cbbbac ...cbbbc ....ccbc ......cc",
    # Psychic: rings that widen
    "RING_SMALL": "..ccc.. .c...c. c.....c .c...c. ..ccc..",
    "RING": "...cccc... .ccbbbbcc. cbb....bbc cb......bc cbb....bbc .ccbbbbcc. ...cccc...",
    "RING_WIDE": "...bbbb... .bb....bb. b........b b........b .bb....bb. ...bbbb...",
    # Ice: frost crystals
    "FLAKE_STAR": "....c.... .c.cac.c. ..cbabc.. .cbcacbc. caaaaaaac .cbcacbc. ..cbabc.. .c.cac.c. ....c....",
    "FLAKE_CROSS": ".cc...cc. cac...cac ccacccacc ..cabac.. ..cbabc.. ..cabac.. ccacccacc cac...cac .cc...cc.",
    "FLAKE_SMALL": "..c.. .cac. caaac .cac. ..c..",
    # Dragon: scales, turning
    "SCALE": "..ccc.. .caaac. cabbbac cabbbac cbbabbc .cbbbc. .cbabc. ..cbc.. ...c...",
    "SCALE_EDGE": "..c.. .cac. cabac cbabc cbbbc .cbc. .cbc. ..c..",
    "SCALE_TILTED": "...cccc ..caabc .cabbac cabbbac cbbabc. cbbbbc. cbbcc.. ccc....",
    # Dark: little clouds
    "CLOUD": "...aaa... .aabbbaa. abbccbbba abbbbccbb cbbbbbbbc .ccbbbcc.",
    "CLOUD_TWO": ".aaa..... abbbaaa.. abccbbbaa abbbbbccb cbbbbbbbc .ccc.ccc.",
    "CLOUD_SMALL": ".aaa. abbba abcbb cbbbc .ccc.",
    # Fairy: stars and hearts
    "STAR": "....c.... ...cac... ...cac... .cccbccc. caabaabac .cccbccc. ...cac... ...cac... ....c....",
    "STAR_SMALL": "..c.. .cac. cabac .cac. ..c..",
    "HEART": ".cc.cc. cabcbbc cabbbbc cbbbbbc .cbbbc. ..cbc.. ...c...",
}

FLAME_PERIOD = 40    # pixels after which the tongues of flame repeat: tall ones every 8, short ones every 5
FLAME_LONGEST = 19   # pixels
RADII = 32           # of the discs, in quarters of a pixel
SPARK_FRAMES, SPARK_POINTS, SPARK_ARCS = 5, 16, 4


def rows(text):
    lines = text.split()
    width = max(len(line) for line in lines)
    assert width <= 16
    return width, [sum(".abc".index(c) << (2 * x) for x, c in enumerate(line)) for line in lines]


def table(numbers, per_line=20):
    lines = [", ".join(str(n) for n in numbers[i:i + per_line]) for i in range(0, len(numbers), per_line)]
    return ",\n     ".join(lines)


def flame_lengths(phase):
    """Per column, how tall its flame is, out of 256 (a little more where two tongues meet)."""
    for x in range(FLAME_PERIOD):
        tall = abs(((x / 8.0 + phase) % 1.0) * 2 - 1)
        short = abs(((x / 5.0 - phase * 2) % 1.0) * 2 - 1)
        yield round(256 * ((1 - tall) ** 2.2 + 0.3 * (1 - short) ** 2))


def flame_sway(phase):
    for k in range(FLAME_LONGEST + 1):
        yield round(math.sin(k / 2.8 + phase * 2 * math.pi) * min(1.5, k / 5))


def half_widths(radius):
    """A disc's rows from its middle down: pixels to each side of the middle, -1 where there is none."""
    for dy in range(8):
        left = radius * radius - dy * dy
        yield int(math.sqrt(left)) if left >= 0 else -1


def spark(frame):
    """One picture of the crackling outline: how far out each corner lies (16ths of a pixel), where the arcs leave the
    outline (one of 48 places) and how long they are (16ths)."""
    draw = random.Random(71 + frame)
    corners = [round(16 * (1.5 + draw.random() if i % 2 == 0 else 3.5 + 2.5 * draw.random())) for i in range(SPARK_POINTS)]
    places = draw.sample(range(2, 46, 5), SPARK_ARCS)
    return corners, places, [round(16 * (9 + 6 * draw.random())) for _ in places]


def main():
    if "--show" in sys.argv:
        for name, text in PICTURES.items():
            print(name, *text.replace(".", " .").replace("a", " a").replace("b", " b").replace("c", " c").split("  "), sep="\n")
        return
    out = ["// Generated by dev_scripts/monotype_aura_gfx.py: the art of the aura behind the player's own Pokémon (aura.c).", ""]
    out += ["// Light, middle, dark.", "static const u16 sAuraColors[NUMBER_OF_MON_TYPES][3] =", "{"]
    for name, colors in COLORS.items():
        out.append(f"    [TYPE_{name}] = {{" + ", ".join("RGB(%d, %d, %d)" % c for c in colors) + "},")
    out += ["};", "", "enum AuraPictureId", "{"] + [f"    AURA_{name}," for name in PICTURES] + ["};", ""]
    out += ["// A row is 16 pixels of two bits, the leftmost in the lowest: 0 transparent, then the three colours.",
            "struct AuraPicture", "{", "    u8 width;", "    u8 height;", "    u32 rows[12];", "};", "",
            "static const struct AuraPicture sAuraPictures[] =", "{"]
    for name, text in PICTURES.items():
        width, lines = rows(text)
        assert len(lines) <= 12
        out.append(f"    [AURA_{name}] = {{{width}, {len(lines)}, {{" + ", ".join(f"0x{r:X}" for r in lines) + "}},")
    out += ["};", "", "// Fire. Per phase: each column's height, out of 256; and how far to the side the flame leans at each height.",
            f"#define FLAME_PERIOD  {FLAME_PERIOD}", f"#define FLAME_LONGEST {FLAME_LONGEST}",
            "static const u16 sFlameLengths[4][FLAME_PERIOD] =", "{"]
    out += [f"    {{{table(list(flame_lengths(p / 4)))}}}," for p in range(4)]
    out += ["};", "static const s8 sFlameSway[4][FLAME_LONGEST + 1] =", "{"]
    out += [f"    {{{table(list(flame_sway(p / 4)))}}}," for p in range(4)]
    out += ["};", "", "// Ghost. Discs by radius, in quarters of a pixel: from the middle row down, the pixels to each side; -1: no row.",
            f"#define RADII {RADII}", "static const s8 sDiscs[RADII][8] =", "{"]
    out += [f"    {{{table(list(half_widths(r / 4)))}}}," for r in range(RADII)]
    out += ["};", "", "// Electric: the pictures of the crackling outline. Distances in 16ths of a pixel.",
            f"#define SPARK_FRAMES {SPARK_FRAMES}", f"#define SPARK_POINTS {SPARK_POINTS}", f"#define SPARK_ARCS   {SPARK_ARCS}",
            "static const struct", "{", "    u8 corners[SPARK_POINTS];", "    u8 places[SPARK_ARCS];", "    u8 lengths[SPARK_ARCS];",
            "} sSparks[SPARK_FRAMES] =", "{"]
    for frame in range(SPARK_FRAMES):
        out.append("    {" + ", ".join("{" + table(part) + "}" for part in spark(frame)) + "},")
    out.append("};")
    with open(OUT, "w", encoding="utf-8") as file:
        file.write("\n".join(out) + "\n")
    print(OUT, len(PICTURES), "pictures")


if __name__ == "__main__":
    main()
