---
id: TLS-044
team: tools
title: `go(to="TerraCave_End")` loops from Route 118 while the storm is on another route
status: open
needs_owner: no
size: normal
seen: 30
found_by: tools lead
evidence: "going round in a loop" for TerraCave_End or TerraCave_Entrance 68 times in 30 runs; 101 of the 109 stops.log entries are from Route118; bug-average-0 talk lines 2749-2755; travel.py, find() "storm"
tokens: 0
---

## What
The storm's cave has no door in the map files, so `go` plans a way to TerraCave through the wrong route and loops. go(to="storm") from the same spot walks to the right cave mouth and tells the player to go to TerraCave_End, which then works. The same is likely for MarineCave_End (not counted).

## Proposed change
For a target in TerraCave or MarineCave from outside it: go to the storm first (the "storm" target) and on from there; with no storm up, say so and name the scientist, as "storm" already does.

## Log
- tools lead, all54: counted over the 52 collected runs' session replies and stops.log; no code run.
