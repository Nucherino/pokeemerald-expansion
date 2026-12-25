---
id: TLS-006
team: tools
title: anim_sheet.py --side foe leaves the foe targeting itself
status: building
needs_owner: no
size: small
seen: 1
found_by: the coder of ANI-004
evidence: tests/play/anim_sheet.py
tokens: 0
---

## What
With --side foe the foe's move is drawn as hitting the foe itself, so the hit lands on the user of the move and the sheet does not show what a player sees.

## Proposed change
Set the target to the player's Pokémon when the foe uses the move (a wrapper that does so was used for ANI-004's foe-side pictures).

## Log
