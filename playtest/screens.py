# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
"""Pictures of the menu screens from a run's save, to look at before and after a change to the look.

  uv run playtest/screens.py OUT [--run water-average-0-high] [--scale 2] [screen ...]

Screens: summary, status (ailments in the party), quests, teach (a TM for the party, a switch), dex, pokenav, card, bag, mart, cards (every TM the shop sells), battle, box (the PC), learn (a move for a Pokémon that knows four), trial (a trial's end), credits
(default: all). OUT is a folder; the current pokeemerald.gba plays the save."""
import argparse
import subprocess
import sys
from pathlib import Path

import story_check
from story_check import Run, function_names, gba
from PIL import Image

MENU = ["POKéDEX", "POKéMON", "BAG", "POKéNAV", "CARD", "SAVE", "OPTION", "EXIT"]


class Screens(Run):
    def __init__(self, save: Path, out: Path, scale: int):
        self.functions, self.problems, self.out, self.scale = function_names(), [], out, scale
        self.emu = gba.launch("screens", str(save))
        info = self.emu.symbols["gMonotypeHarnessInfo"] - gba.ROM_START
        import struct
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
        """The start menu with the cursor on `entry` (its row is written, not walked to), then A."""
        self.emu.write(story_check.MENU_CURSOR, bytes([MENU.index(entry)]))
        self.press("START", release=40)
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
                self.press("DOWN", release=20)
            self.back()
        self.problems.append("learn: no TM in the bag that anyone can still learn")

    def status(self) -> None:
        """The party with a paralysed, a poisoned and a fainted Pokémon."""
        party = self.emu.symbols["gParties"]
        for mon, (status, hp) in {1: (0x40, None), 2: (0x08, None), 3: (0, 0)}.items():
            self.emu.write(party + mon * gba.POKEMON_SIZE + 80, status.to_bytes(4, "little"))
            if hp is not None:
                self.emu.write(party + mon * gba.POKEMON_SIZE + 86, hp.to_bytes(2, "little"))
        self.menu("POKéMON"); self.shot("status-party")
        self.back()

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
        listing = subprocess.run(["arm-none-eabi-nm", str(gba.PLAYTEST.parent / "pokeemerald.elf")], capture_output=True, text=True).stdout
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
        """The party while a TM is taught (ABLE! where the types are), and two rows changing places."""
        self.emu.write(self.emu.symbols["gBagPosition"] + 5, bytes([2]))
        self.menu("BAG"); self.press("A", release=40); self.press("A", release=60)
        for _ in range(8):
            if self.screen() == "CB2_UpdatePartyMenu":
                break
            self.press("A", release=50)
        self.emu.command("wait 60"); self.shot("teach-party"); self.back()
        self.menu("POKéMON"); self.press("A", release=30); self.shot("switch-0")
        self.press("UP", 3, release=10); self.press("A", release=30); self.press("DOWN", 2, release=20); self.press("A", release=8); self.shot("switch-1")
        self.emu.command("wait 8"); self.shot("switch-2"); self.emu.command("wait 40"); self.shot("switch-3"); self.emu.command("wait 40"); self.shot("switch-4"); self.back()

    def battle(self) -> None:
        """A wild battle on Route 101's grass: the boxes, the actions, the moves."""
        self.warp("ROUTE101", (3, 4)); self.var(story_check.VAR_REPEL_STEP_COUNT, 0)
        for _ in range(60):
            if self.screen() == "BattleMainCB2":
                break
            self.press("LEFT", hold=16, release=4); self.press("RIGHT", hold=16, release=4)
        self.emu.command("wait 300"); self.shot("battle-0")
        self.press("B", 3, release=90); self.emu.command("wait 120"); self.shot("battle-1")
        self.press("A", release=40); self.shot("battle-2")
        self.press("B", release=40); self.press("DOWN", release=10); self.press("RIGHT", release=10); self.press("A", release=300)
        self.back()

    def credits(self) -> None:
        self.debug(0, 5); self.emu.command("wait 500"); self.shot("credits-1")
        self.emu.command("press B 90 60"); self.emu.command("wait 300"); self.shot("credits-2")
        self.emu.command("wait 300"); self.shot("credits-3")


SCREENS = ("summary", "status", "quests", "teach", "dex", "pokenav", "card", "bag", "mart", "cards", "battle", "box", "learn", "credits")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("out", type=Path)
    parser.add_argument("--run", default="water-average-0-high")
    parser.add_argument("--scale", type=int, default=2)
    parser.add_argument("screens", nargs="*")
    arguments = parser.parse_args()
    arguments.out.mkdir(parents=True, exist_ok=True)
    save = gba.PLAYTEST / "saved_runs" / arguments.run / "game.sav"
    game = Screens(save, arguments.out.resolve(), arguments.scale)
    game.shot("start")
    for screen in arguments.screens or SCREENS:
        getattr(game, screen)()
    game.emu.close()
    print("\n".join(game.problems) or f"pictures in {arguments.out}", file=sys.stderr)
