---
id: ANI-031
team: animation
owner_team: art
title: Aura from Badge 6: Dark, Rock and Bug show only a few specks beside Fire or Flying
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 1
found_by: animation-lead
evidence: "round 4 album: dark/front-11.png #3 and #4, rock/front-11.png #13 and #15 (player's side, Ever Grande, Badge 8)"
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 415723
---

## What
From Badge 6 the player's aura should look like the peak. Fire, Ghost, Fighting, Ice and Flying read well in battle pictures. Dark (a few small purple dots), Rock (a few pebbles) and Bug (small butterflies) read as specks, mostly lost beside the Pokemon. No fault: they are drawn as designed, on the right side, and cover nothing. No player reported it (players mostly read the game as text); this is from looking at the pictures. The owner saw these three on the sheets for UI-027 and accepted them, so it is a taste question to ask again only now that they can be seen in play.

## Proposed change
For Dark, Rock and Bug only: larger and more pieces (`sBits` and `DrawBit` in `app/src/monotype/aura.c`, pictures from `app/dev_scripts/monotype_aura_gfx.py`), or a second pass of the same pieces lower on the outline. Changes: how those three types' Pokemon look from Badge 6; nothing else. Size: small (under an hour for a coder, plus a before and after picture for the owner). Payoff: modest, 3 of 18 types.

## Log
- Round 4 (animation and sprite pass): filed from the album pictures. Not filmed; Bug was already noted as weakest in UI-027.
- Dec 28: drawn for the owner, never shown before. Three looks each (A bigger and more, B a second row, C a new idea: smoke bank, standing crags, powder band) on branch `claude/ANI-031` (`AURA_DARK_LOOK`, `AURA_ROCK_LOOK`, `AURA_BUG_LOOK` in `aura.c`: 0 now, 1 A, 2 B, 3 C). The coder's own pick: Dark C, Rock A, Bug C. Its checks: build, unit tests 5,813 passed, smoke 55 of 55, no frames lost at the action menu. Also on the branch: `PutPicture` draws a row at a time (larger pictures lost frames); not pictured for the other types. Not checked: dark backgrounds, send-out and move animations. Waits for the owner's pick.
- Dec 28, the owner's pick: Dark C (the smoke bank), Rock B (a second row), Bug as it is now.
- Dec 28, later: the owner asked for the smoke bank smaller, nearer to Fire's flames. Being drawn on `claude/ANI-032`.
