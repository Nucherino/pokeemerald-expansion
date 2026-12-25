---
id: TLS-009
team: tools
title: go: a blocked road does not say who or what is in the way
status: building
needs_owner: no
size: normal
seen: 9
found_by: players, night 1 (18 fresh games)
evidence: agents/mcp/play/travel.py:193-204 (the loop message); notes of normal, psychic, ghost, fairy, flying, rock
tokens: 0
---

## What
`go` answers "Something blocks the way to X: going round in a loop" (or walks the player to another route first) without naming the blocker. Seen for Mauville's Gym while Wally stands at its door (ghost, psychic, normal: one game was walked to Route 111 and 118 and into wild battles), and for roads from Mauville to Petalburg (fairy, flying, rock). travel.py:283-295 already special-cases Wally, but only when `go` starts in MauvilleCity with the Gym as the next map; the ghost, psychic and normal reports came after that case was added or from other spots (not verified which).

## Proposed change
When the walk stops in a loop or blocked, name the person or object standing on the next tile of the plan (from g.objects()) and its position. Extend the Wally case to a trip that starts outside Mauville City. A step in tests/play/check_play.py. Reproduce first from a game saved at Badge 2.

## Log

- Night 1 bugs round: filed from the players' notes. Code read, not reproduced.
