---
id: BUG-007
team: bugs
owner_team: engineering
title: Norman's rematch may skip its once-a-day flag (read in the script, not played)
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: coder
evidence: app/data/maps/PetalburgCity_Gym/scripts.inc: with VAR_PETALBURG_GYM_STATE at 8, case 8 goes straight to the rematch; seen while building TLS-016, not reproduced
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 162375
---

## What
Read in the script, not played: when VAR_PETALBURG_GYM_STATE is 8, Norman's script goes straight to the rematch and may not set the once-a-day flag the other Leaders set, so the rematch (and its Bottle Cap) might be repeatable on one day.


## Proposed change
Play it on a late save: two rematches on one day. If it repeats, set the flag in case 8 as the other Leaders' scripts do, with a step in tests/play/story_check.py or a unit test.


## Log

- Played on the League save with VAR_PETALBURG_GYM_STATE at 8: a fault. Norman gave a second rematch the same day. The
  flag was set after the first win (the `gymrematch` macro does it) but `case 8` never read it.
- Changed: `case 8` goes to NormanPostBattle, which reads Badge 8 and FLAG_DAILY_GYM_REMATCH_5 as case 7 does; the
  players' hint in agents/mcp/play/story.py no longer makes Norman an exception.
- Checks: new step in story_check.py, scenes `x` (FIRE only: fails without the fix, clean with it; other types and
  scenes not run), smoke 55 of 55, docs check 0 missing, check_server and check_play passed.

