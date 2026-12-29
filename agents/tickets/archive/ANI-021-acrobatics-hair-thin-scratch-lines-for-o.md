---
id: ANI-021
team: animation
owner_team: art
title: Acrobatics: hair-thin scratch lines for over a second
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 20
found_by: animation-lead
evidence: moves_all54.md: Acrobatics 11 in 3 games; moves_r2x54.md: 105 in 11; sheet: uv run tests/play/anim_sheet.py "Acrobatics"
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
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
- Proposal on branch `t/ANI-011`, **not to be merged without the owner's yes**. The user spins on the spot and is
  gone; a tumbling crescent of air loops into the foe three times, leaving a curl of puffs, each with a splat and a
  knock; a great one drops from above (white flash, flattened, feathers, dust); the user spins back in.
- Frames: 359 before, 263 now; foe side 391 before, 297 now.
- Weak: the user itself does not somersault (a back sprite turned over shows its cut edge): the spin and the looping
  crescent stand for the flips. The crescent is the shape Air Slash uses, told apart by the looping path.
- Not script only: sprites and tasks are in `app/src/monotype/battle_anim.c` (block "Contact and slash moves"),
  the game's own pictures, recoloured and scaled in code; no new art or sounds. Looked at: sheets before and after,
  both sides, Dragonite and Ampharos only. Not looked at: doubles by eye (only the leak tests), contests, other
  backgrounds, other back sprites. Not heard. Pictures in the session's `r2/aniA/`; side by side `ani-acrobatics.gif`.
- Checks for the batch: "Move Animations" tests narrowed to the six moves and switched on, 11/11 (narrowing
  reverted); smoke 55/55; docs check 0 missing; full `make check -j4` exit 0, 5747 passed of 6185, none failed.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Acrobatics). It comes from its proposal branch into dev.
