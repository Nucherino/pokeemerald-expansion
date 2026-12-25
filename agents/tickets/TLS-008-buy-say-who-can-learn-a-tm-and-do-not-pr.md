---
id: TLS-008
team: tools
title: buy: say who can learn a TM, and do not promise Poké Balls that the Mart does not sell yet
status: building
needs_owner: no
size: normal
seen: 1
found_by: players (normal, psychic, bug, ghost, rock, steel; night1)
evidence: bugs.md of normal-, psychic-, bug-, ghost-, rock- and steel-average-0-night1 (branches claude/night1-m1, m3, m4, m5)
tokens: 0
---

## What
Two players bought a TM in Oldale that nobody in their party could learn (Swift for a Munchlax, Psybeam for an Abra) and reported that the shop gives no sign of who can learn it. The game's TM shop does show it (party icons, lit for those that can learn), but the players' buy tool reports the shop as text and leaves it out. Four players reported that Oldale's Mart sells no Poké Balls although the tool's hints said a Mart sells them: the Mart sells them only after the Pokédex.

## Proposed change
The buy tool's list of a TM shop says for each TM which party members can learn it (and that none can), as the screen does; buying a TM nobody can learn asks for a clear second call or warns in its reply. The hint about Poké Balls (agents/mcp/play/story.py or where it lives) says that Oldale's Mart has them only after the Pokédex. Steps in tests/play/check_play.py.

## Log
