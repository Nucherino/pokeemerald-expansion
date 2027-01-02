---
id: BAL-051
team: balance
owner_team: balance
title: Wild levels: the gap to the team grows 2 levels a Badge
status: implementing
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
reviewer: -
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
