---
id: TLS-028
team: tools
title: go/heal loops when you stand on a cave's exit door tile (Shoal Cave)
status: open
needs_owner: no
size: normal
seen: 3
found_by: players, round all54 (first pass)
evidence: ShoalCave_LowTideEntranceRoom/map.json warp (20,30); fairy-average-2, rock-average-1, ice-average-1 reports
tokens: 0
---

## What
Standing on the arrival tile of Shoal Cave's entrance room (20,30), `go` and `heal` answer 'Something blocks the way to ...: going round in a loop', twice or more. The way out is one step DOWN from that tile (an arrow exit). ice-average-1 found that only a single step D works.

## Proposed change
The route planner (agents/mcp/play/travel.py, walking.py, maps.py) should take an arrow warp you already stand on by pressing its direction. Check: check_play.py step that starts on that tile and calls `heal`; also try one other arrow-exit cave.

## Log
- Not run; cause inferred from the reports and the map's warp.
