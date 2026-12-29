---
id: BAL-010
team: balance
owner_team: balance
title: Gym 8, Juan, is easier than its target, most for bad matchups
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 108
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
First tries won: 43 of 54 (80%). Good 8/9 (89%, target 70), neutral 22/30 (73%, target 55), bad 13/15 (87%, target 40). The brief's single figure for Juan is about 55%. The player's strongest Pokemon is 3 above the ace (57), the average 0.8 below. A loss costs a median 15 min. The bad-matchup types (Fire, Ground, Ice, Rock, Steel) now do better than neutral ones, after the relief of BAL-008. Several reviews also complain that his Hyper Potions make the fight a stall.

## Proposed change
Options: A leave. B one level up for everyone. C give back one level of relief to the five bad-matchup types only. D both B and C. Juan already went two levels up in BAL-008.
None of these options was simulated or played. Numbers: agents/results/balance_all54.md and bosses_all54.md (54 games, three starters for each of 18 types).


## Log
- Balance round on all54: filed from the digest. Nothing built.
- Round 2 (r2x54), agents/results/balance_r2x54.md: 31/49 (63%): good 7/9, neutral 16/26, bad 8/14; players 1.9 levels lower (about 8 of the 16 points). Both rounds 74/103 (72%): good 83, neutral 68, bad 72, against about 55. Recommendation: option C (bad-matchup types only; about 5 points on that group).
- Round 3 (r3x54), agents/results/balance_r3x54.md: Three rounds: mean 71 against about 55; good 85, neutral 65, bad 73. A Mega did not move it (68% with and without). Recommendation: one level back for types winning 8 or 9 of 9 (Flying, Ice, Grass, Electric, Ghost, Psychic), take Poison's +1 off (2/9); about 2 points on the mean. Closing the gap needs about 3 levels or smarter AI (not simulated).
- Dec 26, the owner's picks from the three-round report: B3 option D: Juan one level up for everyone; one level of relief taken back from the types that win 8 or 9 of 9 (Flying, Ice, Grass, Electric, Ghost, Psychic); Poison's added level off. No smarter play here (the owner said no to idea I3). Tried in the simulator first; the numbers go to the owner before it reaches dev.
- Dec 27, built and simulated: the team one level up (ace 59), one level of relief off Flying, Ice, Grass, Electric and Ghost; Psychic had none and is at +1; Poison's added level off. Simulated: all types 16 to 9%, the six 16 to 8%; forecast 65%. Checks: see BAL-006.
