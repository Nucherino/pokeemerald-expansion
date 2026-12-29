---
id: TLS-016
team: tools
owner_team: engineering
title: go to a Gym Leader for a rematch stops early with 'WINONA_1 is beaten'
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: players, night 1 (18 fresh games), second half
evidence: agents/mcp/play/travel.py:290-292; note of electric (Route 110 and Route 105)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 122907
---

## What
`go(to="WINONA")` picks the Leader's first trainer entry. After any trainer fight on the way it sees that entry as beaten (it was, long ago) and ends the trip there, far from the Gym. The League needs four rematches, so this hits every late game that walks to one.

## Proposed change
Stop early only for a trainer that was not beaten when the call began; a Leader asked for by name is walked to.

## Log

- Night 1 bugs round: read in the code, not run.
- Reproduced on a late game: after trainer fights on Route 118, `go(to="WINONA")` said "WINONA_1 is beaten" and stayed there.
- Fixed: a trip ends early only for a trainer not beaten when the call began (so rivals and STEVEN too). Beside a Leader
  in their Gym the reply says whether a rematch waits, or what is needed: all 8 Badges, tomorrow, Wattson's favour.
  All eight Leaders were walked to on a late game; a Winona rematch was played and the next reply said "tomorrow".
- Checks: `check_play.py` three times, all ok (new step check_rematch, which fails without the change); `check_server.py`
  ok; `docs_check.py` 0 missing.
- Seen in the scripts, not played: Norman's script skips the once-a-day flag when VAR_PETALBURG_GYM_STATE is 8
  (case 8 goes straight to the rematch), which the game's old rematch counter may set. The tool mirrors the script.
