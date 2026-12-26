---
id: ANI-017
team: animation
title: Psychic: a 90-power move where nothing strikes the target
status: approved
needs_owner: yes
size: normal
seen: 46
found_by: animation-lead
evidence: moves_all54.md: Psychic 119 in 13 games; moves_r2x54.md: 177 in 20; sheet: uv run tests/play/anim_sheet.py "Psychic"
tokens: 25135
---

## What
Frames are those of the sheet at normal speed, Dragonite attacking Ampharos; frame 0 is the move's announcement. 296 uses in both rounds. 291 frames; `gBattleAnimMove_Psychic`. A striped red and violet field (120 to 216); the only thing that happens to the target is a short blurred wobble (172 to 196). No burst, flash, splash or shake of the screen, and the field is the same one Psybeam and Extrasensory use.

## Proposed change
Pick one.
A. Crush: the target is squeezed hard twice, `invert_screen_color` at each, then a burst on it and a platform shake.
B. Lift and slam: the target rises, hangs, drops; screen shake and splash on landing.
C. Smallest: keep it, add a white-pink flash, a large hit splash and a 10-pixel shake after the wobble.

Show each alternative to the owner as a sheet and GIF next to today's (`uv run tests/play/anim_sheet.py MOVE`, both sides). Script only (`app/data/battle_anim_scripts.s`), no new art, sounds or C code; end every blend and background as it started. Nothing is changed in the game before the owner picks.

## Log
- Round 3 (r3x54): Psychic 96 uses in 13 games. `seen` is now the games of all three rounds together.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Psychic). It comes from its proposal branch into dev.
