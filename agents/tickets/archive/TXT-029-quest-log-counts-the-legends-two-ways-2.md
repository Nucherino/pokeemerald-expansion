---
id: TXT-029
team: text
owner_team: player-experience
title: Quest log counts the legends two ways (2 of 3, and 2 of 6)
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator, round 4
evidence: app/src/monotype/mentor.c:668 and :839; fighting-average-0-r4f
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 60000
---

## What
Next Step says "Legends faced: 2 of 3" and the LEGENDS page says "Legends faced: 2 of 6. Any three will do." Both are true (three of the six are needed), but side by side it reads like a mistake.

## Proposed change
One count in both places: faced N of the 3 needed, and the LEGENDS page says that six wait and any three will do without a second "of" count. Lines fit their boxes.

## Log
- Dec 27: the owner said yes ("Build J and K, draw M for me").
- Dec 27: built. LEGENDS counts `N of 3` as Next Step does, then says there are six and any three will do; from 3 on, `N. That is enough.`
- Checks: pictures at 0, 2 and 3 faced; story check qpr NORMAL and FIRE 2/2 clean; Monotype tests 120/120 (none pins the string).
