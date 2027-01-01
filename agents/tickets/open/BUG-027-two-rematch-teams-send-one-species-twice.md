---
id: BUG-027
team: bugs
owner_team: engineering
title: Two rematch teams send one species twice: Wattson's and Flannery's
status: approved
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: BUG-027 Fix both [the owner's own words, Jan 1, 2027, 21:41 UTC; option 1 as asked: Wattson's in code; for Flannery the Balance lead proposes three replacements for the second Magcargo and the owner picks; the two exceptions leave the test]
size: normal
seen: 1
found_by: orchestrator
evidence: agents/results/builds/BAL-038.from-f97951e2.json
depends_on: -
paths: app/src/monotype/monotype.c, app/src/monotype/data/bosses.h, app/src/data/trainers.party, tests/unit/monotype/bosses.c, docs/DESIGN.md
assignee: -
reviewer: -
tests: -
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
