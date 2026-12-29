---
id: BAL-022
team: balance
owner_team: balance
title: The opening feels too easy: a starter goes from Lv5 to Lv9 by the end of the first rival fight
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 1
found_by: the owner, playing 1.0, Dec 28
evidence: Starly Lv5 to Lv9 after the Route 103 fight. Worked out from the game's formula: Birch's rescue, 2 wild battles and the rival's Lv5 starter give Lv8 to 9 with the double experience below the next Gym's ace (GetMonotypeExp), Lv7 to 8 at 1.5 times, Lv7 without it (Emerald's own pace). Round 4: 89% won this fight first try; players reached Roxanne at Lv14.2 against an ace of 11 to 13 and 84% won first try. Options put to the owner: keep; 1.5 times; start the double only once the Pokedex is in hand; no double.
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 150969
---

## What


## Proposed change


## Log
- Dec 28, the owner: B. One and a half times instead of double; the levels where it stops stay.
- Dec 28, the owner, on second thought: no boost at all ("return the exp gain to base emerald instead of 1.5"). The early boost goes; the rest of the experience rules (scaled by level, the Exp. Share) stay.
- Dec 28, coder: the boost is gone (GetMonotypeExp and its line in battle_script_commands.c removed; the base's function is as the base has it). The test (no extra experience below the ace with no Badge) failed with 1.5 (151 against 101). docs/DESIGN.md with it. showcase/index.html:395 still says "double experience" (the owner's wording). The simulator's levels for Roxanne and Brawly (sim.c, 13 and 18) were set "a level higher for the double experience": numbers left as they are, the comment says so.
