"""How a playthrough session's run begins or goes on (open_run, which mcp_server.get calls at the first tool call).
Needs common, battles (auto_battle) and Game."""

import os
import struct
from pathlib import Path

from .game import game
from .battles import auto_battle

gba = None  # mcp_server, set by play_tools.register()


def open_run(name: str) -> None:
    """A playthrough session's emulator starts itself at the first tool call, where the run left off (its last
    snapshot, or CONTINUE from the title). A new run is begun here too, the same way every time: the type
    (PLAY_TYPE_INDEX, its row in the type menu) and the starter (PLAY_STARTER: 0 left, 1 middle, 2 right) are
    picked, the first battle is fought and Prof. Birch's talk read, up to standing in his lab."""
    fresh = not (gba.RUNS / name / "game.gba").exists()
    gba.start(name, save=str(Path(__file__).resolve().parents[1] / "saves/route101-bag.sav") if fresh else None, resume=not fresh)
    g = game(name)
    def until(test, command: str, limit: int) -> None:
        for _ in range(limit):
            if test():
                return
            g.e.command(command)
    if g.screen() not in ("CB2_Overworld", "BattleMainCB2") and not g.in_battle():  # the title screen: CONTINUE
        until(lambda: g.screen() == "CB2_MainMenu", "press START 4 30", 100)
        until(lambda: g.screen() == "CB2_Overworld", "press A 4 30", 100)
        g.e.command("wait 60")
    if not fresh:
        return
    g.e.command("press A 2 60")  # Prof. Birch's bag: "help me", then the type menu
    g.e.command("press A 2 60")
    for _ in range(int(os.environ.get("PLAY_TYPE_INDEX", "0"))):
        g.e.command("press DOWN 4 8")
    g.e.command("press A 4 8")
    until(lambda: g.screen() == "CB2_StarterChoose", "wait 10", 600)
    g.e.command("wait 60")
    starter = int(os.environ.get("PLAY_STARTER", "1"))
    if starter != 1:
        g.e.command(f"press {'LEFT' if starter == 0 else 'RIGHT'} 4 30")
    until(lambda: g.screen() == "BattleMainCB2", "press A 2 30", 200)
    calm, asked = 0, False
    for _ in range(60):  # the first battle, the nickname question (No), Prof. Birch's talk in the lab
        why, said = g.advance()
        if why == "free" and "Lab" in g.map_folder():
            calm += 1  # twice, a moment apart: his script takes a few frames to begin
            if calm == 2:
                break
            g.e.command("wait 90")
            continue
        calm = 0
        if g.in_battle() and "HandleInputChooseAction" in why:
            auto_battle(name, g)
        elif "YesNo" in why:  # the nickname: No. Then "will you go and meet my kid?": Yes (No asks again)
            g.e.command("press A 4 20" if asked else "press B 4 20")
            asked = True
        elif why != "busy":
            g.e.command("press A 4 20")
    # The game's clock runs on from the opening save's (the first cloud runs saw nothing but night): the three starters of
    # a type begin in the morning, the afternoon and the evening. Local time = the console's clock - this offset.
    offset = g.save2() + 0x98  # localTimeOffset in struct SaveBlock2
    days, hours = struct.unpack("<hb", g.e.read(offset, 3))
    hours -= ((9, 15, 18)[starter] - g.e.read(g.at["gLocalTime"] + 2, 1)[0]) % 24
    g.e.write(offset, struct.pack("<hb", days - (hours < 0), hours % 24))
    g.poll()
    g.jot(f"(auto) The run began: type {g.status.get('type', '?')}, starter {g.brief(g.party())}. In Prof. Birch's lab in Littleroot.")
