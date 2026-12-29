---
id: TXT-020
team: text
owner_team: player-experience
title: After a rematch, 'take that to your mentor at the TOTEM DEN' does not say where it is
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 8
found_by: text lead
evidence: 5 games asked where the TOTEM DEN is (2 in round 1), more in Issues; app/data/scripts/monotype_trials.inc Common_Text_GymRematchTomorrow
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 32520
---

## What
'Take that to your mentor at the TOTEM DEN. Come back tomorrow for another!' Players do not know where the DEN is, and
read it as a step they must do before the Leader's word counts. The quest log's TOTEM DEN entry has the place. agents/results/agent_reports.md (r2x54), 'Lost, and asked for help'; agents/runs/*-r2x54/hints.md.


## Proposed change
Message box, two lines a page:
'At the TOTEM DEN on ROUTE 118, your\n'
'mentor can use it on a stat.\p'
'Come back tomorrow for another!'


## Log
- 2026-12-26 coder: 'At the TOTEM DEN on ROUTE 118, your mentor can train a POKéMON with it.' then 'Come back tomorrow for another!'. Not 'use it on a stat': the same box follows the Gold Bottle Cap, which trains every stat. The label is now global for the unit test ('a rematch's last words say where the TOTEM DEN is'); the boxes were looked at in the story check's pictures.
- Checks on the batch: `make -j4` built; `make check -j4` 5749 passed, 0 failed, exit 0; smoke 55/55; `story_check.py WATER -j 1` 1/1 clean; `check_server.py` and `check_play.py` passed (`check_faint` failed once on a loaded machine and passed on both reruns); `docs_check.py` 0 missing.
- text lead: 3 games wrote that the TOTEM DEN line confused them; round 3 (r3x54) was played without this fix, so this confirms the old line, not a failure of the new one.
