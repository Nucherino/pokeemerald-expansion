---
id: BUG-027
team: bugs
owner_team: engineering
title: Two rematch teams send one species twice: Wattson's and Flannery's
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: BUG-027 Fix both [the owner's own words, Jan 1, 2027, 21:41 UTC; option 1 as asked: Wattson's in code; for Flannery one of three replacements for the second Magcargo; the two exceptions leave the test] and, at 21:59 UTC: Coalossal [the owner's pick of the replacement]. Recorded again after the tests field was filled in, nothing else changed.
size: normal
seen: 1
found_by: orchestrator
evidence: agents/results/builds/BAL-038.from-f97951e2.json
depends_on: -
paths: app/src/monotype/monotype.c, app/src/monotype/data/bosses.h, app/src/data/trainers.party, tests/unit/monotype/bosses.c, docs/DESIGN.md
assignee: coder-48
reviewer: merge.reviewer-4
tests: make check -j4 TESTS="Monotype"; uv run tests/play/story_check.py FIRE ELECTRIC
tokens: 0
---

## What
Found by the builder of BAL-038's fix round (Jan 1, 2027). Wattson's rematch (TRAINER_WATTSON_5) sends Lanturn and Emolga twice against Ground, Grass and Dragon: PickMonotypeBossParty applies the first fight's spare swaps (sMonotypeSwaps) to the rematch too, whose list has no spares, so the swap puts in a species the pair already holds. Flannery's rematch (TRAINER_FLANNERY_5) sends Magcargo twice against Steel, Ice, Bug and Grass: its second pair holds one and her own team has one. Nothing in the repository shows either is meant. The new test of BAL-038 (tests/unit/monotype/bosses.c: no Leader's or Elite Four member's team holds a species twice against any type) excepts both by name so that it passes.

## Expected outcome


## Proposed change
Wattson: the first fight's spare swaps stop applying to the rematch (a fault of the code). Flannery: one of the two Magcargo is replaced; which Pokemon stands in its place is the owner's choice (a team change). The two exceptions leave the test.

## Accepted when
The test in tests/unit/monotype/bosses.c holds no exception and passes; the boss-team table (agents/sim/boss_teams.py) shows both rematch teams without a double against every type; docs/DESIGN.md says who stands where.

## Decided
2027-01-02: complete. On dev with the sixteenth landing (baabfe6f); QA's ready and the merge reviewer's accept at the landed commit.


## Log
- 2027-01-01, the orchestrator: paths set to 'app/src/monotype/bosses.c, app/src/data/trainers.party, tests/unit/monotype/bosses.c, docs/DESIGN.md' (it was '-').
- 2027-01-01, the orchestrator: section 'What' written.
- 2027-01-01, the orchestrator: section 'Proposed change' written.
- 2027-01-01, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: paths set to 'app/src/monotype/monotype.c, app/src/monotype/data/bosses.h, app/src/data/trainers.party, tests/unit/monotype/bosses.c, docs/DESIGN.md' (it was 'app/src/monotype/bosses.c, app/src/data/trainers.party, tests/unit/monotype/bosses.c, docs/DESIGN.md').
- 2027-01-01, the orchestrator: discovered to analyzed.
- 2027-01-01, the orchestrator: analyzed to proposed.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "BUG-027 Fix both [the owner's own words, Jan 1, 2027, 21:41 UTC; option 1 as asked: Wattson's in code; for Flannery the Balance lead proposes three replacements for the second Magcargo and the owner picks; the two exceptions leave the test]"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, balance.lead: The Balance lead's reading (Jan 1, 2027; from code and data, no fight simulated; moves by the generator's rule). Flannery's rematch today (level 60, Torkoal 62): against Steel, Ice, Bug, Grass: Camerupt, Magcargo, Arcanine, Magcargo, Turtonator, Torkoal; against Water, Dragon, Fairy: Magmortar, Ninetales and the same last four; against Rock: Camerupt, Ninetales and the same four; others: Rapidash, Camerupt and the same four. The slot to change is the second (level 60, Sitrus Berry): the soft pair, a slow Magcargo in place of the fast Rapidash. Three replacements for the owner: (1) Coalossal (Rock/Fire), recommended: Overheat, Stone Edge, Earthquake, Body Slam; same speed and weaknesses as Magcargo, Fire hits about a quarter weaker, a little tougher; its ability set to Flash Fire (Steam Engine would make it very fast after a Water hit). (2) Marowak (Ground/Fire here), softest: Earthquake, Thrash, Outrage, Fire Punch; its first Fire hit under half as strong; Earthquake hits Steel hard. (3) Heatmor (Fire): Overheat, Body Slam, Giga Drain, Drain Punch; hits like Magcargo, faster and frailer; harder for Steel and Grass. Wattson: with the fix his six against Ground, Grass and Dragon change from Lanturn, Emolga, Emolga, Lanturn, Electivire, Manectric to Lanturn, Emolga, Ampharos, Raichu, Electivire, Manectric; probably harder, Raichu (Electric/Ice here) has Ice Beam. For the coder: CountMonotypeBossPairs in app/src/monotype/monotype.c also counts the first fight's spares for his rematch.
- 2027-01-01, orchestrator: The owner's pick, Jan 1, 2027, 21:59 UTC: 'Coalossal'. Coalossal (Rock/Fire) takes the second Magcargo's place in TRAINER_FLANNERY_5 (the second slot of the pair against Steel, Ice, Bug and Grass; level 60, Sitrus Berry), with the ability Flash Fire as the Balance lead proposed (its default, Steam Engine, would make it very fast after a Water hit). Wattson's fix as written. The two exceptions leave the test.
- 2027-01-01, the orchestrator: the owner's yes taken back, approved to proposed: "2027-01-01: BUG-027 Fix both [the owner's own words, Jan 1, 2027, 21:41 UTC; option 1 as asked: Wattson's in code; for Flannery the Balance lead proposes three replacements for the second Magcargo and the owner picks; the two exceptions leave the test]". Reason: Only to fill in the tests field, left empty by the orchestrator; the owner's words are recorded again as they were, with the pick of Coalossal
- 2027-01-01, the orchestrator: tests set to 'make check -j4 TESTS="Monotype"; uv run tests/play/story_check.py FIRE ELECTRIC' (it was '-').
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "BUG-027 Fix both [the owner's own words, Jan 1, 2027, 21:41 UTC; option 1 as asked: Wattson's in code; for Flannery one of three replacements for the second Magcargo; the two exceptions leave the test] and, at 21:59 UTC: Coalossal [the owner's pick of the replacement]. Recorded again after the tests field was filled in, nothing else changed."
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: assignee set to 'coder-48' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-02, coder-48: Built on a machine (slot 1, from 48b15ac5, 93 minutes) and merged into the session branch after the fifteenth landing. Wattson: the first fight's spare swaps no longer apply to his rematch (PickMonotypeBossParty skips them; CountMonotypeBossPairs takes no spares off a rematch's list); against Ground, Grass and Dragon he sends Lanturn, Emolga, Ampharos, Raichu, Electivire, Manectric. Flannery: Coalossal (Sitrus Berry, Lv. 60, Flash Fire) stands for the second Magcargo of the pair against Steel, Ice, Bug and Grass; the game gives it Overheat, Stone Edge, Earthquake, Body Slam. The two exceptions left the test. Of 414 boss-team rows (23 fights, 18 types) only those 7 differ; a species twice: 7 rows before, none after. make check Monotype 184 of 184; story check FIRE ELECTRIC 2 of 2 clean. The new test fails on the old teams (Emolga twice, Magcargo twice). Not run: a rematch fight, a simulation, the whole unit suite.
- 2027-01-02, the orchestrator: implementing to testing.
- 2027-01-02, the orchestrator: reviewer set to 'bugs.reviewer-31' (it was '-').
- 2027-01-02, bugs.reviewer-31: verdict accept for commit 366b4efbde3acd5badce291c5c4ae1f62d74a583: Review on the machine at ca13deda: accept, no fix round. Open, none must-fix: the change to CountMonotypeBossPairs has no test (only the simulator's boss_pair switch reads it; the test build's copy of the teams is not recognised as a rematch); showcase/data.js holds Flannery's old rematch team until the data is made again; a tool fault outside the ticket: mGBA does not start the harness for a worktree under /tmp.
- 2027-01-02, the orchestrator: testing to review.
- 2027-01-02, qa-release: verdict ready for commit f83aa6be918614e57bbba26a770c16c82eb0939a: QA: 414 boss rows, no duplicate; unit suite and FIRE ELECTRIC story clean
- 2027-01-02, the orchestrator: reviewer set to 'merge.reviewer-4' (it was 'bugs.reviewer-31').
- 2027-01-02, merge.reviewer-4: verdict accept for commit baabfe6f92100f15f69e4e77338a47c2fbd97d4d: Merge review at the landed commit: accept. The only later code changes are BUG-025's (the Badge list) and BAL-051's (the wild gap); trainers.party and bosses.c are unchanged.
- 2027-01-02, qa-release: verdict ready for commit baabfe6f92100f15f69e4e77338a47c2fbd97d4d: QA at landed commit: holds
- 2027-01-02, orchestrator: review to complete. On dev with the sixteenth landing (baabfe6f); QA's ready and the merge reviewer's accept at the landed commit.
