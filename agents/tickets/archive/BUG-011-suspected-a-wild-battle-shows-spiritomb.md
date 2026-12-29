---
id: BUG-011
team: bugs
owner_team: engineering
title: Suspected: a wild battle shows Spiritomb's picture and box while its text and data are Rotom
status: rejected
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: bugs-lead
evidence: ghost-average-1-r3x54, Route 121, 8:02 (its bugs.md and session talk); not reproduced; no picture of the battle kept
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 236252
---

## What
One player on Route 121 (6 Badges) saw a wild battle whose picture and name box were Spiritomb's, while the battle text and the party-screen data said ROTOM Lv42 (Electric/Ghost); it then printed "The wild Rotom fainted!". It is not known whether the game drew the wrong Pokémon or the players' tool mixed up two encounters in a row (its own replies named both, both Lv42). Not reproduced.


## Proposed change
First establish whether it happens: on Route 121 walk into visible wild Pokémon in quick succession (Rotom and Spiritomb are both in the Ghost list, app/src/monotype/data/wild_lists.h) and take a picture at each battle start. If the picture and the data ever differ, fix that; if not, close as a tool fault.


## Log
- bugs lead, r3x54: read the session's replies (catch SPIRITOMB found none; catch ROTOM answered "Ran against a wild SPIRITOMB" and then "ROTOM Lv42 ... the battle is still on"). The report's own picture is of the field, after the battle.
- Dec 26, orchestrator: dropped as not a game fault. The round's album has both battles of that minute on Route 121 (index.csv of the Ghost sheets: a wild ROTOM at 7:59, a wild SPIRITOMB at 8:01), and the sprites lead looked at both pictures: each shows the right Pokémon. The player's report at 8:02 mixed the two; the tools' reply named the first battle's Pokémon in the second (passed to the tools team with TLS-062's dropped battle lines).
