---
id: BAL-036
team: balance
owner_team: balance
title: The mentor's advice stays as strong as it is from Gym 4; its two weaker forms are measured only if the owner wants one
status: implementing
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-31: The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'
size: small
seen: 1
found_by: The balance lead, round ideas-1
evidence: agents/results/ideas-1/checks.md, lines 37 to 38 and 217 to 221; agents/results/ideas-1/audit/balance-1-rosters-and-growth.md, lines 53 to 74 and findings rows 4 to 6; agents/results/ideas-1/research/balance-level-and-league.md, part 5; agents/results/bosses_r5b.csv; agents/results/ideas-1/review-balance.md; agents/results/ideas-1/review-balance-another-team.md; agents/results/ideas-1/qa-balance-and-engineering.md
depends_on: -
paths: app/dev_scripts/monotype_gym_advice.py, app/src/monotype/data/gym_advice.h
assignee: coder-83
reviewer: -
tests: python3 tests/docs_check.py
tokens: 0
---

## What
The owner asked whether advice should count for less from about Gym 4, as rosters grow. The evidence does not support it. Full advice against none is worth 8 to 14 points at level from Flannery to Juan and 16 to 28 points to a team that is behind (about 1,080 fights a boss and advice; the first review recomputed both). From Gym 4 most types have six or more answers of their own, but the number of answers does not explain what advice is worth (one audit's script, not stored, so it cannot be run again). Four types still have three answers or fewer at Gym 4, two at Gym 6, three at Gym 8.

The played games give a second reason: from Gym 4 on most players are the player who is behind. At the first try the party stood three or more levels under Flannery's ace in 48 of 54 games and under Winona's in 41 of 54 by the second review's count (44 and 38 by mine, with the party's median level); agents, before Dec 29, and those aces have changed since.

No hack was found that fades its help (none of about ten read). What players describe (a handful of posts, partly on official games): little before the first try, more after a loss, which the game does. The League's own advice was never measured: there is none.

## Expected outcome
Advice keeps protecting the player who is behind and the types with few answers. It holds under A, B and C: each keeps the mentor.

## Proposed change
Three choices for the owner.
1. Keep it as it is. No cost.
2. From Flannery on the mentor names one Pokemon, not two or three.
3. From Flannery on he names Pokemon and no TM.

I would pick 1. If the owner wants 2 or 3, the simulator has both as switches and measures them first, one at a time: `python3 agents/sim/calibration/plan.py --lever advised=1 --first 60 --bosses FLANNERY_1 NORMAN_1 WINONA_1 TATE_AND_LIZA_1 JUAN_1` (printed today: 48,600 fights, 5.4 hours by the planner's own rate), the same with `--lever advised_tm=0`, and the base on the same build. A first pass of 20 would give a type about 20 fights a level step, too few to judge it. Before Dec 29 these switches cost 1 to 2 points at these Gyms.

A fourth idea stays on the owner's list, unmeasured: from Gym 4 the mentor names the danger, not the answer. It is the only one that speaks to a reason players give for stopping a hack, one team or move forced on them; no switch measures it and it means about 90 new lines.

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** The recommended choice builds nothing, and the review accepted it. Planner call re-run: 48,600 fights, 5.4 hours. The 44 and 38 of 54 recount exactly. Should-fix before a yes to choice 3 (no TM): app/src/monotype/mentor.c builds '<Pokemon> from <route> can learn <TM>' and 'the Mart sells that TM', so it and the advice tests in tests/unit/monotype.c would change, and neither is in paths. Choice 2 fits the paths.

## Accepted when
The owner has chosen. For 2 or 3: in the what-if's table the types with three or fewer answers at Gyms 4, 6 and 8, pooled to at least 250 fights a pool, do not fall under their band, the cells below level stay inside theirs, and no single type is judged on fewer than 60 fights.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-balance.md.
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2026-12-31, orchestrator: the owner's yes taken back, approved to proposed: "2026-12-31: The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064". Reason: the orchestrator's fault of order: the yes was recorded while the field tests was empty, and the tool holds that field still under a yes. Taken back on the owner's Yes of Dec 31, 2026, only to name the tests; Title, What and Accepted when are as the owner saw them.
- 2026-12-31, the orchestrator: tests set to 'python3 tests/docs_check.py' (it was '-').
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2026-12-31, orchestrator: The owner's yes named no choice of the three. Read as the lead's pick, choice 1: the advice stays as it is, nothing is built and nothing is measured. Told to the owner on Dec 31, 2026 with the offer to name another.
- 2027-01-02, the orchestrator: assignee set to 'coder-83' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
