---
id: BAL-019
team: balance
title: Gym rematches about four levels higher
status: approved
needs_owner: yes
size: small
seen: 1
found_by: orchestrator, round 4
evidence: agents/results/bosses_r4.md: rematches won first try 79-94%, players at 60-68 against 56-58; a third of the interviews call them a victory lap
tokens: 0
---

## What
About a third of the interviewed games call the Leaders' daily rematches flat ("a victory lap"): players arrive at Lv60 to 68 and the Leaders are Lv56 with an ace at 58. First tries were 79 to 94%.

## Proposed change
Raise the rematch teams by about four levels (Lv60, ace 62), with whatever follows from the level (moves learned, evolutions) checked by `agents/sim/check_sets.py`. Run the rematches in the simulator before and after and say both.

## Log
- Dec 27: the owner said yes ("I want all of A to F implemented").
