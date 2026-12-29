---
id: TLS-021
team: tools
owner_team: engineering
title: state says 'Next: Next:' at the League and keeps 'ELITE FOUR 0 of 4' after the credits
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 5
found_by: players, night 1 (18 fresh games), second half
evidence: agents/mcp/play/looking.py:35 with story.py:204; notes of bug, ice, electric, steel
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 122906
---

## What
In the League's rooms and Hall of Fame the quest line of `state` reads 'Next: Next: SIDNEY ...'. After the Champion it still sends the player to Sidney with 0 of 4 beaten, so players could not tell that the game was finished.

## Proposed change
Drop the second 'Next:'; once FLAG_SYS_GAME_CLEAR is set, say the Champion is beaten, as the game's quest log does.

## Log

- Night 1 bugs round: the doubled word read in the code; the after-credits screen not reproduced.
- Reproduced by playing the League: the Hall of Fame's script clears the Elite Four's flags, so during the credits the
  quest line read "0 of 4, SIDNEY next". The doubled "Next:" came from the line carrying its own.
- Fixed: one "Next:"; the Hall of Fame and the lobby after the Champion say the Champion is beaten; in the League's rooms
  on a later round it says so and then whom is next, with the count of that round.
- Checks: as in TLS-016 (check_rematch covers this too).
