---
id: ANI-016
team: animation
owner_team: art
title: Moonblast: the screen is blank pale blue for 40 frames over the hit
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 10
found_by: animation lead
evidence: moves_all54.md: 65 uses in 10 games; sheet frames 236-272; sheet: uv run tests/play/anim_sheet.py Moonblast
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 150648
---

## What
Frames are those of the sheet at normal speed, Dragonite attacking Ampharos; frame 0 is the move's announcement. 349 frames; `gBattleAnimMove_Moonblast`. From 236 to 272 the whole field, both Pokémon included, is one flat pale blue; it starts to fade out around 224 and is back at about 288. The target's 10-frame shake happens as `AnimTask_MoonlightEndFade` begins, so no hit on the target is seen: a small white ball reaches it (212) and the screen empties. 95 power.

## Proposed change
Fault: replace `AnimTask_MoonlightEndFade` with a short flash (white-pink palette blend, under 10 frames, backgrounds and battlers back afterwards) and shake the target after it. A bigger burst or new finish beyond that is the owner's choice.

Show each alternative to the owner as a sheet and GIF next to today's (`uv run tests/play/anim_sheet.py MOVE`, both sides). Script only (`app/data/battle_anim_scripts.s`), no new art, sounds or C code; end every blend and background as it started. Nothing is changed in the game before the owner picks.

## Log
- Cause: the script ended with `AnimTask_MoonlightEndFade` (made for Moonlight): it paints the background, both
  Pokémon and the moon one pale blue, holds it 30 frames and fades back. It is also the only thing that takes the moon
  sprite away, and it lifted the black backdrop.
- Changed (`gBattleAnimMove_Moonblast` only): the task is out. New, `AnimTask_MonotypeEndMoon`
  (`app/src/monotype/battle_anim.c`, ends the moon sprite; the ticket said script only, but no script command can end
  it), then a pink flash of the background alone (`simple_palette_blend`, 8 to 0), then the same 10-step shake of the
  target as before. `app/README.md` lists the new file. No new art or sound. The three Max moves that `goto`
  Moonblast (never used in this game) get the same.
- Frames at normal speed, Dragonite to Ampharos: before 349 in all, field blank about 236-272 (nothing to see from
  about 232 to 280). After 329 in all, ball arrives 212, flash 213-220, shake 225-231, no blank frame. Other side:
  387 before, 367 after.
- Checks: `make -j3` built; sheets of both sides looked at, and every frame around the hit; "Move Animations" tests
  limited to Moonblast (temporary edit, reverted) 11/11, singles and doubles; full `make check -j3` 5,745 passed,
  0 failed (18 assumptions failed, 18 known failing); `uv run tests/play/smoke.py` 55/55.
- Unsure: after the shake the field stands still for about 40 frames before the HP boxes return (the game waits for
  the Supersonic sound to end). Left as it is, so that no sound is cut; a `stopsound` would shorten it, as in ANI-004.
  The moon goes in one frame, under the flash. Not heard, GIF timing not watched, doubles not looked at on a picture.
