---
id: TLS-039
team: tools
owner_team: engineering
title: `go` by name picks someone who is not there: the Marine Cave Archie, Wattson's empty spot
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 40
found_by: tools lead
evidence: "No way to ARCHIE_MARINE_CAVE" 86 times in 40 runs (69 asked "ARCHIE"); bug-average-0 talk lines 1553-1557; agents/mcp/play/travel.py find(), the "a trainer somewhere else" loop
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
With nobody of that name on the current map, `go` takes the first trainer in map order whose name starts with it: ARCHIE_MARINE_CAVE, a late storm fight. Asked at Mt. Pyre, in the Aqua Hideout, the Seafloor Cavern or Sootopolis, the player is told there is no way to Archie and concludes the story is stuck. Same kind of fault as TLS-034 (MAY).

The same happens with Wattson after Badge 5: he stands in Mauville City, but `go(to="Wattson")` walks to his place in the Gym and says nobody is here, because the search of other maps ignores the hide flags (electric-average-1 10:15; the BASEMENT KEY was searched for and filed as a bug).

## Proposed change
Before the map-order scan, choose among the matches the one that is there now (its hide flag clear, not beaten, its scene open), as is done for STEVEN; if only a storm trainer matches and no storm is up, say where the story's Archie is or that he is not out now.

## Log
- tools lead, all54: counted over the 52 collected runs' session replies and stops.log; no code run.
- coder, Dec 26: cause: the search of other maps took the first match in map order, hidden or not; the storm cave's
  Archie was the only Archie with a trainer in an object's script. Fix (travel.py): ARCHIE and MAXIE are looked up in
  story order (the Seafloor Cavern's scene is a tile, as nobody stands there before it); for anyone else one who is
  there now comes before a hidden one; with no storm, a storm cave's boss is "not out now". The story order rests on
  the flags read in the map scripts, not on a played game at each step. Test: check_routes (looked up with find()).
