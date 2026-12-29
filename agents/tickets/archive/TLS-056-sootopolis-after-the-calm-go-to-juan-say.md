---
id: TLS-056
team: tools
owner_team: engineering
title: Sootopolis after the calm: `go` to Juan says "going round in a loop" while Wallace bars the Gym (TLS-043 did not hold)
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 11
found_by: tools lead
evidence: 20 loop replies in 11 r2x54 games for Gym, JUAN or SootopolisCity_Gym_1F; fire-average-2-r2x54 sessions 28 (play time 9:00) and fairy-average-0 26; travel.py, maps.py SHUT
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 28752
---

## What
After Kyogre and Groudon are calmed the next step is Juan's Gym, and Wallace stands before it until spoken to. `go(to="JUAN")` and `go(to="Gym")` answer "going round in a loop". The full map name sometimes answers properly ("WALLACE at (31, 33): go there and interact"), so the right reply exists but not for every name.

## Proposed change
Make `JUAN` and `Gym` give the same reply as the map's name, or walk to Wallace and talk, as `go` does for the rival at the League door. Test: check_routes from Sootopolis with Wallace at the door.

## Log
- tools lead, r2x54: counted over the 48 games' session replies (both rounds); code read, nothing run in the game.
- coder: cause, after the calm WALLACE stands at (31, 33) by a script and the map's file has him elsewhere. A `maps.SHUT` entry says he bars the door and that `interact` with him gives HM Waterfall. Reproduced with the story's variables written into a lab copy (old: loop for JUAN); after talking to him `go(to="JUAN")` arrives. A case in check_routes.
- coder: checks on t/TLS-053: check_play.py, check_server.py, check_harness.py, docs_check.py all passed.
