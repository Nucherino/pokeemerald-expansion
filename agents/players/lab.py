# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3", "pillow"]
# ///
"""Try the player tools in one process, on a copy of a run: quicker than try_play.py, and memory is at hand.

  cp -r agents/runs/RUN agents/runs/RUN-lab        (names that end in -lab are never backed up; delete them after)
  PLAY_RUN=RUN-lab PLAY_HINTS=ask uv run agents/players/lab.py 'call("state"); call("go", to="Route 104")'

The code gets call(tool, **arguments), which prints the reply; g, the Game (g.party(), g.in_battle(), g.status,
g.at["SYMBOL"]); and g.e, the emulator (g.e.read(address, length), g.e.command("wait 60"), g.e.command("screenshot /path.png")).
A run that doesn't exist is begun: add PLAY_TYPE_INDEX (the type's row in the menu, 0 = Normal) and PLAY_STARTER (0 to 2)."""
import os
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "mcp"))
import mcp_server as gba
import play_tools

if "state" not in gba.mcp._tool_manager._tools:
    play_tools.register(gba)
TOOLS = {name: tool.fn for name, tool in gba.mcp._tool_manager._tools.items()}


def call(tool: str, **arguments):
    began = time.monotonic()
    try:
        reply = TOOLS[tool](**arguments)
    except gba.ToolError as error:
        reply = f"ERROR {error}"
    text = " ".join(p if isinstance(p, str) else "[picture]" for p in reply) if isinstance(reply, list) else str(reply)
    print(f"--- {tool} {arguments} ({time.monotonic() - began:.1f} s)\n{text[:2000]}", flush=True)
    return reply


if len(sys.argv) != 2 or "PLAY_RUN" not in os.environ:
    sys.exit(__doc__)
call("state")  # starts the emulator
g = play_tools.game(os.environ["PLAY_RUN"])
exec(sys.argv[1])
