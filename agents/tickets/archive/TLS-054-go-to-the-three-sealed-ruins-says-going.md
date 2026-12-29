---
id: TLS-054
team: tools
owner_team: engineering
title: `go` to the three sealed ruins says "going round in a loop" instead of that they are shut
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 42
found_by: tools lead
evidence: "round in a loop" for Desert Ruins, Island Cave or Ancient Tomb: 231 replies in r2x54 (none tried in all54); 135 of 345 help requests, 42 games; about 2975 calls and 8.8 million weighted tokens in 44 games around them; no game got in; maps.py SHUT; fighting-average-2-r2x54 session 22
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 28752
---

## What
Since the quest log's LEGENDS page is readable (TXT-005), players go to the Desert Ruins, Island Cave and Ancient Tomb. The doors are shut until the Sealed Chamber under Route 134 is solved. `go` reads them as open, walks up and back and says "going round in a loop"; players report a broken door and search the sea and the rock. Three of the six legendaries open the League, and the Cave of Origin and two storms are enough, so this hunt is optional, which no reply says. `go(to="SealedChamber_OuterRoom")` also fails (8 loops in 5 games).

## Proposed change
Add the three doors to maps.py SHUT while FLAG_REGI_DOORS_OPENED (0xE4) is unset, with the reason a person has on screen: the log's line ("what opens the ruins is under the sea: DIVE on ROUTE 134") and "Any three legends will do". Then check that `go` reaches the Sealed Chamber's rooms. Test: check_routes, Desert Ruins with the flag unset. Related for the bugs team: the outer room's back wall opens only to the field move DIG (braille_puzzles.c), so a team that cannot learn Dig may never open the ruins; not checked in the game.

## Log
- tools lead, r2x54: counted over the 48 games' session replies (both rounds); code read, nothing run in the game.
- coder: the ruins' doors and the Sealed Chamber's wall are in `maps.SHUT`, with a reply saying SEALED, what opens them here and that they are optional (`maps.WALLS`). `go` now finds the chamber: Route 134's currents (at map edges too), no surfacing from the underwater map except at its one spot, no trainer sweep on Routes 132 to 134 in passing. In a lab copy (8 Badges): flew and arrived in one call, DIG was offered by a Pokémon that never learned it, and the chamber wall, the far door and all three ruins' puzzles opened by the steps in `maps.WALLS`. So any team with 8 Badges can do it; the reply that a team cannot was not needed. Not done: `go` does not work the puzzles itself; braille boxes still read as garble in `interact`. `story.py` unchanged.
- coder: checks on t/TLS-053: check_play.py, check_server.py, check_harness.py, docs_check.py all passed.
