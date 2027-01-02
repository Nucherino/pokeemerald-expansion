"""Draws the Trainer Card's front as the game builds it, from the repository's own files only (pictures for CAMP-6).

Read from app/: graphics/trainer_card (tiles.png, front.bin, bg.bin, green.pal, badges.png, badge_slots.png),
graphics/fonts (latin_normal.png, latin_small.png), src/fonts.c (glyph widths), charmap.txt, the trainer's picture, and
the type colours of src/pokedex_plus_hgss.c. Every pixel is an entry of the 256 background colours, so a picture can
be checked against the palettes (check() below). Nothing here writes into app/."""
import os
import re
import struct
from PIL import Image

APP = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "..", "app"))
W, H = 240, 160


def rgb5(r, g, b):
    return (r >> 3, g >> 3, b >> 3)


def shade(c, to_white, to_black):  # MonotypeDexShade
    return tuple((v + (31 - v) * to_white // 32) * (32 - to_black) // 32 for v in c)


def jasc(path):
    rows = open(os.path.join(APP, path)).read().split("\n")[3:]
    return [rgb5(*map(int, r.split())) for r in rows if r.strip()]


def png_pal(path, n=16):
    p = Image.open(os.path.join(APP, path)).getpalette()
    return [rgb5(*p[3 * i:3 * i + 3]) for i in range(n)]


TYPE_COLORS = {  # sMonotypeDexColors
    "NORMAL": (128, 128, 104), "FIGHTING": (192, 64, 48), "FLYING": (120, 144, 232), "POISON": (152, 72, 168),
    "GROUND": (176, 132, 48), "ROCK": (152, 128, 64), "BUG": (112, 140, 24), "GHOST": (104, 88, 152),
    "STEEL": (136, 144, 176), "FIRE": (232, 112, 40), "WATER": (64, 128, 224), "GRASS": (64, 152, 56),
    "ELECTRIC": (200, 148, 0), "PSYCHIC": (232, 80, 128), "ICE": (56, 152, 168), "DRAGON": (104, 72, 232),
    "DARK": (104, 88, 80), "FAIRY": (208, 104, 152),
}


def type_color(name):
    return rgb5(*TYPE_COLORS[name])


def read_widths(name):
    src = open(os.path.join(APP, "src/fonts.c")).read()
    body = re.search(name + r"\[\] = \{(.*?)\};", src, re.S).group(1)
    return [int(v) for v in re.findall(r"\d+", body)]


def read_charmap():
    out = {}
    for line in open(os.path.join(APP, "charmap.txt"), encoding="utf-8"):
        m = re.match(r"'(.)'\s*=\s*([0-9A-F]{2})\s*$", line.split("@")[0].rstrip())  # not '\\p' and the like
        if m:
            out[m.group(1)] = int(m.group(2), 16)
    out["'"] = 0xB4  # written '\\'' in the file
    return out


CHARMAP = read_charmap()
FONTS = {
    "normal": (Image.open(os.path.join(APP, "graphics/fonts/latin_normal.png")), read_widths("gFontNormalLatinGlyphWidths")),
    "small": (Image.open(os.path.join(APP, "graphics/fonts/latin_small.png")), read_widths("gFontSmallLatinGlyphWidths")),
}


def text_width(font, text):
    return sum(FONTS[font][1][CHARMAP[c]] for c in text)


class Card:
    """240x160 of palette entries (0 to 255)."""

    def __init__(self, player_type="FIRE"):
        self.px = [[0] * W for _ in range(H)]
        self.owner = [[None] * W for _ in range(H)]  # what drew each pixel, for the overlap check
        self.clashes = set()
        self.things = {}  # what was drawn -> its box [left, top, right, bottom], for measuring the room between things
        self.pal = [(0, 0, 0)] * 256
        self.load(0, jasc("graphics/trainer_card/green.pal"))           # 0 to 2: the card with no stars
        self.load(3 * 16, png_pal("graphics/trainer_card/badges.png"))  # 3: the Badges
        self.load(4 * 16, jasc("graphics/trainer_card/star.pal"))
        self.load(8 * 16, jasc("graphics/trainers/palettes/brendan.pal"))
        self.load(15 * 16, png_pal("graphics/text_window/message_box.png"))
        accent = type_color(player_type)  # LoadMonotypeCardColors
        self.accent = accent
        self.load(2, [shade(accent, 29, 0)])
        self.load(7, [shade(accent, 0, 8), accent])
        self.load(9, [(31, 31, 31), shade(accent, 25, 0), shade(accent, 21, 0), accent, shade(accent, 14, 0)])
        self.load(16 + 12, [(29, 30, 30), (26, 27, 28)])
        self.tiles = Image.open(os.path.join(APP, "graphics/trainer_card/tiles.png"))
        self.badges = Image.open(os.path.join(APP, "graphics/trainer_card/badges.png"))
        self.slots = Image.open(os.path.join(APP, "graphics/trainer_card/badge_slots.png"))
        self.front = list(struct.unpack("<600H", open(os.path.join(APP, "graphics/trainer_card/front.bin"), "rb").read()))
        self.bg = list(struct.unpack("<600H", open(os.path.join(APP, "graphics/trainer_card/bg.bin"), "rb").read()))

    def load(self, at, colors):
        self.pal = self.pal[:at] + list(colors) + self.pal[at + len(colors):]

    def put(self, x, y, entry, who=None):
        if 0 <= x < W and 0 <= y < H:
            self.px[y][x] = entry
            if who is not None:
                if self.owner[y][x] not in (None, who):
                    self.clashes.add((self.owner[y][x], who))  # two things on one pixel
                self.owner[y][x] = who
                box = self.things.setdefault(who, [x, y, x, y])
                box[0], box[1], box[2], box[3] = min(box[0], x), min(box[1], y), max(box[2], x), max(box[3], y)
        elif who is not None:
            self.clashes.add(("outside the screen", who))

    # The card sheet's tiles; 0 is see-through. `sheet` may be a redrawn copy of tiles.png.
    def tile(self, entry, col, row, sheet=None, who=None):
        sheet = sheet or self.tiles
        num, hflip, vflip, pal = entry & 0x3FF, entry & 0x400, entry & 0x800, entry >> 12
        sx, sy = 8 * (num % (sheet.width // 8)), 8 * (num // (sheet.width // 8))
        for y in range(8):
            for x in range(8):
                v = sheet.getpixel((sx + (7 - x if hflip else x), sy + (7 - y if vflip else y))) & 15
                if v:
                    self.put(8 * col + x, 8 * row + y, 16 * pal + v, who)

    def claim(self, who, x, y, width, height):
        """Names a box that tiles drew (a slot's frame, the word BADGES), so that it is measured too."""
        box = self.things.setdefault(who, [x, y, x + width - 1, y + height - 1])
        box[0], box[1] = min(box[0], x), min(box[1], y)
        box[2], box[3] = max(box[2], x + width - 1), max(box[3], y + height - 1)

    def tilemap(self, entries, sheet=None):
        for i, entry in enumerate(entries):
            self.tile(entry, i % 30, i // 30, sheet)

    def blit(self, image, box, x, y, pal, who=None, remap=None):
        sx, sy, w, h = box
        for j in range(h):
            for i in range(w):
                v = image.getpixel((sx + i, sy + j)) & 15
                if v:
                    self.put(x + i, y + j, 16 * pal + (remap[v] if remap else v), who)

    def text(self, font, text, x, y, fg=2, shadow=3, pal=15, who=None):
        sheet, widths = FONTS[font]
        for c in text:
            code = CHARMAP[c]
            gx, gy = 16 * (code % 16), 16 * (code // 16)
            for j in range(16):
                for i in range(widths[code]):
                    v = sheet.getpixel((gx + i, gy + j))
                    if v == 1:
                        self.put(x + i, y + j, 16 * pal + fg, who or ("text", text))
                    elif v == 2 and shadow is not None:
                        self.put(x + i, y + j, 16 * pal + shadow, who or ("text", text))
            x += widths[code]
        return x

    def text_right(self, font, text, right, y, **kw):
        return self.text(font, text, right - text_width(font, text), y, **kw)

    def image(self, scale=1):
        im = Image.new("RGB", (W, H))
        im.putdata([tuple((v << 3) | (v >> 2) for v in self.pal[e]) for row in self.px for e in row])
        return im.resize((W * scale, H * scale), Image.NEAREST) if scale > 1 else im


def room(a, b):
    """Clear pixels between two boxes: across if they stand side by side, down if one is above the other (the larger
    of the two when both). 0 when they touch, below 0 when they overlap."""
    dx = max(a[0] - b[2], b[0] - a[2]) - 1
    dy = max(a[1] - b[3], b[1] - a[3]) - 1
    return max(dx, dy)


def check(card, name):
    """Every colour of the picture is one of the loaded palettes' entries (true by how it is drawn; this proves it)."""
    allowed = {tuple((v << 3) | (v >> 2) for v in c) for c in card.pal}
    used = set(card.image().getdata())
    assert used <= allowed, (name, used - allowed)
    return len(used)
