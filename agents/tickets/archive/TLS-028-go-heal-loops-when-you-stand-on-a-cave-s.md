---
id: TLS-028
team: tools
owner_team: engineering
title: go/heal loops when you stand on a cave's exit door tile (Shoal Cave)
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 3
found_by: players, round all54 (first pass)
evidence: ShoalCave_LowTideEntranceRoom/map.json warp (20,30); fairy-average-2, rock-average-1, ice-average-1 reports
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 193466
---

## What
Standing on the arrival tile of Shoal Cave's entrance room (20,30), `go` and `heal` answer 'Something blocks the way to ...: going round in a loop', twice or more. The way out is one step DOWN from that tile (an arrow exit). ice-average-1 found that only a single step D works.

## Proposed change
The route planner (agents/mcp/play/travel.py, walking.py, maps.py) should take an arrow warp you already stand on by pressing its direction. Check: check_play.py step that starts on that tile and calls `heal`; also try one other arrow-exit cave.

## Log
- Not run; cause inferred from the reports and the map's warp.
- Reproduced from ice-average-1's `states/bug-15.sav`. Cause: `walk_xy` pushed on only for behaviours named
  `*_ARROW_WARP`; the game also treats `MB_SHOAL_CAVE_ENTRANCE` (south) and `MB_STAIRS_OUTSIDE_ABANDONED_SHIP`
  (north, Route 108's way onto the ship) as arrow warps, so `go` and `heal` stood on them and looped. It was not only
  after arriving: any trip out of Shoal Cave by `go` or `heal` ended on that tile.
- Fixed in `agents/mcp/play/walking.py` (`ARROWS`); `check_arrows` in `tests/play/check_play.py` fails without it.
- Why `heal` named Verdanturf: it had chosen Mossdeep (by flight, which needs the open sky); when that trip failed it
  tried every visited Center in turn (`stops.log`), and the reply is the last one's, Verdanturf, last by name. Left as
  it is: a reply that names the chosen Center would be a separate change.
