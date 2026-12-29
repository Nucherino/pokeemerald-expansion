---
id: BAL-006
team: balance
owner_team: balance
title: Roxanne and Brawly one level lower
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 77
found_by: the look after 18 finished games (Dec 24)
evidence: agents/results/balance_all54.md, agents/results/bosses_all54.csv, agents/results/balance_r3x54.md
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 36637
---

## What
Won on the first try by 3 of 7 and 4 of 7 players after the last change; wild battles before them had already fallen from 50 to 28 and from 32 to 14.

In the 54 games of all54: Roxanne 34 of 54 first tries (63%), Brawly 26 of 54 (48%), against the 81 to 91% that Gyms 1 to 3 had before (docs/DESIGN.md). Brawly by matchup: good 11/15, neutral 10/24, bad 5/15. After a loss the median training is 19 min (Roxanne) and 22 min (Brawly); 15 of the 28 Brawly losses took over 20 min. Players arrive level with the ace (strongest Pokemon 1 above, average 0 to 0.5 above).

## Proposed change
Options: A leave (your measure of about 20 minutes a loss is about met). B Brawly's team one level lower (ace 19 to 18). C one level lower at Roxanne and Brawly. D one level lower only for the types each Leader beats.

None of these options was simulated or played. Numbers: agents/results/balance_all54.md and bosses_all54.md (54 games, three starters for each of 18 types).

## Log
- Dec 24: the owner did not pick it. Open it again if players keep asking.
- Balance round on all54: players kept losing here, so reopened as the Log of Dec 24 said.
- Round 2 (r2x54), agents/results/balance_r2x54.md: Roxanne 36/51 (71%), Brawly 33/51 (65%), levels as in round 1. Both rounds: Roxanne 70/105 (67%), Brawly 59/105 (56%; good 73, neutral 52, bad 44). Still below 81-91. Recommendation: option B (Brawly one lower, about +5 points by the level fit); leave Roxanne.
- Round 3 (r3x54), agents/results/balance_r3x54.md: Both kinds pooled over three rounds: Roxanne mean 65 (explorers 58, flyers 72), Brawly 58 (52, 65), against 81-91. The next try wins 53 of 55 and 50 of 66, about 20 min a loss. No small change reaches 81 (4 to 6 levels by the fit). Recommendation: accept about 60-65 for Gyms 1-2, or Brawly one lower (about +5).
- Dec 26, the owner's picks from the three-round report: B1 option D: Roxanne's and Brawly's teams two levels lower (about 75% and 68% expected). Tried in the simulator first; the numbers go to the owner before it reaches dev.
- Dec 27, built and simulated: Roxanne, Brawly and the nine trainers in their Gyms two levels lower (aces 11 and 16). The limits for double experience and wild levels stay at 13 and 18, so a team arrives as before. Simulated, all types: Roxanne 79 to 98%, Brawly 79 to 94%; forecast for real players 83% and 73%. Checks for the whole batch: `make -j4` clean, `make check` 5757 passed of 6195 (no failure; the rest are to-do, known or expected ones), smoke 55/55, `check_sets.py` and `docs_check.py` clean; no story check, nothing played.
