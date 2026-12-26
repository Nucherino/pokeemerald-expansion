---
id: ANI-022
team: animation
title: Mud Shot: pale see-through dots that barely show
status: dropped
needs_owner: yes
size: normal
seen: 33
found_by: animation-lead
evidence: moves_all54.md: Mud Shot 68 in 12 games; moves_r2x54.md: 50 in 12; sheet: uv run tests/play/anim_sheet.py "Mud Shot"
tokens: 25135
---

## What
Frames are those of the sheet at normal speed, Dragonite attacking Ampharos; frame 0 is the move's announcement. 118 uses in both rounds. 293 frames; `gBattleAnimMove_MudShot`. A stream of small pale, half-transparent beige circles (116 to 224) on a light background. They read as bubbles, not mud; the target only trembles, and nothing sticks or splashes when they land.

## Proposed change
Pick one.
A. Opaque, darker mud (drop the `setalpha`), with a mud splash on the target and a shake at the end.
B. Fewer, bigger clods in three bursts, a brown flash and a splash for each.

Show each alternative to the owner as a sheet and GIF next to today's (`uv run tests/play/anim_sheet.py MOVE`, both sides). Script only (`app/data/battle_anim_scripts.s`), no new art, sounds or C code; end every blend and background as it started. Nothing is changed in the game before the owner picks.

## Log
- Round 3 (r3x54): Mud Shot 64 uses in 9 games. `seen` is now the games of all three rounds together.
- Dec 26, the owner's picks from the three-round report: Mud Shot keeps its current animation. Dropped; the proposal is not taken from its branch.
