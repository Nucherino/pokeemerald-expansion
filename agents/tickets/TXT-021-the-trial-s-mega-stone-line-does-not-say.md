---
id: TXT-021
team: text
title: The trial's Mega Stone line does not say to hold the stone or how to Mega Evolve
status: open
needs_owner: no
size: small
seen: 17
found_by: text-lead
evidence: r3x54: 17 of the 50 games that got the Mega Ring never Mega Evolved; app/data/scripts/monotype_trials.inc Common_Text_TrialDone2
tokens: 284606
---

## What
After the second trial the game says only 'The stone answers the ring: in battle, PINSIR can Mega Evolve.' It does not say that the stone is in the bag, that PINSIR must hold it, or that START on the move list Mega Evolves. The guardian is often in the PC then (full party). The stone's bag description does not say 'hold' either.
Caveat on the count: the players' tools told all of them both steps, and none wrote that they were unsure; most left the guardian in the PC. So 17 is who never used it, not who the line confused.

## Proposed change
Common_Text_TrialDone2 (START to be checked in the game before building):
'The stone answers the ring: have\n'
'{STR_VAR_1} hold it, and in battle\l'
'press START when you pick a move.\p'
'One guardian is left.$'

## Log
