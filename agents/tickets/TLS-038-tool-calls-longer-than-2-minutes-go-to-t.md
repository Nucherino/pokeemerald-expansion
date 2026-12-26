---
id: TLS-038
team: tools
title: Tool calls longer than 2 minutes go to the background, and the next calls hang behind them
status: open
needs_owner: no
size: normal
seen: 52
found_by: tools lead
evidence: 631 replies "still running after 120s. It was moved to the background" in 52 runs (490 go, 96 state, 23 heal); ghost-average-1 talk lines 1524-1526; agents/mcp/play/common.py CALL_SECONDS = 240; agents/players/playthrough.py MCP_TOOL_TIMEOUT
tokens: 0
---

## What
A long `go` (Mossdeep Gym, long trips, heal inside it) passes 120 seconds and the player's client moves it to the background. The player then calls `state` or `look`, which waits for the same busy game and is backgrounded too (96 times for `state`). The player reads a state from mid-trip, acts while the trip is still moving, and loses the trip's report. It costs two minutes or more each time and extra calls.

## Proposed change
Make every tool return well under 120 seconds ("Still on the way, call `go` again" already exists: lower the deadline to about 90 s, and count heal, battles and searches inside it), or turn the client's backgrounding off for the players if Claude Code has a setting for it. Check with one long trip in lab.py.

## Log
- tools lead, all54: counted over the 52 collected runs' session replies and stops.log; no code run.
- tools lead: fire-average-0 12:01, go(to="JUAN") from Mauville walked (it did not fly, as it would for a place) past the 900 s tool limit and every call behind it hung, 16 in a row; the player filed it as a frozen game. CALL_SECONDS does not bound this; a trip to a person in another town should fly first.
