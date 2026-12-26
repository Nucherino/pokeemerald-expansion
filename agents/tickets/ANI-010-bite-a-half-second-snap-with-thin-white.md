---
id: ANI-010
team: animation
title: Bite: a half-second snap with thin white teeth
status: approved
needs_owner: yes
size: normal
seen: 66
found_by: animation lead
evidence: moves_all54.md: 155 uses in 23 games; sheet: uv run tests/play/anim_sheet.py Bite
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
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Bite). It comes from its proposal branch into dev.
