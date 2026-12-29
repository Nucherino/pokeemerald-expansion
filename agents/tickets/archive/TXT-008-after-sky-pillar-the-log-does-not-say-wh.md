---
id: TXT-008
team: text
owner_team: player-experience
title: After Sky Pillar the log does not say where to go or stand
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 27
found_by: text lead
evidence: 27 games; Sootopolis; mentor.c badges == 7; SkyPillar_Top/scripts.inc:138
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
Two thin lines. (1) After the scene at the top of Sky Pillar, Next Step still says 'Climb the SKY PILLAR on ROUTE 131... Then return to SOOTOPOLIS CITY.', so players think the summit did nothing and climb again. (2) 'MAXIE and ARCHIE are still in the city. Hear them both out.' does not say they are the two at the Gym's door; some searched for Maxie. The rest of the 27 games' trouble is the tools' (TLS-043: the shut door and the Cave of Origin reported as a loop). Archie at the door is the story's. agents/results/agent_reports.md, 'Lost, and asked for help' (all54).

## Proposed change
Box: the quest log's text panel (app/src/monotype/quest_log.c): wraps itself at 220 px, about 38 characters a line, 4 lines a page, A turns the page. 
1. badges == 7, VarGet(VAR_SKY_PILLAR_STATE) == 1 (set at the summit), before the 'Climb' line:
   'The storm is not over. Go back to SOOTOPOLIS CITY.'
   Check in play what the summit's scene shows, so the line agrees with it.
2. 'The sky over SOOTOPOLIS is calm. MAXIE and ARCHIE stand by the GYM's door. Talk to them both.'

## Log

- Built: "The storm is not over. Go back to SOOTOPOLIS CITY." while `VAR_SKY_PILLAR_STATE` is 1, and "The sky over
  SOOTOPOLIS is calm. MAXIE and ARCHIE stand by the GYM's door. Talk to them both."
- The ticket's "What" is not quite right: the summit also sets `VAR_SOOTOPOLIS_CITY_STATE` to 5, so the log showed the
  "calm" line (not "Climb") right after it. The new line is therefore tried before both.
- Check: unit test.
- Run for the batch TXT-005 to 011: `make check` (5746 passed of 6184, no FAILED), `smoke.py` 55/55, `story_check.py FIRE WATER GRASS` 3/3 clean, pictures looked at.
