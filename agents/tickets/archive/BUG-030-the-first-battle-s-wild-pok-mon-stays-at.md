---
id: BUG-030
team: bugs
owner_team: engineering
title: The first battle's wild Pokémon stays at Lv. 2 under the new wild level rule
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: qa-release
evidence: QA of the sixteenth batch at f83aa6be: the first battle's foe is Lv. 3, was Lv. 2; smoke fails 3 battles in 4 full runs
depends_on: -
paths: app/src/wild_encounter.c, app/src/battle_controllers.c, tests/unit/monotype/first_battle.c, docs/DESIGN.md
assignee: coder-54
reviewer: merge.reviewer-4
tests: make -j4; make check -j4 TESTS="Monotype"; uv run tests/play/smoke.py -j 4
tokens: 0
---

## What
BAL-051 made the gap under the party's strongest 2 levels a Badge. The first battle (the wild Pokémon that chases Prof. Birch) is created through the same rule (app/src/battle_controllers.c, CreateWildMon(GetMonotypeFirstBattleMon(), 2)), so with a Lv. 5 starter it is now Lv. 3, and was Lv. 2. The smoke test then loses battles that it won: 3 failed in 4 full runs (Chikorita, Flabébé, Togepi, the starter at 1 to 3 HP), against 0 in 4 on dev.

## Expected outcome
The first battle's wild Pokémon is Lv. 2 for every type, as before BAL-051. The rule is unchanged everywhere else.

## Proposed change
Keep the first battle out of the team's wild level rule (where the hack's code can do it: in app/src/monotype/, by the first battle's flag; a change to the base's file stays small and says why). Look for any other scripted or story encounter that is created through the rule and changed level with BAL-051 at no Badge (read the callers of the rule), and say what you found; change none of them beyond the first battle without saying so in the report. Nothing else of BAL-051 changes.

## Accepted when
A unit test in tests/unit/monotype/wild.c creates the first battle's Pokémon with a Lv. 5 starter and finds Lv. 2; it fails at the ticket's start. The smoke test passes 55 of 55 in two full runs (uv run tests/play/smoke.py -j 4). The Monotype tests pass.

## Decided
2027-01-02: complete. On dev with the sixteenth landing (baabfe6f); QA's ready and the merge reviewer's accept at the landed commit.


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'app/src/monotype/monotype.c, app/src/battle_controllers.c, app/src/wild_encounter.c, app/include/monotype.h, tests/unit/monotype/wild.c, docs/DESIGN.md' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'make -j4; make check -j4 TESTS="Monotype"; uv run tests/play/smoke.py -j 4' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, orchestrator: proposed to approved. A bug fix: BAL-051 changed the first battle's level, which the owner's rule did not ask for and QA found by a failing smoke test. It restores what the game did before.
- 2027-01-02, the orchestrator: assignee set to 'coder-54' (it was '-').
- 2027-01-02, the orchestrator: paths set to 'app/src/wild_encounter.c, app/src/battle_controllers.c, tests/unit/monotype/first_battle.c, docs/DESIGN.md' (it was 'app/src/monotype/monotype.c, app/src/battle_controllers.c, app/src/wild_encounter.c, app/include/monotype.h, tests/unit/monotype/wild.c, docs/DESIGN.md').
- 2027-01-02, orchestrator: Paths narrowed so that it can be built beside BUG-025, which holds monotype.c, monotype.h and tests/unit/monotype/wild.c: the fix goes where the first battle's Pokémon is created (CreateWildMon in app/src/wild_encounter.c or its call in app/src/battle_controllers.c; a small change to the base's file with its why in a comment), and the test goes in a new file, tests/unit/monotype/first_battle.c, where 'Accepted when' says wild.c.
- 2027-01-02, orchestrator: approved to implementing.
- 2027-01-02, the orchestrator: reviewer set to 'bugs.reviewer-33' (it was '-').
- 2027-01-02, coder-54: Built on a builder machine (slot 5) in 17 minutes: app/src/battle_controllers.c creates the first battle's Pokémon with CreateScriptedWildMon, which the wild level rule does not raise; the rule itself is unchanged. New test tests/unit/monotype/first_battle.c (every type: Lv. 2; the next ordinary wild one is still raised to 3) fails before the change (EXPECT_EQ(3, 2)). Monotype tests 187 of 187; smoke 55 of 55 twice. No other scripted or story encounter goes through the rule and changed at no Badge (read from the callers, not played). Not run: the whole unit suite, the story check. Report: agents/results/builds/BUG-030.from-c1d4ea03.json.
- 2027-01-02, bugs.reviewer-33: verdict accept for commit 9862a0ce7355cd820cfa4d4425e6ec99a41cd7f8: Accept, no fix round. Open notes: CreateScriptedWildMon differs from CreateWildMon beyond the level (no Pokéblock feeder nature check, the static-encounter origin for Synchronize and Cute Charm; with today's settings nature and gender are spread the same); the test stands in first_battle.c, as the Log says.
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, qa-release: verdict ready for commit 2d27e97b6c35a44ab8bf160eac2f5182f54d5941: QA: Lv 2 read for 4 types, smoke 55/55 four times, test fails on the old code.
- 2027-01-02, the orchestrator: reviewer set to 'merge.reviewer-4' (it was 'bugs.reviewer-33').
- 2027-01-02, merge.reviewer-4: verdict accept for commit baabfe6f92100f15f69e4e77338a47c2fbd97d4d: Merge review at the landed commit: accept. Its code, test and sentence in DESIGN.md are unchanged.
- 2027-01-02, qa-release: verdict ready for commit baabfe6f92100f15f69e4e77338a47c2fbd97d4d: QA at landed commit: holds
- 2027-01-02, orchestrator: review to complete. On dev with the sixteenth landing (baabfe6f); QA's ready and the merge reviewer's accept at the landed commit.
