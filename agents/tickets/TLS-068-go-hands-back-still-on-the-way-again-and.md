---
id: TLS-068
team: tools
title: `go` hands back 'Still on the way' again and again with no sign of where it is (TLS-060 left over)
status: open
needs_owner: no
size: normal
seen: 9
found_by: tools-lead
evidence: r3x54: bare handbacks 277 (170 TATE_AND_LIZA in 51 games, 63 WATTSON in 6); 17 chains of 3 or more in 9 games, 101 calls; fairy-average-1 sessions 22-23: 10 then 17 in a row from Route118 (43,11), position unchanged
tokens: 0
---

## What
The reply holds nothing but 'this call's time is up. Call `go` again.' One game made 27 such calls and stood on the same tile before and after; it got out by going elsewhere. TLS-060 noted that the route planner is not cut inside one plan.


## Proposed change
Say the map and tile in the handback; after two with no movement give up with a reason; find why the plan from Route118 (43,11) to Mossdeep takes longer than a call. Test: check_routes, that trip moves.


## Log

- tools lead, r3x54: counted over the games' session replies; nothing run in the game.
