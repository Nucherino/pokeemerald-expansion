---
id: TXT-006
team: text
owner_team: player-experience
title: The quest log does not say Magma shuts the road to Lavaridge
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 52
found_by: text lead
evidence: 52 games; Route 112 before Badge 4; app/src/monotype/mentor.c, badges == 3
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
With three Badges Next Step says only 'TEAM MAGMA was seen on the roads north of MAUVILLE CITY.' Players head for Gym 4, meet two grunts at Route 112 who say nobody passes until the crew is back, and do not learn that the crew is at Meteor Falls or how to get there. The players' tool says more ('Come back after Team Magma at Meteor Falls', agents/mcp/play/maps.py SHUT). agents/results/agent_reports.md, 'Lost, and asked for help' (all54). The gate itself is the story's (known_not_faults).

## Proposed change
Box: the quest log's text panel (app/src/monotype/quest_log.c): wraps itself at 220 px, about 38 characters a line, 4 lines a page, A turns the page. 
badges == 3, before FLAG_MET_ARCHIE_METEOR_FALLS:
  'TEAM MAGMA shuts the road to LAVARIDGE. Follow their crew: through FIERY PATH to FALLARBOR TOWN, then METEOR FALLS on ROUTE 114.'
badges == 3, before FLAG_DEFEATED_EVIL_TEAM_MT_CHIMNEY:
  'TEAM MAGMA is on MT. CHIMNEY. Ride the CABLE CAR on ROUTE 112 and stop them. LAVARIDGE TOWN lies below.'
Then check agents/mcp/play/story.py still reads the lines.

## Log

- Built, as proposed: "TEAM MAGMA shuts the road to LAVARIDGE. Follow their crew: through FIERY PATH to FALLARBOR TOWN,
  then METEOR FALLS on ROUTE 114." and, after Meteor Falls, "TEAM MAGMA is on MT. CHIMNEY. Ride the CABLE CAR on ROUTE 112
  and stop them. LAVARIDGE TOWN lies below."
- Check: unit test "the next step names the place and the way...".
- Run for the batch TXT-005 to 011: `make check` (5746 passed of 6184, no FAILED), `smoke.py` 55/55, `story_check.py FIRE WATER GRASS` 3/3 clean, pictures looked at.
