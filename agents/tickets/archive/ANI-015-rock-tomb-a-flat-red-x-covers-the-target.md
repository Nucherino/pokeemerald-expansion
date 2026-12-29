---
id: ANI-015
team: animation
owner_team: art
title: Rock Tomb: a flat red X covers the target for most of a second
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 69
found_by: animation lead
evidence: moves_all54.md: 103 uses in 22 games; sheet: uv run tests/play/anim_sheet.py "Rock Tomb"
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
Frames are those of the sheet at normal speed, Dragonite attacking Ampharos; frame 0 is the move's announcement. 323 frames, 5.4 s; `gBattleAnimMove_RockTomb`. Four rocks pile up round the target (132 to 200), then from 224 to 272 a large solid red X sits over it and hides both the rocks and the Pokémon. It is meant as 'trapped', but reads as an error or 'it failed', and the last thing seen is not an impact.

## Proposed change
Pick one.
A. The last rock is the hit: no X; a fifth, larger rock falls from above, splash, hard platform shake, dust, rocks crumble.
B. The tomb snaps shut: rocks close in from both sides at once, white flash, target squeezed (`AnimTask_ShakeMon2`), shorter by about 1 s.
C. Keep the X but small and brief (a third of the time) after a splash and a shake, so it is a note and not the finish.

Show each alternative to the owner as a sheet and GIF next to today's (`uv run tests/play/anim_sheet.py MOVE`, both sides). Script only (`app/data/battle_anim_scripts.s`), no new art, sounds or C code; end every blend and background as it started. Nothing is changed in the game before the owner picks.

## Log
- Round 3 (r3x54): Rock Tomb 145 uses in 25 games. `seen` is now the games of all three rounds together.
- Proposal on branch `t/ANI-009`, **not to be merged without the owner's yes**. One version, B: two walls of stone break
  out of the ground beside the target, shut on it (white flash, two hit splats, sideways jolt, the target squeezed),
  hold it, and crumble into gray rubble. No red X.
- Not script only: the walls are sprites in `app/src/monotype/battle_anim.c`. No new art: the game's stone pillar
  picture (no move used it), cut to 32x64 when loaded; whole, it did not fit in sprite memory in a double battle (the
  leak tests failed 8 of 11 until it was cut). Sounds are the ones the move already had, without the X's.
- Frames: 323 before, 253 now; foe side 359 before, 289 now.
- For the owner: while shut (about half a second) the walls hide nearly all of the target. On your own Pokémon the
  walls stand a little higher than its feet, which are behind the text box.
- Looked at: sheets before and after, both sides; one double battle from the player's side. Not looked at: contests, other battle backgrounds.
- Checks: `make -j2`; "Move Animations" tests narrowed to this move and switched on for the run, 11/11 (singles and
  doubles, both sides), then reverted; `uv run tests/play/smoke.py` 55/55. Full `make check -j2`: exit 0, 5746 passed of 6184, no failures
  (18 known failing, 18 assumptions failed, 393 to do).
- Pictures kept outside the repository: `rock_tomb-compare.png`, `rock_tomb-before|after[-foe].png|gif`,
  `rock_tomb-doubles-after.png|gif`.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Rock Tomb). It comes from its proposal branch into dev.
