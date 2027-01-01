---
id: UI-032
team: ui
owner_team: art
title: The quest log names the chapter of the campaign
status: proposed
resume: -
priority: high
needs_owner: yes
owner_yes: -
size: normal
seen: 1
found_by: The art lead (ui, sprites, animation), round ideas-1
evidence: agents/results/ideas-1/audit/ui-every-screen.md, finding 1 and "What a longer campaign and a bigger cast would need answered"; agents/results/ideas-1/research/ui-quests-map-roster.md, parts 1 and 2; agents/results/ideas-1/checks.md, "ui-every-screen.md"; app/src/monotype/quest_log.c, QuestAtPlace, ListEntries, DrawHeader and Task_QuestLog; app/src/monotype/data/quests.h, sStorySteps; agents/tickets/archive/UI-023-quest-log-the-header-reads-done-0-after.md, the log of Dec 26; agents/results/ideas-1/review-art.md; agents/results/ideas-1/qa-art-and-player-experience.md
depends_on: -
paths: app/src/monotype/quest_log.c, app/src/monotype/data/quests.h, app/src/monotype/mentor.c, app/include/constants/monotype_quests.h, agents/mcp/play/story.py, tests/play/story_check.py, tests/unit/monotype/, docs/DESIGN.md, docs/STORY.md
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What
The quest log is the screen a longer campaign strains first. It is one flat list that shows 5 rows and 4 lines of text at a time. It holds 23 entries, and the whole story is one of them: the row Next Step, whose text comes from a table of the story's steps (sStorySteps). The only sign of progress on the page is the header's "Badges n/8". So whatever a longer story puts between two Badges changes the words of one row and nothing else, and every new side quest is one more row of the flat list. Read in the code by the audit, by the reviewer and again by me; the page was seen on 10 pictures of one Water save past the League.
It holds under A, B and C: each puts more between the Badges (A rewrites about 13 scenes, B adds a second arc, C reorders the great events; campaign-brief.md).
What other hacks do: Pokémon Unbound's mission log, rebuilt for Emerald's source by psf <https://github.com/PokemonSanFran/pokeemerald/wiki/Unbound-Quest-Menu> and ported to pokeemerald-expansion by Belle (lienne) <https://github.com/lienne/pokeemerald-expansion/wiki/Unbound-Quest-Menu>, has parent quests with children, a state of its own for "done, reward not collected" and a filter by state. Emerald Legacy has no log; its makers' checklist groups about 80 goals by milestone in play order <https://mryakobo.github.io/poke-emerald-legacy-docs/>. No log the researcher read about groups by chapter: that use is an inference.
What players say, few voices and most of them search extracts: one reviewer calls Unbound's log a thoughtful touch and missed one in Gaia; one Lazarus player asks for a list that shows finished quests; one Rejuvenation player says a log helps after a break, another that a list turns play into ticking boxes. The reviewer found one more: in a Reborn thread on a long game with about 50 side quests in one episode, finding where to go was hard without forums and videos <https://www.rebornevo.com/forums/topic/27848-side-questing-good-game-design-and-the-future-of-reborn/> (a search extract). In this game's round 4 (126 games by AI players) 24 entries in 23 games wrote of the quest list or its text box being small (a keyword floor, praise included). The owner's research paper names an unclear objective as a repeated reason to drop a long hack (its part 1.4).
Not shown: whether a person misses chapters in this game, and how the log looks early in a game.

## Expected outcome
A player who opens the log, at any point and with any of the 18 types, reads on the first row which chapter they are in, how far it has come, and the next step. The steps speak in the player's type as today (mentor, guardian, legendary), from one table for all types, so no type gets a poorer log. It carries whichever chapters the story team writes. Nothing in it changes a fight, so no win target moves.
What stays as the owner decided or as it was built for a reason, in all three looks below: NEW (UI-012); the header's "Badges n/8" (the owner's pick U7, option B, of Dec 26, in UI-023); rewards that wait stand first, then what is open, then what is done (ListEntries); Legends stands right under Next Step (52 playtest games had missed it; QuestAtPlace); the text of the row under the cursor stands below the list and nothing has to be opened to read it.

## Proposed change
Three looks. Each is drawn as a picture with the longest text before the owner picks; the old options script is gone, so each needs a drawing of its own. For each look, the place of all 23 entries from top to bottom:
A, the usual practice (Unbound's parents and children). Rewards that wait; Next Step; Legends while it is open; the open chapter as one row that opens to its steps, done ones ticked; Mentor; Field Moves; Trials; Pokédex rewards; Type Dex; Den; one row "Side quests" that opens to the 11 side quests and the 4 type quests; then each finished chapter as one ticked row that opens. Buttons: on a row that opens, A opens and shuts it; on every other row A turns the text's page as today; B leaves.
B, my pick: today's page with the chapter on it, and nothing that opens. Rewards that wait; Next Step, whose row also names the chapter and reads "step n of m"; Legends while it is open; Mentor; Field Moves; Trials; Pokédex rewards; Type Dex; Den; the 11 side quests and 4 type quests in today's order; at the very bottom one grey row for each finished chapter, and when the cursor rests on it the text panel retells that chapter in two or three lines (a light story journal). The first page is as today. No button changes: A turns the page as today. The header keeps "Badges n/8" and gains the chapter's name beside it.
C, the least change: the list as today in every row; the header gains the chapter's name and the text of Next Step begins with it. No rows for finished chapters.
What this changes of an earlier choice, for the owner to say yes or no to: in B and C the header the owner picked on Dec 26 gains the chapter's name next to the Badges. The first draft of this proposal had the header count the chapter's steps in place of the Badges and took waiting rewards off the top; both are withdrawn, because the first undoes that pick and the second hides a reward. If the owner wants either, it is a separate yes.
Why B: it answers both complaints found (no list of what is done; ticking boxes) on the page the hack already has, adds no second level and no new button, and gives a returning player the story so far. A is proven elsewhere and is the only look that folds the side quests away, which matters if the story team adds many; it adds presses, and its code states no licence, so it is a reference only. C is cheapest and gives no story so far.
Cost: B and C normal, A hard (rows that open, the cursor inside them, pictures of both states). The table of story steps gains one column, the chapter. The next version starts as a new game (the owner, O132), so the seen marks (32, of which 23 are used) may be laid out anew; finished chapters need none.
Risks: a log that says something other than the person in the scene (seen once in Rejuvenation after its rebuild), so one table feeds both; text that overflows with the longest type and place names; in B the list grows by one row a finished chapter, at the bottom.
First: the story team's list of chapters for the direction the owner picks, and the text team's chapter names and retelling lines.

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** Review must-fixes are put right. The 23 entries, 5 rows, 4 panel lines, Badges n/8 header, seen marks and the owner's U7 B pick match the code and UI-023. Tests are named. Note: P3 would add a 24th entry that neither layout places, so decide the order. The Unbound 'thoughtful touch' quote is on the page (I fetched it), but its sources row describes other content. Own research: FireRed/LeafGreen's recap on continue is another answer to 'where was I'. It does not speak against naming the chapter.

## Accepted when
The test that fails without the change, in tests/unit/monotype.c: every row of the story table belongs to exactly one chapter, the chapters follow the table's order without a gap, and for a named list of moments set up by the test (a new game; Badge 1 just won; the raid on the Space Center; Badge 8 just won; Victory Road open) the first story row names the expected chapter and the expected step. Today no row has a chapter, so it fails.
The story check (tests/play/story_check.py, which reads the table from the built ROM through agents/mcp/play/story.py) finds at each of its steps the chapter's name on the row of Next Step.
Pictures of the log at three points of a game (first hour, middle, before the League) in four type colours have been looked at with the longest chapter and place names, with one reward waiting and with Legends open.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-art.md.
- 2027-01-01, the orchestrator: paths set to 'app/src/monotype/quest_log.c, app/src/monotype/data/quests.h, app/src/monotype/mentor.c, app/include/constants/monotype_quests.h, agents/mcp/play/story.py, tests/play/story_check.py, tests/unit/monotype/, docs/DESIGN.md, docs/STORY.md' (it was 'app/src/monotype/quest_log.c, app/src/monotype/data/quests.h, app/src/monotype/mentor.c, app/include/constants/monotype_quests.h, agents/mcp/play/story.py, tests/play/story_check.py, tests/unit/monotype.c, docs/DESIGN.md, docs/STORY.md').
