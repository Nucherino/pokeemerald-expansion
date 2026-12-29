---
id: TXT-011
team: text
owner_team: player-experience
title: Petalburg Gym's locked doors do not say what opens them
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 18
found_by: text lead
evidence: 18 games; PetalburgCity_Gym/scripts.inc:770-773 and 1520-1522
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
Every shut door says 'This door appears to be locked right now...', both before the challenge has begun (gym state < 6) and while the room's trainer is unbeaten. Only the man at the entrance says the doors open when you beat the trainers. Part of the trouble is the tool's walking (TLS-042). agents/results/agent_reports.md, 'Lost, and asked for help' (all54).

## Proposed change
Box: the message box, 2 lines shown, keep each line to 36 characters. 
Trainer-locked doors (the goto_if_not_defeated lines, 788-878), a new text:
  'This door is locked. It opens when\nyou beat this room's TRAINER.'
State < 6 (PetalburgCity_Gym_Text_DoorAppearsLocked):
  'This door is locked. Talk to your\nfather first.'

## Log

- Built, as proposed: the entrance's two doors say "This door is locked. Talk to your father first.", a room's doors (new
  text and `..._RoomDoorLocked` label) "This door is locked. It opens when you beat this room's TRAINER."
- Note: the entrance's doors open by themselves at four Badges; talking to Norman before that gets the number of Badges
  still needed, not an open door.
- Check: `story_check.py` `petalburg_doors` (scene p).
- Run for the batch TXT-005 to 011: `make check` (5746 passed of 6184, no FAILED), `smoke.py` 55/55, `story_check.py FIRE WATER GRASS` 3/3 clean, pictures looked at.
