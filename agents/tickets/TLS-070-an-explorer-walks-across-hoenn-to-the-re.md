---
id: TLS-070
team: tools
title: An explorer walks across Hoenn to the rematches: should it fly when no unbeaten trainer is on the way?
status: approved
needs_owner: yes
size: small
seen: 9
found_by: tools-lead
evidence: r3x54: 'time is up' replies per game 14.5 explorer against 6.2 flyer; all 9 WATTSON chains are explorers; travel.py far_town
tokens: 0
---

## What
Explorers never fly by themselves (the setting from TLS-055). After the eighth Badge the rematch trips cross the map, costing calls and meeting little. Explorers still cost fewer tokens overall than flyers (5.00 against 5.29 million per game).


## Proposed change
Let an explorer's `go` fly when the walked way passes no unbeaten trainer. It changes what 'explorer' means, so the owner decides.


## Log

- tools lead, r3x54: counted over the games' session replies; nothing run in the game.
- Dec 27, the owner: "Allow explorers to fly if there aren't any unbeaten trainers." Built with the five small tool faults (TLS-062, 065, 068, 069, 072) before the last round of play testers.
