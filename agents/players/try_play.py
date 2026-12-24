# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=2.3,<3"]
# ///
"""Call the play tools by hand, to try a tool on a copy of a run: uv run agents/players/try_play.py STEPS.txt
Each line of the file is a tool and its arguments as JSON:  go {"name":"tool-test","to":"Route 110"}"""
import asyncio
import base64
import json
import os
import sys
from pathlib import Path

from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

REPO = Path(__file__).resolve().parents[2]


async def main() -> None:
    server = StdioServerParameters(command="uv", args=["run", "--quiet", "agents/mcp/mcp_server.py"],
                                   cwd=REPO, env={"DISPLAY": os.environ.get("DISPLAY", ":0"), **{k: v for k, v in os.environ.items() if k.startswith("PLAY_")}})
    async with stdio_client(server) as (read, write), ClientSession(read, write) as session:
        await session.initialize()
        shots = 0
        for line in Path(sys.argv[1]).read_text().splitlines():
            if line.strip():
                tool, _, arguments = line.partition(" ")
                print("---", line)
                result = await session.call_tool(tool, json.loads(arguments or "{}"))
                print("\n".join(c.text for c in result.content if hasattr(c, "text")))
                for n, c in enumerate(c for c in result.content if hasattr(c, "data")):  # pictures, beside the step file
                    shot = Path(f"{sys.argv[1]}.{shots}.png"); shots += 1
                    shot.write_bytes(base64.b64decode(c.data)); print("picture:", shot)

asyncio.run(main())
