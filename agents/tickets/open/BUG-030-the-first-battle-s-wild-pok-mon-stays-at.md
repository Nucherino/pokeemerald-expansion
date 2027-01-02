---
id: BUG-030
team: bugs
owner_team: engineering
title: The first battle's wild Pokémon stays at Lv. 2 under the new wild level rule
status: approved
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: qa-release
evidence: QA of the sixteenth batch at f83aa6be: the first battle's foe is Lv. 3, was Lv. 2; smoke fails 3 battles in 4 full runs
depends_on: -
paths: app/src/monotype/monotype.c, app/src/battle_controllers.c, app/src/wild_encounter.c, app/include/monotype.h, tests/unit/monotype/wild.c, docs/DESIGN.md
assignee: -
reviewer: -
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
