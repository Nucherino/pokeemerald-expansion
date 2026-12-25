---
id: TLS-019
team: tools
title: catch says 'No Balls left' when the bag holds Master Balls
status: building
needs_owner: no
size: small
seen: 2
found_by: players, night 1 (18 fresh games), second half
evidence: agents/mcp/play/wild.py:86 and 111; notes of fire (9:27) and rock (11:55, 11:08)
tokens: 0
---

## What
`catch` leaves Master Balls out on purpose ('only when asked for by name'), but it has no argument to ask with. With only Master Balls left it says 'No Balls left: a Mart sells them'. A rock player wanted the Master Ball first against a legend and lost an Ultra Ball instead.

## Proposed change
Give `catch` a `ball` argument, and when only Master Balls are left say so and name `battle(action="ball MASTER_BALL")`.

## Log

- Night 1 bugs round: read in the code.
