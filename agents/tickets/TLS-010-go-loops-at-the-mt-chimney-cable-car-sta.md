---
id: TLS-010
team: tools
title: go loops at the Mt. Chimney cable car station
status: building
needs_owner: no
size: normal
seen: 3
found_by: players, night 1 (18 fresh games)
evidence: agents/mcp/play/maps.py:64-66 (RIDES); notes of normal, fighting, dragon (steel also found the ride confusing)
tokens: 0
---

## What
From the cable car station at the top of Mt. Chimney, `go` to Lavaridge reports a loop; the player had to ride or walk out by hand. The attendant (app/data/maps/MtChimney_CableCarStation/map.json, a beauty at 6,6) is the game's own and only offers the ride down; the way to Lavaridge is out of the station's door and down Jagged Pass. Players took her for someone blocking the road.

## Proposed change
Reproduce from the station with a saved game, then make the planner leave by the door when the target is not beyond the ride (and take the ride with Yes when it is). The message should say that the person at (6,6) is the cable car attendant. A step in tests/play/check_play.py.

## Log

- Night 1 bugs round: filed from the players' notes. Cause not verified.
