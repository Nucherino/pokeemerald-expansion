---
id: ANI-018
team: animation
owner_team: art
title: Psybeam: thin yellow hoops and no hit at the end
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 35
found_by: animation-lead
evidence: moves_all54.md: Psybeam 85 in 13 games; moves_r2x54.md: 137 in 11; sheet: uv run tests/play/anim_sheet.py "Psybeam"
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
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
- Proposal on branch `t/ANI-013`, **not to be merged without the owner's yes**. An orb swells at the mouth, a solid
  beam shoots out with three colours racing along it and its width beating, holds on the foe (white flash, splat,
  rings, the foe pushed back), draws in after itself and ends in a burst.
- Frames, announcement to the end of the HP bar: 303 before, 221 now (foe side 339, 257).
- Weak: the beam's edges are saw-toothed (small pictures turned to the angle); it reads more as light than as
  "psychic"; the dark field is a flat blue-violet.
- Not script only: tasks and sprites are in `app/src/monotype/battle_anim.c` (block "Beam, pulse and mind moves"),
  the game's own pictures, recoloured and scaled in code; no new art or sounds. Looked at: sheets before and after,
  both sides, Dragonite and Ampharos only. Sprite cycles per line counted from OAM each frame, both sides: none over
  the GBA's 1210. Not looked at: doubles by eye (only the leak tests), contests, other backgrounds, other back
  sprites, real hardware. Not heard. Side by side (player's side): the session's `r2/report/site/img/ani-psybeam.gif`.
- Checks for the batch of seven: "Move Animations" tests narrowed to the seven moves and switched on, 11/11
  (narrowing reverted); full `make check -j4` exit 0, 5747 passed of 6185, none failed; smoke 55/55; docs check 0
  missing paths.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Psybeam). It comes from its proposal branch into dev.
