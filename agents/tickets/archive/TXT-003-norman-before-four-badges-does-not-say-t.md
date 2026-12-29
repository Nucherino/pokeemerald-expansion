---
id: TXT-003
team: text
owner_team: player-experience
title: Norman before four Badges does not say to come back with four
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 4
found_by: players, night 1 (18 fresh games)
evidence: app/data/maps/PetalburgCity_Gym/scripts.inc:306-316 and 1260-1264; app/src/monotype/data/boss_text.h:237 (LINE_NORMAN_WAIT); notes of grass, psychic, rock, fighting
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 68722
---

## What
With two or three Badges, Norman says 'you have gotten stronger, I can tell by the number of BADGES' (the base game's line) and then the hack's line about one type's weak points. Nothing says he will only battle at four Badges, so four players read the Gym as broken or a dead end and tried its shut doors.

## Proposed change
Add one box after his line, e.g. 'DAD: Come back when you have four BADGES. Then we will battle.' (owner's yes: story text).

## Log

- Night 1 bugs round: filed from the notes; script read.
- The owner picked wording 2.
- Built: the picked line as `LINE_NORMAN_FOUR` (dev_scripts/monotype_boss_text.py), said after his type line with one
  to three Badges. tests/play/story_check.py, scene p, asks him with each count; the three steps fail without the line.
