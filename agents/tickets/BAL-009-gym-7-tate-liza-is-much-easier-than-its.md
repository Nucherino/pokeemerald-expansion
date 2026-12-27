---
id: BAL-009
team: balance
title: Gym 7, Tate & Liza, is much easier than its target
status: approved
needs_owner: yes
size: normal
seen: 111
found_by: balance lead
evidence: agents/results/balance_all54.md, agents/results/bosses_all54.csv, agents/results/balance_r3x54.md
tokens: 0
---

## What
First tries won: 44 of 54 (81%). By matchup: good 12/12 (100%, target 70), neutral 28/36 (78%, target 55), bad 4/6 (67%, target 40). The player's strongest Pokemon is 2 above the ace (50.6 on average), the team average 1.3 below. A loss costs a median 9 min. Some reviews call it a fair, fun fight.

## Proposed change
Options: A leave. B both aces and team one level up. C two levels up. D same levels, stronger moves or held items as was done for Juan. The type shifts for the bad matchups may need to stay.
None of these options was simulated or played. Numbers: agents/results/balance_all54.md and bosses_all54.md (54 games, three starters for each of 18 types).


## Log
- Balance round on all54: filed from the digest. Nothing built.
- Round 2 (r2x54), agents/results/balance_r2x54.md: 30/50 (60%): good 11/12, neutral 17/32, bad 2/6; players 2 levels lower (levels explain about 8 of the 24 points). Both rounds 74/104 (71%): good 96, neutral 66, bad 50. Neutral and bad are near or above target only by 10; good is far above in both. Recommendation: new option E, one level up only for Bug, Dark, Ghost and Steel. Options B and C for everyone would push a low-level player's bad matchup under 40.
- Round 3 (r3x54), agents/results/balance_r3x54.md: Three rounds: mean 72 against about 57; good matchups 34/36 (Dark 9/9, Bug 9/9, Ghost 8/9, Steel 8/9), neutral 67, bad 50. Recommendation: one more level for Dark, Bug, Ghost and Steel only (they are at +2 or 0 today); smarter switching AI is an untried alternative.
- Dec 26, the owner's picks from the three-round report: B2 option E: Tate & Liza one level up against Dark, Bug, Ghost and Steel teams, and smarter switching and target picks for the two of them. Tried in the simulator first; the numbers go to the owner before it reaches dev.
- Dec 27, the owner on the simulated forecast of about 69% (hoped 57 to 62): "Leave Tate and Liza around 69%." The orchestrator leaves the game's pair-thinking flag out (it froze battles in two ways, one patch has no test, no measurable gain) and keeps the switching.
