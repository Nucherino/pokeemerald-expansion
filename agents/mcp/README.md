# agents/mcp: the game as tools

| File | What |
|---|---|
| `mcp_server.py` | an MCP server: starts mGBA with the ROM and offers the basic tools (start, press, screenshot, read memory, save states). Declared in `/.mcp.json` as `gba` |
| `play_tools.py` | the tools a player uses for a whole game (state, look, go, battle, catch, buy, heal, bug...), and each run's books |
| `harness.lua` | the script inside mGBA: takes text commands on a socket, reads memory, presses buttons |
| `setup.sh` | downloads mGBA into `mgba/` (once per machine); `cloud_setup.sh` is a copy of the cloud environment's setup script |
| `saves/` | the save every new game starts from (Route 101, before the type is picked) |

The checks for these files are in `tests/play` (`check_harness.py`, `check_play.py`, `check_server.py`).
