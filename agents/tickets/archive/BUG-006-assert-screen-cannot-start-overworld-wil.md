---
id: BUG-006
team: bugs
owner_team: engineering
title: Assert screen 'cannot start overworld wild encounter' while surfing on Victory Road
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: players, night 1 (18 fresh games), second half
evidence: app/src/wild_encounter_ow.c:376; app/data/scripts/wild_encounter.inc; note of fairy (VictoryRoad_B2F (27,8), 12:40)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 162375
---

## What
While a player tried to catch a wild Meganium from the water, the game showed its debug assert: the object the encounter script was started for was no longer a wild Pokemon. START returned to the map. A release build would end the encounter without the screen.

## Proposed change
Find how the Pokemon can go away between the script's first check (species) and tryoverworldwildencounter (it cries and approaches in between); end the script quietly, or keep it from despawning.

## Log

- Night 1 bugs round: the message matches the code; not reproduced.
- Reproduced in the emulator on a Victory Road save, by writing memory to set the moment up: the assert screen
  (wild_encounter_ow.c:376) comes when the object is gone by `tryoverworldwildencounter` (localId 252), and when the
  field is unlocked while the encounter script runs (localId 0: field input clears VAR_LAST_TALKED).
- One real way in, seen: a wild Pokemon on land walks into the player during the jump off Surf. The script starts, the
  dismount's task then unlocks the field under it, and the encounter is dropped (no assert in those runs: the script's
  first species check caught it). Which way the players got to the assert is not established; their note puts them on
  water with no land beside it.
- Changed: no encounter starts from a collision while the field is locked (the wild Pokemon tries again later); the
  script checks the species again after the cry and ends quietly; the species command no longer reads past the last
  object. Upstream (master and upcoming) has neither check.
- Checks: unit test "a wild Pokemon that walks into you waits while the field is taken" (fails without the guard),
  monotype unit tests 67 of 67, smoke 55 of 55, docs check 0 missing. The second species check has no committed test:
  seen in the emulator only (object removed during the script: quiet end).
