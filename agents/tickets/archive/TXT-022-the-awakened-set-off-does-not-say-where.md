---
id: TXT-022
team: text
owner_team: player-experience
title: 'The awakened ... set off' does not say where the legendary went
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 11
found_by: text-lead
evidence: r3x54: 11 games reported it as a vanished legendary or a lost battle; app/data/maps/SkyPillar_Top/scripts.inc SkyPillar_Top_Text_RayquazaFlewOff
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 218635
---

## What
At the top of the SKY PILLAR the legendary wakes, the screen says 'The awakened X set off...' and it is gone. Players take it for a battle or a Master Ball lost. The scene goes on in SOOTOPOLIS (known_not_faults.md), but the line does not say so; only Next Step's 'The storm is not over' does.

## Proposed change
'The awakened {STR_VAR_1} is headed\n'
'for SOOTOPOLIS CITY!$'

## Log
- 2026-12-26 coder: the proposed line as written, 'The awakened {MON} is headed for SOOTOPOLIS CITY!' (SkyPillar_Top/scripts.inc, the only place with 'set off'). Next Step ('The storm is not over. Go back to SOOTOPOLIS CITY.') already agrees and is unchanged; story.py quotes neither line's old words. STORY.md item 24. Test: 'the awakened legendary's line says where it went' (every type's legendary). Picture from the story check (BUG, Genesect) looked at.
- Checks on the batch: `make -j2` built; `make check -j2` 5751 passed, 0 failed, exit 0; smoke 55/55; `story_check.py -j 2 BUG FIRE WATER` 3/3 clean; `docs_check.py` 0 missing. Not run: `check_server.py`, `check_play.py` (no tool changed).
