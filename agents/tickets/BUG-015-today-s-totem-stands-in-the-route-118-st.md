---
id: BUG-015
team: bugs
title: Today's totem stands in the Route 118 storm cave's mouth
status: approved
needs_owner: no
size: small
seen: 1
found_by: bug team lead, round 4
evidence: agents/saved_runs/grass-average-0-r4s/shots/bug-15.png; app/data/maps/Route118/map.json (totem and warp both at 9,6)
tokens: 0
---

## What
The totem den's Pokemon stands at (9,6) on Route 118, the same tile as the west Terra Cave mouth of the legendary storm (`app/data/scripts/abnormal_weather.inc:36`, warp at 9,6). When the storm is there, the cave cannot be entered until today's totem is beaten or caught; a player who cannot beat it waits for the next day or the storm to move.
Reproduce: Route 118 with the storm on its west side and the den open (3 Badges, totem not yet fought).

## Proposed change
Hide the totem while `VAR_ABNORMAL_WEATHER_LOCATION` is `ABNORMAL_WEATHER_ROUTE_118_WEST`, or never send the storm to that mouth. Check too that clearing the storm does not wipe the den's cave from the map (not checked).

## Log
