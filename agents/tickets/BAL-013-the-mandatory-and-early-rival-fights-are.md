---
id: BAL-013
team: balance
title: The mandatory and early rival fights are lost far more often than their old targets
status: approved
needs_owner: yes
size: normal
seen: 117
found_by: balance lead
evidence: agents/results/balance_all54.md, agents/results/bosses_all54.csv, agents/results/balance_r3x54.md
tokens: 0
---

## What
May in Rustboro: won 27 of 49 (55%); a loss is not retried, the story goes on. May on Route 110: 32 of 52 first tries (62%), 51 of 91 tries. The sim targets kept for them in agents/sim/bands.py are 90 and 77; docs/DESIGN.md says the rival and Wally should be in the same band as the Elite Four (about 80) or are kept as they were. On Route 110 players are 5 levels above her ace and still lose. Whole types lose all three starters: Bug, Fighting, Ground, Steel and Dragon in Rustboro; Dragon, Electric and Normal on Route 110. Training after a Route 110 loss is short (median 4 min). Route 119 (80%) and Ever Grande (79%) are near 80.

## Proposed change
Options: A leave (a lost rival fight is cheap). B one level off her team in Rustboro. C B and one level off on Route 110. D change the one Pokemon that walls a type, for the types that lose all three.
None of these options was simulated or played. Numbers: agents/results/balance_all54.md and bosses_all54.md (54 games, three starters for each of 18 types).


## Log
- Balance round on all54: filed from the digest. Nothing built.
- Round 2 (r2x54), agents/results/balance_r2x54.md: Rustboro 26/50 (52%), Route 110 31/51 (61%): unchanged. Route 119 fell from 80% to 59% (levels explain about 5 points; 70% together), Ever Grande 71%. Both rounds: Dragon lost 6/6 in Rustboro and on Route 110, Fighting 6/6 in Rustboro. Recommendation: option B (one level off in Rustboro); watch Route 119.
- Round 3 (r3x54), agents/results/balance_r3x54.md: Three rounds: Rustboro 56, Route 110 60, Route 119 69, Mauville 79, Ever Grande 74, Victory Road 84. Recommendation: set the positive level shifts to 0 where players lose (Rustboro Fighting +3 0/9, Bug +3, Ghost +2; Route 110 Electric +2 1/9, Dark +1; Wally Mauville Grass +2). Dragon, Ground, Dark (Rustboro), Dragon (110), Psychic (Wally) need another Pokemon or move.
- Dec 26, the owner's picks from the three-round report: B6 option C: the added levels off the rival's (and Wally's) team where the type loses (seven pairs), and May's whole team one level lower in Rustboro. Tried in the simulator first; the numbers go to the owner before it reaches dev.
- Dec 27, the owner on Fighting in Rustboro (about 27% simulated) and Dark on Route 110 (2 of 48): "Take levels off the rivals team." Levels below the rival's normal team for those two pairs, at most four, tuned in the simulator.
