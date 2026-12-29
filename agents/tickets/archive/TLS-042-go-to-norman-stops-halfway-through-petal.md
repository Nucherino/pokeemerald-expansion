---
id: TLS-042
team: tools
owner_team: engineering
title: `go(to="NORMAN")` stops halfway through Petalburg Gym
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 44
found_by: tools lead
evidence: "No way to Norman" after beating MARY and RANDALL in 44 runs (54 replies; 52 in stops.log); about 12 calls (median) from there to the fight, 601 in all; fire-average-0 talk lines 1040-1051; travel.py, the PetalburgCity_Gym branch
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
The Gym is a chain of rooms whose doors open when a room's trainer is beaten. `go` beats the first room's two trainers, then reports "No way to Norman". The player has to find the next trainer (PARKER, ...) from `look` and walk door by door; `state` lists the rest as "no way to them from this spot".

## Proposed change
Keep going: after each fight plan again from the new room and choose a reachable room trainer until the target is reachable (the code loops over GYM_DOORS trainers but stops after the first room or two; find why with lab.py).

## Log
- tools lead, all54: counted over the 52 collected runs' session replies and stops.log; no code run.
- coder, Dec 26: cause: every trainer the loop tried was marked as tried, also those no door led to yet, so the later
  rooms' were never gone to. Fix (travel.py): one search picks a trainer who can be reached now; only that one is marked.
  Test: check_routes walks all the rooms to Norman; it fails without the fix (stops after MARY).
