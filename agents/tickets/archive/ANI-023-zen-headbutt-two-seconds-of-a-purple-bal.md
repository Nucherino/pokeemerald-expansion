---
id: ANI-023
team: animation
owner_team: art
title: Zen Headbutt: two seconds of a purple ball sitting on the user
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 19
found_by: animation-lead
evidence: moves_all54.md: Zen Headbutt 49 in 6 games; moves_r2x54.md: 57 in 7; sheet: uv run tests/play/anim_sheet.py "Zen Headbutt"
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 25135
---

## What
Frames are those of the sheet at normal speed, Dragonite attacking Ampharos; frame 0 is the move's announcement. 106 uses in both rounds. 367 frames, 6.1 s; `gBattleAnimMove_ZenHeadbutt`. A half-hidden purple ball sits on the user and does nothing from about 144 to 256, then a small lunge and one small lilac star (284 to 292). The hit is a few frames of a long move and there is no screen shake.

## Proposed change
Pick one.
A. Cut the charge to under half a second; at the hit a purple flash, a large splash, the target knocked back and the platforms shaking.
B. The user streaks across with afterimages, `invert_screen_color` at contact, a burst.

Show each alternative to the owner as a sheet and GIF next to today's (`uv run tests/play/anim_sheet.py MOVE`, both sides). Script only (`app/data/battle_anim_scripts.s`), no new art, sounds or C code; end every blend and background as it started. Nothing is changed in the game before the owner picks.

## Log
- Round 3 (r3x54): Zen Headbutt 62 uses in 6 games. `seen` is now the games of all three rounds together.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Zen Headbutt). It comes from its proposal branch into dev.
