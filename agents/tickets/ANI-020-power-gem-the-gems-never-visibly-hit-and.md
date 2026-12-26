---
id: ANI-020
team: animation
title: Power Gem: the gems never visibly hit, and the target does not react
status: approved
needs_owner: yes
size: normal
seen: 21
found_by: animation-lead
evidence: moves_all54.md: Power Gem 65 in 6 games; moves_r2x54.md: 72 in 7; sheet: uv run tests/play/anim_sheet.py "Power Gem"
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
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Power Gem). It comes from its proposal branch into dev.
