---
id: TLS-009
team: tools
owner_team: engineering
title: go: a blocked road does not say who or what is in the way
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 9
found_by: players, night 1 (18 fresh games)
evidence: agents/mcp/play/travel.py:193-204 (the loop message); notes of normal, psychic, ghost, fairy, flying, rock
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 299115
---

## What
`go` answers "Something blocks the way to X: going round in a loop" (or walks the player to another route first) without naming the blocker. Seen for Mauville's Gym while Wally stands at its door (ghost, psychic, normal: one game was walked to Route 111 and 118 and into wild battles), and for roads from Mauville to Petalburg (fairy, flying, rock). travel.py:283-295 already special-cases Wally, but only when `go` starts in MauvilleCity with the Gym as the next map; the ghost, psychic and normal reports came after that case was added or from other spots (not verified which).

## Proposed change
When the walk stops in a loop or blocked, name the person or object standing on the next tile of the plan (from g.objects()) and its position. Extend the Wally case to a trip that starts outside Mauville City. A step in tests/play/check_play.py. Reproduce first from a game saved at Badge 2.

## Log

- Night 1 bugs round: filed from the players' notes. Code read, not reproduced.
- Built. Reproduced from the players' games: Wally (Gym from Route 111), the grunts before the cable car (Route 112 and
  Fiery Path), a new one (a storm cave's way out used as a short cut through Route 118's cliff: the Petalburg loops),
  Lilycove's Wailmer and Fortree's unseen Kecleon. `go` now shuts those roads until the story opens them, names who
  stands in the way, and talks to Wally whatever the Gym trip was called. Jagged Pass moved into the same table.
  Checks: check_play.py all ok (new check_blocked, on saves/wally.sav; its emulator steps fail on the old code),
  check_server.py ok, docs_check.py 0 missing.
  Not done: loops in MagmaHideout_4F and on Route 119 and at the Weather Institute, and "No way" to Norman before
  4 Badges, not looked into. A loop's named reply is tested through blocked_by only, not through a looping walk.
