---
id: BUG-006
team: bugs
title: Assert screen 'cannot start overworld wild encounter' while surfing on Victory Road
status: building
needs_owner: no
size: normal
seen: 1
found_by: players, night 1 (18 fresh games), second half
evidence: app/src/wild_encounter_ow.c:376; app/data/scripts/wild_encounter.inc; note of fairy (VictoryRoad_B2F (27,8), 12:40)
tokens: 0
---

## What
While a player tried to catch a wild Meganium from the water, the game showed its debug assert: the object the encounter script was started for was no longer a wild Pokemon. START returned to the map. A release build would end the encounter without the screen.

## Proposed change
Find how the Pokemon can go away between the script's first check (species) and tryoverworldwildencounter (it cries and approaches in between); end the script quietly, or keep it from despawning.

## Log

- Night 1 bugs round: the message matches the code; not reproduced.
