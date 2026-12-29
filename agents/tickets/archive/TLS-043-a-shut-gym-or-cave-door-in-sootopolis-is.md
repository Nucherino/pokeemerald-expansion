---
id: TLS-043
team: tools
owner_team: engineering
title: A shut Gym or cave door in Sootopolis is reported as "going round in a loop"
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 35
found_by: tools lead
evidence: go to Gym/JUAN in Sootopolis before HM Waterfall: "going round in a loop" 53 times in 35 runs, none after it; "No way to Cave of Origin" 50 times in 39 runs; dark-average-0 talk lines 2076-2086
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
At Badge 7 the Gym door is shut until Archie, Maxie and Wallace's scenes are done (after the Sky Pillar). The mentor has just said "before the GYM", so players try `go(Gym)` and are told something blocks the way, going round in a loop, "`look` shows who stands in the way". They read it as a broken road and search the city. The Cave of Origin reply is the same kind: it names no story step.

## Proposed change
When the target is Sootopolis's Gym and it is still shut, answer "the Gym's door is shut" plus the quest log's own line (story.next_step, which a person sees in START > QUESTS). Do the same for any blocked-road reply that names only the last gate (e.g. "come back after Team Aqua's hideout" when the step is Mt. Pyre).

## Log
- tools lead, all54: counted over the 52 collected runs' session replies and stops.log; no code run.
- coder, Dec 26: cause: the planner read the Gym's door as open (a script shuts it, and the map is too big to be read
  live), and after HM Waterfall it read the old man before the Cave of Origin as stood aside, though he is back until
  Badge 8. Fix: both doors are in maps.py SHUT (a map may now have two entries); the reply says the door is shut and
  gives the quest log's step; every shut-road reply and every "talk to who stands there" reply gives that step too;
  "Gym" in a town with a Gym means that Gym. Test: check_routes (Gym, JUAN, Cave of Origin).
