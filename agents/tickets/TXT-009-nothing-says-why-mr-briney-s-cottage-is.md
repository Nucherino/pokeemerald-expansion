---
id: TXT-009
team: text
title: Nothing says why Mr. Briney's cottage is empty
status: building
needs_owner: no
size: small
seen: 20
found_by: text lead
evidence: 20 games; Route 104 before Badge 2; mentor.c badges == 1; RustboroCity/events.inc:40-44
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
