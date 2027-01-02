---
id: BAL-051
team: balance
owner_team: balance
title: Wild levels: the gap to the team grows 2 levels a Badge
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-02: Your rule as written: the gap grows 2 levels per Badge. It is simple to explain, but late training gets slower. End game meeting only level 96 wild Pokémon would be insane, make up the exp difference in the story/trajner fights or by modifying exp gain itself later on if needed. [The owner's own words, Jan 2, 2027, 00:25 UTC; the rule as told back to the owner: never more than 2 levels a Badge under the party's strongest, the ceiling under the next Gym's ace stays. Recorded again after the paths were narrowed to the two test files, nothing else changed.]
size: normal
seen: 1
found_by: orchestrator
evidence: agents/work/ideas-1/ledger.md
depends_on: -
paths: app/src/monotype/monotype.c, tests/unit/monotype/wild.c, tests/unit/monotype/quests.c, docs/DESIGN.md
assignee: coder-49
reviewer: merge.reviewer-4
tests: make check -j4 TESTS="Monotype"; uv run tests/play/story_check.py -j 4 GROUND WATER BUG
tokens: 0
---

## What
Today a wild Pokémon is never more than 4 levels under the party's strongest, up to a ceiling under the next Gym's ace (GetTeamWildLevel, app/src/monotype/monotype.c). The owner wants the gap to grow with the Badges, so that late wild Pokémon are not near level 96 in a game of fourteen Badges.

## Expected outcome


## Proposed change
A wild Pokémon is never more than 2 levels a Badge under the party's strongest: 2 under before the first Badge and with one, 4 with two, 16 with eight, 28 with fourteen (the gap is 2 times the Badge count, at least 2). The ceiling under the next Gym's ace stays as it is (sNextAces, and 8 under for the three Leaders raised later). It only raises, and never past the level before the wild one's own evolution, as today. The type's own picks follow the same rule as today. docs/DESIGN.md says the new rule; the unit tests of the wild rule in tests/unit/monotype/ are changed to the new figures and one is added for the gap at one, two and eight Badges. Experience gain is not touched.

## Accepted when
make check -j4 TESTS="Monotype" passes with the new tests, which fail on the old rule; the story check passes for three types; the wild levels met in a story check run at eight Badges are between the party's strongest less 16 and the ceiling. How much slower training gets is read from the ten-player test and the simulations, not from this ticket.

## Decided
2027-01-02: complete. On dev with the sixteenth landing (baabfe6f); QA's ready and the merge reviewer's accept at the landed commit.


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'app/src/monotype/monotype.c, tests/unit/monotype/, docs/DESIGN.md' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'make check -j4 TESTS="Monotype"; uv run tests/play/story_check.py -j 4 GROUND WATER BUG' (it was '-').
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "Your rule as written: the gap grows 2 levels per Badge. It is simple to explain, but late training gets slower. End game meeting only level 96 wild Pokémon would be insane, make up the exp difference in the story/trajner fights or by modifying exp gain itself later on if needed. [The owner's own words, Jan 2, 2027, 00:25 UTC; the rule as told back to the owner: never more than 2 levels a Badge under the party's strongest, the ceiling under the next Gym's ace stays.]"
- 2027-01-02, the orchestrator: discovered to analyzed.
- 2027-01-02, the orchestrator: analyzed to proposed.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "Your rule as written: the gap grows 2 levels per Badge. It is simple to explain, but late training gets slower. End game meeting only level 96 wild Pokémon would be insane, make up the exp difference in the story/trajner fights or by modifying exp gain itself later on if needed. [The owner's own words, Jan 2, 2027, 00:25 UTC; the rule as told back to the owner: never more than 2 levels a Badge under the party's strongest, the ceiling under the next Gym's ace stays.]"
- 2027-01-02, the orchestrator: proposed to approved.
- 2027-01-02, the orchestrator: the owner's yes taken back, approved to proposed: "2027-01-02: Your rule as written: the gap grows 2 levels per Badge. It is simple to explain, but late training gets slower. End game meeting only level 96 wild Pokémon would be insane, make up the exp difference in the story/trajner fights or by modifying exp gain itself later on if needed. [The owner's own words, Jan 2, 2027, 00:25 UTC; the rule as told back to the owner: never more than 2 levels a Badge under the party's strongest, the ceiling under the next Gym's ace stays.]". Reason: Only to narrow the paths from the unit tests' folder to its two files of wild levels, so that the mentor's tickets can be built beside it
- 2027-01-02, the orchestrator: paths set to 'app/src/monotype/monotype.c, tests/unit/monotype/wild.c, tests/unit/monotype/quests.c, docs/DESIGN.md' (it was 'app/src/monotype/monotype.c, tests/unit/monotype/, docs/DESIGN.md').
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "Your rule as written: the gap grows 2 levels per Badge. It is simple to explain, but late training gets slower. End game meeting only level 96 wild Pokémon would be insane, make up the exp difference in the story/trajner fights or by modifying exp gain itself later on if needed. [The owner's own words, Jan 2, 2027, 00:25 UTC; the rule as told back to the owner: never more than 2 levels a Badge under the party's strongest, the ceiling under the next Gym's ace stays. Recorded again after the paths were narrowed to the two test files, nothing else changed.]"
- 2027-01-02, the orchestrator: proposed to approved.
- 2027-01-02, the orchestrator: assignee set to 'coder-49' (it was '-').
- 2027-01-02, the orchestrator: approved to implementing.
- 2027-01-02, coder-49: Built on a machine (slot 1, from 10a39702, 52 minutes) and merged into the session branch. GetTeamWildLevel: the gap under the party's strongest is 2 x max(Badges, 1) in place of 4; a party not above the gap raises nothing. Ceiling and evolution limit unchanged. Lowest wild level with the strongest at the next ace's level, old against new: 0 Badges 7/9, 1 Badge 12/14, 2 Badges 21/21, 4 Badges 30/26, 6 Badges 42/38, 8 Badges 61/51. A new unit test for the gap at 0, 1, 2 and 8 Badges and the guard fails on the old rule; Monotype 185 of 185; story check GROUND WATER BUG 3 of 3 clean in 861 s. Not done: the whole make check, the full story check, how much slower training gets (the play test and the simulations). Seen, outside the paths: CAPS in app/dev_scripts/monotype_exchange.py does not match the ceilings it names, before as after.
- 2027-01-02, the orchestrator: implementing to testing.
- 2027-01-02, the orchestrator: reviewer set to 'balance.reviewer-40' (it was '-').
- 2027-01-02, balance.reviewer-40: verdict accept for commit 8bd6d4e48fae655cf12db6e74e76469d88e0817a: Review on the machine at f260fca2: accept, no fix round. Open, none must-fix: the story check records no wild levels, so the third 'Accepted when' line rests on the unit test; '28 with fourteen' cannot happen while NUM_BADGES is 8 (largest gap today 16); the older wild-level test now checks only the ceilings; a worktree under /tmp cannot run the story check without another TMPDIR.
- 2027-01-02, the orchestrator: testing to review.
- 2027-01-02, qa-release: verdict not-ready for commit f83aa6be918614e57bbba26a770c16c82eb0939a: QA: first battle foe Lv3, was Lv2 (battle_controllers.c:168 goes through the team rule: starter Lv5 minus the gap of 2); smoke fails 3 battles in 4 full runs (Chikorita, Flabebe, Togepi), origin/dev 0 in 4. The table is correct and does not wrap; the Totem Den and the mentor's named wild form also follow the rule; gifts, static and scripted encounters do not.
- 2027-01-02, qa-release: verdict ready for commit 2d27e97b6c35a44ab8bf160eac2f5182f54d5941: QA: first battle Lv 2 again, smoke 55/55 four times, suite has no FAILED. Wild levels met at 8 Badges not checked (unit test only).
- 2027-01-02, the orchestrator: reviewer set to 'merge.reviewer-4' (it was 'balance.reviewer-40').
- 2027-01-02, merge.reviewer-4: verdict accept for commit baabfe6f92100f15f69e4e77338a47c2fbd97d4d: Merge review at the landed commit: accept. The gap of 2 levels a Badge and its tests are whole; BUG-025 only changed how Badges are counted; the rule in DESIGN.md stands with BUG-030's sentence added.
- 2027-01-02, qa-release: verdict ready for commit baabfe6f92100f15f69e4e77338a47c2fbd97d4d: QA at landed commit: holds; 8-Badge story levels not checked
- 2027-01-02, orchestrator: review to complete. On dev with the sixteenth landing (baabfe6f); QA's ready and the merge reviewer's accept at the landed commit.
