---
id: BAL-055
team: balance
owner_team: balance
title: Room for the new trainers, and their teams
status: approved
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-02: The same five with swaps by your type (recommended), Cofagrigus and Sigilyph against Electric included. / Go with recommended options for all those questions
size: normal
seen: 1
found_by: The engineering lead, campaign piece 1, final
evidence: agents/work/ideas-1/campaign-piece-1.md, CAMP-7; agents/work/ideas-1/campaign-piece-1-final.md, question 1
depends_on: TLS-313
paths: app/include/constants/opponents.h, app/src/data/trainers.party, app/src/monotype/data/bosses.h, tests/unit/monotype/bosses.c
assignee: coder-75
reviewer: balance.reviewer-43
tests: make check -j4 TESTS="test/monotype/bosses.c"; python3 agents/sim/check_sets.py; make -j4; make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
All 864 trainer places are taken. Part 1 needs 20, the whole road 107 (the plan, "The ladder").

## Expected outcome
20 new trainers stand ready in the files, not yet placed: 5 in the Underpass, 4 on the tower's floors, 4 of the Gym, Brandon, 5 in the Ember Dig, Tabitha.

## Proposed change
Raise the limit once, for the whole campaign (a save from before does not load rightly after it; docs/DESIGN.md allows that). The teams are those of agents/work/ideas-1/part-1-balance-tables.md, line for line.
- Brandon (the owner, Jan 2, 2027: 'The same five with swaps by your type (recommended), Cofagrigus and Sigilyph against Electric included'): a new entry TRAINER_BRANDON_1 with the class of a Leader (the one he has is the Battle Frontier's); five Pokémon, Hippowdon 40, Krookodile 40, Runerigus 38, Vibrava 38, ace Claydol 41 with a Sitrus Berry and Earthquake; one Hyper Potion, AI and IVs as Norman's; the four pairs and the spare of the table in bosses.h, level shifts at zero.
- The other nineteen (four on the tower's floors and five in the Underpass at 37, four of the Gym at 39, five grunts of the Dig at 38, Tabitha 41 with ace Camerupt 42): three Pokémon each as in the table, none with Self-Destruct. The owner's yes of Jan 2, 2027: 'Go with recommended options for all those questions' (yes, as in the table).

## Accepted when
A test in tests/unit/monotype/bosses.c finds all 20 with legal teams and the table's levels, and Brandon with the class of a Leader, the five of the table and the swap each of the 18 types meets. It fails without them. check_sets.py finds every team legal at its level (no Golurk or Flygon at 41).

## Decided


## Log
- 2027-01-02, the orchestrator: filed as proposed from ideas-1-campaign-part-1.md.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, orchestrator: The owner, Jan 2, 2027: 'The same five with swaps by your type (recommended), Cofagrigus and Sigilyph against Electric included.' That settles Brandon's team. The other nineteen teams of the table are asked next.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "The same five with swaps by your type (recommended), Cofagrigus and Sigilyph against Electric included. / Go with recommended options for all those questions"
- 2027-01-02, orchestrator: proposed to approved. The owner, Jan 2, 2027: Brandon's team by name, and the recommended option to 'May the other nineteen new trainers have the teams in the table?' (yes, as in the table of agents/work/ideas-1/part-1-balance-tables.md, which the owner was sent).
- 2027-01-02, the orchestrator: assignee set to 'coder-75' (it was '-').
- 2027-01-02, orchestrator: A builder (coder-75) started at 13:22 UTC, Jan 2, in a worktree on top of TLS-313 as its reviewer accepted it (on the session branch, not yet landed). The board keeps this ticket at approved until TLS-313 is complete: the tool refuses implementing before that, and the state is moved then. If TLS-313 changes before it lands, this build is put on top of the changed commits before its review.
- 2027-01-02, coder-75: Built in a worktree (56d9d6cc on bal-055-build, over 4bdf516c). Twenty trainers in the files, placed nowhere: the limit raised to 1000 (884 used); Brandon a Leader with the five and the swaps for 18 types, shift 0; the other nineteen line for line as the table (Tabitha five, as the table's row: the ticket's 'three each' is its own summary and the table governs); no Golurk or Flygon; Golem and Weezing without Self-Destruct (the previous level move in its place); the 864 old entries of the generated trainers.h identical, bosses.h only appended. make rc 0; bosses.c 23 of 23; the 16 Monotype files 202 of 202; smoke 55 of 55; check_sets rc 0; tools_check 275; game-tables 64. Broken on purpose: 'EXPECT_EQ(42, 41)' and 'EXPECT_EQ(19, 0)' (Fly), restored. Choices where the ticket was open: invented names (Idris, Rowan, Tansy, Nadir, Pelham, Holt, Emil, Sable, Piers, Lazar, Gideon, Theo, Amara); IVs road 0 (Ruin Maniac 6, Black Belt 12), Gym 12, Tabitha 22; the Gym's AI Basic Trainer; Cooltrainers carry a Hyper Potion; grunts 3 and 5 female. To look at: Amara's Nidoqueen knows only Growl, Poison Sting, Scratch, Tail Whip by level; the test excepts Tabitha's Cacturne's Needle Arm. NOT READY TO LAND alone, as the ticket's own text foresaw (a save from before does not load rightly): tests/unit/save.c pins the save's size (15744, now 15764) and fails; the tools' five saved games under agents/mcp/saves are misread (variables moved), so tests/play/check_play.py fails. Also outside the paths: app/README.md's limits ('864 of 864', '15,744'), two comments in flags.h, BRANDON_1 into check_sets.py's default. Not run: the whole make check, the story check. The state stays approved until TLS-313 is complete (the tool's rule); see the line of Jan 2 above.
- 2027-01-02, the orchestrator: reviewer set to 'balance.reviewer-43' (it was '-').
- 2027-01-02, balance.reviewer-43: verdict accept for commit 56d9d6cc14093b95f3977db4259936acd306b673: Accept at 56d9d6cc, no must-fix; it must not land alone (the save's size test and the tools' saved games: TLS-340, TLS-341). The table: 20 of 20 trainers equal (73 Pokémon: species, level, held item, count; the trainers' items as named); Tabitha five, every other row but Brandon's three; her moves equal the Hideout entry's. Brandon: the five, the four pairs, the spare and both bosses.h lines match; AI and IVs as Norman's; shift 0; his row is appended at index 15, the Gym readers (monotype.c:687, 812-833) still cover rows 0 to 7 and Sidney stays row 8; he stands on no map. The 864 old generated entries are equal and none moved; the new ids are 864 to 883. No moved system or daily flag is used by number (common.py computes them from the headers). Legal: evolution levels fit, check_sets with all 20 names returns 0, no Self-Destruct or Explosion; the Needle Arm exception follows the table's words. bosses.c 23 of 23; no existing test loosened. Notes, none must-fix: bosses.c:620-700 does not assert the nineteen's IVs, AI, items and written moves; check_sets.py:21's default skips the new trainers (TLS-340 adds Brandon); the second Brandon test hardcodes row 15. For the merge: app/README.md:104, 107 and the hex comments in flags.h (TLS-340); save block 1 has 108 bytes left; sim.c:173, 181 treats any Leader below eight Badges as the next Gym (before Brandon is simulated: noted on BUG-031). For the owner: Amara's Nidoqueen (level 39) knows only Growl, Poison Sting, Scratch, Tail Whip; the names ROWAN and PIERS are also a professor's and a Leader's of other games, AMARA, THEO and GIDEON are Battle Frontier names already. Not checked: the whole make check, smoke, the story check.
- 2027-01-02, orchestrator: On the session branch as 847dac0b (picked from 56d9d6cc). From here on the session branch's play checks fail on the stored saved games until TLS-341 puts the converted ones in place; the landing candidate for wave 2 and the second batch is the branch land19 at b07f3fd7.
