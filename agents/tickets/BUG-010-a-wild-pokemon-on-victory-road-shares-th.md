---
id: BUG-010
team: bugs
title: A wild Pokemon on Victory Road shares the player's tile and no battle starts
status: open
needs_owner: no
size: normal
seen: 1
found_by: bugs-lead
evidence: grass-average-1-r2x54, VictoryRoad_B2F (35,18), play time 11:58; app/src/wild_encounter_ow.c:640 (TryTriggerOverworldWildEncounter)
tokens: 258980
---

## What
On Victory Road B2F a wild Venusaur (an overworld Pokemon, the kind that walks about) stood on the same tile as the player, then as the Pokemon following the player. The player walked over it from several sides and no battle started; the route finder could not "reach" it. A player would see a wild Pokemon that cannot be fought. Seen once. Suspected: not reproduced (the report kept only the last in-game save, not the moment, and spawns are random).

Seen in the game's object list, three looks in a row (`talk.py grass-average-1-r2x54`, the `catch VENUSAUR` call and after): wild Venusaur at (35,18) while the player stood at (35,18), then follower at (35,18).


## Proposed change
Find how a wild Pokemon can end up on the player's tile without a collision: an elevation that does not match (Victory Road has two levels), or a spawn or step onto the player's or follower's tile (`TryTriggerOverworldWildEncounter` only runs on a collision, `app/src/wild_encounter_ow.c:640`). Then start the encounter or remove the object. Related: `BUG-006` (the same system, another fault).


## Log
