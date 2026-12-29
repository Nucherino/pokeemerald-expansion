---
id: TXT-018
team: text
owner_team: player-experience
title: Seafloor Cavern: Next Step does not say to surface by the sunken submarine
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 29
found_by: text lead
evidence: 10 games asked in the underwater pocket and 6 in the rooms at Badge 7; mentor.c, !FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 32520
---

## What
'TEAM AQUA went under the sea. DIVE on ROUTE 128, south of MOSSDEEP, to reach the SEAFLOOR CAVERN.' The dive ends in a
small underwater room with the stolen submarine and nothing else; nothing says to come up there. Round 1's `go` stopped
here too (TLS-037, fixed): 44 games then, 10 now. The same line stays up inside the cavern, where players ask where
ARCHIE is (the maze itself is the game's). agents/results/agent_reports.md (r2x54), 'Lost, and asked for help'; agents/runs/*-r2x54/hints.md.


## Proposed change
Outside the cavern:
'TEAM AQUA went under the sea. DIVE'
'on ROUTE 128, south of MOSSDEEP,'
'and come up beside the sunken sub:'
'the SEAFLOOR CAVERN is there.'
While the player is on a SeafloorCavern_* map:
'ARCHIE is deep in this cave. Go on'
'to its farthest room.'


## Log
- 2026-12-26 coder: both lines as proposed. Inside is MAPSEC_SEAFLOOR_CAVERN (entrance and rooms, not the underwater room), by IsInSeafloorCavern() in mentor.c, which story.py's next_step reads too. Checked: the whole underwater room with the submarine can be surfaced from. Test added, both places.
- Checks on the batch: `make -j4` built; `make check -j4` 5749 passed, 0 failed, exit 0; smoke 55/55; `story_check.py WATER -j 1` 1/1 clean; `check_server.py` and `check_play.py` passed (`check_faint` failed once on a loaded machine and passed on both reruns); `docs_check.py` 0 missing.
- text lead: 15 games asked in the underwater room or the cavern; round 3 (r3x54) was played without this fix, so this confirms the old line, not a failure of the new one.
