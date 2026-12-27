---
id: TLS-068
team: tools
title: `go` hands back 'Still on the way' again and again with no sign of where it is (TLS-060 left over)
status: building
needs_owner: no
size: normal
seen: 92
found_by: tools-lead
evidence: r3x54: bare handbacks 277 (170 TATE_AND_LIZA in 51 games, 63 WATTSON in 6); 17 chains of 3 or more in 9 games, 101 calls; fairy-average-1 sessions 22-23: 10 then 17 in a row from Route118 (43,11), position unchanged
tokens: 30000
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
- coder, Dec 27: the handback no longer comes without a sign. A call cut while clearing a map now names the map and
  tile and counts like any other; one cut in a room's search says how many places it has tried; a third call of one trip
  that ends on the same tile gives up (the way leads back there). The Route118 stall itself is still not reproduced.
  Checks: parts in check_tools and check_routes.
- coder, Dec 27: on branch t/TLS-tools: check_play.py whole, twice in a row, both exit 0; check_server.py, check_harness.py, smoke.py (55/55) and docs_check.py passed.
- tools lead, round 4 (126 games, with the coder's changes of Dec 27): 2,167 'Still on the way' replies, 1,365 of them in the Mossdeep and Fortree Gym rooms being walked out (about 11 a game, some 30 hours of game time at up to 90 s each); 152 chains of 3 or more in 83 games, longest 6; the count of places tried went back down 492 times (117 games), so the search often starts over. Each handback now names the place. Next: keep the room's solved way, or solve the two Gyms from the map.
