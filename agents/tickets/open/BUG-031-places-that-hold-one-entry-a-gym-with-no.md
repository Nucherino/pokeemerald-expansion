---
id: BUG-031
team: bugs
owner_team: engineering
title: Places that hold one entry a Gym with no guard, to be closed before a ninth Badge: the mentor's advice bits, the boss rows, the simulator's count, the loss and revenge variables
status: discovered
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: qa-release
evidence: QA's third look at 71477640: inside BUG-025's paths mentor.c:273 (a ninth collides), data/bosses.h:22 with monotype.c:635 and 760, sim.c:380 (< 8); outside: caps.c:12-19 and 89-96 (caps off), vars.h:273-280 with loss.c:139, revenge.c:75 (a ninth overwrites BEATEN_BY_OTHER), loss.c:445
depends_on: -
paths: -
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What


## Expected outcome


## Proposed change


## Accepted when


## Decided


## Log
