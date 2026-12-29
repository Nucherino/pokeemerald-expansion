---
id: TXT-009
team: text
owner_team: player-experience
title: Nothing says why Mr. Briney's cottage is empty
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 20
found_by: text lead
evidence: 20 games; Route 104 before Badge 2; mentor.c badges == 1; RustboroCity/events.inc:40-44
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
Briney is not home until the President of Devon has given you the letter. The theft that starts that chain is a trigger in eastern Rustboro (x = 23): a player who leaves the Gym and walks south never sets it off. Until then Next Step is 'Earn your second BADGE. BRAWLY's GYM is in DEWFORD TOWN.', so players go to the empty cottage and are stuck. After the letter the same line names no boat. agents/results/agent_reports.md, 'Lost, and asked for help' (all54).

## Proposed change
Box: the quest log's text panel (app/src/monotype/quest_log.c): wraps itself at 220 px, about 38 characters a line, 4 lines a page, A turns the page. 
Two new branches in mentor.c, both badges == 1:
  a) !FlagGet(FLAG_DEVON_GOODS_STOLEN) && !FlagGet(FLAG_RECOVERED_DEVON_GOODS) && !FlagGet(FLAG_RECEIVED_POKENAV):
     'There is trouble in RUSTBORO CITY. Walk east, toward ROUTE 116, before you set off for DEWFORD.'
  b) FlagGet(FLAG_RECEIVED_POKENAV) && !FlagGet(FLAG_VISITED_DEWFORD_TOWN):
     'MR. BRINEY will sail you to DEWFORD TOWN, where BRAWLY's GYM is. His cottage is on ROUTE 104, by the sea.'
Test both in tests/unit/monotype.c.

## Log

- Built the two quest-log lines; the trigger is not moved.
- First line, changed from the proposal: "There is trouble in RUSTBORO CITY. Walk by ROXANNE's GYM before you set off for
  DEWFORD TOWN." The trigger (x = 23, rows 20-24) is the street just west of the Gym's door: walking "east, toward
  ROUTE 116" from the Gym or north of the street never crosses it.
- Second: "MR. BRINEY will sail you to DEWFORD TOWN, where BRAWLY's GYM is. His cottage is on ROUTE 104, by the sea."
- Unsure: by the map's collision the Gym's door can only be left across the trigger, so a player cannot walk past the
  theft after Roxanne as the ticket says. Why 20 games found the cottage empty is not explained by it; worth a look at
  the raw runs (the second line covers those who already had the POKéNAV).
- Check: unit test.
- Run for the batch TXT-005 to 011: `make check` (5746 passed of 6184, no FAILED), `smoke.py` 55/55, `story_check.py FIRE WATER GRASS` 3/3 clean, pictures looked at.
