---
id: ANI-020
team: animation
owner_team: art
title: Power Gem: the gems never visibly hit, and the target does not react
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 21
found_by: animation-lead
evidence: moves_all54.md: Power Gem 65 in 6 games; moves_r2x54.md: 72 in 7; sheet: uv run tests/play/anim_sheet.py "Power Gem"
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 25135
---

## What
Frames are those of the sheet at normal speed, Dragonite attacking Ampharos; frame 0 is the move's announcement. 137 uses in both rounds. 349 frames; `gBattleAnimMove_PowerGem` (commented in the script as a copy of Hidden Power). A second of dim screen with nothing (148 to 184), tiny blue gems circle the user (188 to 236), then a few spread out round the target and leave the screen (248 to 260). No splash, shake or wobble on the target: an 80-power Rock move that looks like a charge-up.

## Proposed change
Pick one.
A. Gems form at the user, then fly into the target one after another with a splash each and a last flash and shake.
B. Keep the ring, cut the wait, and end with a burst on the target, screen shake and purple-white flash.

Show each alternative to the owner as a sheet and GIF next to today's (`uv run tests/play/anim_sheet.py MOVE`, both sides). Script only (`app/data/battle_anim_scripts.s`), no new art, sounds or C code; end every blend and background as it started. Nothing is changed in the game before the owner picks.

## Log
- Round 3 (r3x54): Power Gem 81 uses in 8 games. `seen` is now the games of all three rounds together.
- Proposal on branch `t/ANI-013`, **not to be merged without the owner's yes**. Five jewels (pink, aqua, gold) are
  set round the user one by one, each is shot into the foe (splat and knock each time), then white flash, jewels
  bursting out of it and jolting platforms.
- Frames, announcement to the end of the HP bar: 349 before, 245 now (foe side 387, 283).
- Weak: on the foe's side the jewels cover the user while they wait; they are blocky at twice their size; the last
  burst shows the same jewels again, not shards.
- Not script only: tasks and sprites are in `app/src/monotype/battle_anim.c` (block "Beam, pulse and mind moves"),
  the game's own pictures, recoloured and scaled in code; no new art or sounds. Looked at: sheets before and after,
  both sides, Dragonite and Ampharos only. Sprite cycles per line counted from OAM each frame, both sides: none over
  the GBA's 1210. Not looked at: doubles by eye (only the leak tests), contests, other backgrounds, other back
  sprites, real hardware. Not heard. Side by side (player's side): the session's `r2/report/site/img/ani-power_gem.gif`.
- Checks for the batch of seven: "Move Animations" tests narrowed to the seven moves and switched on, 11/11
  (narrowing reverted); full `make check -j4` exit 0, 5747 passed of 6185, none failed; smoke 55/55; docs check 0
  missing paths.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Power Gem). It comes from its proposal branch into dev.
