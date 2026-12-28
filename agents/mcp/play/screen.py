"""Game's methods about the screen: text being printed and waiting, the tasks and menus that are up, text read off a
window's pixels, and `advance`, which lets the game run until the player has to decide something.
Needs common; mixed into Game (game.py)."""

import re
import struct
import zlib
from functools import cached_property

from .common import BRAILLE, CHARS, MOVE_NAMES, decode, source, squash

gba = None  # mcp_server, set by play_tools.register()


# EVOSTATE_REPLACE_MOVE's number in the evolution scene's list of states
EVO_REPLACE_MOVE = re.findall(r"^\s+(EVOSTATE_\w+),", source("src/evolution_scene.c"), re.M).index("EVOSTATE_REPLACE_MOVE")
MENU_TASK = re.compile(r"YesNo|Multichoice|ListMenu|Input|Shop|StartMenu|ScrollingMultichoice")
# struct PokemonSummaryScreenData (src/pokemon_summary_screen.c): currentMon at 0x0C, the summary from 0x70 to 0xC0, four
# pages of two 0x800 tilemaps, eight bytes of modes and page numbers, a byte of padding, newMove, then the cursor.
NEW_MOVE_AT = 0x40CA


MOVES = {squash(n) for n in MOVE_NAMES.values()}
# How much of a text buffer is read: all of gStringVar4 (0x3E8, app/include/string_util.h). The longest field box is
# about 850 letters; 400 cut 90 of them. (A battle's buffer is smaller; either text ends at its 0xFF.)
TEXT_BYTES = 1000
# A screen still being set up reads no button, between the fade that hid the last one and its own (the summary: 13 frames).
LOADING = re.compile(r"CB2_(Init|Show|SetUp|Load|Open)")
# ...nor does the summary while it changes to the Pokémon above or below (longer than a press and its release) or slides
# to another page: its input task's place is taken by one of these.
BUSY_TASK = re.compile(r"Task_ChangeSummaryMon|PssScroll")
# gPaletteFade's `active` bit (include/palette.h, struct PaletteFadeControl): the top bit of the word after multipurpose1
# and the two time-of-day pointers. Byte 7, read until TLS-084, is in one of the pointers, and no fade was ever seen.
FADE_ACTIVE = 15


def is_news(text: str, me: str) -> bool:
    """Does this line change what the player has, or must do? A Pokémon joined or sent to the PC, something received or
    handed over, a Badge, a full Bag, an evolution, a move learned or refused. `me` is the player's name."""
    move = re.fullmatch(r".{1,14} (?:learned|did not learn(?: the move)?) (.+?)[!.…]+", text)
    if move:
        return squash(move[1]) in MOVES
    me = re.escape(me)
    return bool(re.search(rf"^{me} (received|obtained|found|handed over|got) |^Obtained | joined {me}!$|went to the PC|sent to the PC"
                          r"|(transferred|sent) to .{0,30}(PC|BOX)|BAG is full|^Too bad!|evolved into \S+!$|has Mega Evolved into |hatched from|TRIAL PASSED", text))


class ReadsScreen:
    """Game's reading of the screen, and `advance`."""

    # -- whether the screen takes a button --
    def fading(self) -> bool:
        """A screen fade is under way (gPaletteFade.active): a screen that fades reads no button."""
        return bool(self.u8(self.at["gPaletteFade"] + FADE_ACTIVE) & 0x80)

    def wait_settled(self, frames: int = 120) -> None:
        """Before a button: wait while the screen is fading, being set up or busy, or the press is lost (TLS-084). A
        settled screen costs three reads and no frame. After a wait the screen must be found settled twice, 4 frames
        apart: one frame lies between the fade out and the next screen's set-up."""
        calm, waited = 0, False
        for _ in range(frames // 4):
            busy = self.fading() or bool(LOADING.match(self.screen())) or any(map(BUSY_TASK.match, self.tasks()))
            calm = 0 if busy else calm + 1
            if not busy and (not waited or calm == 2):
                return
            waited = True
            self.e.command("wait 4")

    # -- text on screen --
    def printers(self) -> tuple[bool, bool]:
        """(some text is being printed, some text waits for a button press)."""
        printer, active, waiting = self.u32(self.at["sFirstTextPrinter"]), False, False
        for _ in range(8):
            if not 0x02000000 <= printer < 0x04000000:
                break
            flags, state = self.e.read(printer + self.printer_state - 1, 2)
            if flags & 0x40:
                active, waiting = True, waiting or state in (1, 2, 3)  # RENDER_STATE_WAIT, CLEAR, SCROLL_START: a press moves the text on
            printer = self.u32(printer + self.printer_next)
        return active, waiting

    def script_waits_for_button(self) -> bool:
        context = self.at["sGlobalScriptContext"]
        return self.u8(context + 1) == 2 and self.u32(context + self.native_at) & ~1 == self.at["WaitForAorBPress"] & ~1

    def mega_symbol(self) -> int | None:
        """The Mega symbol beside your HP box while the move list is open: None when the game shows none (it can't now),
        else 0, or 1 once START has armed it (src/battle_gimmick.c)."""
        size, callback = 72, self.at["SpriteCb_GimmickTrigger"] | 1  # sizeof(struct Sprite), include/sprite.h
        data = self.e.read(self.at["gSprites"], 65 * size)  # MAX_SPRITES + 1
        for at in range(0, len(data), size):
            # callback at 0x1C, animNum at 0x2A, data[1] (tHide) at 0x30, the inUse bit at 0x3E
            if struct.unpack_from("<I", data, at + 0x1C)[0] == callback and data[at + 0x3E] & 1 and not struct.unpack_from("<h", data, at + 0x30)[0]:
                return data[at + 0x2A]
        return None

    def yes_no_box(self) -> bool:
        """The battle script's own Yes/No box is up ("Use next Pokémon?"): no task and no controller asks for it."""
        command = self.u8(self.u32(self.at["gBattlescriptCurrInstr"]))
        return (self.u32(self.at["gBattleScriptingCommandsTable"] + 4 * command) & ~1 == self.at["Cmd_yesnobox"] & ~1
                and self.u8(self.at["gBattleCommunication"]) == 1)  # 1: the box is drawn

    def asks_use_next(self) -> bool:
        """The box up is "Use next Pokémon?": a wild battle, yours has fainted. Yes brings the party screen, No runs."""
        return self.in_battle() and self.yes_no_box() and not self.battler(0)["hp"]

    def new_text(self) -> str | None:
        # (the evolution scene writes in both, in and out of a battle: its "replace a move?" went by unread, Dec 22)
        battle, both = self.in_battle(), "Evolution" in self.screen()
        if battle and not both:
            # What a battle leaves in the field's buffer shows in no field box: a Ball picked in the bag writes "Aaa used
            # the Ultra Ball." there, and read after a knock-out it was a Ball thrown at a fainted Pokémon (TLS-030).
            self.said["gStringVar4"] = self.e.read(self.at["gStringVar4"], TEXT_BYTES).split(b"\xff")[0]
        for name in ("gStringVar4", "gDisplayedStringBattle") if both else ("gDisplayedStringBattle",) if battle else ("gStringVar4",):
            raw = self.e.read(self.at[name], TEXT_BYTES).split(b"\xff")[0]
            if raw and raw != self.said[name]:
                self.said[name] = raw
                if raw in BRAILLE:  # a sign in braille (braillemessage)
                    return f"(In braille) {BRAILLE[raw]}"
                text = decode(raw + b"\xff")
                # (the move menu's labels pass through the same buffer; "BADGES" is what the CONTINUE screen leaves in it,
                # read as a line by the first walk, which it stopped, TLS-062. Numbers alone, or PP and numbers, are a column of
                # the summary's stats, which it composes there: told by their shape, as they stay after it closes, TLS-075)
                return None if text.startswith("PP ") or text == "BADGES" or len(text) < 3 or re.fullmatch(r"(PP)?[\d /]+", text) else text
        return None

    def evolving(self) -> tuple[int, int] | None:
        """(what the evolution scene is asking: 4 is its own Yes/No box (MVSTATE_HANDLE_YES_NO, src/evolution_scene.c), the party
        number of the one evolving) while that scene learns a move, else None."""
        data = self.e.read(self.at["gTasks"], 16 * self.task_size)
        for i in range(16):
            task = data[i * self.task_size:(i + 1) * self.task_size]
            if task[4] and self.functions.get(struct.unpack_from("<I", task)[0] & ~1, "") == "Task_EvolutionScene":
                values = struct.unpack_from("<16h", task, 8)
                return (values[6], values[10]) if values[0] == EVO_REPLACE_MOVE else None
        return None

    def move_screen(self) -> tuple[dict, int, int] | None:
        """The summary screen that asks which move a new one replaces: (the Pokémon it shows, the new move, the line the
        cursor is on: 0 to 3 its moves, 4 the new one). None when it isn't up."""
        if "Task_HandleReplaceMoveInput" not in self.tasks():
            return None
        at = self.u32(self.at["sMonSummaryScreen"])
        mon, (move, cursor) = self.mon(self.e.read(at + 0xC, 100)), struct.unpack("<HB", self.e.read(at + NEW_MOVE_AT, 3))
        return (mon, move, cursor) if mon and len(mon["moves"]) == 4 and move in MOVE_NAMES and cursor <= 4 else None

    def tasks(self) -> list[str]:
        data = self.e.read(self.at["gTasks"], 16 * self.task_size)
        return [self.functions.get(struct.unpack_from("<I", data, i * self.task_size)[0] & ~1, "?")
                for i in range(16) if data[i * self.task_size + 4]]

    def list_row(self) -> int:
        """The line a list menu's cursor is on, counted from the top of the whole list (struct ListMenu: scrollOffset + selectedRow)."""
        data = self.e.read(self.at["gTasks"], 16 * self.task_size)
        for i in range(16):
            task = data[i * self.task_size:(i + 1) * self.task_size]
            if task[4] and self.functions.get(struct.unpack_from("<I", task)[0] & ~1, "") == "ListMenuDummyTask":
                return sum(struct.unpack_from("<2H", task, 8 + 24))
        return 0

    # -- text read off a window's pixels --
    @cached_property
    def letters(self) -> list[tuple[str, int, list[int], int]]:
        """FONT_NORMAL's Latin glyphs: (the character, blank columns before it, its other columns as bits down, how many dots)."""
        glyphs, widths = (self.at[n] - gba.ROM_START for n in ("gFontNormalLatinGlyphs", "gFontNormalLatinGlyphWidths"))
        letters = []
        for code, char in CHARS.items():
            if not 0 < code < 0xF7 or char == "0":  # (0 is drawn like O: window_line tells them apart by what stands next to it)
                continue
            rows = struct.unpack_from("<32H", self.e.rom, glyphs + 0x40 * code)  # four 8x8 tiles, two bits a dot, 1 the ink
            columns = [sum(1 << y for y in range(15) if rows[16 * (y // 8) + 8 * (x // 8) + y % 8] >> (14 - 2 * (x % 8)) & 3 == 1)
                       for x in range(self.e.rom[widths + code])]
            lead = next((x for x, dots in enumerate(columns) if dots), None)
            if lead is not None:
                letters.append((char, lead, columns[lead:], sum(bin(dots).count("1") for dots in columns)))
        return letters

    def window_line(self, window: int, left: int, top: int) -> str:
        """The line of text drawn from (left, top) of a window, read off its pixels; # for ink that is no letter of the font."""
        width, height, tiles = struct.unpack("<3xBB3xI", self.e.read(self.at["gWindows"] + 12 * window, 12))  # struct Window
        if not 0x02000000 <= tiles < 0x04000000:
            return ""
        data = self.e.read(tiles, 32 * width * height)  # 4 bits a dot, tile by tile
        dots = [[data[32 * (y // 8 * width + x // 8) + 4 * (y % 8) + x % 8 // 2] >> 4 * (x % 2) & 15 for y in range(top, min(top + 15, 8 * height))]
                for x in range(8 * width)]
        if any(dot > 3 for column in dots[left:] for dot in column):
            return "#"  # text in another colour: dark grey (2) on white (1), shadow (3), is all this reads
        ink = [sum(1 << y for y, dot in enumerate(column) if dot == 2) for column in dots]
        text, x, end = "", left, left
        while x < len(ink):
            if not ink[x]:
                x += 1
                continue
            char, lead, columns, _ = max((g for g in self.letters if ink[x:x + len(g[2])] == g[2]),
                                         key=lambda g: (g[3], len(g[2])), default=("#", 0, [0], 0))
            text += (" " if text and x - lead - end >= 3 else "") + char  # (a space is 3 dots wide)
            x = end = x + len(columns)
        # 0 and O are one shape: in a run that holds another figure (1,OOO), it is 0
        return re.sub(r"[\dO,]+", lambda run: run[0].replace("O", "0") if re.search(r"[1-9]", run[0]) else run[0], text)

    # -- letting the game run until the player has to decide something --
    def advance(self, limit: int = 3600) -> tuple[str, list[str]]:
        """Run the game, pressing A only where text waits for it, until a decision is the player's.
        Returns why it stopped and the text that went by.
          free      standing on the map, in control
          battle    the battle asks for an action (the reason names the menu)
          menu      a menu or a Yes/No box is open
          screen    another screen is up (bag, party, shop…) and nothing is moving
          waiting   nothing has happened for a while: probably a box that isn't text. Look.
          busy      the limit ran out with the game still doing something"""
        said, idle, free, script = [], 0, 0, 0
        if not self.in_battle():
            self.fight = False
        for turn in range(limit // 8):
            text = self.new_text()
            if text and said and text.startswith(said[-1]):
                said[-1] = text  # the same box, caught half printed the first time
            elif text:
                said.append(text)
            battle, screen = self.in_battle(), self.screen()
            if not battle:
                self.fight_news.clear()
                if self.battle and screen == "CB2_Overworld":
                    self.book()  # ended: written here, as another may begin before this returns (TLS-083)
            if text and is_news(text, decode(self.e.read(self.save2(), 8))) and text not in self.fight_news:
                self.news = self.news[-59:] + [text]  # kept for the reply, however much is said after it (replies.with_news)
                if battle:  # the Mega Evolution sequence puts its line up twice: once a fight is enough
                    self.fight_news.add(text)
            if text and not battle:  # the field's lines, kept for the automatic battler: what is said after a fight (TLS-050)
                if self.field and text.startswith(self.field[-1]):
                    self.field[-1] = text
                else:
                    self.field = self.field[-11:] + [text]
            if battle and (text or script != (script := self.u32(self.at["gBattlescriptCurrInstr"]))):
                # The turn is moving on: a new line, or the battle script at a new command. (Weather, an ability pop-up and a form
                # change in a row say nothing for over 150 frames: double battles on Dec 18 were called "waiting" mid-turn.)
                idle = 0
            active, waiting = self.printers()
            if "Evolution" in screen:
                if text and "evolved into" in text:
                    self.snap("evolve:" + text.split("evolved into")[1].strip(" !\n"), text, show=True, settle=40)
                if (self.evolving() or (0, 0))[0] == 4:  # its Yes/No box is no task of its own
                    self.e.command("wait 8")
                    return "menu: EvolutionYesNo", said
            if not battle and screen != "BattleMainCB2":
                self.fight = False
            if battle and screen == "BattleMainCB2":
                controls = [self.controller(b) for b in range(self.u8(self.at["gBattlersCount"]))]
                ask = next((c for c in controls[::2] if "Input" in c), None)
                if ask:
                    self.book()  # begun: one over in this turn is in no `poll` (TLS-083)
                    self.snap_battle()
                    return f"battle: {ask}", said
                quiet = all(c in ("PlayerBufferRunCommand", "OpponentBufferRunCommand", "BattleControllerDummy", "?") or "BufferRunCommand" in c
                            for c in controls) and not self.u8(self.at["gAnimScriptActive"])
                if self.u8(self.at["gBattleScripting"] + self.level_up_at) or "Task_HandleCaughtMonPageInput" in self.tasks():
                    if "Task_HandleCaughtMonPageInput" in self.tasks():
                        species = gba.SPECIES_NAMES.get(self.battler(1)["species"], "?")
                        self.snap(f"dex:{species}", f"The Pokédex page of a new catch, {species}", show=True, settle=20)
                    else:
                        self.snap("levelup", "The level-up box")
                    waiting = True  # the level-up box, the Pokédex page of a new catch: any button
                if quiet and idle >= 40 and said and "Will you switch" in said[-1]:
                    self.e.command("press B 2 6")  # No, as every agent answered, a call each time; `battle` "switch N" costs a turn instead
                    said[-1] += " (answered No)"
                    idle = 0
                if turn % 16 == 15 and "Task_HandleMonAnimation" not in self.tasks() and "Cmd_waitanimation" in self.at:
                    # A game bug in ROMs built before Dec 17's fix (three Haiku runs froze on it at Roxanne): choosing the next
                    # Pokémon while the foe's knock-out animation played left its counter set, and the next move waited for ever.
                    code = (self.at["Cmd_waitanimation"] & ~1) - gba.ROM_START
                    if self.e.rom[code + 14:code + 18] == bytes.fromhex("e8235b00"):  # the counter is at gBattleStruct + 0x1D0
                        at = self.u32(self.at["gBattleStruct"]) + 0x1D0
                        if self.u8(at) & 7:
                            self.e.write(at, bytes([self.u8(at) & ~7]))
                if said and "nickname" in said[-1].lower():
                    waiting = False  # (a level-up flag left set must not press A here: that is Yes, and the naming screen)
                if quiet and idle >= 40 and said and "nickname" in said[-1].lower():
                    self.e.command("press B 2 6")  # "Give a nickname?": No. Names don't matter to the playtest.
                    idle = 0
                    continue
                if quiet and idle >= 40 and said and "party is full. send" in " ".join(said[-1].lower().split()):
                    self.e.command("press A 2 6")  # "Send X to the PC?": Yes. (Swapping there and then went wrong in 8 of 18 runs.)
                    said[-1] += " (answered Yes)"
                    self.learned = getattr(self, "learned", []) + ["(Your party is full: the catch went to the PC box.)"]
                    idle = 0
                    continue
                if quiet and idle >= 48 and self.yes_no_box():
                    return "battle: YesNo", said
            elif not battle and screen == "CB2_Overworld" and not self.locked() and not active:
                free += 1
                if free >= 3:  # three looks in a row: a trainer who spotted you has had time to start their script
                    self.snap_place()
                    return "free", said
                self.e.command("wait 8")
                continue
            else:
                quiet = screen != "CB2_OverworldBasic" and "Evolution" not in screen  # (a battle about to begin; an evolution playing)
            free = 0
            if waiting or (not battle and self.script_waits_for_button()):
                if not battle and "Evolution" not in screen:
                    self.snap_text()
                self.e.command("press A 2 6")
                idle = 0
                continue
            if not battle and idle >= 24 and "ExecuteMatchCall" in self.tasks():
                self.e.command("press B 2 6")  # a phone call's last page waits for a button with no arrow: every call cost a turn (Dec 17)
                idle = 0
                continue
            if not battle and not active:
                menu = [t for t in self.tasks() if MENU_TASK.search(t) and "Dummy" not in t]
                # (a menu's task is there before its screen has faded in; 200: in case a fade never ends)
                if menu and idle >= 16 and (idle >= 200 or not self.fading()):
                    if "WaitForFade" not in menu[0]:  # (START's own fade: dark)
                        self.snap(f"menu:{menu[0]}:{zlib.crc32(self.said['gStringVar4']):08x}", f"{menu[0]}: {said[-1] if said else ''}")
                    return f"menu: {', '.join(menu)}", said
            self.e.command("wait 8")
            idle = idle + 8 if quiet and not active else 0
            if "LoadMap" in screen or "ChangeMap" in screen:
                idle = 0  # between two maps: not a screen to work
            if idle >= 120 and screen not in ("CB2_Overworld", "BattleMainCB2") and (idle >= 240 or not self.fading()):
                self.snap(f"screen:{screen}", f"The screen {screen}")
                return f"screen: {screen}", said
            if screen == "CB2_Overworld" and not active and not self.locked():
                continue  # the script ended during that wait: the next look finds you free
            # A boat ride or a cutscene says nothing for a long while, and what a field script waits for is found above: a
            # running one is let play (Maxie waking Groudon and Steven's walk were "waiting" in every game, TLS-041).
            scene = (screen == "CB2_Overworld" and self.locked() and self.u8(self.at["sGlobalScriptContext"] + 1)
                     and "Task_PCMainMenu" not in self.tasks())
            if idle >= (150 if battle else 2700 if scene else 900 if screen == "CB2_Overworld" else 300):
                return "waiting", said
        return "busy", said
