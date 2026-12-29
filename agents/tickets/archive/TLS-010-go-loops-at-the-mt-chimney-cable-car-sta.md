---
id: TLS-010
team: tools
owner_team: engineering
title: go loops at the Mt. Chimney cable car station
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 3
found_by: players, night 1 (18 fresh games)
evidence: agents/mcp/play/maps.py:64-66 (RIDES); notes of normal, fighting, dragon (steel also found the ride confusing)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 215206
---

## What
From the cable car station at the top of Mt. Chimney, `go` to Lavaridge reports a loop; the player had to ride or walk out by hand. The attendant (app/data/maps/MtChimney_CableCarStation/map.json, a beauty at 6,6) is the game's own and only offers the ride down; the way to Lavaridge is out of the station's door and down Jagged Pass. Players took her for someone blocking the road.

## Proposed change
Reproduce from the station with a saved game, then make the planner leave by the door when the target is not beyond the ride (and take the ride with Yes when it is). The message should say that the person at (6,6) is the cable car attendant. A step in tests/play/check_play.py.

## Log

- Night 1 bugs round: filed from the players' notes. Cause not verified.
- Reproduced (Maxie's flags written into memory): from the station, `go` to Lavaridge or a Pokémon Center said "going round in a loop", as in the players' stops.log, at the door (7, 11). With Maxie beaten it worked. The attendant was not the cause: before that battle the two teams stand across the way down Jagged Pass (MtChimney, (19-22, 39)) under story flags, so the plan read the way as open from the station and as shut from outside, and went in and out.
- Fixed: `Game.refresh` (play/game.py) puts that row in the planner's fixed obstacles until Maxie is beaten: it now says "No way" to Lavaridge, and rides down for a Center or Route 112. `look` names the attendant; the story hint for that step says the teams shut Jagged Pass.
- Test: `check_cable_car` in tests/play/check_play.py, on a new save, agents/mcp/saves/cable-car.sav (a night-1 game taken to the station and saved). check_play all ok; without the fix its `look` and its Lavaridge trip both fail; docs_check 0 missing. check_server not run (no tool description changed).
- Not done: `go(to="cable car")` matches the car's picture and finds no way. Several night-1 games also looped to Jagged Pass from Route 112 and the Fiery Path; not looked into (perhaps the grunts before the lower station, hidden by a flag too).
