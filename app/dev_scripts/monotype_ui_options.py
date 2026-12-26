# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
"""Monotype: draws the options for eleven screen tickets (UI-009, UI-010, UI-018 to UI-026) for the owner to pick from.
Nothing in the game changes: each sheet is a real picture of the screen with the change painted on it, in the game's own
fonts.

  uv run app/dev_scripts/monotype_ui_options.py --capture SHOTS [--app DIR]   take the base pictures (plays the ROM)
  uv run app/dev_scripts/monotype_ui_options.py SHOTS OUT [--only UI-023 ...] draw OUT/UI-0NN.png and OUT/overview.png

The base pictures come from the save of water-average-0-all54 (saved_runs/). --app is the folder with the built
pokeemerald.gba (default: app/). The save has 8 Badges; the pictures that need an earlier player have Badges and flags
cleared in memory: 2 Badges for the Trainer Card (UI-009, UI-018 to UI-022 speak of such a player), 5 for UI-010, UI-023
and UI-024.

UI-025 (the Mega trigger) and UI-026 (the Pokédex's "Weak to" line) come from the save of grass-average-0-r3x54: its
VENUSAUR holds VENUSAURITE, and EXEGGUTOR (seven weaknesses) is marked as caught in memory for the Pokédex page.
--capture takes only the base pictures that the --only tickets need.

UI-010, UI-019 and UI-025 are built (option A of each): their sheets paint on the screens as they were before that,
so --only leaves them out with a newer build."""
import argparse
import re
import struct
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

APP = Path(__file__).resolve().parents[1]
REPO = APP.parent
RUN = "water-average-0-all54"
GRASS_RUN = "grass-average-0-r3x54"  # UI-025 and UI-026


# ---------------------------------------------------------------------------
# Base pictures
# ---------------------------------------------------------------------------

def capture(shots: Path, app: Path, tickets: list[str]) -> None:
    sys.path[:0] = [str(REPO / "agents" / "mcp"), str(REPO / "tests" / "play")]
    import mcp_server as gba
    gba.APP = app
    import screens

    shots.mkdir(parents=True, exist_ok=True)
    if "UI-025" in tickets:
        capture_mega(screens, shots)
    if "UI-026" in tickets:
        capture_dex_info(screens, gba, shots)
    if set(tickets) - {"UI-025", "UI-026"}:
        capture_water(screens, gba, shots)


def capture_mega(screens, shots: Path) -> None:
    """The move menu of a Pokémon holding its Mega Stone, before and after START, in a wild battle."""
    game = screens.Screens(REPO / "agents" / "saved_runs" / GRASS_RUN / "game.sav", shots, 2)
    game.warp("ROUTE101", (3, 4))
    party = game.emu.symbols["gParties"]
    lead = game.emu.read(party, screens.gba.POKEMON_SIZE)
    game.edit_mon(0, move="SWEET_SCENT")
    game.menu("POKéMON"); game.press("A", release=30); game.press("DOWN", release=10); game.press("A", release=60)
    game.emu.write(party, lead)
    if not game.wait_for(lambda: game.screen() == "BattleMainCB2") or not game.wait_for(lambda: game.controller() == "HandleInputChooseAction", "B"):
        sys.exit("no wild battle")
    game.press("A", release=60); game.shot("mega")
    game.press("START", release=60); game.shot("megaon")
    game.emu.close()


def capture_dex_info(screens, gba, shots: Path) -> None:
    """The Pokédex's INFO page of EXEGGUTOR, marked as caught in memory: seven weaknesses, one of them x4."""
    import subprocess
    game = screens.Screens(REPO / "agents" / "saved_runs" / GRASS_RUN / "game.sav", shots, 2)
    number, flag_bytes = 103, 129  # its national number; the size of dexSeen, which lies before dexCaught
    for flags in (game.dex_at, game.dex_at - flag_bytes):
        at = game.u32("gSaveBlock1Ptr") + flags + (number - 1) // 8
        game.emu.write(at, bytes([game.emu.read(at, 1)[0] | 1 << (number - 1) % 8]))
    listing = subprocess.run(["arm-none-eabi-nm", str(gba.APP / "pokeemerald.elf")], capture_output=True, text=True).stdout
    at = next(int(line.split()[0], 16) for line in listing.splitlines() if line.endswith(" sLastSelectedPokemon"))
    game.emu.write(at, (number - 3).to_bytes(2, "little"))  # the list opens with its cursor on #103
    game.menu("POKéDEX"); game.emu.command("wait 60"); game.press("A", release=150); game.shot("dexinfo")
    game.emu.close()


def capture_water(screens, gba, shots: Path) -> None:
    """The base pictures of UI-009, UI-010 and UI-018 to UI-024."""
    from play.common import MOVE_NAMES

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
    capture_quests_and_map(game)

    game.warp("ROUTE101", (3, 4)); emu.command("wait 120")  # wild Pokémon here: the dex's footer shows R DEXNAV
    game.menu("POKéDEX"); emu.command("wait 60")
    game.press("DOWN", 72, release=12); emu.command("wait 40"); game.shot("dex"); game.back()
    capture_party(game)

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


def five_badges(game) -> dict[int, bool]:
    """Make the save a player with 5 Badges, on the way to the sixth (UI-023, UI-024, UI-010). Returns what to put back."""
    import story_check
    names = ["FLAG_SYS_GAME_CLEAR", "FLAG_SOOTOPOLIS_ARCHIE_MAXIE_LEAVE", "FLAG_DAILY_TOTEM_DEN"]
    names += [f"FLAG_VISITED_{town}" for town in ("FORTREE_CITY", "LILYCOVE_CITY", "MOSSDEEP_CITY", "SOOTOPOLIS_CITY",
                                                  "PACIFIDLOG_TOWN", "EVER_GRANDE_CITY")]
    off = [game.badge_flag + i for i in range(5, 8)] + list(story_check.flag_ids(*names).values())
    was = {flag: bool(game.emu.read(game.u32("gSaveBlock1Ptr") + game.flags_at + flag // 8, 1)[0] >> flag % 8 & 1) for flag in off}
    for flag in off:
        game.set_flag(flag, False)
    return was


def put_back(game, flags: dict[int, bool]) -> None:
    for flag, on in flags.items():
        game.set_flag(flag, on)


def capture_quests_and_map(game) -> None:
    flags = five_badges(game)
    # VAR_MONOTYPE_MENTOR, VAR_MONOTYPE_TRIALS, VAR_MONOTYPE_DEX_REWARDS: mid-game values, so nothing is done or ready
    kept = {var: game.var(var) for var in (0x4091, 0x409B, 0x409D)}
    for var, value in ((0x4091, 3), (0x409B, 0), (0x409D, 1)):
        game.var(var, value)
    for visit in range(2):  # the first visit reads every entry, so the second has no NEW marks left
        game.press("START", release=40); game.press("SELECT", release=150)
        if visit:
            game.shot("quests")
        for _ in range(24):
            if not visit:
                game.press("DOWN", release=20)
        game.back()

    game.menu("POKéNAV"); game.emu.command("wait 120"); game.press("A", release=150)
    game.shot("navgrey")
    for step, times in (("LEFT", 4), ("UP", 5)):  # from LITTLEROOT to RUSTBORO CITY
        for _ in range(times):
            game.press(step, hold=2, release=24)
    game.shot("navrustboro")
    game.back()
    for var, value in kept.items():
        game.var(var, value)
    put_back(game, flags)


def capture_party(game) -> None:
    """The little menu of the party's second Pokémon on ROUTE 101, where FLY works and FLASH does not."""
    flags = five_badges(game)
    def choose(name: str) -> None:
        game.menu("POKéMON"); game.press("DOWN", release=20); game.press("RIGHT", release=20); game.press("A", release=40)
        game.shot(name)
    choose("partymenu")
    game.press("DOWN", 2, release=12); game.press("A", release=120); game.shot("partycant")  # FLASH: "Can't use that here."
    game.back()
    flash = game.badge_flag + 1  # without the second Badge the list is the one option B would show
    game.set_flag(flash, False)
    choose("partynoflash")
    game.back()
    game.set_flag(flash, True)
    put_back(game, flags)


# ---------------------------------------------------------------------------
# The game's fonts
# ---------------------------------------------------------------------------

FONTS = {"normal": "Normal", "narrow": "Narrow", "small": "Small", "small_narrow": "SmallNarrow", "narrower": "Narrower",
         "small_narrower": "SmallNarrower"}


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

    def ink_rows(self, text: str) -> list[int]:
        """The rows of the text's cells that have ink."""
        return [j for c in text for j in range(16) for i in range(self.widths[self.chars[c]])
                if self.pixels[self.chars[c] % 16 * 16 + i, self.chars[c] // 16 * 16 + j] == 1]

    def ink_top(self, text: str) -> int:
        """Rows above the highest ink of the text in its cells."""
        return min(self.ink_rows(text))

    def wrap(self, text: str, width: int) -> list[str]:
        lines = [""]
        for word in text.split():
            longer = f"{lines[-1]} {word}".strip()
            if self.width(longer) > width and lines[-1]:
                lines.append(word)
            else:
                lines[-1] = longer
        return lines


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
    # UI-023: the quest log's header
    # -----------------------------------------------------------------------

    def header(self, image, text):
        """DrawHeader of src/monotype/quest_log.c with `text` on the right."""
        small = self.font["small_narrow"]
        rect(image, (60, 0, 240, 15), LOG_ACCENT)
        small.draw(image, 234 - small.width(text), 1, text, WHITE, LOG_DEEP)

    def header_strip(self, caption, text):
        """The header as it reads in another state, for under a label."""
        image = self.shot("quests").crop((0, 0, 240, 15))
        self.header(image, text)
        strip = Image.new("RGB", (216, 15), PAPER)
        self.font["small"].draw(strip, 0, 1, caption, DARK, SHADE)
        strip.paste(image.crop((134, 0, 240, 15)), (110, 0))
        if self.font["small"].width(caption) > 108:
            raise SystemExit(f"quest log: the caption '{caption}' does not fit")
        return strip

    def done_rows(self, image):
        """Option C: the list at its end, where won Badges and passed steps are DONE rows (DrawList, DrawText)."""
        narrow, small = self.font["narrow"], self.font["small_narrow"]
        page = image.getpixel((2, 20))
        rect(image, (0, 17, 240, 86), page)
        rows = ["Knuckle Badge", "Steven's Letter", "Dynamo Badge", "Heat Badge", "Balance Badge"]
        for row, name in enumerate(rows):
            y = 18 + 13 * row
            chosen = row == len(rows) - 1
            if chosen:
                rect(image, (4, y - 1, 230, y + 12), LOG_ACCENT, rounded=True)
                rect(image, (5, y, 229, y + 11), LOG_PALE, rounded=True)
            narrow.draw(image, 10, y - 2, name.replace("'", "\u2019"), LOG_GREY, LOG_PALE_SHADOW if chosen else LOG_SHADOW)
            width = small.width("DONE") + 6
            rect(image, (226 - width, y, 226, y + 11), LOG_DONE, rounded=True)
            small.draw(image, 226 - width + 3, y - 1, "DONE", WHITE, LOG_DONE)
        rect(image, (233, 18, 236, 81), LOG_EDGE)  # the scroll bar at the bottom: 5 of 15 rows
        rect(image, (233, 60, 236, 81), LOG_ACCENT)
        rect(image, (4, 86, 236, 144), LOG_EDGE, rounded=True)
        rect(image, (5, 87, 235, 143), WHITE, rounded=True)
        for i, line in enumerate(("You beat your father NORMAN and won the", "BALANCE BADGE in PETALBURG CITY.")):
            narrow.draw(image, 10, 85 + 14 * i, line.replace("'", "\u2019"), LOG_DARK, LOG_SHADOW)

    def ui023(self):
        now = self.shot("quests")
        a, b, c = now.copy(), now.copy(), now.copy()
        self.header(a, "8 open")
        self.header(b, "Badges 5/8")
        self.header(c, "Open 8  /  Done 7")
        self.done_rows(c)
        return [(now, "Now: 5 Badges, and it says Done 0"),
                (a, "Only what is open, until a quest is done"),
                (b, "Story progress: Badges won"),
                (c, "Badges and steps become DONE rows at the end")]

    # -----------------------------------------------------------------------
    # UI-024: the town map's marks
    # -----------------------------------------------------------------------

    def name_box(self, source, name, second):
        """The full view's name box of `source`, one line higher, with `second` under the name."""
        narrow = self.font["narrow"]
        image = source.copy()
        top = source.crop((128, 120, 240, 128))
        side = source.crop((128, 128, 240, 129))
        image.paste(top, (128, 106))
        for y in range(114, 144):
            image.paste(side, (128, y))
        rect(image, (135, 128, 234, 129), WHITE)
        for y, text, ink in ((113, name, DARK), (128, second, DEEP)):
            rect(image, (135, y, 235, y + 15), WHITE)
            if 137 + narrow.width(text) > 235:
                raise SystemExit(f"map: '{text}' does not fit the name box")
            narrow.draw(image, 137, y, text, ink, SHADE)
        return image

    def key(self, image, source):
        """Option A: what the three marks mean, on the sea above the name box."""
        small = self.font["small_narrow"]
        rect(image, (164, 93, 238, 123), NIGHT, rounded=True)
        rect(image, (165, 94, 237, 122), WHITE, rounded=True)
        for i, ((x, y), word) in enumerate((((20, 92), "City"), ((36, 20), "Town"), ((108, 20), "Not visited"))):
            image.paste(source.crop((x - 4, y - 4, x + 4, y + 4)), (168, 96 + 9 * i))
            if small.draw(image, 179, 92 + 9 * i, word, DARK, SHADE) > 236:
                raise SystemExit(f"map key: {word} does not fit")

    def town_names(self, image):
        """Option C: every town's and city's name beside its mark; the ones not visited yet in grey."""
        font = self.font["small_narrow"]
        for name, x, y, visited in TOWNS:
            end = x + font.width(name)
            if x < 1 or end > 239 or y < -3:
                raise SystemExit(f"map: {name} is off the screen")
            for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (1, 1), (-1, 1), (1, -1), (-1, -1)):
                font.draw(image, x + dx, y + dy, name, OUTLINE)
            font.draw(image, x, y, name, WHITE if visited else (189, 189, 198))

    def ui024(self):
        now = self.shot("navgrey")
        a = now.copy()
        self.key(a, now)
        b = self.name_box(self.shot("navrustboro"), "RUSTBORO CITY", "GYM, POKéMON CENTER")
        c = now.copy()
        self.town_names(c)
        return [(now, "Now: red, blue and grey are not explained"),
                (a, "A key of the marks. UI-021's arrow and ring still fit"),
                (b, "Name box says Gym, Center, legend. UI-021 C's Next line sits below"),
                (c, "Town names on the map. Crowds UI-021's arrow and ring")]

    def box_strips(self):
        """B's name box at two more places, side by side."""
        source = self.shot("navrustboro")
        boxes = [self.name_box(source, name, second).crop((130, 107, 238, 147)) for name, second in
                 (("OLDALE TOWN", "POKéMON CENTER"), ("ROUTE 111", "LEGEND: Desert Ruins"))]
        strip = Image.new("RGB", (boxes[0].width * 2 + 4, boxes[0].height), PAPER)
        for i, box in enumerate(boxes):
            strip.paste(box, (i * (box.width + 4), 0))
        return strip

    # -----------------------------------------------------------------------
    # UI-010: field moves in the party menu
    # -----------------------------------------------------------------------

    def greyed(self, image):
        """FLASH in the little menu in a pale grey: paler than SWITCH and ITEM, which work."""
        changed = 0
        for y in range(89, 105):
            for x in range(12, 80):
                r, g, b = image.getpixel((x, y))
                if b - r > 40:  # the blue letters and their blue shadow
                    changed += 1
                    image.putpixel((x, y), (173, 173, 181) if r < 120 else (231, 231, 231))
        if not changed:
            raise SystemExit("party menu: no blue FLASH where it was expected")

    def message(self, source, text):
        """The party screen with `text` in place of "Can't use that here." under the cards."""
        normal = self.font["normal"]
        image = source.copy()
        ground = source.getpixel((2, 150))
        rect(image, (6, 144, 180, 160), ground)
        if 8 + normal.width(text) > 180:
            raise SystemExit(f"party menu: '{text}' runs into CANCEL")
        normal.draw(image, 8, 144, text, INK, SHADE)
        return image

    def ui010(self):
        now = self.shot("partymenu")
        a = now.copy()
        self.greyed(a)
        b = self.shot("partynoflash")
        c = self.message(self.shot("partycant"), "Flash only lights dark caves.")
        return [(now, "Now: FLASH is blue on a route, where it can't work"),
                (a, "What can't be used here is pale grey"),
                (b, "What can't be used here is left out"),
                (c, "Grey as in A; choosing it says why")]

    def party_strip(self):
        """C's grey row, and what it says for FLY, indoors."""
        rows = self.shot("partymenu")
        self.greyed(rows)
        text = "Fly only works outdoors."
        said = self.message(self.shot("partycant"), text).crop((4, 144, 12 + self.font["normal"].width(text), 160))
        strip = Image.new("RGB", (56 + said.width, 32), PAPER)
        strip.paste(rows.crop((14, 73, 64, 105)), (0, 0))
        strip.paste(said, (56, 8))
        return strip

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


    # -----------------------------------------------------------------------
    # UI-025: the Mega trigger
    # -----------------------------------------------------------------------

    def tiny(self, image, x, y, word, colour):
        """Capitals five rows high, as on the L MOVE INFO tab."""
        for c in word:
            stamp(image, x, y, TINY[c], {"#": colour})
            x += len(TINY[c][0]) + 1

    def mega_tab(self, image):
        """A START MEGA tab standing on the trigger, made of the L MOVE INFO tab's frame."""
        source = Image.open(APP / "graphics" / "battle_interface" / "move_info_window_l.png")
        frame = source.convert("RGB")
        for y in range(source.height):
            for x in range(source.width):
                frame.putpixel((x, y), (0, 0, 0) if source.getpixel((x, y)) == 0 else gba_rgb(*frame.getpixel((x, y))))
        left, top = 108, 61
        nine_slice(image, frame, (0, 0, 31, 29), (left, top, left + 28, top + 23))
        rect(image, (left + 2, top + 3, left + 26, top + 11), TAB_PILL, rounded=True)
        rect(image, (left + 3, top + 10, left + 25, top + 11), TAB_GREY)
        rect(image, (left + 25, top + 4, left + 26, top + 10), TAB_GREY)
        self.tiny(image, left + 4, top + 4, "START", TAB_GREY)
        self.tiny(image, left + 5, top + 13, "MEGA", TAB_INK)

    def mega_chip(self, image):
        """Option B, once armed: a MEGA chip in the trigger's colours on the rim of the PP and type box. Beside the type there
        is no room for it with a long type name, and on the PP line it would hide the effectiveness arrow."""
        small = self.font["small"]
        rect(image, (165, 108, 203, 123), OUTLINE, rounded=True)
        for x in range(166, 202):
            place = (x - 166) / 35 * (len(RAINBOW) - 1)
            step = min(int(place), len(RAINBOW) - 2)
            rect(image, (x, 109, x + 1, 122), mix(RAINBOW[step], RAINBOW[step + 1], place - step))
        x, y = 184 - small.width("MEGA") // 2, 115 - (min(small.ink_rows("MEGA")) + max(small.ink_rows("MEGA"))) // 2
        for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1), (1, 1), (-1, 1), (1, -1), (-1, -1)):
            small.draw(image, x + dx, y + dy, "MEGA", OUTLINE)
        small.draw(image, x, y, "MEGA", WHITE)

    def lit_box(self, image):
        """Option C, once armed: the move box's rim and the ground around it in VENUSAURITE's pink, and the words on the rim."""
        rim, ground = (181, 189, 198), (239, 247, 247)
        for y in range(112, 160):
            for x in range(240):
                colour = image.getpixel((x, y))
                if colour == rim:
                    image.putpixel((x, y), STONE)
                elif colour == ground:
                    image.putpixel((x, y), STONE_PALE)
        small = self.font["small"]
        words = "MEGA EVOLUTION READY"
        width = small.width(words) + 6
        rect(image, (238 - width, 109, 238, 122), OUTLINE, rounded=True)
        rect(image, (239 - width, 110, 237, 121), STONE, rounded=True)
        y = 115 - (min(small.ink_rows(words)) + max(small.ink_rows(words))) // 2
        small.draw(image, 241 - width, y, words, WHITE, STONE_DEEP)

    def ui025(self):
        now, armed = self.shot("mega"), self.shot("megaon")
        if now.getpixel((166, 115)) == now.getpixel((100, 135)):
            raise SystemExit("mega: the move box is not where it was expected")
        a = now.copy()
        self.mega_tab(a)
        b, c = armed.copy(), armed.copy()
        self.mega_tab(b)
        self.mega_chip(b)
        self.lit_box(c)
        self.mega_tab(c)
        return [(now, "Now: a small DNA mark, nothing says START"),
                (a, "A START MEGA tab stands on the mark"),
                (b, "Tab; once on, a bright MEGA chip"),
                (c, "Tab; once on, the move box lights up")]

    def trigger_strips(self):
        """The trigger after START, today and with A's tab: the DNA mark gets its colours."""
        def strip(caption, image):
            small = self.font["small"]
            crop = image.crop((104, 60, 140, 104))
            out = Image.new("RGB", (36 + crop.width, crop.height), PAPER)
            for i, line in enumerate(caption.split("\n")):
                small.draw(out, 0, 8 + 13 * i, line, DARK, SHADE)
                if small.width(line) > 34:
                    raise SystemExit(f"mega: the caption '{line}' does not fit")
            out.paste(crop, (36, 0))
            return out

        armed = self.shot("megaon")
        tabbed = armed.copy()
        self.mega_tab(tabbed)
        return strip("After\nSTART:", armed), strip("After\nSTART:", tabbed)

    # -----------------------------------------------------------------------
    # UI-026: the Pokédex's "Weak to" line
    # -----------------------------------------------------------------------

    # EXEGGUTOR's weaknesses in the page's order (x4 first), and its description.
    WEAK = [("BUG", True), ("FLY", False), ("POI", False), ("GHO", False), ("FIR", False), ("ICE", False), ("DAR", False)]
    ENTRY = ("Originally from the tropics, Exeggutor’s heads grow larger from exposure to strong sunlight. "
             "It is said that when the heads fall, they group to form an Exeggcute.")

    def weakness(self, image, x, y, weak, height=8, font="small_narrower"):
        """One type's chip with its top left at (x, y), and "x4" beside it; returns the x for the next one."""
        sys.path.insert(0, str(APP / "dev_scripts"))
        from monotype_type_chips import SHEETS  # the type colours
        kind, double = weak
        face = self.font[font]
        name = kind.title()
        width = face.width(name) + 3
        colour = gba_rgb(*dict(SHEETS[0] + SHEETS[1])[kind])
        rect(image, (x, y, x + width - 1, y + height), colour)
        rows = face.ink_rows(kind.title())
        top = y + (height - (max(face.ink_rows("B")) - min(rows) + 1) + 1) // 2 - min(rows)
        face.draw(image, x + 1, top, name, WHITE, colour)  # the shadow in the chip's colour, as the game draws it
        if double:
            face.draw(image, x + width, top, "x4", DARK, SHADE)
            width += face.width("x4") + 1
        return x + width + 1

    def label_on_line(self, image, x, chip_top, font):
        """"Weak to" on the baseline of the chips whose top is chip_top; returns the x after it."""
        face = self.font[font]
        return face.draw(image, x, chip_top + 7 - max(face.ink_rows("Wea")), "Weak to", DARK, SHADE)

    def ui026(self):
        now = self.shot("dexinfo")
        page = now.getpixel((1, 88))
        if now.getpixel((8, 96)) != WHITE or now.getpixel((2, 100)) == page:
            raise SystemExit("dex: the description box is not where it was expected")
        clean = now.copy()
        rect(clean, (0, 82, 147, 92), page)  # the weakness line
        for y in range(92, 94):  # its descenders, on the description box's top
            rect(clean, (8, y, 147, y + 1), now.getpixel((200, y)))

        # A: the box starts 16 lines lower and holds three lines in a narrower font; the row takes what it gave up
        a = clean.copy()
        top = 108
        border = clean.crop((2, 92, 238, 96))
        rect(a, (2, 92, 240, top), page)
        a.paste(border, (2, top))
        for y in range(top + 4, 160):  # the box without its text: each row as it is at the right margin
            rect(a, (8, y, 231, y + 1), now.getpixel((231, y)))
        face = self.font["narrow"] if len(self.font["narrow"].wrap(self.ENTRY, 224)) <= 3 else self.font["narrower"]
        lines = face.wrap(self.ENTRY, 224)
        if len(lines) > 3:
            raise SystemExit("dex: the description needs more than three lines")
        left = (240 - max(face.width(line) for line in lines)) // 2
        for i, line in enumerate(lines):
            face.draw(a, left, top + 3 + 14 * i, line, DARK, PALE_SHADE)
        x = self.font["normal"].draw(a, 6, 92, "Weak to", DARK, PALE_SHADE) + 4
        for weak in self.WEAK:
            x = self.weakness(a, x, 93, weak, 14, "normal")
        if x > 238:
            raise SystemExit(f"dex A: the weakness row is {x - 238} pixels too wide")

        # B: types up 3 lines, the footprint to the left, HT and WT on one line, two rows of chips under them
        b = clean.copy()
        types = now.crop((146, 49, 215, 63))
        stats = now.crop((146, 64, 240, 92))
        footprint = now.crop((119, 52, 139, 74))
        rect(b, (116, 50, 145, 75), page)  # the footprint box and the lines that tie it to the HT box
        b.paste(footprint, (94, 62))
        rect(b, (146, 49, 215, 63), page)
        b.paste(types, (146, 46))
        rect(b, (146, 64, 240, 92), page)
        edge = stats.getpixel((1, 10))
        rect(b, (119, 60, 238, 74), edge, rounded=True)
        rect(b, (120, 61, 237, 73), WHITE)
        rect(b, (121, 61, 124, 73), now.getpixel((8, 8)))  # the green bar
        face = self.font["narrow"]
        x = 128
        for text, gap in (("HT", 4), ("6’07”", 12), ("WT", 4), ("264.6 lbs.", 0)):
            x = face.draw(b, x, 60, text, DARK, PALE_SHADE) + gap
        if x > 237:
            raise SystemExit(f"dex B: HT and WT are {x - 237} pixels too wide")
        x = self.label_on_line(b, 121, 74, "small_narrow") + 3
        for weak in self.WEAK[:3]:
            x = self.weakness(b, x, 74, weak, 9, "small_narrow")
        if x > 239:
            raise SystemExit(f"dex B: the first row is {x - 239} pixels too wide")
        x = 158
        for weak in self.WEAK[3:]:
            x = self.weakness(b, x, 83, weak, 9, "small_narrow")
        if x > 239:
            raise SystemExit(f"dex B: the second row is {x - 239} pixels too wide")

        # C: the same place, a margin and a larger "Weak to"; the HT/WT box gives up the pixels on its left
        c = clean.copy()
        shift = 15
        box = now.crop((146, 63, 240, 92))
        rect(c, (146, 63, 240, 92), page)
        c.paste(box.crop((0, 0, 8, 29)), (146 + shift, 63))           # its left edge with the green bar
        c.paste(box.crop((8 + shift, 0, 94, 29)), (154 + shift, 63))  # the right part, where the values stand
        for y in range(66, 90):  # the labels HT and WT, moved along
            for x in range(154, 171):
                colour = now.getpixel((x, y))
                if colour in (DARK, PALE_SHADE):
                    c.putpixel((x + shift, y), colour)
        x = self.label_on_line(c, 8, 83, "narrow") + 3
        for weak in self.WEAK:
            x = self.weakness(c, x, 83, weak)
        if x - 1 > 146 + shift:
            raise SystemExit(f"dex C: the chips run {x - 147 - shift} pixels into the HT/WT box")
        return [(now, "Now: \"Weak to\" is tiny and on the edge"),
                (a, "Text box of three narrower lines; big row"),
                (b, "\"Weak to\" on the right, under a one-line HT/WT"),
                (c, "Bigger \"Weak to\" off the edge; narrower HT box")]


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
# The quest log's colours, as the emulator shows them with a Water player.
LOG_ACCENT, LOG_DEEP, LOG_PALE, LOG_PALE_SHADOW = (66, 132, 231), (41, 90, 156), (206, 222, 247), (173, 198, 239)
LOG_DARK, LOG_SHADOW, LOG_EDGE = (49, 57, 74), (214, 222, 231), (181, 189, 206)
LOG_GREY, LOG_DONE = gba_rgb(120, 128, 144), gba_rgb(72, 160, 80)
# UI-024, option C: (name, x, y of its text on the 240x160 screen, visited by a player with 5 Badges).
TOWNS = [("Fallarbor", 41, 13, True), ("Fortree", 93, 23, False), ("Lavaridge", 57, 37, True), ("Lilycove", 146, 30, False),
         ("Mossdeep", 193, 46, False), ("Rustboro", 17, 48, True), ("Mauville", 66, 53, True), ("Verdanturf", 49, 72, True),
         ("Petalburg", 2, 76, True), ("Oldale", 49, 85, True), ("Littleroot", 27, 113, True), ("Slateport", 82, 100, True),
         ("Dewford", 35, 128, True), ("Pacifidlog", 130, 105, False), ("Sootopolis", 160, 81, False), ("Ever Grande", 184, 97, False)]
# UI-025: the tab's colours (move_info_window_l.png), the armed trigger's, and VENUSAURITE's pink.
TAB_PILL, TAB_GREY, TAB_INK = gba_rgb(249, 253, 255), gba_rgb(107, 115, 115), gba_rgb(82, 74, 90)
RAINBOW = [(231, 90, 189), (148, 123, 255), (66, 173, 247), (41, 189, 156), (222, 189, 41), (247, 123, 74)]
STONE, STONE_PALE, STONE_DEEP = gba_rgb(248, 80, 192), gba_rgb(255, 200, 236), gba_rgb(152, 32, 112)
TINY = {"S": [".##", "#..", ".#.", "..#", "##."], "T": ["###", ".#.", ".#.", ".#.", ".#."],
        "A": [".#.", "#.#", "###", "#.#", "#.#"], "R": ["##.", "#.#", "##.", "#.#", "#.#"],
        "M": ["#...#", "##.##", "#.#.#", "#...#", "#...#"], "E": ["###", "#..", "##.", "#..", "###"],
        "G": [".###", "#...", "#.##", "#..#", ".###"]}
LABEL = {"2": [".####.", "##..##", "...##.", "..##..", ".##...", "######"],
         "8": [".####.", "##..##", ".####.", "##..##", "##..##", ".####."],
         "/": ["....##", "....##", "...##.", "..##..", ".##...", "##...."]}


# ---------------------------------------------------------------------------
# The sheets
# ---------------------------------------------------------------------------

TITLES = {"UI-009": "Start menu", "UI-010": "Field moves in the party menu", "UI-018": "Bag pockets", "UI-019": "Pokédex list",
          "UI-020": "Move effectiveness", "UI-021": "Town map", "UI-022": "Trainer Card", "UI-023": "Quest log header",
          "UI-024": "Town map marks", "UI-025": "Battle: the Mega trigger", "UI-026": "Pokédex: Weak to"}
PICKS = {"UI-009": 1, "UI-010": 3, "UI-018": 3, "UI-019": 1, "UI-020": 2, "UI-021": 3, "UI-022": 3, "UI-023": 2,
         "UI-024": 2, "UI-025": 3, "UI-026": 2}  # 1 = A, 2 = B, 3 = C
FOOTNOTES = {"UI-025": "Any of A, B or C can also get the words: the trial's line and the quest log say "
                       "\"Press START while choosing a move.\""}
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
    """One picture at `scale` with its name and label under it, and under them `extra` at the same scale."""
    width = 240 * scale
    face, name_face = type_face(size), type_face(size + 4)
    measure = ImageDraw.Draw(image)
    x = 8 + measure.textlength(name + "  ", font=name_face)
    lines = [""]
    for word in label.split():
        if lines[-1] and measure.textlength(f"{lines[-1]} {word}", font=face) > width - x - 8:
            lines.append(word)
        else:
            lines[-1] = f"{lines[-1]} {word}".strip()
    below = 160 * scale + 6 + len(lines) * (size + 6) + 8
    height = max(160 * scale + size * 2 + 22, below if extra is None else below + extra.height * scale + 6)
    out = Image.new("RGB", (width, height), PAPER)
    out.paste(image.resize((width, 160 * scale), Image.NEAREST), (0, 0))
    draw = ImageDraw.Draw(out)
    draw.text((8, 160 * scale + 6), name, font=name_face, fill=BLUE)
    for i, line in enumerate(lines):
        draw.text((x, 160 * scale + 6 + i * (size + 6)), line, font=face, fill=TEXT)
    if extra is not None:
        left = max(8, min(int(x), width - extra.width * scale - 8))
        out.paste(extra.resize((extra.width * scale, extra.height * scale), Image.NEAREST), (left, below))
    return out


def grid(panels, title, columns=2, gap=16, head=64, footnote=""):
    width = columns * panels[0].width + (columns + 1) * gap
    rows = [panels[i:i + columns] for i in range(0, len(panels), columns)]
    face, lines = type_face(28), []
    for word in footnote.split():
        if lines and face.getlength(f"{lines[-1]} {word}") <= width - 2 * gap:
            lines[-1] += f" {word}"
        else:
            lines.append(word)
    height = head + sum(max(p.height for p in row) + gap for row in rows) + (40 * len(lines) + gap if lines else 0)
    sheet = Image.new("RGB", (width, height), (200, 202, 210))
    draw = ImageDraw.Draw(sheet)
    draw.text((gap, 12), title, font=type_face(36), fill=TEXT)
    y = head
    for row in rows:
        for i, item in enumerate(row):
            sheet.paste(item, (gap + i * (item.width + gap), y))
        y += max(p.height for p in row) + gap
    for line in lines:
        draw.text((gap, y), line, font=face, fill=TEXT)
        y += 40
    return sheet


def draw_sheets(shots: Path, out: Path, tickets: list[str]) -> None:
    out.mkdir(parents=True, exist_ok=True)
    art = Art(shots)
    screens = {ticket: getattr(art, ticket.lower().replace("-", ""))() for ticket in tickets}
    legends = art.legends() if "UI-020" in tickets else {}
    if "UI-023" in tickets:
        legends |= {("UI-023", 0): art.header_strip("For the CHAMPION:", "Open 9  /  Done 0"),
                    ("UI-023", 1): art.header_strip("Once one is done:", "7 open  /  Done 1"),
                    ("UI-023", 2): art.header_strip("For the CHAMPION:", "Badges 8/8")}
    if "UI-024" in tickets:
        legends[("UI-024", 2)] = art.box_strips()
    if "UI-010" in tickets:
        legends[("UI-010", 3)] = art.party_strip()
    if "UI-025" in tickets:
        legends[("UI-025", 0)], legends[("UI-025", 1)] = art.trigger_strips()
    for ticket, pictures in screens.items():
        panels = [panel(image, NAMES[i], label.removeprefix("Now: "), 3, 28, legends.get((ticket, i)))
                  for i, (image, label) in enumerate(pictures)]
        grid(panels, f"{ticket}  {TITLES[ticket]}", footnote=FOOTNOTES.get(ticket, "")).save(out / f"{ticket}.png")

    pairs = []
    for ticket, pictures in screens.items():
        pick = PICKS[ticket]
        pair = [panel(pictures[0][0], "Now", "", 2, 22),
                panel(pictures[pick][0], NAMES[pick], pictures[pick][1], 2, 22, legends.get((ticket, pick)))]
        block = Image.new("RGB", (pair[0].width * 2 + 8, max(p.height for p in pair) + 34), PAPER)
        ImageDraw.Draw(block).text((8, 4), f"{ticket}  {TITLES[ticket]}", font=type_face(24), fill=TEXT)
        for i, item in enumerate(pair):
            block.paste(item, (i * (pair[0].width + 8), 34))
        pairs.append(block)
    grid(pairs, "Now, and the option suggested for each", 1 if len(pairs) <= 3 else 2, gap=20).save(out / "overview.png")
    print(f"sheets in {out}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("shots", type=Path, help="the folder of base pictures")
    parser.add_argument("out", type=Path, nargs="?", help="where the sheets go")
    parser.add_argument("--capture", action="store_true", help="take the base pictures into SHOTS")
    parser.add_argument("--app", type=Path, default=APP, help="the folder with the built ROM, for --capture")
    parser.add_argument("--only", nargs="+", default=list(TITLES), choices=list(TITLES), metavar="UI-0NN",
                        help="draw these tickets' sheets (default: all)")
    arguments = parser.parse_args()
    if arguments.capture:
        capture(arguments.shots.resolve(), arguments.app.resolve(), arguments.only)
    if arguments.out:
        draw_sheets(arguments.shots.resolve(), arguments.out.resolve(), arguments.only)
    elif not arguments.capture:
        parser.error("give OUT, the folder for the sheets")
