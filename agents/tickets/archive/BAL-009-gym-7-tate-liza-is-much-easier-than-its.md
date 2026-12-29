---
id: BAL-009
team: balance
owner_team: balance
title: Gym 7, Tate & Liza, is much easier than its target
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 111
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
- Dec 27, built and simulated: one level up against Dark, Ghost and Steel (now 3) and Bug (now 1); `Smart Switching` and `Deep Partner Thinking` on. Simulated: the four types 62 to 50%, all types 52 to 50%; forecast 69%, over the 57 to 62 aimed at. The pair setting froze battles: a move list read past its fourth move, and a pair was left without a move when the score against the ally was the one compared. Both corrected in `battle_ai_main.c`, then 864 fights without a freeze; the first has a test, the second only those fights. Checks: see BAL-006.
- Dec 27, the owner: leave Tate & Liza around 69%. The levels and `Smart Switching` stay. `Deep Partner Thinking` is out again, with its corrections to `battle_ai_main.c` and its test: 2 to 3 points under today with it, 3 without it, so no gain.
  What was found in the flag, for a report to the base project (pokeemerald-expansion 1.18.1, `src/battle_ai_main.c`), both ending in a double battle that never goes on:
  (1) `BattleAI_DeepPartnerThinking` walks the ally's moves with `allyMoves[allyIndex] != MOVE_NONE` and no bound, so a Pokémon with four moves is read on into its IVs and those numbers are used as moves. In a test: two opponents with four moves each and IVs of 25 (with other IVs it can pass unseen) give "invalid move: 59193". Correction: also `allyIndex < MAX_MON_MOVES`.
  (2) `ChooseMoveOrAction_DoublesDeep` compares combinations by `gAiThinkingStruct->score[interimAction.moveIndex]`, but by then that array holds the score against the last battler looked at (often the ally), not the chosen target. When it is 0 for all, no move is chosen: `GetMoveIndex(MOVE_NONE)` gives 4, and the partner reads its ally's move from slot 4. Seen late in a fight (Medicham beside Grumpig, turn 6); no unit test reproduced it. Correction: compare `gAiBattleData->finalScore[battlerAtk][interimAction.target][interimAction.moveIndex]`, and fall back to `ChooseMoveOrAction_Doubles` when nothing scored. With both, 864 fights ran without a freeze.
  Without the flag: with `sim.py` all types 49% (180 fights), Dark, Bug, Ghost and Steel 55% (96); an earlier run 49% and 49% (432 and 96). With it 50% and 50%. The forecast stays about 69%.
  Checks: `make -j4` clean, `make check` 5760 passed of 6198 with no failure, smoke 55/55, `check_sets.py` and `docs_check.py` clean; nothing played.
