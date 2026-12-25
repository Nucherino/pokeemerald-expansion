---
id: TLS-011
team: tools
title: catch throws every Ball without a stop
status: building
needs_owner: no
size: small
seen: 3
found_by: players, night 1 (18 fresh games)
evidence: agents/mcp/play/wild.py:87-118 (stops only at 15 throws); notes of fighting (10 Balls), flying (4), rock (7 and 15)
tokens: 0
---

## What
One `catch` call keeps throwing until the Pokémon is caught, faints or flees, up to 15 Balls, the best first. Players lost their whole stock, Great and Ultra Balls included, on one wild Pokémon and could not decide to stop.

## Proposed change
Give `catch` a ball budget (default about 5, a `balls` argument for more). When it is used up, return with the battle still on, saying how many of each Ball are left. A step in tests/play/check_play.py. Separately unverified: fighting reported `catch BRELOOM` ending as 'won, 0 Balls thrown' after a wild Conkeldurr fight, rock 'lost, 0 Balls thrown'; try to reproduce both while there (wild.py:74-85, the 'wrong Pokémon' branch).

## Log

- Night 1 bugs round: filed from the players' notes. Code read, not reproduced.
