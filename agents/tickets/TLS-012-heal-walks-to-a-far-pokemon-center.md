---
id: TLS-012
team: tools
title: heal walks to a far Pokemon Center
status: building
needs_owner: no
size: normal
seen: 2
found_by: players, night 1 (18 fresh games)
evidence: agents/mcp/play/services.py:116 (heal); notes of grass and ghost (from Meteor Falls to Rustboro, Fallarbor nearer)
tokens: 0
---

## What
`heal` from Meteor Falls 1F took the party to Rustboro City, far south-west, although Fallarbor's Center is nearer. The game then returns a lost battle to Rustboro too, because that is where the party last healed (ghost: after losing to Tabitha on Mt. Chimney), so the player walks the long way back twice.

## Proposed change
Check how `go("Pokemon Center")` picks the nearest one (travel.py find and the plan): choose by walking distance, and name the town in heal's reply. Falling back to the visited Centers (services.py, newest first) may be what chose Rustboro; not verified.

## Log

- Night 1 bugs round: filed from the players' notes. Not reproduced; whether Fallarbor was walkable from that spot is not checked.
