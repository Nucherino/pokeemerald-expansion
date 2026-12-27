# Tools team (tickets `TLS`)

**Goal.** The players' tools behave like hands and eyes: a player is never stuck, lost or misled because of the tool.

**Read, cheapest first**
1. `uv run tests/play/check_harness.py`, `check_play.py`, `check_server.py` (times: `tests/README.md`).
2. Each run's `hints.md` (where players asked the way) and the stuck and loop notes in `agents/results/agent_reports.md`.
3. `python3 agents/players/talk.py RUN FIRST LAST`: one stretch of what a player said, called and got back.

**To try a tool**: `agents/players/lab.py` on a copy of a run whose name ends in `-lab`.

**Fixes need no yes.** After changing `agents/mcp/play_tools.py`, `play/` or `mcp_server.py`: `check_play.py` and
`check_server.py`. After `harness.lua`: `check_harness.py`, then the smoke test. A tool must not tell the player more
than a person would see on the screen or in the quest log.
