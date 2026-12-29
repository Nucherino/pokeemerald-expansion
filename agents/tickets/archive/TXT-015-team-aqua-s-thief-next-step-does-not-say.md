---
id: TXT-015
team: text
owner_team: player-experience
title: TEAM AQUA's thief: Next Step does not say he is inside Rusturf Tunnel
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 15
found_by: text lead
evidence: 12 games asked at Badge 1 (6 in round 1); app/src/monotype/mentor.c, badges == 1 && FLAG_DEVON_GOODS_STOLEN
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 32520
---

## What
Next Step says 'TEAM AQUA stole DEVON's GOODS. Chase the thief east along ROUTE 116.' The thief is inside RUSTURF
TUNNEL. Players look for a way east to Verdanturf, meet the breakable rocks and ask. agents/results/agent_reports.md (r2x54), 'Lost, and asked for help'; agents/runs/*-r2x54/hints.md.


## Proposed change
'TEAM AQUA stole DEVON's GOODS.'
'The thief ran into RUSTURF TUNNEL,'
'at the end of ROUTE 116.'


## Log
- 2026-12-26 coder: 'TEAM AQUA stole DEVON's GOODS. The thief ran east along ROUTE 116, into RUSTURF TUNNEL.' Not 'at the end of ROUTE 116': the map goes on past the tunnel's door to Verdanturf. Test in 'the next step names the place and the way'.
- Checks on the batch: `make -j4` built; `make check -j4` 5749 passed, 0 failed, exit 0; smoke 55/55; `story_check.py WATER -j 1` 1/1 clean; `check_server.py` and `check_play.py` passed (`check_faint` failed once on a loaded machine and passed on both reruns); `docs_check.py` 0 missing.
- text lead: 3 games asked where the thief went; round 3 (r3x54) was played without this fix, so this confirms the old line, not a failure of the new one.
