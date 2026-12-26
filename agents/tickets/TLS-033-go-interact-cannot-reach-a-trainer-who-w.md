---
id: TLS-033
team: tools
title: `go`/`interact` cannot reach a trainer who walks a route (Magma Hideout)
status: open
needs_owner: no
size: normal
seen: 1
found_by: players, round all54 (first pass)
evidence: grass-average-2 report; MagmaHideout_2F_1R/map.json Grunt5 (MOVEMENT_TYPE_WALK_SEQUENCE_DOWN_RIGHT_UP_LEFT, sight 3)
tokens: 0
---

## What
The player tried about 15 turns to fight a grunt who walks a loop: it had moved on every time, and `interact` did nothing. The game is as the base has it; the tool cannot meet a moving trainer.

## Proposed change
`go` to a walking trainer should wait in their path until they see or reach you (interact's catch-up logic in talking.py may be reused). Check: check_play.py step on that grunt.

## Log
- From the report and the map; not run.
