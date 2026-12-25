---
id: TLS-021
team: tools
title: state says 'Next: Next:' at the League and keeps 'ELITE FOUR 0 of 4' after the credits
status: building
needs_owner: no
size: small
seen: 5
found_by: players, night 1 (18 fresh games), second half
evidence: agents/mcp/play/looking.py:35 with story.py:204; notes of bug, ice, electric, steel
tokens: 0
---

## What
In the League's rooms and Hall of Fame the quest line of `state` reads 'Next: Next: SIDNEY ...'. After the Champion it still sends the player to Sidney with 0 of 4 beaten, so players could not tell that the game was finished.

## Proposed change
Drop the second 'Next:'; once FLAG_SYS_GAME_CLEAR is set, say the Champion is beaten, as the game's quest log does.

## Log

- Night 1 bugs round: the doubled word read in the code; the after-credits screen not reproduced.
