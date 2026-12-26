---
id: ANI-016
team: animation
title: Moonblast: the screen is blank pale blue for 40 frames over the hit
status: open
needs_owner: no
size: normal
seen: 10
found_by: animation lead
evidence: moves_all54.md: 65 uses in 10 games; sheet frames 236-272; sheet: uv run tests/play/anim_sheet.py Moonblast
tokens: 0
---

## What
Frames are those of the sheet at normal speed, Dragonite attacking Ampharos; frame 0 is the move's announcement. 349 frames; `gBattleAnimMove_Moonblast`. From 236 to 272 the whole field, both Pokémon included, is one flat pale blue; it starts to fade out around 224 and is back at about 288. The target's 10-frame shake happens as `AnimTask_MoonlightEndFade` begins, so no hit on the target is seen: a small white ball reaches it (212) and the screen empties. 95 power.

## Proposed change
Fault: replace `AnimTask_MoonlightEndFade` with a short flash (white-pink palette blend, under 10 frames, backgrounds and battlers back afterwards) and shake the target after it. A bigger burst or new finish beyond that is the owner's choice.

Show each alternative to the owner as a sheet and GIF next to today's (`uv run tests/play/anim_sheet.py MOVE`, both sides). Script only (`app/data/battle_anim_scripts.s`), no new art, sounds or C code; end every blend and background as it started. Nothing is changed in the game before the owner picks.

## Log
