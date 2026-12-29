---
id: TXT-010
team: text
owner_team: player-experience
title: Next Step does not say how the Magma hideout on Jagged Pass opens
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 19
found_by: text lead
evidence: 19 games; Jagged Pass after Mt. Pyre; mentor.c badges == 6; JaggedPass/scripts.inc:39-63
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
Next Step says 'TEAM MAGMA hides on JAGGED PASS, below MT. CHIMNEY. Go there.' The entrance is a rock wall that opens only when you come by with the Magma Emblem, and the pass is walked downhill from the top, so players sweep it from below or see no door. The tools' hint says both ('ride the cable car... the Magma Emblem opens it'). agents/results/agent_reports.md, 'Lost, and asked for help' (all54).

## Proposed change
Box: the quest log's text panel (app/src/monotype/quest_log.c): wraps itself at 220 px, about 38 characters a line, 4 lines a page, A turns the page. 
'The sea to MOSSDEEP is blocked. Ride the CABLE CAR up MT. CHIMNEY and walk down JAGGED PASS: the MAGMA EMBLEM opens their hideout.'

## Log

- Built: "The sea to MOSSDEEP is blocked. Ride the CABLE CAR up MT. CHIMNEY and walk down JAGGED PASS: the MAGMA EMBLEM
  opens TEAM MAGMA's hideout." ("their hideout" in the proposal had no one to point to.)
- Check: unit test.
- Run for the batch TXT-005 to 011: `make check` (5746 passed of 6184, no FAILED), `smoke.py` 55/55, `story_check.py FIRE WATER GRASS` 3/3 clean, pictures looked at.
