---
id: TLS-038
team: tools
owner_team: engineering
title: Tool calls longer than 2 minutes go to the background, and the next calls hang behind them
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 52
found_by: tools lead
evidence: 631 replies "still running after 120s. It was moved to the background" in 52 runs (490 go, 96 state, 23 heal); ghost-average-1 talk lines 1524-1526; agents/mcp/play/common.py CALL_SECONDS = 240; agents/players/playthrough.py MCP_TOOL_TIMEOUT
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 289352
---

## What
A long `go` (Mossdeep Gym, long trips, heal inside it) passes 120 seconds and the player's client moves it to the background. The player then calls `state` or `look`, which waits for the same busy game and is backgrounded too (96 times for `state`). The player reads a state from mid-trip, acts while the trip is still moving, and loses the trip's report. It costs two minutes or more each time and extra calls.

## Proposed change
Make every tool return well under 120 seconds ("Still on the way, call `go` again" already exists: lower the deadline to about 90 s, and count heal, battles and searches inside it), or turn the client's backgrounding off for the players if Claude Code has a setting for it. Check with one long trip in lab.py.

## Log
- tools lead, all54: counted over the 52 collected runs' session replies and stops.log; no code run.
- tools lead: fire-average-0 12:01, go(to="JUAN") from Mauville walked (it did not fly, as it would for a place) past the 900 s tool limit and every call behind it hung, 16 in a row; the player filed it as a frozen game. CALL_SECONDS does not bound this; a trip to a person in another town should fly first.
- coder: cause. (1) The players' `claude -p` inherited `CLAUDE_AUTO_BACKGROUND_TASKS=true` from the cloud session, so a call over 120 s went to the background and the next ones queued behind it (reproduced with a mock API and a slow MCP tool; with `CLAUDE_CODE_MCP_AUTO_BACKGROUND_MS=0` it is waited for). (2) Calls were that long: `go(to="TATE")` from grass-average-0 bug-8 took 368 s (planner 191 s, the switch search 170 s), and a trip to a person walked where a flight was far shorter.
- coder: done. `playthrough.py` `CLIENT_ENV` turns backgrounding off (check_server.py). The planner caches tiles and steps (maps.py: tile, water, reach, ways_out, spread; 1599 old and new answers compared, no difference). `walking.search` no longer tries steps into walls and ends after 6 minutes. `go` flies first to a far person or map when that saves over 100 steps. One deadline of 90 s per tool call, shared by the trips inside it; `train`, `sweep` and the automatic battler hand back the same way. After: the same `go` takes 90 s, fire-average-0 bug-18 `go(to="JUAN")` 29 s.
- coder: left. The deadline is looked at between steps, so one long leg, a fight or a switch search can carry a call past 120 s (only matters to a client that still backgrounds). A search cut by time starts over on the next call.
