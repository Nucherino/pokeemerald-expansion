---
id: TXT-018
team: text
title: Seafloor Cavern: Next Step does not say to surface by the sunken submarine
status: open
needs_owner: no
size: small
seen: 14
found_by: text lead
evidence: 10 games asked in the underwater pocket and 6 in the rooms at Badge 7; mentor.c, !FLAG_KYOGRE_ESCAPED_SEAFLOOR_CAVERN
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
