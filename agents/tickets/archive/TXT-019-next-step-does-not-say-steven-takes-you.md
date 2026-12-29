---
id: TXT-019
team: text
owner_team: player-experience
title: Next Step does not say STEVEN takes you to WALLACE
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 27
found_by: text lead
evidence: 15 games asked at Badge 7 (19 in round 1); mentor.c, !FLAG_WALLACE_GOES_TO_SKY_PILLAR; SootopolisCity/scripts.inc SootopolisCity_EventScript_StevenLeadPlayerCaveOfOrigin
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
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
- 2026-12-26 coder: while FLAG_STEVEN_GUIDES_TO_CAVE_OF_ORIGIN is unset: 'The weather has gone mad. DIVE on ROUTE 126 into SOOTOPOLIS CITY. Talk to STEVEN there: he takes you to the CAVE OF ORIGIN and WALLACE.' Reworded from 'takes you to WALLACE in the CAVE': his walk ends at the cave's entrance, Wallace is further in. Test added, before and after the flag.
- Checks on the batch: `make -j4` built; `make check -j4` 5749 passed, 0 failed, exit 0; smoke 55/55; `story_check.py WATER -j 1` 1/1 clean; `check_server.py` and `check_play.py` passed (`check_faint` failed once on a loaded machine and passed on both reruns); `docs_check.py` 0 missing.
- text lead: 12 games asked for the way to WALLACE and the CAVE OF ORIGIN; round 3 (r3x54) was played without this fix, so this confirms the old line, not a failure of the new one.
