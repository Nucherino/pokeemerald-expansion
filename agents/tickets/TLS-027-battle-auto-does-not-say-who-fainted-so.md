---
id: TLS-027
team: tools
title: `battle` auto does not say who fainted, so a won fight reads as a display bug
status: open
needs_owner: no
size: small
seen: 5
found_by: players, round all54 (first pass)
evidence: agents/mcp/play/battles.py auto_battle (returns 'Beat X (...) in N turns.'); psychic-average-2, electric-average-0, electric-average-1, rock-average-1, grass-average-0
tokens: 0
---

## What
After an automatic fight the reply is one line. Later `state` shows party members at 0 HP and players report a wrong HP readout or a party that was 'not healed'. The faints were real.

## Proposed change
Add the fainted party members to auto_battle's line ('... 25 turns. Fainted: Pikachu, Joltik.'), as `catch` already does (wild.py `fainted`).

## Log
- Read in the code; the faints themselves not replayed.
