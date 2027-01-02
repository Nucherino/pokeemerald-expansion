---
id: BAL-052
team: balance
owner_team: balance
title: The mentor gives a Mega Stone after the eighth and the fourteenth Badge
status: review
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-02: Yes as in the calendar, keep the advice rows [the owner's own words, Jan 2, 2027, to the question: May I approve BAL-052, BAL-053 and TLS-320 with the calendar I sent (the mentor gives a Mega Stone at Badges 8 and 14, a third is won in the Totem Den from Badge 10, and the battle items go on sale at Badges 7, 9, 11, 13 and 14)? Option 1: Yes, as in the calendar.]
size: normal
seen: 1
found_by: balance.lead
evidence: agents/work/ideas-1/late-game-gifts-table.md
depends_on: BUG-025
paths: app/src/monotype/power_ups.c, app/src/monotype/data/power_ups.h, app/src/monotype/mentor.c, app/include/monotype.h, app/include/constants/vars.h, app/data/specials.inc, app/data/scripts/monotype_mentor.inc, app/data/scripts/monotype_trials.inc, tests/unit/monotype/power_ups.c, tests/play/story_check.py, agents/mcp/play/story.py, docs/DESIGN.md, docs/STORY.md
assignee: coder-74
reviewer: balance.reviewer-42
tests: make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
A player's team gains nothing new late in the game. The second trial gives one Mega Stone; only Rock gets another (Diancite). The owner chose more Mega Stones and battle items on Jan 2, 2027, and asked that they be spread out, not handed over after every Gym (agents/work/ideas-1/ledger.md, both sections of Jan 2 on the late gifts). The calendar is the Balance lead's (agents/work/ideas-1/late-game-gifts-table.md, 'Second version') and waits for the owner's yes. The battle items are the Mart's, in a ticket of their own.

## Expected outcome
After Badge 8 the mentor gives a Mega Stone for a family of the player's type, and after Badge 14 a second one. Today's game gives the first; the other begins when the fourteenth Badge exists, with no new code. The table also holds the stone of Badge 10, which the Totem Den will give in a later ticket. The mentor gives no battle item.

## Proposed change
app/src/monotype/data/power_ups.h: 18 rows of three {stone, species} pairs from agents/work/ideas-1/late-game-gifts-table.md, and for each column its Badge count and giver: 8 mentor, 10 Den, 14 mentor. app/src/monotype/power_ups.c: a function that gives the stone for a type and column, one that says what the mentor owes at a Badge count, and a special that buffers the next owed stone or returns FALSE. Badges are counted with BUG-025's counter (build after it). An unused variable, one that agents/work/ideas-1/answers/places-ready.md does not list for the campaign, becomes VAR_MONOTYPE_POWER_UPS: a bit for each stone given. Common_EventScript_PowerUps gives what is owed and sets the bit only when giveitem succeeded; it is called beside each of the three calls of Common_EventScript_MegaPracticeOffer (monotype_mentor.inc, monotype_trials.inc). Words: the line names the Pokémon and says 'one Mega Evolution a battle'; without a Mega Ring it adds that the second trial gives one. Quest log: a waiting visit says 'and a gift' when a stone is owed; with no visit waiting, it names the Totem Den. docs/DESIGN.md and docs/STORY.md say the rule; the hints in agents/mcp/play/story.py follow.

## Accepted when
tests/unit/monotype/power_ups.c fails without the change. For all 18 types and three stones: the species can use the stone; base and Mega have the type; the three families differ and none is the second guardian's; the family can be had by that Badge count (GetMonotypePool, starters, Egg, or a guardian whose Badge is reached). The mentor owes nothing at 7 Badges, one stone at 8, still one in all at 10 to 13, two at 14. With eight Badges the stone comes once, and a second talk gives nothing; with a full Bag it stays owed. Every line fits the message box for all types. The story check takes the stone at Ever Grande, and an inspector looked at the picture. make check -j4, the smoke test and the story check pass. No simulation is asked here (the owner: 'wait on balance simulation for option 1').

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'app/src/monotype/power_ups.c, app/src/monotype/data/power_ups.h, app/src/monotype/mentor.c, app/include/monotype.h, app/include/constants/vars.h, app/data/specials.inc, app/data/scripts/monotype_mentor.inc, app/data/scripts/monotype_trials.inc, tests/unit/monotype/power_ups.c, tests/play/story_check.py, agents/mcp/play/story.py, docs/DESIGN.md, docs/STORY.md' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'make check -j4; uv run tests/play/smoke.py; uv run tests/play/story_check.py -j 4' (it was '-').
- 2027-01-02, the orchestrator: depends_on set to 'BUG-025' (it was '-').
- 2027-01-02, the orchestrator: discovered to analyzed.
- 2027-01-02, the orchestrator: analyzed to proposed.
- 2027-01-02, the orchestrator: title set to 'The mentor gives a Mega Stone after the eighth and the fourteenth Badge' (it was 'The mentor gives a battle item or a Mega Stone after every Badge from the seventh on').
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "Yes as in the calendar, keep the advice rows [the owner's own words, Jan 2, 2027, to the question: May I approve BAL-052, BAL-053 and TLS-320 with the calendar I sent (the mentor gives a Mega Stone at Badges 8 and 14, a third is won in the Totem Den from Badge 10, and the battle items go on sale at Badges 7, 9, 11, 13 and 14)? Option 1: Yes, as in the calendar.]"
- 2027-01-02, the orchestrator: proposed to approved.
- 2027-01-02, the orchestrator: assignee set to 'coder-74' (it was '-').
- 2027-01-02, the orchestrator: assignee set to 'coder-74' (it was 'coder-74').
- 2027-01-02, orchestrator: approved to implementing.
- 2027-01-02, coder-74: Built in a worktree (d0fe4339 on bal-052-build, over TLS-313). The table of 18 types by three stones; the mentor's gift after the eighth Badge with its once-only bit, a second talk giving nothing and a full Bag leaving it owed; the counts 7, 8, 10 to 13 and 14 by function (the game has eight Gyms); every line fits; the quest log and the hints. tests/unit/monotype/power_ups.c 6 of 6; Monotype 209 of 209; broken on purpose five of six tests failed (table, count, once, text, quest log), and with the give step alone broken the full-Bag test failed (EXPECT_EQ(1, 0)); the story check's scene m for 18 types clean in 11 min 41 s, and without the script calls it says '0 CAMERUPTITE in the Bag (wanted 1)'; smoke 55 of 55; docs check clean; tools_check 275. Choices where the ticket was open: VAR_ROUTE134_STATE became the variable; MEGA EVOLUTION in capitals; a full Bag says the game's own 'BAG is full'; the quest log with a gift owed and no visit puts 'A gift waits: see X in the TOTEM DEN' before the usual text (the entry's state unchanged). Pictures in the scratch folder bal052 (stone-1-take-this, stone-2-one-a-battle, stone-3-no-ring, stone-4-obtained, stone-bag-full, quest-log-mentor-owed-1). Not done: the whole make check, the whole story check, an old save loaded, the Den's stone (a later ticket).
- 2027-01-02, the orchestrator: reviewer set to 'balance.reviewer-42' (it was '-').
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, balance.reviewer-42: verdict accept for commit d0fe43393abff76089a21ff04293fbbbcdd1c141: Accept at d0fe4339, no must-fix. The table: 54 of 54 cells equal to the approved one (stone and species, by script); every cell's Mega form and type hold in the unit run (185 of 185 for 'Monotype: ', the six new tests among them). The gift's bit is set only after giveitem succeeded; a full Bag says so and it stays owed; a second talk gives nothing; an old save with the visits done gets it from the Den's mentor. Badges are counted by CountBadges. VAR_ROUTE134_STATE (0x4081) is used by nothing in app/ and is not among the twelve the campaign's paper names. The story check's diff only adds. Notes, none must-fix: monotype_mentor.inc:155-157 breaks 'MEGA / RING' across lines; story.py's stone_tip says any talk hands it over, which the after-loss talk and the Littleroot goodbye do not; the no-Ring line cannot be reached in practice (the Sky Pillar needs all three trials). Not checked: the story check, smoke, the whole make check, an old save loaded.
- 2027-01-02, orchestrator: The pictures (inspector-6): no clipping, overflow, broken frame or garbage in any of the seven; the text's colour, font and place are the game's. 'Obtained the Cameruptite!' is the base game's own item line. The picture stone-bag-full shows a Hyper Training line, not the full-Bag moment: to be taken again. Two remarks on the words go to the owner as suggestions (the paper for-the-owner-after-the-12-hours.md). A small fix round to the builder: the MEGA RING line break, stone_tip's wording, the picture.
- 2027-01-02, coder-74: The touch-up (101e56be): the no-Ring line keeps MEGA RING together ('You'll need a / MEGA RING. The second trial gives one.', 119 and 197 px of 208); story.py's stone_tip names the talks that hand the stone over (a scene in a Center, the Gym advice, the Totem Den) and says the lost-fight talk and the Littleroot goodbye do not; the Bag-full pictures taken again (stone-bag-full-1, -2) and stone-3-no-ring too. 209 against the reviewer's 185: the pattern 'Monotype' also matches 'Monotype sim:', 'sim levers:', 'practice:' and 'starters'. power_ups.c 6 of 6; quests.c 9 of 9; mentor.c 16 of 16; docs check clean; story check scene m for FIRE and WATER clean in 84 s; make ok.
- 2027-01-02, balance.reviewer-42: verdict accept for commit 101e56bef49eb059d4a46070078de23bc5d4c0ac: Accept at 101e56be: only the three described files changed, no test or logic touched; the hint matches the three call sites and rightly leaves out the lost-fight talk and the Littleroot goodbye; the width test still covers the changed line. Read, not run again.
- 2027-01-02, orchestrator: The retaken pictures (inspector-7): no fault. Bag full: 'Too bad! / The BAG is full...', then the mentor's usual line in his den; the no-Ring line as expected. A suggestion for the owner's paper: the full-Bag moment does not say what was being given or that it still waits. On the session branch as 7bf6a454 and 0944fa95.
