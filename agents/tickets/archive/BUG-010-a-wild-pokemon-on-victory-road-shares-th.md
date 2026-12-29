---
id: BUG-010
team: bugs
owner_team: engineering
title: A wild Pokemon on Victory Road shares the player's tile and no battle starts
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: bugs-lead
evidence: grass-average-1-r2x54, VictoryRoad_B2F (35,18), play time 11:58; app/src/wild_encounter_ow.c:640 (TryTriggerOverworldWildEncounter)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 484281
---

## What
On Victory Road B2F a wild Venusaur (an overworld Pokemon, the kind that walks about) stood on the same tile as the player, then as the Pokemon following the player. The player walked over it from several sides and no battle started; the route finder could not "reach" it. A player would see a wild Pokemon that cannot be fought. Seen once. Suspected: not reproduced (the report kept only the last in-game save, not the moment, and spawns are random).

Seen in the game's object list, three looks in a row (`talk.py grass-average-1-r2x54`, the `catch VENUSAUR` call and after): wild Venusaur at (35,18) while the player stood at (35,18), then follower at (35,18).


## Proposed change
Find how a wild Pokemon can end up on the player's tile without a collision: an elevation that does not match (Victory Road has two levels), or a spawn or step onto the player's or follower's tile (`TryTriggerOverworldWildEncounter` only runs on a collision, `app/src/wild_encounter_ow.c:640`). Then start the encounter or remove the object. Related: `BUG-006` (the same system, another fault).


## Log
Not a fault of the game. Victory Road B2F has a bridge: tiles x 33-35, y 18-19 are level 15, the north-south path there
is level 3 and the east-west one level 4. A wild Pokemon on the bridge and a player passing under it share x,y; their
levels differ (`AreElevationsCompatible`), so the collision in `GetObjectObjectCollidesWith` is never found and
`TryTriggerOverworldWildEncounter` is not reached: the vanilla rule for bridges, the same as for trainers. Shown on a
lab copy from the report's `bug-20.sav`: player (35,19) at level 3, a wild Sableye on (35,19) at level 4, drawn over
the deck; a wild one at level 3 next to the player started its battle. The report's "catch: going round in a loop" and
"steps: something blocks" came back the same way. The game's code is unchanged.

The fault was in the players' tools: `look` gave no level and `go`/`catch` walked under the bridge and reported a loop.
Changed `agents/mcp/play/` (`same_level`; `beside`/`route`/`walk_xy` take the target's level; `look` says "on another
level than you"), with an assertion in `check_planner` (`tests/play/check_play.py`): before, the route was empty and
said it had arrived; after, it goes round. From the same snapshot `catch` now reaches the Sableye and starts the battle.

Not tried, as the report needs none of them: ledge jumps, bike, surfing, scripts, repel. From reading only: a ledge jump
does not look at its landing tile (`CheckForObjectEventCollision`), so a jump might land on a wild Pokemon; not shown.
