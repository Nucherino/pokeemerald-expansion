---
id: TLS-053
team: tools
owner_team: engineering
title: go(to="ARCHIE") says "not out now" in the Seafloor Cavern (TLS-039 did not hold)
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 42
found_by: tools lead
evidence: "Archie is not out now" 152 replies in 42 r2x54 games, most in SeafloorCavern rooms; calls from reaching the cavern to beating Archie: median 23.5 in all54, 77 in r2x54 (2625 -> 5272 calls); travel.py villain(); MossdeepCity_SpaceCenter_2F/scripts.inc:328; mentor.c:584
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 211168
---

## What
The quest log says DIVE to the Seafloor Cavern, the player is in it and asks for Archie, and `go` answers that Archie is not out now. `villain()` offers the Room9 scene only while FLAG_DEFEATED_MAGMA_SPACE_CENTER (0x75) is set, but the rival's call soon after the Space Center clears that flag again (mentor.c says so). So the condition is false from then on. Round 1's `go` got there. Players asked for help saying Room9 is a dead end with no Archie, and guessed map names (SeafloorCavern_Room10, 13 games). About 7 million more tokens than round 1 in this stretch.

## Proposed change
Do not rest the condition on flag 0x75: use a flag that stays (HM Dive received, 0x7B, or the variable mentor.c uses), and keep `not g.flag(0x81)`. Test with a snapshot from after the rival's call: check_routes looks ARCHIE up from a Seafloor Cavern room and gets Room9's (17, 42).

## Log
- tools lead, r2x54: counted over the 48 games' session replies (both rounds); code read, nothing run in the game.
- coder: cause, `villain()` waited on FLAG_DEFEATED_MAGMA_SPACE_CENTER (0x75), which the rival's call clears; Archie's cavern now goes by HM Dive received, Maxie's Space Center by VAR_MOSSDEEP_CITY_STATE < 3. Not reproduced from a player's save: flags written into a lab copy, where `go(to="ARCHIE")` walked from the entrance to Room9 (17, 42) and Archie's battle. check_routes now clears 0x75 and sets 0x7B.
- coder: checks on t/TLS-053: check_play.py, check_server.py, check_harness.py, docs_check.py all passed.
