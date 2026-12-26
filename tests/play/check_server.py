# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3"]
# ///
"""Check that the gba MCP server works, the way Claude Code will use it.

Run from the repo root:  uv run tests/play/check_server.py
Two mGBA windows open for a few seconds.

This is the *client* side of MCP: it starts mcp_server.py as a child process,
then sends it the same JSON-RPC messages Claude Code sends (initialize,
tools/list, tools/call), through the official SDK's ClientSession.
"""

import asyncio
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

REPO = Path(__file__).resolve().parents[2]
sys.path.append(str(REPO / "agents" / "players"))
import playthrough
EXPECTED_TOOLS = {"start", "press", "wait", "screenshot", "party", "status", "read_memory",
                  "save_state", "load_state", "stop", "list_emulators",
                  # play_tools.py, checked by check_play.py:
                  "state", "look", "go", "walk_to", "steps", "interact", "advance", "battle", "keys", "heal", "buy", "save",
                  "use_item", "train", "lead", "sweep", "catch", "bug", "answer", "fly", "pc", "type_chart", "todo", "note", "notes"}


async def call(session: ClientSession, tool: str, **arguments):
    """Call one tool and fail loudly if the server reports an error."""
    result = await session.call_tool(tool, arguments)
    if result.is_error:
        sys.exit(f"{tool} failed: {result.content[0].text}")
    return result.content  # a list of text and image pieces


def text(content) -> str:
    return content[0].text


async def main() -> None:
    # A player's client waits for a long call: moved to the background at 120 s, the next calls hang behind it (TLS-038).
    assert playthrough.CLIENT_ENV["CLAUDE_CODE_MCP_AUTO_BACKGROUND_MS"] == "0", playthrough.CLIENT_ENV
    # The same command and env as .mcp.json. stdio_client starts it and connects to its
    # stdin/stdout. It passes on only a few safe variables plus `env`, and mGBA needs
    # DISPLAY to open its window.
    server = StdioServerParameters(command="uv", args=["run", "--quiet", "agents/mcp/mcp_server.py"],
                                   cwd=REPO, env={"DISPLAY": os.environ.get("DISPLAY", ":0")})
    async with stdio_client(server) as (read, write), ClientSession(read, write) as session:
        await session.initialize()  # the MCP handshake: versions and capabilities

        tools = {tool.name for tool in (await session.list_tools()).tools}
        assert tools == EXPECTED_TOOLS, f"tools differ: {tools ^ EXPECTED_TOOLS}"
        print("tools:", ", ".join(sorted(tools)))

        # Two emulators, driven at the same time, like two agents would.
        await asyncio.gather(call(session, "start", name="check-a"), call(session, "start", name="check-b"))
        a, b = await asyncio.gather(
            call(session, "press", name="check-a", buttons="A", times=3),
            call(session, "wait", name="check-b", frames=300))
        print("check-a after 3 presses:", text(a), "| check-b after waiting:", text(b))

        print("status:", text(await call(session, "status", name="check-a")))
        print("party:", text(await call(session, "party", name="check-a")))
        print("read gMain:", text(await call(session, "read_memory", name="check-a", where="gMain", length=8)))

        shot = (await call(session, "screenshot", name="check-a"))[0]
        assert shot.type == "image" and shot.mime_type == "image/png", shot.type
        print(f"screenshot: {len(shot.data)} base64 characters of PNG")

        # A mistake should come back as a message Claude can read and fix (a ToolError).
        bad = await session.call_tool("press", {"name": "check-a", "buttons": "Z"})
        assert bad.is_error and "unknown button Z" in bad.content[0].text, bad.content[0].text
        print("bad button:", bad.content[0].text)

        await call(session, "save_state", name="check-a", label="intro")
        await call(session, "wait", name="check-a", frames=120)
        await call(session, "load_state", name="check-a", label="intro")
        print("save and load state: ok")

        await asyncio.gather(call(session, "stop", name="check-a"), call(session, "stop", name="check-b"))
        print("all checks passed")


asyncio.run(main())
