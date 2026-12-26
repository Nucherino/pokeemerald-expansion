---
id: ANI-021
team: animation
title: Acrobatics: hair-thin scratch lines for over a second
status: approved
needs_owner: yes
size: normal
seen: 20
found_by: animation-lead
evidence: moves_all54.md: Acrobatics 11 in 3 games; moves_r2x54.md: 105 in 11; sheet: uv run tests/play/anim_sheet.py "Acrobatics"
tokens: 25135
---

## What
Frames are those of the sheet at normal speed, Dragonite attacking Ampharos; frame 0 is the move's announcement. 116 uses in both rounds. 359 frames, 6 s; `gBattleAnimMove_Acrobatics`. The user leaves as a flat dark blue oval (116 to 140, the sprite Fly uses), the sky comes in (144 to 180), thin white lines flicker on the target (184 to 264). The target never moves; no splash or shake. A move that often hits for 110 power looks like scratches.

## Proposed change
Pick one.
A. Three dives: the user's afterimage crosses the target from different sides, a splash and shake each, a bigger last one.
B. Keep the sky, shorten the fades, put hit splashes and target shake on the slashes.

Show each alternative to the owner as a sheet and GIF next to today's (`uv run tests/play/anim_sheet.py MOVE`, both sides). Script only (`app/data/battle_anim_scripts.s`), no new art, sounds or C code; end every blend and background as it started. Nothing is changed in the game before the owner picks.

## Log
- Round 3 (r3x54): Acrobatics 28 uses in 6 games. `seen` is now the games of all three rounds together.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Acrobatics). It comes from its proposal branch into dev.
