---
id: TLS-069
team: tools
title: `catch` still throws its Balls at a wild Pokémon over half HP after a weakening hit failed (TLS-057 left over)
status: approved
needs_owner: no
size: small
seen: 38
found_by: tools-lead
evidence: r3x54 after the fix arrived: 80 `catch` replies ending 'Not weakened' with Balls thrown, 156 Balls, 38 games; wild.py catch: the stop needs `not swings`
tokens: 0
---

## What
TLS-057 holds where no hit was tried (207 replies in 42 games stopped with no Ball). After one or more weakening hits that leave the foe over half HP (or the lead under half), all Balls are still thrown and the reason comes afterwards.


## Proposed change
Stop with the reason before the first Ball there too, unless weaken=false. Test: check_weaken.


## Log

- tools lead, r3x54: counted over the games' session replies; nothing run in the game.
