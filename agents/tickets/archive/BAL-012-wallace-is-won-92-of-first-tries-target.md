---
id: BAL-012
team: balance
owner_team: balance
title: Wallace is won 92% of first tries, target 70 to 75
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 118
found_by: balance lead
evidence: agents/results/balance_all54.md, agents/results/bosses_all54.csv, agents/results/balance_r3x54.md
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 36637
---

## What
First tries won: 45 of 49 (92%): good 8/9, neutral 25/27, bad 12/13. The player's strongest Pokemon is 5 above his ace (71), the average level with it. Sidney 89%, Phoebe 79%, Glacia 89%, Drake 79% (target about 80 each). 21 of 49 champions (43%) beat all five without a loss, close to the target of about half. A harder Wallace lowers that: at 72% for him alone it would be about 1 in 3. About a dozen reviews say the League was too easy.

## Proposed change
Options: A leave (keeps about half clearing first time). B Wallace harder to about 72% and accept about 1 in 3 clearing. C Wallace harder and Phoebe and Drake a little easier, to keep the clear rate. D aim Wallace at about 80 like the others and change nothing.
None of these options was simulated or played. Numbers: agents/results/balance_all54.md and bosses_all54.md (54 games, three starters for each of 18 types).


## Log
- Balance round on all54: filed from the digest. Nothing built.
- Round 2 (r2x54), agents/results/balance_r2x54.md: 37/44 (84%) recorded first tries, players about 1 level lower. Both rounds 83/94 (88%), 89% counting unrecorded wins; bad matchup 26/28. Cleared without a loss: 24/54 and 19/49 (42% together). Level has little effect near 90% (about 2 points a level), so a plain level rise does little. Recommendation: new option E, give back one level of relief to the bad-matchup types.
- Round 3 (r3x54), agents/results/balance_r3x54.md: Three rounds: mean 87 (explorers 88, flyers 85) against 70-75; 82% with a Mega, 81% without. League cleared without a loss 42%. Recommendation: accept about 85; reaching 72 by levels would take about 7.
- Dec 26, the owner's picks from the three-round report: B5 option D: no level change; better held items and moves on Wallace's two weakest Pokémon and smarter switching, tuned to about 80%. Tried in the simulator first; the numbers go to the owner before it reaches dev.
- Dec 27, built and simulated: no level change. Wailord: Choice Scarf, Water Spout, Surf, Ice Beam, Earthquake. Seaking: Choice Band, Waterfall, Megahorn, Drill Run, Poison Jab. `Smart Switching` on. Simulated: 40 to 35%; forecast 81%, a change small enough to be partly chance. Two milder item choices moved nothing (38 and 39%). Checks: see BAL-006.
