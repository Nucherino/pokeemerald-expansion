---
id: TLS-298
team: tools
owner_team: engineering
title: The tool that films a move never presses a button, and crashes when a message waits for one
status: proposed
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 4
found_by: The orchestrator, Dec 31, 2026: what the last tool reviews and the filming of every move's animation left behind
evidence: tests/play/anim_sheet.py, `record()` and `write_sheet()`; Dec 31: Gravity, Magic Room, Wonder Room and Taunt. The game does not hang: with A pressed the battle came back to its menu each time (tried for all four). For the foe's only move the message "can't use Splash because of gravity!" (after Taunt: "after the taunt!") waits for a button, and so does the long message of the two rooms
depends_on: -
paths: tests/play/anim_sheet.py, tests/play/check_play.py
assignee: -
reviewer: -
tests: uv run tests/play/anim_sheet.py Gravity "Magic Room" "Wonder Room" Taunt "Trick Room"
tokens: 0
---

## What
The tool waits for the battle's menu to come back and presses nothing on the way. After these four moves a message waits for the player, so
the clip runs to its limit of 2,400 frames, and the sheet is then written from a last frame that has no picture: the tool ends with a Python
error, and the moves after it in the same call are not filmed.

## Expected outcome
The four moves get their sheets like every other, and a turn that truly never ends is said in one line, with the sheet of what was seen and
without stopping the moves after it.

## Proposed change
When the move's own script has ended and a message has stood for some frames, press A, as a player does. When the limit is reached all the
same: take the pictures up to the last one there is, write the sheet, print the warning, go on with the next move.

## Accepted when
- The four moves and Trick Room are filmed in one call, each with its clip up to the menu.
- A stand-in for a turn that never ends gives a sheet and the warning, and the next move is filmed.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-k.md.
