---
id: ANI-017
team: animation
owner_team: art
title: Psychic: a 90-power move where nothing strikes the target
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 46
found_by: animation-lead
evidence: moves_all54.md: Psychic 119 in 13 games; moves_r2x54.md: 177 in 20; sheet: uv run tests/play/anim_sheet.py "Psychic"
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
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
- Proposal on branch `t/ANI-013`, **not to be merged without the owner's yes**. The user sparkles, three rings close
  on the foe, which is seized, lifted and tinted violet, squeezed thin and then flat (a splat each), and thrown down
  in a white flash with rings flying out, three splats and jolting platforms. The striped background is gone.
- Frames, announcement to the end of the HP bar: 291 before, 245 now (foe side 327, 281).
- Weak: the rings are thin lines; your own back sprite cannot be lifted, so on the foe's side only the squeeze and
  the throw down show; the splats are the game's yellow ones.
- Not script only: tasks and sprites are in `app/src/monotype/battle_anim.c` (block "Beam, pulse and mind moves"),
  the game's own pictures, recoloured and scaled in code; no new art or sounds. Looked at: sheets before and after,
  both sides, Dragonite and Ampharos only. Sprite cycles per line counted from OAM each frame, both sides: none over
  the GBA's 1210. Not looked at: doubles by eye (only the leak tests), contests, other backgrounds, other back
  sprites, real hardware. Not heard. Side by side (player's side): the session's `r2/report/site/img/ani-psychic.gif`.
- Checks for the batch of seven: "Move Animations" tests narrowed to the seven moves and switched on, 11/11
  (narrowing reverted); full `make check -j4` exit 0, 5747 passed of 6185, none failed; smoke 55/55; docs check 0
  missing paths.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Psychic). It comes from its proposal branch into dev.
