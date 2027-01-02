# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
"""Pictures of the menu screens from a run's save, to look at before and after a change to the look.

  uv run tests/play/screens.py OUT [--run water-average-0-r4e] [--scale 2] [screen ...]

Screens: summary, status (ailments in the party), party (its cards in every state: names, items, an Egg, small parties, the little menus), choose (three
for a tag battle, that battle's own two party screens with the longest names, a status and a faint, and the check
that all six cards stand there), double (the party in a double battle), quests, teach (a TM for the party, two switches), dex, pokenav, card, bag, mart, cards (every TM the shop sells), battle, box (the PC), learn (a move for a Pokémon that knows four), trial (a trial's end), credits
(default: all). OUT is a folder; the current pokeemerald.gba plays the save."""
import argparse
import struct
import subprocess
import sys
from pathlib import Path

import story_check
from story_check import Run, function_names, gba
from PIL import Image
from play.common import BADGE_PLACE, CHARS, ITEM_IDS, MOVE_NAMES, TRAINER_FLAGS, TRAINER_IDS

CARD_TILE = 62  # the first of a party card's nine tiles: PARTY_CARD_TILE, app/include/monotype_party_grid.h
MENU = ["POKéDEX", "POKéMON", "BAG", "POKéNAV", "QUESTS", "CARD", "SAVE", "OPTION", "EXIT"]


class Screens(Run):
    def __init__(self, save: Path, out: Path, scale: int):
        self.functions, self.problems, self.out, self.scale = function_names(), [], out, scale
        self.emu = gba.launch("screens", str(save))
        info = self.emu.symbols["gMonotypeHarnessInfo"] - gba.ROM_START
        (self.vars_at, self.flags_at, self.badge_flag, self.object_size, self.coords_at,
         self.battle_mon_size, self.dex_at, self.boxes_at, self.box_mon_size) = struct.unpack_from("<9H", self.emu.rom, info)
        self.warp_destination = story_check.WARP_DESTINATION
        for _ in range(200):  # the title, CONTINUE
            if self.screen() == "CB2_Overworld":
                break
            self.press("START", release=20)
            self.press("A", release=20)
        self.emu.command("wait 200")
        self.back()

    def shot(self, name: str) -> None:
        path = self.out / f"{name}.png"
        self.emu.command(f"screenshot {path}")
        with Image.open(path) as picture:
            picture = picture.convert("RGB")
        picture.resize((240 * self.scale, 160 * self.scale), Image.NEAREST).save(path)

    def menu(self, entry: str) -> None:
        """The start menu with the cursor on `entry` (its row is written once the menu is open, not walked to), then A."""
        self.press("START", release=40)
        self.emu.write(story_check.MENU_CURSOR, bytes([MENU.index(entry)]))
        self.press("A", release=90)
        self.emu.command("wait 60")

    def back(self) -> None:
        for _ in range(20):
            if self.screen() == "CB2_Overworld":
                break
            self.press("B", release=40)
        self.press("B", 3, release=30)

    def summary(self) -> None:
        self.menu("POKéMON"); self.shot("party")
        self.press("A", release=30); self.press("A", release=120)
        for page in range(4):
            self.shot(f"summary-{page + 1}")
            self.press("RIGHT", release=60)
        self.press("A", release=40); self.shot("summary-moves")
        self.press("B", release=40); self.press("LEFT", 2, release=60)
        for mon in range(2, 5):
            self.press("DOWN", release=90); self.shot(f"summary-stats-{mon}")
        self.back()

    def pokenav(self) -> None:
        self.menu("POKéNAV"); self.emu.command("wait 120"); self.shot("pokenav-1")
        self.press("DOWN", release=40); self.shot("pokenav-2")
        self.press("A", release=120); self.shot("pokenav-3")
        self.press("DOWN", release=40); self.press("A", release=120); self.shot("pokenav-4")
        self.back()

    def card(self) -> None:
        self.menu("CARD"); self.emu.command("wait 60"); self.shot("card")
        self.press("A", release=90); self.shot("card-back")
        self.back()

    def bag(self) -> None:
        self.menu("BAG")
        for pocket in range(5):
            self.shot(f"bag-{pocket + 1}")
            self.press("RIGHT", release=60)
        self.back()


    def debug(self, *rows: int) -> None:
        """The debug menu: down so many rows and A, for each menu in turn."""
        self.debug_menu()
        for row in rows:
            self.press("DOWN", row, release=8); self.press("A", release=30)

    def box(self) -> None:
        self.debug(1, 0); self.emu.command("wait 60")
        for _ in range(4):  # "booted up the PC", "Which PC?", "Storage System opened"
            self.press("A", release=70)
        self.press("A", release=200)  # MOVE POKéMON
        self.shot("box-mon")
        self.press("DOWN", 4, release=20); self.press("RIGHT", 5, release=20); self.emu.command("wait 40"); self.shot("box-empty")
        self.press("B", release=60); self.press("A", release=120)
        self.back()

    def learn(self) -> None:
        """The first TM of the bag that a party member can learn, up to the choice of the move to forget."""
        self.emu.write(self.emu.symbols["gBagPosition"] + 5, bytes([2]))  # struct BagPosition: pocket
        for tm in range(12):
            self.menu("BAG"); self.press("DOWN", tm, release=8)
            self.press("A", release=40); self.press("A", release=60)   # USE
            for _ in range(8):
                if self.screen() == "CB2_UpdatePartyMenu":
                    break
                self.press("A", release=50)
            self.emu.command("wait 60")
            for mon in range(6):
                self.press("A", release=60)
                for _ in range(9):
                    if self.screen() == "MainCB2":
                        self.emu.command("wait 90"); self.shot("learn-1")
                        self.press("DOWN", release=40); self.shot("learn-2")
                        self.press("B", release=90); self.press("A", 3, release=60)
                        return self.back()
                    self.press("A", release=40)
                if self.screen() != "CB2_UpdatePartyMenu":
                    break
                self.press(("RIGHT", "DOWN", "LEFT", "DOWN", "RIGHT", "DOWN")[mon], release=20)  # over all six cards
            self.back()
        self.problems.append("learn: no TM in the bag that anyone can still learn")

    def state(self, verb: str) -> None:
        """Save the emulator's state, or load it back: out of a trainer's battle, which can't be left."""
        self.emu.command(f"{verb}state {self.emu.folder / 'states' / 'screens.ss'}")
        self.emu.command("wait 10")

    def edit_mon(self, slot: int, name: str = "", item: str | None = None, egg: bool = False, stats: dict[int, tuple[str, int]] = {}, move: str = "") -> None:
        """Rewrite a party Pokémon in memory: its name, its item, its first move, an Egg, or fields of struct Pokemon by offset."""
        at = self.emu.symbols["gParties"] + slot * gba.POKEMON_SIZE
        raw = bytearray(self.emu.read(at, gba.POKEMON_SIZE))
        personality, trainer = struct.unpack_from("<II", raw)
        words = [word ^ personality ^ trainer for word in struct.unpack_from("<12I", raw, 32)]
        blocks = bytearray(struct.pack("<12I", *words))
        growth = gba.GROWTH_BLOCK_POSITION[personality % 24] * 12
        if item is not None:
            number, = struct.unpack_from("<H", blocks, growth + 2)
            struct.pack_into("<H", blocks, growth + 2, number & ~0x3FF | (ITEM_IDS[item] if item else 0))  # heldItem:10
        if move:
            attacks = [1, 1, 2, 3, 2, 3, 0, 0, 0, 0, 0, 0, 2, 3, 1, 1, 3, 2, 2, 3, 1, 1, 3, 2][personality % 24] * 12  # substruct 1
            number, = struct.unpack_from("<H", blocks, attacks)
            struct.pack_into("<H", blocks, attacks, number & ~0x7FF | {n: i for i, n in MOVE_NAMES.items()}[move])  # move1:11
        if egg:
            misc = [3, 2, 3, 2, 1, 1, 3, 2, 3, 2, 1, 1, 3, 2, 3, 2, 1, 1, 0, 0, 0, 0, 0, 0][personality % 24] * 12  # substruct 3
            ivs, = struct.unpack_from("<I", blocks, misc + 4)
            struct.pack_into("<I", blocks, misc + 4, ivs | 1 << 30)
            raw[19] |= 0b100
            name = "EGG"
        words = struct.unpack("<12I", blocks)
        struct.pack_into("<H", raw, 28, sum((word & 0xFFFF) + (word >> 16) for word in words) & 0xFFFF)
        struct.pack_into("<12I", raw, 32, *(word ^ personality ^ trainer for word in words))
        if name:
            letters = {letter: code for code, letter in reversed(CHARS.items())}
            code = (bytes(letters[letter] for letter in name) + b"\xff" * 12)[:12]
            raw[8:18] = code[:10]
        for offset, (kind, value) in stats.items():
            struct.pack_into("<" + kind, raw, offset, value)
        self.emu.write(at, bytes(raw))

    STATUS, LEVEL, HP, MAX_HP = 80, 84, 86, 88  # struct Pokemon

    def party(self) -> None:
        """The party's cards in each state, the little menus beside a card of each column, then three and one Pokémon."""
        parties = self.emu.symbols["gParties"]
        kept = self.emu.read(parties, 6 * gba.POKEMON_SIZE)
        self.edit_mon(0, item="NEVER_MELT_ICE", stats={self.LEVEL: ("B", 100), self.HP: ("H", 999), self.MAX_HP: ("H", 999)})
        self.edit_mon(1, name="WWWWWWWWWW", item="BLACK_SLUDGE", stats={self.STATUS: ("I", 0x40), self.HP: ("H", 79)})
        self.edit_mon(2, item="", stats={self.HP: ("H", 0)})
        self.edit_mon(3, item="HEAVY_DUTY_BOOTS", stats={self.STATUS: ("I", 0x08), self.HP: ("H", 20)})
        self.edit_mon(4, item="", egg=True)
        self.edit_mon(5, item="SITRUS_BERRY", stats={self.STATUS: ("I", 0x10)})
        self.menu("POKéMON"); self.shot("party-cards")
        self.press("RIGHT", release=20); self.press("DOWN", release=20); self.shot("party-cursor-right")
        self.press("A", release=30); self.shot("party-menu-right")
        self.press("B", release=30); self.press("LEFT", release=20); self.shot("party-cursor-fainted")
        self.press("DOWN", release=20); self.press("RIGHT", release=20)
        self.press("A", release=30); self.press("UP", 2, release=10); self.press("A", release=30); self.shot("party-item-right")
        self.press("DOWN", release=10); self.press("A", release=140); self.shot("party-took")  # TAKE: the message stands at the top
        self.press("A", release=60); self.shot("party-took-after")
        self.press("DOWN", release=20); self.shot("party-cancel")
        self.back()
        for count in (3, 1):
            self.emu.write(parties, kept)
            self.emu.write(parties + count * gba.POKEMON_SIZE, bytes((6 - count) * gba.POKEMON_SIZE))
            self.edit_mon(0, item="LEFTOVERS")
            self.menu("POKéMON"); self.press("DOWN", release=20); self.press("RIGHT", release=20); self.shot(f"party-{count}")
            self.back()
        self.emu.write(parties, kept)

    def six_cards(self, name: str) -> None:
        """A problem unless a card's first and last tiles stand in all six places of BG1 (two columns of three)."""
        tiles = self.emu.read(0x0600F000, 18 * 32 * 2)  # BG1's tilemap in VRAM
        for place in range(6):
            left, top = place % 2 * 15, place // 2 * 6
            found = [struct.unpack_from("<H", tiles, (y * 32 + x) * 2)[0] & 0x3FF for x, y in ((left, top), (left + 14, top + 5))]
            if found != [CARD_TILE, CARD_TILE + 8]:
                self.problems.append(f"{name}: no card in place {place + 1} of 6 (BG1 tiles {found})")

    def choose(self) -> None:
        """Three of the party for STEVEN's tag battle, then that battle's party screens: both teams before it, and in it."""
        self.state("save")
        self.set_flag(story_check.flag_ids("FLAG_HIDE_MOSSDEEP_CITY_SPACE_CENTER_2F_STEVEN")["FLAG_HIDE_MOSSDEEP_CITY_SPACE_CENTER_2F_STEVEN"], False)
        self.warp("MOSSDEEP_CITY_SPACE_CENTER_2F", (2, 8))
        self.press("LEFT", hold=2, release=12)
        for _ in range(40):
            if self.screen() == "CB2_UpdatePartyMenu":
                break
            self.press("A", release=50)
        self.emu.command("wait 60"); self.shot("choose-0")
        for i, step in enumerate(("", "RIGHT", "DOWN"), 1):
            if step:
                self.press(step, release=20)
            self.press("A", release=30)
            if i == 2:
                self.shot("choose-menu")
            self.press("A", release=30); self.shot(f"choose-{i}")
        longest = "WWWWWWWWWW"
        self.edit_mon(0, name=longest, item="BLACK_SLUDGE")
        self.edit_mon(1, stats={self.STATUS: ("I", 0x40)})
        self.press("A", release=30)
        for _ in range(60):
            if self.emu.read(self.emu.symbols["gPartyMenu"] + 8, 1)[0] & 0xF == 5 and self.screen() == "CB2_UpdatePartyMenu":  # PARTY_MENU_TYPE_MULTI_SHOWCASE
                break
            self.emu.command("wait 10")
        self.emu.command("wait 120"); self.shot("tag-showcase"); self.six_cards("tag-showcase")
        for _ in range(60):
            if self.screen() == "BattleMainCB2" and self.functions.get(self.u32("gBattlerControllerFuncs") & ~1) == "HandleInputChooseAction":
                break
            self.press("B", release=40)
        partner = 2 * 6  # gParties[B_TRAINER_PARTNER], six places each
        self.edit_mon(1, name=longest, item="HEAVY_DUTY_BOOTS", stats={self.STATUS: ("I", 0x08)})
        self.edit_mon(2, stats={self.HP: ("H", 0)})
        self.edit_mon(partner, name=longest, item="NEVER_MELT_ICE", stats={self.LEVEL: ("B", 100), self.HP: ("H", 999), self.MAX_HP: ("H", 999)})
        self.edit_mon(partner + 1, stats={self.STATUS: ("I", 0x10)})
        self.press("DOWN", release=10); self.press("A", release=150); self.shot("tag-party"); self.six_cards("tag-party")
        self.press("RIGHT", release=20); self.shot("tag-party-right")
        self.press("A", release=40); self.shot("tag-party-menu")
        self.press("B", release=40); self.press("DOWN", 2, release=20); self.shot("tag-party-down")
        self.press("A", release=40); self.shot("tag-party-menu-down")
        self.press("B", release=40); self.press("LEFT", release=20); self.shot("tag-party-fainted")
        self.press("DOWN", release=20); self.shot("tag-party-cancel")
        self.state("load")

    def double(self) -> None:
        """TATE and LIZA: the two that are out are the top row; the second Pokémon's order follows the first's."""
        self.state("save")
        self.set_flag(TRAINER_FLAGS.start + TRAINER_IDS["TATE_AND_LIZA_1"], False)
        self.set_flag(self.badge_flags[BADGE_PLACE["MIND"]], False)
        folder, (x, y) = story_check.BOSSES["TATE_AND_LIZA_1"]
        self.warp("MOSSDEEP_CITY_GYM", (x, y + 1))
        self.press("UP", hold=2, release=12); self.press("A", release=30)
        for _ in range(80):
            if self.screen() == "BattleMainCB2" and self.functions.get(self.u32("gBattlerControllerFuncs") & ~1) == "HandleInputChooseAction":
                break
            self.press("B", release=40)
        self.press("DOWN", release=10); self.press("A", release=150); self.shot("double-party")
        self.press("DOWN", release=20); self.press("A", release=40); self.shot("double-party-menu")
        self.state("load")

    def status(self) -> None:
        """The party with a paralysed, a poisoned and a fainted Pokémon."""
        party = self.emu.symbols["gParties"]
        kept = self.emu.read(party, 6 * gba.POKEMON_SIZE)  # put back: a fainted one can't be chosen for `choose`'s battle
        for mon, (status, hp) in {1: (0x40, None), 2: (0x08, None), 3: (0, 0)}.items():
            self.emu.write(party + mon * gba.POKEMON_SIZE + 80, status.to_bytes(4, "little"))
            if hp is not None:
                self.emu.write(party + mon * gba.POKEMON_SIZE + 86, hp.to_bytes(2, "little"))
        self.menu("POKéMON"); self.shot("status-party")
        self.back()
        self.emu.write(party, kept)

    def mart(self) -> None:
        for name, y in (("items", 3), ("tms", 2)):
            self.warp("RUSTBORO_CITY_MART", (3, y))
            self.press("LEFT", hold=2, release=20)
            self.press("A", release=60)
            for _ in range(6):
                if self.screen() == "CB2_BuyMenu":
                    break
                self.press("A", release=50)
            self.emu.command("wait 60"); self.shot(f"mart-{name}-1")
            for i in range(2, 6):
                self.press("DOWN", 2, release=25); self.shot(f"mart-{name}-{i}")
            self.press("A", release=60); self.shot(f"mart-{name}-buy")
            self.press("A", release=90); self.shot(f"mart-{name}-buy2")
            self.press("B", 6, release=60); self.back()

    def cards(self) -> None:
        """Every card of the TM shop on one sheet: look for text that runs into something."""
        self.warp("RUSTBORO_CITY_MART", (3, 2))
        self.press("LEFT", hold=2, release=20)
        for _ in range(7):
            if self.screen() == "CB2_BuyMenu":
                break
            self.press("A", release=55)
        self.emu.command("wait 60")
        listing = subprocess.run(["arm-none-eabi-nm", str(gba.APP / "pokeemerald.elf")], capture_output=True, text=True).stdout
        at = next(int(line.split()[0], 16) for line in listing.splitlines() if line.endswith(" sMartInfo"))
        count = int.from_bytes(self.emu.read(at + 12, 2), "little")
        cards, path = [], self.out / "mart-cards.png"
        for _ in range(count):
            self.emu.command(f"screenshot {path}")
            with Image.open(path) as picture:
                cards.append(picture.convert("RGB").crop((121, 16, 240, 146)))
            self.press("DOWN", hold=4, release=24)
        sheet = Image.new("RGB", (10 * 121, -(-count // 10) * 132), "magenta")
        for i, card in enumerate(cards):
            sheet.paste(card, (i % 10 * 121, i // 10 * 132))
        sheet.save(path)
        self.back()

    def dex(self) -> None:
        self.menu("POKéDEX"); self.emu.command("wait 60"); self.shot("dex-list")
        for i in range(1, 4):
            self.press("DOWN", 3, release=20); self.emu.command("wait 30"); self.shot(f"dex-list-{i}")
        self.back(); self.menu("POKéDEX"); self.emu.command("wait 60"); self.press("DOWN", 2, release=30); self.press("UP", 2, release=30)
        self.emu.command("wait 40"); self.shot("dex-owned")
        self.press("A", release=150); self.shot("dex-info")
        for i in range(1, 4):
            self.press("RIGHT", release=120); self.shot(f"dex-info-{i}")
        self.back()

    def quests(self) -> None:
        self.press("START", release=40); self.press("SELECT", release=150); self.shot("quests-1")
        for i in range(2, 10):
            self.press("DOWN", release=30); self.shot(f"quests-{i}")
            if i == 7:
                self.press("A", release=30); self.shot("quests-page2")
        self.back()

    def teach(self) -> None:
        """The party while a TM is taught (ABLE! where the HP is), and two cards changing places, in one column and across."""
        self.emu.write(self.emu.symbols["gBagPosition"] + 5, bytes([2]))
        self.menu("BAG"); self.press("A", release=40); self.press("A", release=60)
        for _ in range(8):
            if self.screen() == "CB2_UpdatePartyMenu":
                break
            self.press("A", release=50)
        self.emu.command("wait 60"); self.shot("teach-party"); self.back()
        self.menu("POKéMON"); self.press("A", release=30); self.shot("switch-0")
        self.press("UP", 3, release=10); self.press("A", release=30); self.press("DOWN", 2, release=20); self.press("A", release=2); self.shot("switch-1")
        self.emu.command("wait 6"); self.shot("switch-2"); self.emu.command("wait 14"); self.shot("switch-3"); self.emu.command("wait 60"); self.shot("switch-4")
        self.press("A", release=30); self.press("UP", 3, release=10); self.press("A", release=30)  # and one of each column
        self.press("RIGHT", release=20); self.press("A", release=8); self.shot("switch-5"); self.emu.command("wait 60"); self.shot("switch-6"); self.back()

    def wait_for(self, done, press: str = "") -> bool:
        """Up to 100 goes, pressing `press` (or only waiting) between them, until done()."""
        for _ in range(100):
            if done():
                return True
            if press:
                self.press(press, release=30)
            else:
                self.emu.command("wait 10")
        return False

    def controller(self) -> str:
        """What the player's side of the battle is waiting in."""
        return self.functions.get(self.u32("gBattlerControllerFuncs") & ~1, "")

    def battle(self) -> None:
        """A wild battle on Route 101's grass: the wild Pokémon appearing, the actions, the moves, the party. Sweet Scent
        starts it (wild Pokémon walk on the map, so pacing the grass meets none), the lead's move only until then."""
        self.state("save")
        self.warp("ROUTE101", (3, 4))
        party = self.emu.symbols["gParties"]
        lead = self.emu.read(party, gba.POKEMON_SIZE)
        self.edit_mon(0, move="SWEET_SCENT")
        self.menu("POKéMON"); self.press("A", release=30)                  # the lead's little menu: SUMMARY,
        self.press("DOWN", release=10); self.press("A", release=60)        # then its field move
        self.emu.write(party, lead)                                        # before the battle reads it
        steps = (("battle-0", lambda: self.screen() == "BattleMainCB2", ""),
                 ("battle-1", lambda: self.controller() == "HandleInputChooseAction", "B"))
        for name, done, press in steps:
            if not self.wait_for(done, press):
                self.problems.append(f"battle: no {name}, Sweet Scent's wild battle did not get there ({self.screen()})")
                return self.state("load")
            self.emu.command(f"wait {300 if name == 'battle-0' else 60}"); self.shot(name)
        self.press("A", release=40); self.shot("battle-2")
        self.press("B", release=40); self.press("DOWN", release=10); self.press("A", release=150); self.shot("battle-party")
        self.state("load")

    def credits(self) -> None:
        self.debug(0, 5); self.emu.command("wait 500"); self.shot("credits-1")
        self.emu.command("press B 90 60"); self.emu.command("wait 300"); self.shot("credits-2")
        self.emu.command("wait 300"); self.shot("credits-3")


SCREENS = ("summary", "party", "status", "quests", "teach", "dex", "pokenav", "card", "bag", "mart", "cards", "battle", "box", "learn", "double", "choose", "credits")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("--run", default="water-average-0-r4e", help="a folder in agents/saved_runs")
    parser.add_argument("--scale", type=int, default=2)
    parser.add_argument("screens", nargs="*")
    arguments = parser.parse_args()
    save = gba.AGENTS / "saved_runs" / arguments.run / "game.sav"
    if not save.exists():
        parser.error(f"no saved game {arguments.run}: name a folder of agents/saved_runs with --run")
    arguments.out.mkdir(parents=True, exist_ok=True)
    game = Screens(save, arguments.out.resolve(), arguments.scale)
    game.shot("start")
    for screen in arguments.screens or SCREENS:
        getattr(game, screen)()
    game.emu.close()
    print("\n".join(game.problems) or f"pictures in {arguments.out}", file=sys.stderr)
    sys.exit(1 if game.problems else 0)
