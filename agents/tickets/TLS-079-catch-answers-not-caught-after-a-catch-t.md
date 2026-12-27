---
id: TLS-079
team: tools
title: `catch` answers 'NOT caught' after a catch that worked, when another battle follows at once
status: building
needs_owner: no
size: small
seen: 11
found_by: tools-lead
evidence: r4 (126 games), see What and below
tokens: 0
---

## What
The Ball catches the Pokemon, the next battle begins (a Trial or a trainer) before `catch` reads the result, and the reply says 'NOT caught, the battle is still on', often with 'A Ball can't reach it just now'. The same reply holds the line 'was transferred to ... PC' for that species. 11 replies in 11 games. The player believes it failed, and may throw at the new foe or hunt the species again.

## Proposed change
In `catch`, note the Pokemon it is after when the first battle starts; when a battle is on again with another foe or a trainer's flag, or the party or PC holds the new one, say caught and then report the new battle. Check: check_play with a catch followed by a battle.

## Log

- tools lead, round 4: filed. Evidence: `agents/mcp/play/wild.py`: `outcome = "" if on else ...` near the end of `catch`, and the loop over `g.advance()`. Examples: bug-average-2-r4f session-12 (PINSIR, then a LINOONE battle), fairy-average-2-r4s session-8 (NINETALES, then BALTOY; the player's own bug note at 5:20).
