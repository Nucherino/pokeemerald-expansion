---
id: TLS-068
team: tools
title: `go` hands back 'Still on the way' again and again with no sign of where it is (TLS-060 left over)
status: approved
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
- coder, Dec 26: partly. The stuck state itself (`fairy-average-1`, Route118 (43, 11), 12 minutes without moving) was
  not reproduced: on the restored save `go` moves from there. Found on that trip: each leg to a Gym Leader behind a
  puzzle searched the whole world three or four times (3 to 6 s each) and could outlast a call; now once or twice, and
  a search is about 1.7 times faster. The handback names the map and tile; the second in a row without a step gives
  the trip up and says why. Checks: a part in check_play `check_routes`.
- Dec 26, orchestrator: taken into `dev` with the batch. Stays open: the stall on Route 118 (43, 11) was not reproduced; what changed is that a handback says where the player stands and a second one without a step gives the trip up.
