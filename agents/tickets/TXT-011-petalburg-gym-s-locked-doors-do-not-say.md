---
id: TXT-011
team: text
title: Petalburg Gym's locked doors do not say what opens them
status: building
needs_owner: no
size: small
seen: 18
found_by: text lead
evidence: 18 games; PetalburgCity_Gym/scripts.inc:770-773 and 1520-1522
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
