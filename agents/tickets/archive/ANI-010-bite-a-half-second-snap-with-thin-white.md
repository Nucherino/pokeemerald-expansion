---
id: ANI-010
team: animation
owner_team: art
title: Bite: a half-second snap with thin white teeth
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 66
found_by: animation lead
evidence: moves_all54.md: 155 uses in 23 games; sheet: uv run tests/play/anim_sheet.py Bite
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
Frames are those of the sheet at normal speed, Dragonite attacking Ampharos; frame 0 is the move's announcement. Third most used move. 169 frames, of which the move itself is about 35 (88 to 120): a thin white pair of jaws closes once on the target, a faint splash, a 4-pixel wobble. No colour, no darkness, no shake of the screen, so it looks like a minor move beside Crunch (same teeth, on its own dark background). `gBattleAnimMove_Bite`, shared with no other move.

## Proposed change
Pick one. It should stay short, and smaller than Crunch.
A. Dark snap: quick dim of the background (black, about 8/16), the jaws, a white flash as they close, target knocked back.
B. Jaws with weight: the jaws start larger apart and slam (play `CreateBite` faster), `invert_screen_color` for 4 frames at the close, hit splash, 8-pixel shake of the target.
C. Lunge and bite: the user thrusts forward (`gHorizontalLungeSpriteTemplate`), jaws, splash, platforms shake.

Show each alternative to the owner as a sheet and GIF next to today's (`uv run tests/play/anim_sheet.py MOVE`, both sides). Script only (`app/data/battle_anim_scripts.s`), no new art, sounds or C code; end every blend and background as it started. Nothing is changed in the game before the owner picks.

## Log
- Round 3 (r3x54): Bite 174 uses in 24 games. `seen` is now the games of all three rounds together.
- Proposal on branch `t/ANI-009`, **not to be merged without the owner's yes**. One version, a mix of A and B: the
  field darkens, the jaws hang wide open, snap shut in a few frames, the target flashes white and is squeezed while the
  jaws hold on and shake, two hit splats, the platforms jolt; then they let go and the light returns. No colour
  inversion (tried: it washed the dark field out to lilac). Smaller than Crunch: one bite, no second pair of jaws.
- Not script only: the jaws and the squeeze are in `app/src/monotype/battle_anim.c` (the game's teeth picture, opaque).
  `CreateBite` is unchanged: other moves call it. The script uses `AnimTask_BlendBattleAnimPal`, because
  `simple_palette_blend` silently drops a fade that starts while the last one runs.
- Frames: 169 before, 167 now; foe side 205 before, 203 now. Same sound, started at the same moment (not heard).
- Looked at: sheets before and after, both sides. Not looked at: doubles by eye (only the leak tests), contests.
- Checks: `make -j2`; "Move Animations" tests narrowed to this move and switched on for the run, 11/11 (singles and
  doubles, both sides), then reverted; `uv run tests/play/smoke.py` 55/55. Full `make check -j2`: exit 0, 5746 passed of 6184, no failures
  (18 known failing, 18 assumptions failed, 393 to do).
- Pictures kept outside the repository: `bite-compare.png`, `bite-before|after[-foe].png|gif`, and `crunch-before.png|gif` to compare.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Bite). It comes from its proposal branch into dev.
