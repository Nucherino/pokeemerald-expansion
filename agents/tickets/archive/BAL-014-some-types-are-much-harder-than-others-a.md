---
id: BAL-014
team: balance
owner_team: balance
title: Some types are much harder than others at single early Gyms
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 68
found_by: balance lead
evidence: agents/results/balance_all54.md, agents/results/bosses_all54.csv, agents/results/balance_r3x54.md
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 273671
---

## What
Types that lost all 3 first tries with long training (minutes per losing game): Ground at Brawly (26, 52, 15), Poison at Roxanne (19, 42, 25), Dragon at Flannery (26, 22, 32), Steel at Brawly (35, 23, 21), Grass at Winona (9, 14, 37), Fire at Brawly (10, 20, 38), Dark at Brawly (11, 29, 30). Over the whole game Grass lost 13 of 39 first tries and trained 353 min in all, Dark 298, Poison 261; Rock 78, Flying 93. Dragon at Flannery is a good matchup on paper and still 0 of 3, 2 to 4 levels under her ace.

## Proposed change
Options: A leave (every type did get through). B one more level of relief for these type and Gym pairs (never more than four down). C give these types an answer earlier: a wild Pokemon or TM before that Gym. D B for the worst three only (Ground and Steel at Brawly, Poison at Roxanne).
None of these options was simulated or played. Numbers: agents/results/balance_all54.md and bosses_all54.md (54 games, three starters for each of 18 types).


## Log
- Balance round on all54: filed from the digest. Nothing built.
- Round 2 (r2x54), agents/results/balance_r2x54.md: Both rounds, Gym pairs lost 6/6: Grass at Winona, Ice at Norman; 5/6: Dark and Fairy at Winona, Dragon and Ice at Flannery, Fire at Roxanne, Fire, Grass and Steel at Brawly. Chance alone would give 2 or 3 such pairs, there are 10. Ground at Brawly and Poison at Roxanne are now 4/6. Recommendation: option B for these pairs, the two 6/6 first. Whether each already has four levels of relief was not checked.
- Round 3 (r3x54), agents/results/balance_r3x54.md: Three rounds: 7 Gym pairs lost 7 or more of 9 (chance about 2): Grass Winona 8/9, Dark Winona, Dragon Flannery, Fire Brawly, Ice Flannery, Ice Norman, Poison Juan 7/9. Five of them carry a level bump today (Winona Grass and Dark +2, Flannery Dragon +2, Norman Ice +1, Juan Poison +1). Recommendation: set those to 0; then look at Ice at Flannery and Fire at Brawly.
- Dec 26, the owner's picks from the three-round report: B7 option B: the added levels off for the five pairs (Winona against Grass and Dark, Flannery against Dragon, Norman against Ice, Juan against Poison). Tried in the simulator first; the numbers go to the owner before it reaches dev.
- Dec 27, built and simulated: added levels off: Winona against Grass and Dark, Flannery against Dragon, Norman against Ice, Juan against Poison. Simulated: Grass 62 to 88%, Dark 71 to 83, Dragon 31 to 58, Ice 67 to 77; Poison 25 to 25, as Juan's team went up a level for everyone (BAL-010). Checks: see BAL-006.
