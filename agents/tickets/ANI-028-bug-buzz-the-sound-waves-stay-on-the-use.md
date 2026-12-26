---
id: ANI-028
team: animation
title: Bug Buzz: the sound waves stay on the user and never reach the target
status: approved
needs_owner: yes
size: normal
seen: 24
found_by: animation-lead
evidence: uv run tests/play/anim_sheet.py "Bug Buzz" (this round: /tmp/claude-0/s/907139168822/scratchpad/r3/leads/anim/sheets/bug_buzz.png)
tokens: 0
---

## What
The Bug type's big special move (134 uses in three rounds). Red rings grow and vanish around the user only (frames 148-196) while notes drift off; the rings never reach the target, which does not shake, blink or flash before its HP bar drops.

## Proposed change
Rings that travel to the target, the target shaking while they hit, and a flash on arrival.

## Log
- Round 3 (r3x54): filed from the sheet; not yet drawn.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (Bug Buzz). It comes from its proposal branch into dev.
