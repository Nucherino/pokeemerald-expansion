---
id: TXT-023
team: text
owner_team: player-experience
title: Next Step at the Weather Institute does not say Team Aqua's boss is upstairs
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 3
found_by: text-lead
evidence: r3x54: 3 games asked (flying-average-2, ground-average-1, ground-average-2); app/src/monotype/mentor.c 'TEAM AQUA has taken over the WEATHER INSTITUTE'
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
'TEAM AQUA has taken over the WEATHER INSTITUTE on ROUTE 119.' One game beat the grunts on the ground floor and, with the line unchanged, asked where the leader was. Two were stopped by the lookouts on the road east and did not know to go inside.

## Proposed change
'TEAM AQUA has taken over the\n'
'WEATHER INSTITUTE on ROUTE 119.\l'
'Their boss waits on its top floor.'

## Log
- 2026-12-26 coder: 'TEAM AQUA has taken over the WEATHER INSTITUTE on ROUTE 119. Their ADMIN SHELLY is on its top floor.' (mentor.c). Changed from the proposal ('Their boss waits...'): in this game 'the BOSS' is ARCHIE (the 1F grunt: 'The BOSS ... sent us out'), and upstairs (2F, the top) is AQUA ADMIN SHELLY. TEAM AQUA and SHELLY hold the Institute for every type. The quest log re-wraps the text, so 'floor.' sits alone on a third line of four. STORY.md item 17. Test: in 'the next step names the place and the way'. Picture at five Badges looked at. story.py's hint for this stretch already says to beat both floors.
- Checks on the batch: `make -j2` built; `make check -j2` 5751 passed, 0 failed, exit 0; smoke 55/55; `story_check.py -j 2 BUG FIRE WATER` 3/3 clean; `docs_check.py` 0 missing. Not run: `check_server.py`, `check_play.py` (no tool changed).
