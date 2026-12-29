---
id: TXT-016
team: text
owner_team: player-experience
title: Next Step does not say where the HARBOR is
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 12
found_by: text lead
evidence: 9 games asked at Badge 6 (5 in round 1); mentor.c, !FLAG_MET_TEAM_AQUA_HARBOR; app/data/maps/SlateportCity/map.json warps to SLATEPORT_CITY_HARBOR (28,12), (40,7)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 32520
---

## What
'The sea to MOSSDEEP is blocked. CAPT. STERN needs you at the HARBOR in SLATEPORT CITY.' Players go back to the
SHIPYARD (where they met DOCK) or the MUSEUM, and say they cannot find him. The harbor is the building in the town's
north-east. agents/results/agent_reports.md (r2x54), 'Lost, and asked for help'; agents/runs/*-r2x54/hints.md.


## Proposed change
'The sea to MOSSDEEP is blocked.'
'CAPT. STERN needs you at the'
'HARBOR, the big building in the'
'north-east of SLATEPORT CITY.'


## Log
- 2026-12-26 coder: the proposed line as written ('CAPT. STERN needs you at the HARBOR, the big building in the north-east of SLATEPORT CITY'), checked against the warp at (28,12) of 40x60 and a picture of the building. Test added.
- Checks on the batch: `make -j4` built; `make check -j4` 5749 passed, 0 failed, exit 0; smoke 55/55; `story_check.py WATER -j 1` 1/1 clean; `check_server.py` and `check_play.py` passed (`check_faint` failed once on a loaded machine and passed on both reruns); `docs_check.py` 0 missing.
- text lead: 3 games asked where CAPT. STERN or the HARBOR is at Badge 6; round 3 (r3x54) was played without this fix, so this confirms the old line, not a failure of the new one.
