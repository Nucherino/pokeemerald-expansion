---
id: TLS-082
team: tools
owner_team: engineering
title: The simulator prints 8 moves and two items as numbers: its name maps miss constants given by another's name
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: coder, Dec 27 (TLS-075)
evidence: agents/sim/sim.py and boss_teams.py read names without aliases, as the players' tools did before TLS-075
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 38607
---

## What


## Proposed change


## Log
- coder, Dec 28: `sim.py` and `boss_teams.py` import `play.common`'s counted `MOVE_NAMES`/`ITEM_NAMES` (no emulator, 0.2 s). The 8 moves: SKETCH, FAKE_OUT, ROOST, HONE_CLAWS, FLYING_PRESS, SHORE_UP, DYNAMAX_CANNON, TERA_BLAST; items ORANGE_MAIL, CHERI_BERRY. `check_sets.py` now fails on an unnamed move or item (with the old reading: FAKE_OUT, HONE_CLAWS, ROOST, on Sidney, Glacia, Brawly, Norman, Winona, Tate and Liza, Juan, Wallace). Only the printed names were wrong: the ROM fights the battles, and no script turns these names back into numbers or reads the `team` column.
  Checks at the branch's head, all passed: check_play whole, check_server, check_harness, smoke (55/55), check_sets, docs_check.
