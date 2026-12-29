---
id: TLS-044
team: tools
owner_team: engineering
title: `go(to="TerraCave_End")` loops from Route 118 while the storm is on another route
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 30
found_by: tools lead
evidence: "going round in a loop" for TerraCave_End or TerraCave_Entrance 68 times in 30 runs; 101 of the 109 stops.log entries are from Route118; bug-average-0 talk lines 2749-2755; travel.py, find() "storm"
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
The storm's cave has no door in the map files, so `go` plans a way to TerraCave through the wrong route and loops. go(to="storm") from the same spot walks to the right cave mouth and tells the player to go to TerraCave_End, which then works. The same is likely for MarineCave_End (not counted).

## Proposed change
For a target in TerraCave or MarineCave from outside it: go to the storm first (the "storm" target) and on from there; with no storm up, say so and name the scientist, as "storm" already does.

## Log
- tools lead, all54: counted over the 52 collected runs' session replies and stops.log; no code run.
- coder, Dec 26: cause: Route 118's cave mouth is a door in the map file, so the planner rode in there whatever the
  storm; the other mouths are walls in the file and could not be planned to from afar. Fix (maps.py, game.py): the
  planner knows where the storm is: that mouth or dark patch is open, the other routes' are shut. From outside with no
  storm, or one of the other kind, `go` says so (travel.py). Checked on the maps: all 16 storm places lead to their cave
  from three towns, none without a storm. In the game: one land storm (check_routes); no sea storm was walked.
  Seen on the way: Route 114's north mouth needs Waterfall (the 8th Badge, which storms come after anyway).
