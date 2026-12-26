---
id: BUG-009
team: bugs
title: After the Hall of Fame one save slot was damaged: 'The save file is corrupted'
status: open
needs_owner: no
size: hard
seen: 1
found_by: players, round all54 (first pass)
evidence: fighting-average-0 (branch claude/all54-fighting): game.sav and states/bug-11.sav, flash sector 4 has sector 20's footer (id 5, counter 71) over old data; 1 of 4 finished games
tokens: 0
---

## What
After the credits the title screen said 'The save file is corrupted. The previous save file will be loaded.' The newest save (8 Badges, Littleroot bedroom, where a Champion wakes) is valid and loaded; no progress was lost, though the player thought so. The older slot is broken: physical sector 4 (slot 0) carries the footer meant for sector 20 (same place in flash bank 1), so it looks as if the flash bank changed during the Hall of Fame save. The other three finished games' saves are clean. Real hardware could be affected too; unknown.

## Proposed change
Reproduce: run the story check's credits step (tests/play/story_check.py, scene b) several times and check all 28 save sectors' checksums in the .sav afterwards; add that check to the step. Then look at what can switch the flash bank during TrySavingData(SAVE_HALL_OF_FAME) (src/hall_of_fame.c:525, src/agb_flash*.c SwitchFlashBank), and whether mGBA or the players' tool (autostate) can cause it.

## Log
- Sector checksums computed from the branch's files; not reproduced.
