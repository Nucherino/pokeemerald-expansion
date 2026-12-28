---
id: TLS-077
team: tools
title: Beside Maxie in the Magma Hideout, `heal` and `go` to a Pokemon Center say Maxie blocks the way
status: building
needs_owner: no
size: normal
seen: 68
found_by: tools-lead
evidence: r4 (126 games), see What and below
tokens: 0
---

## What
`go(to="MAXIE")` puts the player on MagmaHideout_4F (15, 21), next to Maxie. A player who then asks to `heal` first is told 'Something blocks the way to the Pokemon Center in Lavaridge Town: MAXIE ... Beat them'. 68 of 126 games, 86 replies, 77 of them from that tile (`stops.log`: 'loop' from MagmaHideout_4F, 78 for 'pokemon center' and 76 for the Lavaridge Center by name). The player cannot fly indoors, so it fights a boss with a worn team, the moment a person would go back to heal. Median 11 calls, the fight included, until the next heal.

## Proposed change
Find why the walk out loops (Maxie's tile is taken to be on the way to the warp at (20, 21); the other way out, by (46, 7), is not tried or not reached) and let `heal` leave the way the player came. Check: a check_routes part from (15, 21). If there is truly no way out, `go(to="MAXIE")` should say so and heal before the last room.

## Log

- tools lead, round 4: filed. Evidence: Counted over replies and `agents/saved_runs/*r4*/stops.log`. `app/data/maps/MagmaHideout_4F/map.json`: Maxie at (16, 21), warps (46, 7) and (20, 21). The note of bug-average-0-r4e (interview at 6:14) says there is no way to heal before the fight. Cause not reproduced.
