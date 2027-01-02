#!/usr/bin/env python3
"""Four looks of the way down on Route 111, for the owner to pick from. Proposals only: nothing in app/ is written.

    uv run --with pillow agents/work/ideas-1/ember-dig/pit_art.py     (after build.py, whose route plan it draws on)

Writes pit-a.png, pit-b.png, pit-c.png, pit-d.png, pit-d2.png (the whole scene at 3x) and pit-tiles.png (the bare squares at
8x), and counts the new tiles. D and D2 are no new art: a square
of the MirageTower tileset, and squares the General tileset has. Colours are read from the General tileset's palette files, which Route 111 has loaded: 05 (its sand),
03 (its cliffs and cave mouths), 02 (pit B only: wood and red). A square is two layers, as in the game: the sand below,
the pit above; each 8 by 8 tile of a layer keeps to one palette, which the script checks.
"""
import math
import sys

from PIL import Image, ImageDraw

sys.dont_write_bytecode = True
import build  # noqa: E402

PALS = build.ROOT / "app/data/tilesets/primary/general/palettes"


def palette(n):
    words = (PALS / f"{n:02d}.pal").read_text().split()[3:]
    return [tuple(int(v) for v in words[i * 3:i * 3 + 3]) for i in range(16)]


P5, P3, P2 = palette(5), palette(3), palette(2)
S4, S3, S2, S1 = P5[11], P5[12], P5[13], P5[14]
R0, R1, R2, R3, R4, R5, R6 = P3[8], P3[14], P3[13], P3[12], P3[11], P3[10], P3[9]
B0, B1, B2, B3 = P2[8], P2[6], P2[7], P2[5]
X0, X1 = P2[11], P2[10]


def sand_square():
    """The rippled sand square the ground there is made of (metatile 593), as the route draws it."""
    path = build.HERE / "route-111-part.txt"
    tiles = build.map_sketch.build(build.ROOT, path)[0]
    w, h, rgb = build.map_sketch.picture(tiles, 1, 1, [593])
    return Image.frombytes("RGB", (w, h), bytes(rgb))


SAND = sand_square()


class Pit:
    def __init__(self, across, down):
        self.across, self.down = across, down
        self.w, self.h = across * 16, down * 16
        self.low = {(x, y): SAND.getpixel((x % 16, y % 16)) for x in range(self.w) for y in range(self.h)}
        self.top = {}

    def sand(self, x, y, colour):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.low[x, y] = colour

    def put(self, x, y, colour):
        if 0 <= x < self.w and 0 <= y < self.h:
            self.top[x, y] = colour

    def box(self, x0, y0, x1, y1, colour):
        for y in range(y0, y1 + 1):
            for x in range(x0, x1 + 1):
                self.put(x, y, colour)

    def image(self):
        out = Image.new("RGB", (self.w, self.h))
        for at, colour in self.low.items():
            out.putpixel(at, self.top.get(at, colour))
        return out

    def count(self):
        """(squares, new 8 by 8 tiles), a tile and its mirror images counted once."""
        seen, new = set(), 0
        layers = (("sand", self.low), ("pit", self.top))
        for name, layer in layers:
            for ty in range(0, self.h, 8):
                for tx in range(0, self.w, 8):
                    tile = tuple(tuple(gba(layer.get((tx + x, ty + y))) for x in range(8)) for y in range(8))
                    colours = {c for row in tile for c in row if c is not None}
                    if name == "sand":
                        if all(tile[y][x] == gba(SAND.getpixel(((tx + x) % 16, (ty + y) % 16))) for y in range(8) for x in range(8)):
                            continue
                        allowed = (P5,)
                    else:
                        if not colours:
                            continue
                        allowed = (P3, P2)
                    assert any(colours <= {gba(c) for c in p[1:]} for p in allowed), f"{name} tile at {tx},{ty} mixes palettes: {colours}"
                    flips = {tile, tile[::-1], tuple(r[::-1] for r in tile), tuple(r[::-1] for r in tile[::-1])}
                    if not flips & seen:
                        seen.add(tile)
                        new += 1
        return self.across * self.down, new


def gba(colour):
    """A colour as the console holds it, 5 bits a channel: the rendered sand and the palette file then agree."""
    return None if colour is None else tuple(v >> 3 for v in colour)


def pit_a():
    """The usual: a hole with a sand rim closed all round, sand steps going down inside. Mirrored left and right."""
    p = Pit(3, 2)
    cx, cy = 23.5, 15.5

    def inside(x, y, grow=0.0):
        return math.hypot((x - cx) / (20.0 + grow), (y - cy) / (11.5 + grow)) <= 1

    for y in range(p.h):
        for x in range(p.w):
            if inside(x, y):
                p.put(x, y, R0)
                if not inside(x, y - 4):
                    p.put(x, y, R1)  # the far wall under the back rim
            elif inside(x, y, 4):  # the rim: a dark outer line, a light crown, a dark inner lip
                p.sand(x, y, S1 if not inside(x, y, 2.6) else S4 if inside(x, y, 1.2) is False else S1)
    # four steps: the nearest is the top one and lit, each further one narrower and darker
    for y0, height, half, tread, riser in ((22, 5, 12, R6, R4), (18, 4, 10, R4, R2), (15, 3, 8, R2, R1),
                                           (12, 3, 6, R1, R0)):
        for y in range(y0, y0 + height):
            for x in range(24 - half, 24 + half):
                if inside(x, y):
                    p.put(x, y, tread if y < y0 + max(1, height - 2) else riser)
    return p


def pit_b():
    """Magma's shaft: timber sunk into a sand lip, a ladder standing out of the hole, a red pennant at the corner."""
    p = Pit(3, 2)

    def rounded(x, y, x0, y0, x1, y1, r):
        dx, dy = max(x0 + r - x, 0, x - (x1 - r)), max(y0 + r - y, 0, y - (y1 - r))
        return x0 <= x <= x1 and y0 <= y <= y1 and dx * dx + dy * dy <= r * r + 1

    for y in range(p.h):  # the lip of thrown-up sand, in the sand layer
        for x in range(p.w):
            if rounded(x, y, 2, 7, 39, 31, 6):
                p.sand(x, y, S1 if not rounded(x, y, 3, 8, 38, 30, 5) else S4 if not rounded(x, y, 5, 10, 36, 28, 4) else S2)
    p.box(9, 13, 32, 26, R0)  # the dark
    p.box(9, 13, 32, 16, R1)  # the far wall
    # the timber, set inside the lip: a back beam and two side boards; the near edge is the sand itself
    p.box(7, 10, 34, 10, R0)
    p.box(7, 11, 34, 11, R5)
    p.box(7, 12, 34, 12, R3)
    for x in (7, 33):
        p.box(x, 13, x + 1, 26, R3)
        p.box(x, 13, x, 26, R4)
    p.box(9, 27, 32, 27, R1)  # the shadow under the near lip
    # the ladder: two thick rails standing out of the hole, four broad rungs
    for x in (14, 25):
        p.box(x - 1, 2, x + 3, 24, R0)
        p.box(x, 3, x, 23, R6)
        p.box(x + 1, 3, x + 1, 23, R4)
        p.box(x + 2, 3, x + 2, 23, R2)
    for y, light, dark in ((6, R6, R3), (11, R5, R3), (16, R4, R2), (21, R3, R1)):
        p.box(17, y, 24, y, light)
        p.box(17, y + 1, 24, y + 1, dark)
        p.box(17, y + 2, 24, y + 2, R0)
    # Magma's pennant, its pole standing against the corner of the beam (these tiles use the wood-and-red palette)
    p.box(40, 1, 40, 16, B0)
    p.box(41, 1, 41, 16, B2)
    for y in range(1, 12):  # a three-cornered flag
        end = 47 - abs(y - 6)
        for x in range(42, end + 1):
            p.put(x, y, B0 if x == end else X1 if y < 6 else X0)
    for x in range(38, 44):  # the sand heaped round its foot, in the sand layer
        for y in range(14, 20):
            if math.hypot((x - 40.5) / 3.2, (y - 17) / 2.8) <= 1:
                p.sand(x, y, S1 if y > 17 else S4)
    return p


def pit_c():
    """The other: a stone stair sunk into the ground, the top step lit and each lower one darker."""
    p = Pit(2, 2)
    def rounded(x, y, x0, y0, x1, y1, r):
        dx, dy = max(x0 + r - x, 0, x - (x1 - r)), max(y0 + r - y, 0, y - (y1 - r))
        return x0 <= x <= x1 and y0 <= y <= y1 and dx * dx + dy * dy <= r * r + 1

    for y in range(p.h):  # a lip of sand closed all round
        for x in range(p.w):
            if rounded(x, y, 0, 0, 31, 31, 5):
                p.sand(x, y, S1 if not rounded(x, y, 1, 1, 30, 30, 4) else S4 if not rounded(x, y, 3, 3, 28, 28, 2) else S2)
    p.box(4, 4, 27, 27, R0)  # the well
    # a stone kerb on three sides; the fourth is where one steps in
    p.box(3, 3, 28, 3, R5)
    p.box(3, 4, 4, 27, R4)
    p.box(27, 4, 28, 27, R2)
    # five steps from the near side down into the dark, each set further in between the well's walls
    for y0, y1, inset, tread, riser in ((22, 27, 0, R6, R4), (17, 20, 1, R4, R2), (13, 15, 2, R3, R1),
                                        (10, 11, 3, R2, R1), (7, 8, 4, R1, R0)):
        p.box(5 + inset, y0, 26 - inset, y1, riser)
        p.box(5 + inset, y0, 26 - inset, y0 + (y1 - y0) // 2, tread)
    return p


# ---------------------------------------------------------------- the pictures

MOUTH = [[128, 129, 130], [144, 167, 146]]  # a small rock with a walk-in mouth, all of the General tileset


def desert(at, art):
    image = build.draw_plan(build.HERE / "route-111-part.txt")[4].convert("RGB")
    image.paste(art, ((at[0] - 9) * 16, (at[1] - 45) * 16))
    return image


def scene(image, title, note):
    """The fallen desert of route-111-entrance.png (its squares 9,45 on), at 3x, the mentor beside the way down."""
    big = image.resize((image.width * 3, image.height * 3), Image.NEAREST).convert("RGBA")
    mentor = build.sprite("gentleman").resize((48, 96), Image.NEAREST)
    big.alpha_composite(mentor, ((22 - 9) * 48, (57 - 45) * 48))
    out = Image.new("RGB", (big.width, big.height + 140), (20, 20, 20))
    out.paste(big.convert("RGB"), (0, 140))
    d = ImageDraw.Draw(out)
    d.text((16, 42), title, fill=(255, 220, 120), font=build.font(46), anchor="lm")
    d.text((16, 104), note, fill=(255, 255, 255), font=build.font(32), anchor="lm")
    return out


def mouth():
    """D's six squares as the game draws them, and on the plain sand two rows lower, where their corners match."""
    tiles = build.map_sketch.build(build.ROOT, build.HERE / "route-111-part.txt")[0]
    w, h, rgb = build.map_sketch.picture(tiles, 3, 2, [n for row in MOUTH for n in row])
    return Image.frombytes("RGB", (w, h), bytes(rgb))


def ladder_hole():
    """D's square: MirageTower metatile 575 with that tileset's own palette, as the tower draws it."""
    tiles = build.map_sketch.Set(build.ROOT, "General", "MirageTower")
    w, h, rgb = build.map_sketch.picture(tiles, 1, 1, [575])
    return Image.frombytes("RGB", (w, h), bytes(rgb))


def main():
    pits = [("a", pit_a(), "Pit A: a hole with steps", "A sand rim all round; steps going down"),
            ("b", pit_b(), "Pit B: Magma's shaft", "Timber sunk in the sand, a ladder, a red pennant"),
            ("c", pit_c(), "Pit C: a sunk stone stair", "The top step lit, the lower ones dark")]
    sheet = []
    for letter, pit, title, note in pits:
        squares, tiles = pit.count()
        print(f"pit {letter}: {pit.across} by {pit.down}, {squares} new squares (metatiles), {tiles} new 8x8 tiles")
        scene(desert((18, 55), pit.image()), title, note).save(build.HERE / f"pit-{letter}.png")
        sheet.append((f"{letter.upper()}: {squares} new squares, {tiles} new 8x8 tiles", pit.image()))
    hole, rock = ladder_hole(), mouth()
    scene(desert((19, 56), hole), "Pit D: the tower's ladder hole", "No new art: one square, copied over").save(build.HERE / "pit-d.png")
    scene(desert((18, 58), rock), "Pit D2: a cave mouth", "No new art, nothing to copy").save(build.HERE / "pit-d2.png")
    sheet.append(("D: one square copied", hole))
    sheet.append(("D2: six squares already there", rock))
    page = Image.new("RGB", (640, sum(art.height * 8 + 90 for _, art in sheet)), (20, 20, 20))
    d = ImageDraw.Draw(page)
    y = 0
    for heading, art in sheet:
        d.text((20, y + 40), heading, fill=(255, 220, 120), font=build.font(30), anchor="lm")
        big = art.resize((art.width * 8, art.height * 8), Image.NEAREST)
        page.paste(big, (20, y + 70))
        for x in range(0, big.width + 1, 128):  # the lines between squares
            d.line((20 + x, y + 70, 20 + x, y + 70 + big.height), fill=(255, 0, 255), width=1)
        for row in range(0, big.height + 1, 128):
            d.line((20, y + 70 + row, 20 + big.width, y + 70 + row), fill=(255, 0, 255), width=1)
        y += big.height + 90
    page.save(build.HERE / "pit-tiles.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
