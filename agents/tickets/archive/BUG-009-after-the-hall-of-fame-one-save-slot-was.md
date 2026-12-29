---
id: BUG-009
team: bugs
owner_team: engineering
title: After the Hall of Fame one save slot was damaged: 'The save file is corrupted'
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: hard
seen: 1
found_by: players, round all54 (first pass)
evidence: fighting-average-0 (branch claude/all54-fighting): game.sav and states/bug-11.sav, flash sector 4 has sector 20's footer (id 5, counter 71) over old data; 1 of 4 finished games
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 196468
---

## What
After the credits the title screen said 'The save file is corrupted. The previous save file will be loaded.' The newest save (8 Badges, Littleroot bedroom, where a Champion wakes) is valid and loaded; no progress was lost, though the player thought so. The older slot is broken: physical sector 4 (slot 0) carries the footer meant for sector 20 (same place in flash bank 1), so it looks as if the flash bank changed during the Hall of Fame save. The other three finished games' saves are clean. Real hardware could be affected too; unknown.

## Proposed change
Reproduce: run the story check's credits step (tests/play/story_check.py, scene b) several times and check all 28 save sectors' checksums in the .sav afterwards; add that check to the step. Then look at what can switch the flash bank during TrySavingData(SAVE_HALL_OF_FAME) (src/hall_of_fame.c:525, src/agb_flash*.c SwitchFlashBank), and whether mGBA or the players' tool (autostate) can cause it.

## Log
- Sector checksums computed from the branch's files; not reproduced.
- Built. How often: 1 of the 23 all54 games that reached the Hall of Fame by now (all 218 save files on the round's branches checked, 54 games and their bug reports; only this game's two are damaged).
- Cause: the players' tool with mGBA, not the game. The harness's snapshot every 1800 frames can fall inside the Hall of Fame save (286 frames). `loadstate` used mGBA's default flags, which work on a copy of the save file and reset the flash bank to 0 after the state had set it, so the rest of a sector of 16 to 27 went to the sector 16 lower; the game's own verify then wrote the right one again, so nothing was reported. Reproduced: a snapshot on each of the 286 frames, 95 of them damaged a sector when loaded; 0 of 286 with the fix, and none without a snapshot. In fighting-average-0 the first 2267 bytes of sector 4 are old and the rest equals sector 20: one switch in the middle of a sector. Its session 27 ended on the Hall of Fame screen and session 28 resumed from a snapshot; the snapshot itself was not kept, so that last link is inferred.
- Fixed in agents/mcp/harness.lua: `loadstate` puts the save file back in place (SAVESTATE.ALL), which keeps the bank. The game's code is untouched.
- Checks: tests/play/check_save.py (new: names a save's damaged sectors); check_harness.py loads a snapshot taken inside a save (fails without the fix, passes with it); story_check.py's credits step checks the Hall of Fame's save.
- Ran: check_harness ok; story_check FIRE, WALLACE only, 1/1 clean; smoke 55/55; check_server passed; check_play passed (one run in between stopped when the shared display :0 went away; the next was clean). No `make check`: nothing in app/ changed.
