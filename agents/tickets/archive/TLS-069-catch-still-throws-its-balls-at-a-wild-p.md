---
id: TLS-069
team: tools
owner_team: engineering
title: `catch` still throws its Balls at a wild Pokémon over half HP after a weakening hit failed (TLS-057 left over)
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 38
found_by: tools-lead
evidence: r3x54 after the fix arrived: 80 `catch` replies ending 'Not weakened' with Balls thrown, 156 Balls, 38 games; wild.py catch: the stop needs `not swings`
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 20000
---

## What
TLS-057 holds where no hit was tried (207 replies in 42 games stopped with no Ball). After one or more weakening hits that leave the foe over half HP (or the lead under half), all Balls are still thrown and the reason comes afterwards.


## Proposed change
Stop with the reason before the first Ball there too, unless weaken=false. Test: check_weaken.


## Log

- tools lead, r3x54: counted over the games' session replies; nothing run in the game.
- coder, Dec 27: no Ball while the wild Pokémon is over half HP, also after weakening hits that left it there; the
  reply says why, and `catch(weaken=false)` throws as before. Checks: check_weaken.
- coder, Dec 27: on branch t/TLS-tools: check_play.py whole, twice in a row, both exit 0; check_server.py, check_harness.py, smoke.py (55/55) and docs_check.py passed.
