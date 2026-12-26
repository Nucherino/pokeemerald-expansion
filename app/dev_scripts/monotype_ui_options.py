# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
"""Monotype: draws the options for six screen tickets (UI-009, UI-018 to UI-022) for the owner to pick from. Nothing in
the game changes: each sheet is a real picture of the screen with the change painted on it, in the game's own fonts.

  uv run app/dev_scripts/monotype_ui_options.py --capture SHOTS [--app DIR]   take the seven base pictures (plays the ROM)
  uv run app/dev_scripts/monotype_ui_options.py SHOTS OUT                     draw OUT/UI-0NN.png and OUT/overview.png

The base pictures come from the save of water-average-0-all54 (saved_runs/). --app is the folder with the built
pokeemerald.gba (default: app/). The mocks show a player with 2 Badges; the save itself has 8, so the Trainer Card
picture has the other six cleared in memory."""
import argparse
import re
import struct
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

APP = Path(__file__).resolve().parents[1]
REPO = APP.parent
RUN = "water-average-0-all54"


# ---------------------------------------------------------------------------
# Base pictures
# ---------------------------------------------------------------------------

def capture(shots: Path, app: Path) -> None:
    sys.path[:0] = [str(REPO / "agents" / "mcp"), str(REPO / "tests" / "play")]
    import mcp_server as gba
    gba.APP = app
    import screens
    from play.common import MOVE_NAMES

    shots.mkdir(parents=True, exist_ok=True)
    game = screens.Screens(REPO / "agents" / "saved_runs" / RUN / "game.sav", shots, 2)
    emu = game.emu

    game.emu.write(screens.story_check.MENU_CURSOR, bytes([screens.MENU.index("POKéNAV")]))
    game.press("START", release=60); game.shot("startmenu"); game.back()
    game.menu("POKéNAV"); emu.command("wait 120"); game.press("A", release=150); game.shot("navmap"); game.back()
    game.menu("CARD"); emu.command("wait 60"); game.shot("card"); game.back()
    badges = [game.badge_flag + i for i in range(2, 8)]
    for flag in badges:
        game.set_flag(flag, False)
    game.menu("CARD"); emu.command("wait 60"); game.shot("card2"); game.back()
    for flag in badges:
        game.set_flag(flag, True)
    emu.write(emu.symbols["gBagPosition"] + 5, bytes([1]))  # the Poké Balls pocket
    game.menu("BAG"); game.shot("bag"); game.back()

    game.warp("ROUTE101", (3, 4)); emu.command("wait 120")  # wild Pokémon here: the dex's footer shows R DEXNAV
    game.menu("POKéDEX"); emu.command("wait 60")
    game.press("DOWN", 72, release=12); emu.command("wait 40"); game.shot("dex"); game.back()

    # A wild Golduck against four moves that are weak, strong, weak and neutral. Another wild one: load and wait longer.
    ids = {name: number for number, name in MOVE_NAMES.items()}
    party = emu.symbols["gParties"]
    game.state("save")
    for attempt in range(40):
        game.state("load"); emu.command(f"wait {7 * attempt + 1}")
        lead = emu.read(party, gba.POKEMON_SIZE)
        game.edit_mon(0, move="SWEET_SCENT")
        game.menu("POKéMON"); game.press("A", release=30); game.press("DOWN", release=10); game.press("A", release=60)
        personality, trainer = struct.unpack_from("<II", lead)
        blocks = bytearray(struct.pack("<12I", *(w ^ personality ^ trainer for w in struct.unpack_from("<12I", lead, 32))))
        attacks = [1, 1, 2, 3, 2, 3, 0, 0, 0, 0, 0, 0, 2, 3, 1, 1, 3, 2, 2, 3, 1, 1, 3, 2][personality % 24] * 12
        for i, move in enumerate(("LIQUIDATION", "GRASS_KNOT", "ICE_BEAM", "PLAY_ROUGH")):
            old, = struct.unpack_from("<H", blocks, attacks + 2 * i)
            struct.pack_into("<H", blocks, attacks + 2 * i, old & ~0x7FF | ids[move])
            blocks[attacks + 8 + i] = 20 if move == "GRASS_KNOT" else 10
        words = struct.unpack("<12I", blocks)
        edited = bytearray(lead)
        struct.pack_into("<H", edited, 28, sum((w & 0xFFFF) + (w >> 16) for w in words) & 0xFFFF)
        struct.pack_into("<12I", edited, 32, *(w ^ personality ^ trainer for w in words))
        emu.write(party, bytes(edited))
        if not game.wait_for(lambda: game.screen() == "BattleMainCB2") or not game.wait_for(lambda: game.controller() == "HandleInputChooseAction", "B"):
            sys.exit("no wild battle")
        foe = emu.read(party + 6 * gba.POKEMON_SIZE, gba.POKEMON_SIZE)
        p, t = struct.unpack_from("<II", foe)
        plain = struct.pack("<12I", *(w ^ p ^ t for w in struct.unpack_from("<12I", foe, 32)))
        if struct.unpack_from("<H", plain, gba.GROWTH_BLOCK_POSITION[p % 24] * 12)[0] & 0x7FF == 55:  # Golduck
            break
    else:
        sys.exit("no wild Golduck in 40 tries")
    emu.command("wait 60")
    game.press("A", release=40); game.press("RIGHT", release=40); game.shot("battle")
    emu.close()


# ---------------------------------------------------------------------------
# The game's fonts
# ---------------------------------------------------------------------------

FONTS = {"normal": "Normal", "narrow": "Narrow", "small": "Small", "small_narrow": "SmallNarrow"}


class Font:
    def __init__(self, name: str, chars: dict[str, int]):
        source = (APP / "src" / "fonts.c").read_text()
        body = source.split(f"gFont{FONTS[name]}LatinGlyphWidths[] = {{")[1].split("}")[0]
        self.widths = [int(x) for x in body.replace("\n", " ").split(",") if x.strip()]
        self.sheet = Image.open(APP / "graphics" / "fonts" / f"latin_{name}.png")
        self.pixels = self.sheet.load()
        self.chars = chars

    def width(self, text: str) -> int:
        return sum(self.widths[self.chars[c]] for c in text)

    def draw(self, image: Image.Image, x: int, y: int, text: str, ink, shadow=None) -> int:
        """Text with its cell's top left at (x, y), as the game prints it; returns the x after it."""
        for c in text:
            code = self.chars[c]
            left, top = code % 16 * 16, code // 16 * 16
            for j in range(16):
                for i in range(self.widths[code]):
                    value = self.pixels[left + i, top + j]
                    colour = ink if value == 1 else shadow if value == 2 else None
                    if colour and 0 <= x + i < image.width and 0 <= y + j < image.height:
                        image.putpixel((x + i, y + j), colour)
            x += self.widths[code]
        return x

    def ink_top(self, text: str) -> int:
        """Rows above the highest ink of the text in its cells."""
        return min(j for c in text for j in range(16) for i in range(self.widths[self.chars[c]])
                   if self.pixels[self.chars[c] % 16 * 16 + i, self.chars[c] // 16 * 16 + j] == 1)


def charmap() -> dict[str, int]:
    chars = {}
    for line in (APP / "charmap.txt").read_text(encoding="utf-8").splitlines():
        found = re.match(r"'(.|\\')'\s*=\s*([0-9A-F]{2})\b", line)
        if found:
            chars.setdefault(found[1].replace("\\'", "'"), int(found[2], 16))
    chars["▶"] = 0xEF
    return chars


# ---------------------------------------------------------------------------
# Colours and shapes
# ---------------------------------------------------------------------------

def gba_rgb(r, g, b):
    """A colour as the emulator shows it: five bits a channel."""
    return tuple((v >> 3) << 3 | v >> 6 for v in (r, g, b))


WHITE = (255, 255, 255)
INK, SHADE = (99, 99, 99), (214, 214, 206)          # the start menu's text
DARK, PALE_SHADE = (41, 49, 66), (214, 214, 231)    # the Pokédex's and the card's
BLUE = (66, 132, 231)                               # the player's type colour (Water) as the screens show it
DEEP, NIGHT = (49, 107, 181), (41, 82, 140)
STRIP = (206, 222, 247)
GOLD, OUTLINE = (255, 214, 58), (41, 41, 57)
GREEN, RED, GREY = (49, 165, 66), (230, 66, 49), (132, 132, 140)
TYPES = {"WAT": gba_rgb(64, 128, 224), "GRA": gba_rgb(64, 152, 56), "ICE": gba_rgb(56, 152, 168), "FAI": gba_rgb(208, 104, 152)}


def mix(a, b, share):
    return tuple(round(x + (y - x) * share) for x, y in zip(a, b))


def rect(image, box, colour, rounded=False):
    """Fill box = (left, top, right, bottom), right and bottom not included; rounded cuts the four corner pixels."""
    left, top, right, bottom = box
    for y in range(top, bottom):
        for x in range(left, right):
            if not (rounded and x in (left, right - 1) and y in (top, bottom - 1)):
                image.putpixel((x, y), colour)


def stamp(image, x, y, rows, colours):
    for j, line in enumerate(rows):
        for i, dot in enumerate(line):
            if dot in colours:
                image.putpixel((x + i, y + j), colours[dot])


def nine_slice(image, source, frame, box, corner=6):
    """Draw a copy of the window `frame` of `source` at `box`, its edges and middle stretched."""
    sl, st, sr, sb = frame
    left, top, right, bottom = box
    for y in range(top, bottom):
        sy = st + (y - top) if y - top < corner else sb - (bottom - y) if bottom - y <= corner else st + corner
        for x in range(left, right):
            sx = sl + (x - left) if x - left < corner else sr - (right - x) if right - x <= corner else sl + corner
            colour = source.getpixel((sx, sy))
            if colour != (0, 0, 0):  # outside the frame's round corners
                image.putpixel((x, y), colour)


class Art:
    def __init__(self, shots: Path):
        self.shots = shots
        chars = charmap()
        self.font = {name: Font(name, chars) for name in FONTS}

    def shot(self, name: str) -> Image.Image:
        return Image.open(self.shots / f"{name}.png").convert("RGB").resize((240, 160), Image.NEAREST)

    def centred(self, image, font, left, right, y, text, ink, shadow=None):
        self.font[font].draw(image, left + (right - left - self.font[font].width(text) + 1) // 2, y, text, ink, shadow)

    # -----------------------------------------------------------------------
    # UI-009: the start menu
    # -----------------------------------------------------------------------

    HINT = (3, 3, 93, 29)  # the QUESTS window in the picture, frame included

    def window(self, image, source, inner):
        """A window as DrawStdWindowFrame draws it around the inner box (tiles of 8 pixels)."""
        nine_slice(image, source, self.HINT, (inner[0] - 5, inner[1] - 5, inner[2] + 5, inner[3] + 5))

    def menu(self, image, source, entries, chosen, left, icons=False):
        normal = self.font["normal"]
        self.window(image, source, (left, 8, 232, 8 + 8 * (2 * len(entries) + 2)))
        for i, entry in enumerate(entries):
            y = 17 + 16 * i
            x = left + 8
            if icons:
                stamp(image, x, y + 2, ICONS[entry], {"o": OUTLINE, "a": BLUE, "w": WHITE, "g": GOLD, "r": RED})
                x += 13
            end = normal.draw(image, x, y, entry, INK, SHADE)
            if end > 232:
                raise SystemExit(f"start menu: {entry} does not fit ({end - 232} pixels over)")
            if i == chosen:
                normal.draw(image, left, y, "▶", INK, SHADE)

    def ui009(self):
        now = self.shot("startmenu")
        clean = now.copy()
        rect(clean, self.HINT, (0, 0, 0))  # outside the room is black
        a = clean.copy()
        self.menu(a, now, ["POKéDEX", "POKéMON", "BAG", "POKéNAV", "QUESTS", "CARD", "SAVE", "OPTION"], 3, 176)

        # B: the hint window made as wide as the space beside the menu (19 tiles) and two rows high
        b = now.copy()
        self.window(b, now, (8, 8, 160, 40))
        b.paste(now.crop((8, 9, 34, 23)), (8, 9))  # the SELECT key
        self.font["narrow"].draw(b, 37, 9, "QUESTS", INK, SHADE)
        narrow = self.font["narrow"]
        steps = ["ROXANNE in RUSTBORO CITY", "BRAWLY in DEWFORD TOWN", "WATTSON in MAUVILLE CITY", "FLANNERY in LAVARIDGE",
                 "your father in PETALBURG", "WINONA in FORTREE CITY", "the twins in MOSSDEEP CITY",
                 "JUAN in SOOTOPOLIS CITY", "the LEAGUE in EVER GRANDE"]
        for step in steps:  # every Next Step the box could show has to fit on its line
            if narrow.width("Next: " + step) > 148:
                raise SystemExit(f"quest box: 'Next: {step}' is too wide")
        narrow.draw(b, 12, 24, "Next: " + steps[2], BLUE, SHADE)

        c = clean.copy()
        self.menu(c, now, ["POKéDEX", "POKéMON", "BAG", "POKéNAV", "QUESTS", "CARD", "SAVE", "OPTION"], 1, 168, icons=True)
        return [(now, "Now: QUESTS in a corner, card under your name"),
                (a, "QUESTS and CARD are lines in the list"),
                (b, "Bigger QUESTS box that shows the next step"),
                (c, "An icon by each line; starts on POKéMON")]

    # -----------------------------------------------------------------------
    # UI-018: the Bag's pockets
    # -----------------------------------------------------------------------

    PICTURE = (38, 36, 100, 99)  # the bag's picture

    def bag_base(self, now, strip_bottom):
        """The Bag without its icon row, the bag's picture moved down to make room for a taller one."""
        image = now.copy()
        page = [now.getpixel((1, y)) for y in range(160)]
        left, top, right, bottom = self.PICTURE
        picture = [(x, y, now.getpixel((x, y))) for y in range(top, bottom) for x in range(left, right) if now.getpixel((x, y)) != page[y]]
        for x, y, _ in picture:
            image.putpixel((x, y), page[y])
        for y in range(24, 36):
            for x in range(8, 106):
                image.putpixel((x, y), page[y])
        down = max(0, strip_bottom + 1 - min(y for _, y, _ in picture))
        for x, y, colour in picture:
            if y + down >= 100:
                raise SystemExit("bag: the picture would run into the description card")
            image.putpixel((x, y + down), colour)
        return image

    def ui018(self):
        now = self.shot("bag")
        a = self.bag_base(now, 37)
        rect(a, (19, 24, 109, 37), STRIP, rounded=True)
        for i, icon in enumerate(POCKETS.values()):
            left = 19 + 18 * i
            if i == 1:
                rect(a, (left, 24, left + 18, 37), BLUE, rounded=True)
            stamp(a, left + 2, 24, icon, {"o": OUTLINE, "w": WHITE, "r": RED, "g": GOLD, "b": TYPES["WAT"], "n": (165, 99, 49),
                                          "l": GREEN, "p": (156, 82, 181), "s": (181, 189, 206)})

        b = self.bag_base(now, 37)
        rect(b, (8, 24, 107, 37), STRIP, rounded=True)
        small = self.font["small"]
        stamp(b, 12, 27, ARROW_LEFT, {"#": RED})
        small.draw(b, 19, 24, "ITEMS", DARK, WHITE)
        small.draw(b, 96 - small.width("TMs"), 24, "TMs", DARK, WHITE)
        stamp(b, 99, 27, [line[::-1] for line in ARROW_LEFT], {"#": RED})
        for left_name, right_name in (("KEY ITEMS", "BALLS"), ("ITEMS", "TMs"), ("BALLS", "BERRIES"), ("TMs", "KEY ITEMS"), ("BERRIES", "ITEMS")):
            if small.width(left_name) + small.width(right_name) > 72:
                raise SystemExit(f"bag: {left_name} and {right_name} do not fit side by side")

        c = self.bag_base(now, 37)
        words = ["ITEM", "BALL", "TM", "BERRY", "KEY"]
        widths = [small.width(word) + 3 for word in words]
        x = (108 - sum(widths)) // 2
        if x < 1:
            raise SystemExit("bag: the five tabs do not fit")
        for i, (word, width) in enumerate(zip(words, widths)):
            rect(c, (x, 24, x + width, 37), BLUE if i == 1 else STRIP, rounded=True)
            small.draw(c, x + 2, 24, word, WHITE if i == 1 else DARK, NIGHT if i == 1 else WHITE)
            x += width
        return [(now, "Now: other pockets are tiny grey icons"),
                (a, "Bigger coloured icons; the open one filled"),
                (b, "Icons replaced by the two neighbours' names"),
                (c, "Five word tabs; the open one filled")]

    # -----------------------------------------------------------------------
    # UI-019: the Pokédex list
    # -----------------------------------------------------------------------

    @staticmethod
    def row(i):
        """The list's row i (0 to 6): top of its 16 pixel band; row 3 is the cursor's."""
        return 24 + 16 * i

    def ui019(self):
        now = self.shot("dex")
        # A: a chip behind the number wherever the number is in the type's colour today
        a = now.copy()
        chips = 0
        for i in range(7):
            top = self.row(i)
            number = {(x, y) for y in range(top, top + 16) for x in range(19, 42) if now.getpixel((x, y)) == DEEP}
            if not number:
                continue
            chips += 1
            rect(a, (18, top + 2, 42, top + 15), BLUE, rounded=True)
            for x, y in number:
                a.putpixel((x + 1, y + 1), NIGHT)
            for x, y in number:
                a.putpixel((x, y), WHITE)
        if not chips:
            raise SystemExit("dex: no number in the type's colour in the picture")

        # B: the same screen listing only Water: seen and caught as this save has them
        b = now.copy()
        ball = now.crop((11, self.row(3) + 3, 19, self.row(3) + 13))
        ball_mask = Image.new("1", ball.size)
        for y in range(ball.height):
            for x in range(ball.width):
                ball_mask.putpixel((x, y), ball.getpixel((x, y)) != now.getpixel((11, self.row(3) + 3 + y)))
        rows = [("0062", "Poliwrath", False), ("0072", "Tentacool", True), ("0073", "Tentacruel", False), ("0079", "Slowpoke", True),
                ("0080", "???", False), ("0086", "???", False), ("0087", "???", False)]
        font = self.font["narrow"]
        for i, (number, name, owned) in enumerate(rows):
            top = self.row(i)
            ground = now.getpixel((60, top + 2))
            rect(b, (11, top + 2, 111, top + (15 if i == 3 else 16)), ground)
            y = top + 4 - font.ink_top(number)
            font.draw(b, 20, y, number, DEEP, PALE_SHADE)
            font.draw(b, 43, y, name, DARK, PALE_SHADE)
            if owned:
                b.paste(ball, (11, top + 3), ball_mask)
        # the footer, closed up to make room for the key that shows the whole list again
        footer = now.copy()
        rect(footer, (0, 149, 240, 160), now.getpixel((1, 149)))
        x = 3
        for left, right in ((5, 36), (43, 84), (90, 156), (163, 213)):  # A INFO, R DEXNAV, SELECT SEARCH, START MENU
            footer.paste(now.crop((left, 149, right, 160)), (x, 149))
            x += right - left + 3
        r_key = now.crop((43, 149, 51, 160))
        footer.paste(r_key, (x, 149))
        key = r_key.getpixel((4, 1))
        ground = now.getpixel((1, 149))
        for j in range(149, 160):
            for i in range(1, 7):
                if footer.getpixel((x + i, j)) not in (WHITE, ground):
                    footer.putpixel((x + i, j), WHITE)
        stamp(footer, x + 2, 151, ["#...", "#...", "#...", "#...", "#...", "####"], {"#": DEEP if key == WHITE else WHITE})
        end = self.font["small_narrow"].draw(footer, x + 10, 147, "ALL", WHITE, NIGHT)
        if end > 240:
            raise SystemExit(f"dex: the footer is {end - 240} pixels too wide")
        b.paste(footer.crop((0, 149, 240, 160)), (0, 149))

        # C: the header's lower edge becomes the bar for the type's kinds: 42 of 155 caught
        c = now.copy()
        rect(c, (0, 14, 240, 19), NIGHT)
        rect(c, (1, 15, 1 + round(238 * 42 / 155), 18), GOLD)
        return [(now, "Now: your type only has blue numbers"),
                (a, "Your type's numbers on a filled chip"),
                (b, "Only your type listed; L shows all"),
                (c, "A bar under the header: 42 of 155")]

    # -----------------------------------------------------------------------
    # UI-020: how well a move works
    # -----------------------------------------------------------------------

    MOVES = [("Liquidation", "WAT", "down"), ("Grass Knot", "GRA", "up"), ("Ice Beam", "ICE", "down"), ("Play Rough", "FAI", None)]

    def chip(self, image, x, y, width, word, colour, font="small_narrow"):
        rect(image, (x, y, x + width, y + 14), colour, rounded=True)
        self.centred(image, font, x, x + width, y, word, WHITE, mix(colour, OUTLINE, 0.55))

    def ui020(self):
        now = self.shot("battle")
        narrow = self.font["narrow"]
        a = now.copy()
        rect(a, (10, 118, 154, 154), WHITE)
        for i, (move, kind, _) in enumerate(self.MOVES):
            x, y = 16 + 72 * (i % 2), 120 + 16 * (i // 2)
            if i == 1:  # the chosen move: a dark frame and the cursor
                rect(a, (x - 1, y - 1, x + 65, y + 16), OUTLINE, rounded=True)
                self.font["normal"].draw(a, x - 8, y, "▶", OUTLINE, SHADE)
            rect(a, (x, y, x + 64, y + 15), TYPES[kind], rounded=True)
            narrow.draw(a, x + 4, y, move, WHITE, mix(TYPES[kind], OUTLINE, 0.55))
            if narrow.width(move) > 60:
                raise SystemExit(f"battle: {move} does not fit its chip")

        b = now.copy()
        for i, (_, _, mark) in enumerate(self.MOVES):
            x, y = 9 + 72 * (i % 2), 125 + 16 * (i // 2)
            if mark:
                stamp(b, x, y, MARKS[mark], {"o": OUTLINE, "g": GREEN, "r": RED})

        c = now.copy()
        rect(c, (165, 120, 200, 135), WHITE)  # "PP" and the arrow give way to the chip; the count stays
        self.chip(c, 166, 120, 33, "SUPER", GREEN)
        return [(now, "Now: a small arrow, chosen move only"),
                (a, "All four moves in their type's colour"),
                (b, "Up or down mark beside all four moves"),
                (c, "A word chip instead of PP and arrow")]

    def legends(self):
        """What the other states of B and C look like, shown under their labels."""
        b = Image.new("RGB", (156, 14), WHITE)
        small = self.font["small"]
        x = 2
        for mark, word in (("up", "strong"), ("down", "weak"), ("cross", "no effect")):
            stamp(b, x, 4, MARKS[mark], {"o": OUTLINE, "g": GREEN, "r": RED, "x": GREY})
            x = small.draw(b, x + 9, 0, word, DARK, SHADE) + 6
        c = Image.new("RGB", (112, 16), WHITE)
        if max(self.font["small_narrow"].width(word) for word in ("SUPER", "WEAK", "IMMUNE")) > 31:
            raise SystemExit("battle: a chip's word does not fit")
        for i, (word, colour) in enumerate((("SUPER", GREEN), ("WEAK", RED), ("IMMUNE", GREY))):
            self.chip(c, 2 + 37 * i, 1, 33, word, colour)
        return {("UI-020", 2): b, ("UI-020", 3): c}

    # -----------------------------------------------------------------------
    # UI-021: the town map
    # -----------------------------------------------------------------------

    def arrow(self, image):
        stamp(image, 74, 51, GOAL_ARROW, {"o": OUTLINE, "g": GOLD, "w": (255, 247, 181)})

    def ring(self, image):
        for y in range(92, 126):
            for x in range(28, 62):
                distance = ((x - 43.5) ** 2 + (y - 107.5) ** 2) ** 0.5
                if 10.5 <= distance < 11.5 or 14 <= distance < 15:
                    image.putpixel((x, y), OUTLINE)
                elif 11.5 <= distance < 14:
                    image.putpixel((x, y), GOLD)

    def ui021(self):
        now = self.shot("navmap")
        a, b = now.copy(), now.copy()
        self.arrow(a)
        self.ring(b)
        c = now.copy()
        self.arrow(c)
        self.ring(c)
        bar = now.getpixel((100, 152))
        rect(c, (90, 147, 240, 160), bar)
        font = self.font["narrow"]
        goals = ["RUSTBORO GYM", "DEWFORD GYM", "MAUVILLE GYM", "LAVARIDGE GYM", "PETALBURG GYM", "FORTREE GYM",
                 "MOSSDEEP GYM", "SOOTOPOLIS GYM", "POKéMON LEAGUE"]
        if max(font.width("Next: " + goal) for goal in goals) > 144:
            raise SystemExit("map: a next goal does not fit the bottom line")
        font.draw(c, 236 - font.width("Next: " + goals[2]), 145, "Next: " + goals[2], WHITE, NIGHT)
        return [(now, "Now: nothing marks the next goal"),
                (a, "A blinking arrow on the next Gym town"),
                (b, "A blinking ring around your head icon"),
                (c, "Arrow, ring and a Next line below")]

    # -----------------------------------------------------------------------
    # UI-022: the Trainer Card
    # -----------------------------------------------------------------------

    def ui022(self):
        now, full = self.shot("card2"), self.shot("card")
        band = [now.getpixel((222, y)) for y in range(160)]
        backgrounds = {now.getpixel((x, y)) for y in range(121, 138) for x in range(104, 120)} | set(band[118:140])
        slots = [32 + 24 * i for i in range(8)]
        shapes = [{(x - left, y - 121): full.getpixel((x, y)) for y in range(121, 138) for x in range(left - 1, left + 17)
                   if full.getpixel((x, y)) not in backgrounds} for left in slots]

        def cleared():
            image = now.copy()
            for left in slots[2:]:
                for y in range(120, 138):
                    for x in range(left - 1, left + 17):
                        image.putpixel((x, y), band[y])
            return image

        def count(image):
            for k, char in enumerate("2/8"):
                stamp(image, 72 + 7 * k, 114, LABEL[char], {"#": (41, 57, 66)})

        a = cleared()
        dim = (148, 165, 206)
        for left, shape in list(zip(slots, shapes))[2:]:
            for x, y in shape:
                a.putpixel((left + x, 121 + y), dim)
        count(a)

        b = cleared()
        sys.path.insert(0, str(APP / "dev_scripts"))
        from monotype_type_chips import FONT  # the party's type chips: their tiny letters
        gyms = [("ELE", (200, 148, 0)), ("FIR", (232, 112, 40)), ("NOR", (128, 128, 104)), ("FLY", (120, 144, 232)),
                ("PSY", (232, 80, 128)), ("WAT", (64, 128, 224))]
        for left, (word, colour) in zip(slots[2:], gyms):
            colour = mix(gba_rgb(*colour), band[125], 0.3)
            rect(b, (left - 1, 121, left + 17, 137), colour, rounded=True)
            letters = [FONT[c].split() for c in word]
            x = left - 1 + (19 - sum(len(rows[0]) + 1 for rows in letters)) // 2
            for rows in letters:
                stamp(b, x, 127, rows, {"#": WHITE})
                x += len(rows[0]) + 1
        count(b)

        c = a.copy()
        ground = [now.getpixel((228, y)) for y in range(160)]
        for y in range(36, 112):
            for x in range(138, 230):
                c.putpixel((x, y), ground[y])
        for i, name in enumerate(("poliwhirl", "golduck", "barbaracle", "blastoise", "azumarill", "pelipper")):
            icon = Image.open(APP / "graphics" / "pokemon" / name / "icon.png")
            icon = icon.crop((0, 0, 32, 32))
            colours = icon.convert("RGB")
            left, top = 138 + 31 * (i % 3), 40 + 33 * (i // 3)
            rect(c, (left + 1, top + 1, left + 30, top + 32), STRIP, rounded=True)
            for y in range(32):
                for x in range(1, 31):
                    if icon.getpixel((x, y)) != 0:
                        c.putpixel((left + x, top + y), gba_rgb(*colours.getpixel((x, y))))
        return [(now, "Now: empty slots look like stray numbers"),
                (a, "Dim badge shapes and a count, 2/8"),
                (b, "Each empty slot shows its Gym's type"),
                (c, "Dim shapes, count, and your team")]


# Pictures drawn for the mocks, one character a pixel.
ICONS = {
    "POKéDEX": ["ooooooooo.", "oaaaaaaao.", "oawwaaaao.", "oawwaaaao.", "oaaaaaaao.", "ooooooooo.", "oaaoaoaao.", "oaaaaaaao.", "ooooooooo."],
    "POKéMON": ["..ooooo...", ".orrrrro..", "orrrrrrro.", "orrrorrro.", "ooooworoo.", "owwwowwwo.", "owwwwwwwo.", ".owwwwwo..", "..ooooo..."],
    "BAG": ["...ooo....", "..o...o...", "..ooooo...", ".oaaaaao..", "oaaaaaaao.", "oaoooooao.", "oaowwwoao.", "oaaaaaaao.", ".ooooooo.."],
    "POKéNAV": [".......oo.", ".......o..", "ooooooooo.", "oaaaaaaao.", "oawwwwwao.", "oawwwwwao.", "oaaaaaaao.", "oaaoaoaao.", "ooooooooo."],
    "QUESTS": ["..ooooo...", ".oggggggo.", "oggggoggo.", "oggggoggo.", "oggggoggo.", "oggggggggo", "oggggoggo.", ".oggggggo.", "..ooooo..."],
    "CARD": ["..........", "oooooooooo", "oaaaaaaaao", "owwwwwwwwo", "owaawooowo", "owaawwwwwo", "owaawooowo", "oooooooooo", ".........."],
    "SAVE": ["oooooooo..", "oaowwwoao.", "oaowwwoao.", "oaoooooao.", "oaaaaaaao.", "oaooooaao.", "oaowwoaao.", "oaowwoaao.", "ooooooooo."],
    "OPTION": ["...ooo....", ".o.oao.o..", ".oooaooo..", "ooaaaaaoo.", "oaaawaaao.", "ooaaaaaoo.", ".oooaooo..", ".o.oao.o..", "...ooo...."],
}
POCKETS = {
    "items": [".....ooo.....", "....onnno....", ".....opo.....", "....opppo....", "...opppppo...", "..opwppppp o.", "..opwpppppo..",
              "..opppppppo..", "..opppppppo..", "..opppppppo..", "...opppppo...", "....ooooo...."],
    "balls": [".............", "....ooooo....", "..oorrrrroo..", ".orwwrrrrrro.", ".orwrrrrrrro.", "orrrrooorrrro", "ooooowwwooooo",
              "owwwwwwwwwwwo", ".owwwooowwwo.", ".owwwwwwwwwo.", "..oowwwwwoo..", "....ooooo...."],
    "tms": [".............", "....ooooo....", "..ooggggsoo..", ".oggggggsssso", ".ogggooogssso", "oggggowwogsso", "osssgowwogggo",
            "osssgooogggo.", "ossssggggggo.", "..oosggggoo..", "....ooooo....", "............."],
    "berries": [".......oo....", "......ollo...", "....olllo....", "..oo.ono.oo..", ".orrooooorro.", "orrwrrorrrrro", "orwrrrorrrrro",
                "orrrrrorrrrro", "orrrrrorrrrro", ".orrrro orrro", "..orroo orro.", "...oo....oo.."],
    "keys": [".............", ".oooo........", "oggggo.......", "ogoogo.......", "ogoogooooooo.", "oggggggggggo.", "oggggooogogo.",
             ".oooo..ogogo.", "........o.o..", ".............", ".............", "............."],
}
ARROW_LEFT = ["..#", ".##", "###", "###", ".##", "..#"]
MARKS = {
    "up": ["...o...", "..ogo..", ".ogggo.", "ogggggo", "ooooooo"],
    "down": ["ooooooo", "orrrrro", ".orrro.", "..oro..", "...o..."],
    "cross": ["oo...oo", "oxo.oxo", ".oxoxo.", "..oxo..", ".oxoxo.", "oxo.oxo", "oo...oo"],
}
GOAL_ARROW = ["...ooooo...", "...owggo...", "...owggo...", "...owggo...", "ooooggggooo", "owgggggggoo", ".ogggggggo.",
              "..ogggggo..", "...ogggo...", "....ogo....", ".....o....."]
LABEL = {"2": [".####.", "##..##", "...##.", "..##..", ".##...", "######"],
         "8": [".####.", "##..##", ".####.", "##..##", "##..##", ".####."],
         "/": ["....##", "....##", "...##.", "..##..", ".##...", "##...."]}


# ---------------------------------------------------------------------------
# The sheets
# ---------------------------------------------------------------------------

TITLES = {"UI-009": "Start menu", "UI-018": "Bag pockets", "UI-019": "Pokédex list", "UI-020": "Move effectiveness",
          "UI-021": "Town map", "UI-022": "Trainer Card"}
PICKS = {"UI-009": 1, "UI-018": 3, "UI-019": 1, "UI-020": 2, "UI-021": 3, "UI-022": 3}  # 1 = A, 2 = B, 3 = C
NAMES = ["Now", "A", "B", "C"]
PAPER, TEXT = (244, 244, 246), (24, 24, 32)


def type_face(size):
    for path in ("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "DejaVuSans-Bold.ttf"):
        try:
            return ImageFont.truetype(path, size)
        except OSError:
            pass
    return ImageFont.load_default(size)


def panel(image, name, label, scale, size, extra=None):
    """One picture at `scale` with its name and label under it."""
    width = 240 * scale
    out = Image.new("RGB", (width, 160 * scale + size * 2 + 22 + (16 * scale if extra is not None else 0)), PAPER)
    out.paste(image.resize((width, 160 * scale), Image.NEAREST), (0, 0))
    draw = ImageDraw.Draw(out)
    face = type_face(size)
    draw.text((8, 160 * scale + 6), name, font=type_face(size + 4), fill=BLUE)
    words, line, y = label.split(), "", 160 * scale + 6
    x = 8 + draw.textlength(name + "  ", font=type_face(size + 4))
    for word in words:
        if line and draw.textlength(f"{line} {word}", font=face) > width - x - 8:
            draw.text((x, y), line, font=face, fill=TEXT)
            line, y = word, y + size + 6
        else:
            line = f"{line} {word}".strip()
    draw.text((x, y), line, font=face, fill=TEXT)
    if extra is not None:
        out.paste(extra.resize((extra.width * scale, extra.height * scale), Image.NEAREST), (int(x), 160 * scale + size + 20))
    return out


def grid(panels, title, columns=2, gap=16, head=64):
    width = columns * panels[0].width + (columns + 1) * gap
    rows = [panels[i:i + columns] for i in range(0, len(panels), columns)]
    height = head + sum(max(p.height for p in row) + gap for row in rows)
    sheet = Image.new("RGB", (width, height), (200, 202, 210))
    draw = ImageDraw.Draw(sheet)
    draw.text((gap, 12), title, font=type_face(36), fill=TEXT)
    y = head
    for row in rows:
        for i, item in enumerate(row):
            sheet.paste(item, (gap + i * (item.width + gap), y))
        y += max(p.height for p in row) + gap
    return sheet


def draw_sheets(shots: Path, out: Path) -> None:
    out.mkdir(parents=True, exist_ok=True)
    art = Art(shots)
    legends = art.legends()
    screens = {ticket: getattr(art, ticket.lower().replace("-", ""))() for ticket in TITLES}
    for ticket, pictures in screens.items():
        panels = [panel(image, NAMES[i], label.removeprefix("Now: "), 3, 28, legends.get((ticket, i)))
                  for i, (image, label) in enumerate(pictures)]
        grid(panels, f"{ticket}  {TITLES[ticket]}").save(out / f"{ticket}.png")

    pairs = []
    for ticket, pictures in screens.items():
        pick = PICKS[ticket]
        pair = [panel(pictures[0][0], "Now", "", 2, 22), panel(pictures[pick][0], NAMES[pick], pictures[pick][1], 2, 22)]
        block = Image.new("RGB", (pair[0].width * 2 + 8, max(p.height for p in pair) + 34), PAPER)
        ImageDraw.Draw(block).text((8, 4), f"{ticket}  {TITLES[ticket]}", font=type_face(24), fill=TEXT)
        for i, item in enumerate(pair):
            block.paste(item, (i * (pair[0].width + 8), 34))
        pairs.append(block)
    grid(pairs, "Now, and the option suggested for each", gap=20).save(out / "overview.png")
    print(f"sheets in {out}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("shots", type=Path, help="the folder of base pictures")
    parser.add_argument("out", type=Path, nargs="?", help="where the sheets go")
    parser.add_argument("--capture", action="store_true", help="take the base pictures into SHOTS")
    parser.add_argument("--app", type=Path, default=APP, help="the folder with the built ROM, for --capture")
    arguments = parser.parse_args()
    if arguments.capture:
        capture(arguments.shots.resolve(), arguments.app.resolve())
    if arguments.out:
        draw_sheets(arguments.shots.resolve(), arguments.out.resolve())
    elif not arguments.capture:
        parser.error("give OUT, the folder for the sheets")
