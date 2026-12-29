---
id: TLS-070
team: tools
owner_team: engineering
title: An explorer walks across Hoenn to the rematches: should it fly when no unbeaten trainer is on the way?
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 9
found_by: tools-lead
evidence: r3x54: 'time is up' replies per game 14.5 explorer against 6.2 flyer; all 9 WATTSON chains are explorers; travel.py far_town
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 40000
---

## What
Explorers never fly by themselves (the setting from TLS-055). After the eighth Badge the rematch trips cross the map, costing calls and meeting little. Explorers still cost fewer tokens overall than flyers (5.00 against 5.29 million per game).


## Proposed change
Let an explorer's `go` fly when the walked way passes no unbeaten trainer. It changes what 'explorer' means, so the owner decides.


## Log
- tools lead, r3x54: counted over the games' session replies; nothing run in the game.
- Dec 27, the owner: "Allow explorers to fly if there aren't any unbeaten trainers." Built with the five small tool faults (TLS-062, 065, 068, 069, 072) before the last round of play testers.
- coder, Dec 27, the owner's decision ("allow explorers to fly if there aren't any unbeaten trainers"): an explorer's
  `go` flies when the way it would walk passes no unbeaten trainer that can be walked up to (bosses apart; the map it
  leaves is cleared first and the map it goes to is visited either way), and says "(Flew to X: it leaves no trainer
  you have not beaten behind.)". Else it walks as before. A trip to a tile never flies, as before. Not changed: a
  trip to "Pokemon Center" (and `heal`) still flies where that is shorter, trainers or not, as it did for explorers
  since TLS-055. The meaning of
  "explorer" is updated in docs/WORKFLOWS.md, playthrough.py and bosses.py. Checks: check_planner (the walked way),
  check_replies.
- coder, Dec 27: on branch t/TLS-tools: check_play.py whole, twice in a row, both exit 0; check_server.py, check_harness.py, smoke.py (55/55) and docs_check.py passed.
