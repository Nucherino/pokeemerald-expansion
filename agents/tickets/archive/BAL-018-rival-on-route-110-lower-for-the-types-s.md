---
id: BAL-018
team: balance
owner_team: balance
title: Rival on Route 110: lower for the types she walls (Normal, Fighting, Ghost, Grass)
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 1
found_by: orchestrator, round 4
evidence: agents/results/bosses_r4.csv: first tries Normal 0/7, Fighting 1/7, Ghost 2/6, Grass 2/7
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 120000
---

## What
The rival's team is built to counter the player's type. On Route 110 that is a wall for four types: first tries in round 4 were Normal 0 of 7 (Machop, Makuhita, Lucario at Lv19-21 against a top level of 22), Fighting 1 of 7, Ghost 2 of 6, Grass 2 of 7; all types together 61%, between Gyms at 81% and 85%. The simulator agrees for Normal (6%).

## Proposed change
Lower her Route 110 team for these four types by two or three levels in the rival's per-type level table (the one `agents/sim/rival_shift.py` reads), no more than is needed: the aim is a hard fight a player can win at the first or second try (about 50 to 75% in the simulator), not an easy one. A first look in the simulator: three levels down gave Normal 100% and Grass 100% (too easy), two levels down left Normal at 6%, so Normal has a cliff (a move or an evolution at one level): find it and prefer the level just past it, or one move, over a blanket drop.

## Log
- Dec 27: the owner said yes ("I want all of A to F implemented").
- Dec 27: Route 110 shifts in rivals.h: Normal +1 to -1, Fighting -1 to -2, Ghost 0 to -1, Grass -2 to -3 (sim, 48 battles each: 6 to 90, 40 to 54, 46 to 56, 52 to 69%).
- The Normal cliff is the lead: Riolu becomes Lucario at Lv20 (lead = 18 + shift + 2); at shift 0 it won 3 of 24, so -1 is the smallest drop that passes it, though above the 50 to 80% aim.
