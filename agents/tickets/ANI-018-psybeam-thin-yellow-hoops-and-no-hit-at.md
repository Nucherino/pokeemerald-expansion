---
id: ANI-018
team: animation
title: Psybeam: thin yellow hoops and no hit at the end
status: approved
needs_owner: yes
size: normal
seen: 35
found_by: animation-lead
evidence: moves_all54.md: Psybeam 85 in 13 games; moves_r2x54.md: 137 in 11; sheet: uv run tests/play/anim_sheet.py "Psybeam"
tokens: 25135
---

## What
Frames are those of the sheet at normal speed, Dragonite attacking Ampharos; frame 0 is the move's announcement. 222 uses in both rounds. 303 frames; `gBattleAnimMove_Psybeam`. Thin yellow ovals drift to the target one or two at a time for over a second (140 to 212) on the same field as Psychic; the target turns pink (164 to 196). It reads as hoops, not a beam, and ends with no splash or shake. Close to the soft rings of ANI-013.

## Proposed change
Pick one.
A. A dense beam: rings twice as close and fast, ending in a burst and a 6-pixel shake.
B. Shorter (about 1 s less), with `invert_screen_color` for a few frames and a splash when the first ring lands.

Show each alternative to the owner as a sheet and GIF next to today's (`uv run tests/play/anim_sheet.py MOVE`, both sides). Script only (`app/data/battle_anim_scripts.s`), no new art, sounds or C code; end every blend and background as it started. Nothing is changed in the game before the owner picks.

## Log
- Round 3 (r3x54): Psybeam 114 uses in 11 games. `seen` is now the games of all three rounds together.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Psybeam). It comes from its proposal branch into dev.
