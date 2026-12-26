---
id: TXT-019
team: text
title: Next Step does not say STEVEN takes you to WALLACE
status: open
needs_owner: no
size: small
seen: 15
found_by: text lead
evidence: 15 games asked at Badge 7 (19 in round 1); mentor.c, !FLAG_WALLACE_GOES_TO_SKY_PILLAR; SootopolisCity/scripts.inc SootopolisCity_EventScript_StevenLeadPlayerCaveOfOrigin
tokens: 32520
---

## What
'The weather has gone mad. DIVE on ROUTE 126 into SOOTOPOLIS CITY and find WALLACE in the CAVE OF ORIGIN.' The cave
cannot be entered until STEVEN, standing in the city, is talked to; he walks the player there. Players look for the way to
the cave. The tools' hint names him (story.py:72), the game's line does not. agents/results/agent_reports.md (r2x54), 'Lost, and asked for help'; agents/runs/*-r2x54/hints.md.


## Proposed change
While FLAG_STEVEN_GUIDES_TO_CAVE_OF_ORIGIN is unset:
'The weather has gone mad. DIVE on'
'ROUTE 126 into SOOTOPOLIS CITY.'
'Talk to STEVEN there: he takes you'
'to WALLACE in the CAVE OF ORIGIN.'
After it, keep today's line.


## Log
