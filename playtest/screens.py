# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
"""Pictures of the menu screens from a run's save, to look at before and after a change to the look.

  uv run playtest/screens.py OUT [--run water-average-0-high] [--scale 2] [screen ...]

Screens: summary, pokenav, card, bag, box, learn (default: all). OUT is a folder; the current pokeemerald.gba plays the save."""
import argparse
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


SCREENS = ("summary", "pokenav", "card", "bag")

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
