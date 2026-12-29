---
id: TXT-017
team: text
owner_team: player-experience
title: Next Step does not say where Aqua's hideout is, or that the WAILMER leaves by itself
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 15
found_by: text lead
evidence: 12 games asked about the WAILMER or the hideout at Badge 6 (14 in round 1); mentor.c, !FLAG_TEAM_AQUA_ESCAPED_IN_SUBMARINE; LilycoveCity warp to AQUA_HIDEOUT_1F at (70,5)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 32520
---

## What
'The sea to MOSSDEEP is blocked. TEAM AQUA hides in the cove of LILYCOVE CITY. SURF to its cave.' Players try the
sea route east, where a WAILMER (not drawn) and a grunt bar the way, and take that for the thing to solve. Others cannot
find the cove. TLS-052 changed the tools' hint; the game's line is as before. agents/results/agent_reports.md (r2x54), 'Lost, and asked for help'; agents/runs/*-r2x54/hints.md.


## Proposed change
'TEAM AQUA's WAILMER bars the sea'
'until their hideout is beaten. It'
'is a cave in the north-east of'
'LILYCOVE CITY. SURF there.'


## Log
- 2026-12-26 coder: 'TEAM AQUA's WAILMER bars the sea to MOSSDEEP until you beat their hideout, a cave in the north-east of LILYCOVE CITY. SURF there.' The proposal, with MOSSDEEP kept from the old line. Checked: the WAILMER's tiles are set while FLAG_TEAM_AQUA_ESCAPED_IN_SUBMARINE is unset; the warp at (70,5) of 80x40 is a cave mouth on water. Test added.
- Checks on the batch: `make -j4` built; `make check -j4` 5749 passed, 0 failed, exit 0; smoke 55/55; `story_check.py WATER -j 1` 1/1 clean; `check_server.py` and `check_play.py` passed (`check_faint` failed once on a loaded machine and passed on both reruns); `docs_check.py` 0 missing.
- text lead: 3 games asked about the hideout or the WAILMER; round 3 (r3x54) was played without this fix, so this confirms the old line, not a failure of the new one.
