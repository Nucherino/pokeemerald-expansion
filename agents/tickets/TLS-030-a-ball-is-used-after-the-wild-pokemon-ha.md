---
id: TLS-030
team: tools
title: A Ball is used after the wild Pokemon has fainted ('Aaa used the Ultra Ball')
status: open
needs_owner: no
size: normal
seen: 4
found_by: players, round all54 (first pass)
evidence: poison-average-1, rock-average-2, ground-average-2, dark-average-2 reports; agents/mcp/play/wild.py, battles.py
tokens: 0
---

## What
Players report that a wild Pokemon fainted (their own attack) and then the line 'Aaa used the Ultra Ball' (or Great/Premier) appeared, with that Ball gone from the bag. 'Aaa' is the player's name. The game's victory-catch feature is off (B_FLAG_VICTORY_CATCH_* are 0, include/config/battle.h:383), so this is either the tool choosing a Ball at the wrong moment or an old line read again.

## Proposed change
Reproduce first: from a save, `battle` 'ball X' then 'fight N' with repeat=3 on a wild Pokemon, then `catch` with a KO, counting the bag before and after. If the bag count is right, make the old line not be repeated.

## Log
- Cause not found. Not reproduced.
