---
id: BAL-037
team: balance
owner_team: balance
title: Two wild picks of three types cannot reach their last form: Galarian Slowpoke and the counterfeit Poltchageist
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-31: The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's words of the same evening to the question whether the ticket may also change the item table: 'Yes BAL can change app/src/data/items.h.'
size: small
seen: 1
found_by: The balance lead, round ideas-1
evidence: app/src/monotype/data/wild_lists.h, lines 94 (Ghost), 138 (Grass) and 160 (Psychic); app/src/data/pokemon/species_info/gen_1_families.h, lines 10867 and 10869, and gen_9_families.h, line 7585 (the evolutions by item); app/src/shop_criteria.c, `GetEvoItemShopBadges` (none of the three); app/src/monotype/data/gym_advice.h, line 152; agents/results/ideas-1/audit/balance-1-rosters-and-growth.md, line 51 and findings row 11; agents/results/ideas-1/review-balance.md; agents/results/ideas-1/review-balance-another-team.md; agents/results/ideas-1/qa-balance-and-engineering.md
depends_on: -
paths: app/src/shop_criteria.c, app/data/scripts/tm_shop.inc, tests/unit/monotype.c, app/src/data/items.h
assignee: coder-3
reviewer: merge.reviewer
tests: make -j4; make check -j4; python3 agents/sim/check_sets.py
tokens: 0
---

## What
Galarian Slowpoke evolves with a Galarica Cuff or Wreath, the counterfeit Poltchageist with an Unremarkable Teacup. In the game's code and data the three items stand only in the item table, the icon table and those evolution lines: no shop list, no map, no script, no held item of a wild Pokemon and no pickup table names them (my search and both reviews'; nobody tried it in the game). The two lines are wild picks of three types, Ghost, Grass and Psychic, and stand in the exchange lists too. The mentor advises Galarian Slowpoke to Psychic with the Dig TM, so a player who follows him raises a Pokemon that stays in its first form. Ghost, Grass and Psychic are three of the four types that lost most first tries in the last play round.

The first review's scan of 42 evolution items found two more with no shop, map or script: the Prism Scale (Feebas) and the Oval Stone (Happiny). The files show other ways for both: Feebas also evolves at high beauty, and the Oval Stone is a held item of the wild Chansey line and stands in the mining game's tables. Whether a player can use any of these ways in this game was not checked.

## Expected outcome
Every Pokemon a type can catch or be given can reach its last form with what the game gives. Three types gain a last form; no other type changes. It holds under A, B and C.

## Proposed change
The clerk who sells evolution items by Badge sells the three items from the Badge at which the lines are caught. For the Prism Scale and the Oval Stone one look in the game first: if no other way works, the clerk sells them too. Cost: three to five rows of a list and a test. Risk: none seen; the last forms come no earlier than other evolutions by item. It is also the first cheap step for Grass, whose Sinistcha cannot be had today.

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** Fault confirmed: the three items appear only in evolution lines and item tables; the clerk has none of them. Review should-fix points are put right. Should-fix before the yes: 'no other type changes' and 'Risk: none seen' are wrong. app/src/monotype/teams.c (Evolve, about lines 146 to 170) treats an item no shop sells as owned, so Wally, the rival and the simulator's player teams evolve these from Lv10 today; a Badge number for the three changes those teams, including a Psychic rival for a Poison player. Say so, as it is a boss change. Also, a test inside the game cannot search maps and scripts: name the shop list plus a written list of exceptions.

## Accepted when
A unit test finds, for every wild, starter, exchange and legendary pick whose evolution needs an item, that item in a shop list, on a map or in a script, or another way of the same evolution that the test names with its reason; it also fails on an evolution that needs another species or another type in the party; `python3 agents/sim/check_sets.py` stays clean.

## Decided
2027-01-01: complete. On dev with the tenth landing (Jan 1, 2027, merge commit 07fefe21): accepted by its reviewer on its own branch, confirmed whole in the merged state by a second reviewer, found ready by QA at the batch's tip, every check of the push gate passed.


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-balance.md.
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2026-12-31, orchestrator: the owner's yes taken back, approved to proposed: "2026-12-31: The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064". Reason: the orchestrator's fault of order: the yes was recorded while the field tests was empty, and the tool holds that field still under a yes. Taken back on the owner's Yes of Dec 31, 2026, only to name the tests; Title, What and Accepted when are as the owner saw them.
- 2026-12-31, the orchestrator: tests set to 'make -j4; make check -j4; python3 agents/sim/check_sets.py' (it was '-').
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2026-12-31, the orchestrator: assignee set to 'coder-3' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, coder-3: built on t/BAL-037 as 1aa4834d, and not whole yet: the three items also need the line '.shopCriteriaFunc = ShopCriteria_EvoItemUnlocked' in app/src/data/items.h, which is not among the ticket's paths; without it the clerk sells them from the start, and two tests fail. The patch of three lines waits in the builder's scratch folder. Cuff, Wreath and Teacup at 2 Badges, when both lines turn wild. Prism Scale not added (Feebas evolves by Beauty; Lilycove's Pokéblocks) and Oval Stone not added (wild Chansey holds it, for Normal after Badge 7): from the files only. Teams that change: none in 144 cells of type and fight over 24 seeds. The new test fails before (Poltchageist, Slowpoke; 8 found) and passes with the patch; with the patch in a scratch copy the whole make check passed 5835, failed 0. In the worktree make -j4, docs_check, tools_check and check_sets pass. Outside the ticket: no Sweet can be had, so Milcery never evolves.
- 2026-12-31, orchestrator: implementing to approved. it waits for the owner's word on one more path (app/src/data/items.h, three lines); its branch stands
- 2026-12-31, orchestrator: the owner's yes taken back, approved to proposed: "2026-12-31: The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'". Reason: the owner allowed one more path on Dec 31, 2026 ('Yes BAL can change app/src/data/items.h.'); under a recorded yes the paths can only lose entries, so the yes is taken back, the path added and the yes recorded again with the owner's words
- 2026-12-31, the orchestrator: paths set to 'app/src/shop_criteria.c, app/data/scripts/tm_shop.inc, tests/unit/monotype.c, app/src/data/items.h' (it was 'app/src/shop_criteria.c, app/data/scripts/tm_shop.inc, tests/unit/monotype.c').
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's words of the same evening to the question whether the ticket may also change the item table: 'Yes BAL can change app/src/data/items.h.'"
- 2026-12-31, orchestrator: proposed to approved.
- 2026-12-31, orchestrator: approved to implementing.
- 2027-01-01, coder-3: second commit d5ce55e9 on 1aa4834d: the three lines in app/src/data/items.h, on the owner's word. make -j4 ok; Monotype tests 153 of 153; make check 5835 of 6273 passed, 0 failed (393 to do, 18 known failing, 18 assumptions failed); check_sets exit 0; docs_check and tools_check clean. The new test failed before (8 found) and passes; the Badge-gate test passes. Teams that change: none, the 144 cells run again with the patch are the same.
- 2027-01-01, orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'balance.reviewer' (it was '-').
- 2027-01-01, balance.reviewer: verdict accept for commit d5ce55e91454b5ce7e7c187a961d233177105422: accept, for 1aa4834d and d5ce55e9 together (the first alone fails two tests, as its message says). Monotype 159 of 159 with the change; with the non-test changes reverted the reach test and the Badge-gate test fail. No boss team can differ; the team builder reads only the Badge gate. Should-fix for the orchestrator: Milcery (Fairy) still cannot evolve, as no Sweet can be had; the test excepts the seven Sweets openly; a follow-up ticket for the owner. Notes: showcase/data.js is stale after this; the test counts a sold held item on a trade evolution as met; Stern gives only one of Tooth or Scale. Whole make check, docs, tools and story checks not rerun by the reviewer.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit 753649e29b53f0bd7a0a42ad12de308edf67011d: QA of the batch at its tip: the clerk holds the three items to 2 Badges; the two tests fail without the change; check_sets is silent. Milcery still cannot evolve (BAL-047, for the owner). Report: agents/work/ideas-1/reviews/qa-batch11.md
- 2027-01-01, the orchestrator: reviewer set to 'merge.reviewer' (it was 'balance.reviewer').
- 2027-01-01, merge.reviewer: verdict accept for commit 753649e29b53f0bd7a0a42ad12de308edf67011d: Review of the merged state QA checked (753649e29b): the change its first reviewer accepted is there whole and unaltered; every other hunk on the ticket's paths is another ticket's: unit tests added by ANI-037, TXT-038, UI-033 and ANI-036. No merge between the accepted commit and this one has a combined hunk. Read only; no test was run for this word.
- 2027-01-01, the orchestrator: review to complete. On dev with the tenth landing (Jan 1, 2027, merge commit 07fefe21): accepted by its reviewer on its own branch, confirmed whole in the merged state by a second reviewer, found ready by QA at the batch's tip, every check of the push gate passed.
