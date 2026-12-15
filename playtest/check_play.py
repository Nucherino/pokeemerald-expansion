# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3"]
# ///
"""Check the playthrough tools (play_tools.py) the way an agent uses them: uv run playtest/check_play.py
From the save at Birch's bag it picks Fire, wins the first battle with `battle`, answers the two
questions, leaves the lab by its mat, walks to Route 101, stops and resumes. About a minute.
Run it after changing play_tools.py, harness.lua or mcp_server.py."""

import asyncio
import os
import re
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

REPO = Path(__file__).resolve().parent.parent
RUN = "check-play"
FIRE = re.findall(r"dynmultipush Route101_Text_Type\w+, TYPE_(\w+)", (REPO / "data/maps/Route101/scripts.inc").read_text()).index("FIRE")


async def main() -> None:
    server = StdioServerParameters(command="uv", args=["run", "--quiet", "playtest/mcp_server.py"],
                                   cwd=REPO, env={"DISPLAY": os.environ.get("DISPLAY", ":0")})
    async with stdio_client(server) as (read, write), ClientSession(read, write) as session:
        await session.initialize()

        async def call(tool: str, expect: str, **arguments) -> str:
            """Call a tool; its text must contain `expect`."""
            result = await session.call_tool(tool, {"name": RUN, **arguments})
            text = " ".join(c.text for c in result.content if c.type == "text")
            assert not result.is_error and expect in text, f"{tool} {arguments}: wanted {expect!r}, got:\n{text}"
            return text

        await call("start", "Started", save=str(REPO / "playtest/saves/route101-bag.sav"))
        await call("press", "frame", buttons="START", times=6, release=30)  # the title screen
        await call("press", "frame", buttons="A", times=8, release=45)      # CONTINUE
        await call("advance", "You can move. Route101")
        assert "birchs bag" in await call("look", "@")
        await call("interact", "Which type of POKéMON will you train?")     # the text, then the type menu
        await call("keys", "CB2_StarterChoose", sequence=f"DOWN*{FIRE} A", look=False)
        await call("advance", "Task_HandleStarterChooseInput")
        await call("keys", "", sequence="A", look=False)
        await call("keys", "", sequence="A", look=False)
        text = await call("advance", "Battle, your turn")
        assert "FIRE" in text and "Foe: ZIGZAGOON Lv2 [NORMAL] HP about 100%" in text, text
        await call("type_chart", "x4", attack="FIRE", defender="GRASS/STEEL")
        for _ in range(8):
            text = await call("battle", "", action="fight 1")
            if "fainted" in text:
                break
        assert "gained" in text and "Task_HandleYesNoInput" in text, text  # the battle ended; Birch asks about a nickname
        await call("keys", "", sequence="B", look=False)
        await call("advance", "go see")
        await call("keys", "", sequence="A", look=False)
        await call("advance", "You can move. LittlerootTown_ProfessorBirchsLab")
        assert "PP 35/35" in await call("state", "Party:")
        await call("walk_to", "You can move. LittlerootTown (7, 17)", x=6, y=12)  # the mat needs a push: out to the town
        await call("walk_to", "LittlerootTown (10, 0)", x=10, y=0)
        await call("steps", "Route101 (10, 19)", path="U")                         # over the edge of the map
        await call("todo", "Every trainer on Route101 is beaten")
        await call("note", "Noted", text="Check: reached Route 101.")
        await call("wait", "frame", frames=1900)                                    # past a snapshot (every 1800 frames)
        await call("stop", "Stopped")
        await call("start", "Back at the last snapshot", resume=True)
        await call("state", "Place: Route101 (10, 19)")
        await call("notes", "reached Route 101")
        await call("stop", "Stopped")
        rows = (REPO / "playtest/runs" / RUN / "battles.csv").read_text().splitlines()
        assert len(rows) == 2 and ",wild,,0,CYNDAQUIL:5,ZIGZAGOON:2," in rows[1] and ",won," in rows[1], rows
        print("ok: look, walk_to, steps, interact, advance, battle, keys, state, todo, type_chart, note, resume, battles.csv")


asyncio.run(main())
