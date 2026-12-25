---
id: BUG-007
team: bugs
title: Norman's rematch may skip its once-a-day flag (read in the script, not played)
status: building
needs_owner: no
size: small
seen: 1
found_by: coder
evidence: app/data/maps/PetalburgCity_Gym/scripts.inc: with VAR_PETALBURG_GYM_STATE at 8, case 8 goes straight to the rematch; seen while building TLS-016, not reproduced
tokens: 0
---

## What
Read in the script, not played: when VAR_PETALBURG_GYM_STATE is 8, Norman's script goes straight to the rematch and may not set the once-a-day flag the other Leaders set, so the rematch (and its Bottle Cap) might be repeatable on one day.


## Proposed change
Play it on a late save: two rematches on one day. If it repeats, set the flag in case 8 as the other Leaders' scripts do, with a step in tests/play/story_check.py or a unit test.


## Log
