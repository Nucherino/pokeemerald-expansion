---
id: TLS-077
team: tools
owner_team: engineering
title: Beside Maxie in the Magma Hideout, `heal` and `go` to a Pokemon Center say Maxie blocks the way
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 68
found_by: tools-lead
evidence: r4 (126 games), see What and below
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 158949
---

## What
`go(to="MAXIE")` puts the player on MagmaHideout_4F (15, 21), next to Maxie. A player who then asks to `heal` first is told 'Something blocks the way to the Pokemon Center in Lavaridge Town: MAXIE ... Beat them'. 68 of 126 games, 86 replies, 77 of them from that tile (`stops.log`: 'loop' from MagmaHideout_4F, 78 for 'pokemon center' and 76 for the Lavaridge Center by name). The player cannot fly indoors, so it fights a boss with a worn team, the moment a person would go back to heal. Median 11 calls, the fight included, until the next heal.

## Proposed change
Find why the walk out loops (Maxie's tile is taken to be on the way to the warp at (20, 21); the other way out, by (46, 7), is not tried or not reached) and let `heal` leave the way the player came. Check: a check_routes part from (15, 21). If there is truly no way out, `go(to="MAXIE")` should say so and heal before the last room.

## Log

- tools lead, round 4: filed. Evidence: Counted over replies and `agents/saved_runs/*r4*/stops.log`. `app/data/maps/MagmaHideout_4F/map.json`: Maxie at (16, 21), warps (46, 7) and (20, 21). The note of bug-average-0-r4e (interview at 6:14) says there is no way to heal before the fight. Cause not reproduced.
- coder, Dec 28: cause: nobody is stuck in the room, the way in (by (46, 7)) is a way out. But Maxie's tile was only
  taken while he was on screen: the plan left the floor by the way in, came back onto it with him "not there" and went
  on through his tile to (20, 21); seeing him again it turned back, a loop. Reproduced on saves/cable-car.sav with the
  flags of before the fight written in (the same tile (15, 21) and reply); no run has a snapshot near him, so no new
  save. Changed: an entry in maps.SHUT for (16, 21) until FLAG_HIDE_MAGMA_HIDEOUT_GRUNTS; README.md. `heal` now
  walks out and flies to Lavaridge in one call. Check: check_hideout in check_play.py (fails without the entry with
  the players' reply). Other bosses, on the maps alone: from beside every boss the way to open sky is the same with and
  without them standing there (Archie at the Seafloor Cavern, Wally's two Victory Road spots, the Space Center);
  no other team leader, admin or grunt parts a floor's exits except grunts who must be beaten to get past. The Aqua
  Hideout has no Archie; its admin parts nothing. The League's shut rooms are intended and `heal` says so. Not
  compared (no way out on the files alone either way): Terra and Marine Cave, the Mauville, Mossdeep and Sootopolis
  Gyms' puzzles, Steven's cave, the museum's upper floor.
  Checks, with TLS-084 on top: check_play (whole, 30 ok), check_server, check_harness, smoke 55/55, docs_check pass.
  Seen in the same runs, not looked into: "No way" from Jagged Pass to the hideout (21 games' stops.log). One way to
  get it: the pass's tiles stay as read live, its entrance shut, for the rest of that session's plans from afar.
