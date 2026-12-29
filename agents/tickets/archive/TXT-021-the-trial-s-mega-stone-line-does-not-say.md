---
id: TXT-021
team: text
owner_team: player-experience
title: The trial's Mega Stone line does not say to hold the stone or how to Mega Evolve
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 17
found_by: text-lead
evidence: r3x54: 17 of the 50 games that got the Mega Ring never Mega Evolved; app/data/scripts/monotype_trials.inc Common_Text_TrialDone2
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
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
- 2026-12-26 coder: 'The stone answers the ring: have {MON} hold it, and in battle press START when you pick a move. // One guardian is left.' (`Common_Text_TrialDone2`, now global for the test). START checked in the code: `HandleInputChooseMove` in battle_controller_player.c arms the gimmick on START_BUTTON. The quest log's trial entry and the reward box do not mention the stone, so they are unchanged. STORY.md item 14. Test: 'the second trial's last words say how to Mega Evolve the guardian' (every type's second guardian). Pictures from the story check (BUG, Pinsir) looked at. UI-025 (the trigger's missing label) is untouched.
- Checks on the batch: `make -j2` built; `make check -j2` 5751 passed, 0 failed, exit 0; smoke 55/55; `story_check.py -j 2 BUG FIRE WATER` 3/3 clean; `docs_check.py` 0 missing. Not run: `check_server.py`, `check_play.py` (no tool changed).
