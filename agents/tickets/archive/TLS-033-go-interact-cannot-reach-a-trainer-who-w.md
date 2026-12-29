---
id: TLS-033
team: tools
owner_team: engineering
title: `go`/`interact` cannot reach a trainer who walks a route (Magma Hideout)
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: players, round all54 (first pass)
evidence: grass-average-2 report; MagmaHideout_2F_1R/map.json Grunt5 (MOVEMENT_TYPE_WALK_SEQUENCE_DOWN_RIGHT_UP_LEFT, sight 3)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
The player tried about 15 turns to fight a grunt who walks a loop: it had moved on every time, and `interact` did nothing. The game is as the base has it; the tool cannot meet a moving trainer.

## Proposed change
`go` to a walking trainer should wait in their path until they see or reach you (interact's catch-up logic in talking.py may be reused). Check: check_play.py step on that grunt.

## Log
- From the report and the map; not run.
- Cause: `go` walked to where the grunt had stood and said "beside them, facing them" wherever they were by then.
- Fix: for an unbeaten trainer who walks a route, `go` waits where they stood (up to 150 turns of 8 frames) until they see you, or talks to them when they come alongside; for anyone who has wandered more than 2 tiles off it no longer claims to be beside them. Step in check_play.py on MagmaHideout_2F_1R Grunt5; also met: MARIA (Route 117) and DUSTY (Route 111). Those two were already met before the fix.
- Trainers behind counters: the reports name none and `beside()` already reaches over a counter; nothing changed.
