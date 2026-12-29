---
id: BUG-017
team: bugs
owner_team: engineering
title: A battle freezes on "The opposing Whiscash used Amnesia!" (Seafloor Cavern, Shelly; Electric game 0 of round 5)
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: hard
seen: 1
found_by: round 5 player electric-average-0-r5b
evidence: bugs.md entries 20 and 21 of the run on claude/r5b-electric (pictures bug-20.png, bug-21.png): last Pokemon Galvantula, all moves Electric, Whiscash Lv43; text box stays, sprite flickers, no input advances, play clock stops
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 261099
---

## What

A double battle (Shelly and the Grunt together). One of the player's last two Pokemon falls to the turn's last action, so
nobody is sent out and the menu comes at once, while the foes still play their knock-out animation. The target cursor
(HandleInputChooseMove) puts its blink over the sprite's callback, and choosing leaves SpriteCallbackDummy_2 there. The
animation's tasks (Task_HandleMonAnimation) end only on SpriteCallbackDummy, so battlerKOAnimsRunning never falls to 0
and the next waitanimation waits for ever. Damaging moves and items do not wait there; a status move does: Amnesia.
The fault is the base game's (expansion 1.18.1), not the hack's.

## Proposed change

The turn's choice waits until the knock-out animations are over (half a second in the case measured).

## Log

- Dec 28: found in the run's snapshot, played again on the built ROM, fixed in HandleTurnActionSelectionState
  (app/src/battle_main.c). Check: tests/play/check_double_ko.py (stands still without the fix, goes on with it). The
  unit tests cannot show it: their battles have no target cursor.
