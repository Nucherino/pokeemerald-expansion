---
id: TXT-036
team: text
owner_team: player-experience
title: A check finds a wrong article or a line too wide in every text the game fills with a type, a species or a name
status: proposed
resume: -
priority: high
needs_owner: yes
owner_yes: -
size: normal
seen: 1
found_by: The player-experience lead (text), round ideas-1
evidence: agents/results/ideas-1/audit/text-1-story-words.md, finding 5 and its list of what is not known, confirmed in agents/results/ideas-1/checks.md, the table of faults; the review, agents/results/ideas-1/review-player-experience.md (until the round ends agents/results/ideas-1/review-player-experience.md), its finding on the trade lines; looked up for this correction: app/data/maps/RustboroCity_House1/scripts.inc lines 39 and 47, app/data/maps/FortreeCity_House1/scripts.inc lines 45 and 60, app/src/monotype/monotype.c line 430 (GetMonotypeTrade), app/src/monotype/data/starters.h line 31, tests/unit/monotype.c lines 1833 (TextFits) and 2466; agents/results/ideas-1/research/text-writing.md, findings 2 and 7; agents/results/ideas-1/qa-art-and-player-experience.md
depends_on: TXT-035
paths: tests/text_check.py, tests/README.md, tests/unit/monotype/, docs/WORKFLOWS.md, agents/teams/text.md, agents/teams/known_not_faults.md, app/data/maps/RustboroCity_House1/scripts.inc, app/data/maps/FortreeCity_House1/scripts.inc, app/data/maps/PacifidlogTown_House3/scripts.inc, app/data/maps/BattleFrontier_Lounge6/scripts.inc
assignee: -
reviewer: -
tests: python3 tests/text_check.py; make check -j4 TESTS=Monotype
tokens: 0
---

## What
What is wrong. A sentence written once and filled in by the game can come out wrong for some fill-ins. Two kinds are known. First, the hack's own lines with a type in them: A ICE-type TRAINER and Now a ELECTRIC type, six cases of type and foe, derived by the audit, confirmed by the round's checker, and being corrected under TXT-035. Second, found by the review and looked up again for this correction: Emerald's trade lines, which the hack now fills with a species of the player's type. Rustboro's trader says a (species) twice and is given the type's first early Pokémon, which is ODDISH for Grass and ELECTRIKE for Electric; Fortree's is given the second, EKANS for Poison. That fault shows in the game today (read in the code, not seen on screen) and gets a ticket of its own from the orchestrator; it is not proposed here.

What is not guarded. The unit tests check that mentor, type, boss and quest lines fit their box (TextFits, 208 pixels, with the fill-ins of every type). Nothing checks an article, and nothing checks a map-script text that the hack fills in. The first version of this proposal would have run its article test over the two generators' strings only and would have missed the trade lines; the review was right.

Why it matters now. The campaign brief counts what a direction must rewrite at the least: about 98 text boxes under A, 145 under B, 543 under C, with the lines that exist once for each type and the mentor's 18 voices on top. Every new sentence with a slot in it can break in the same way, and nobody reads 18 versions of 543 boxes by eye.

What other hacks do, and what players say. Errors in the text are the complaint the research met most often, though mainly in one old thread where makers and players are mixed: 8 posters over two pages name typos or grammar ( https://eeveeexpo.com/threads/214/ ). The rule against building a sentence around a word that changes its article is Microsoft's guide for translators: https://learn.microsoft.com/en-us/globalization/internationalization/concatenation . Neither the researcher nor the reviewer found a hack that tests its text across fill-ins; that is no evidence that none does.

Monotype and the 18 types. This is the one fault only a game with a chosen type has. It shows for a few types only, so a player of ICE, ELECTRIC, GRASS or POISON meets what the others never see. It holds under A, B and C and changes no word a player reads.

## Expected outcome
A line that reads wrong for one type, one foe type, one species or one of the two rivals, or that runs out of its box with the longest name filled in, is stopped before anybody plays it, wherever it is written: in a generator, in the hack's C code or in a map script. A writer of a new chapter gets the answer in seconds and without a build.

## Proposed change
Two parts, both without tokens.

Part 1, a script that only reads, tests/text_check.py, no build needed. It joins the pieces of every text under app/data (map scripts, shared scripts, match calls) and every string of app/src/monotype with its generated headers, reads a line break inside a text as a space (one of TXT-035's two lines breaks exactly between the article and the slot), and fails on a or an that stands directly before a slot the game fills in, unless the line is in the script's own list with what fills that slot and why the article is right. A search of mine finds 45 such lines under app/data in 18 files today (21 in shared scripts, 8 in text files, the rest in eight map folders, the four trade houses among them) and two more in the hack's lines (the two of TXT-035); I counted them and did not read each. Each is reworded, or listed with its reason; a line that is wrong in Emerald itself goes to agents/teams/known_not_faults.md and not on the board. The script's first lines say what it cannot see: grammar other than a and an, and widths.

Part 2, inside the game's own tests, where the real fill-ins and pixel widths are. Beside TextFits, a second look at the filled-in text: a before a word that begins with a vowel, an before one that does not, and the same word twice across a slot. It runs wherever TextFits runs today, so every mentor scene, type line, boss line and quest entry gets it for all 18 types at once. One new test fills the four trade houses' texts with both species of every type and checks width and article; for that the labels of those texts are made visible to the tests (the colons only, no word).

Stays as it is: every word a player reads (the corrections are TXT-035's and the trade ticket's), and the box width of 208 pixels.

Why this and not the first version. The review named the cheaper way: the unit tests already build every story line for every type, so the article look is added there instead of teaching the generators pixel widths; the generators wrap at 34 characters, know no widths and are run by hand, not by the build. Other ways: an inspector reading the story check's sheets for all 18 types (a whole run took 97 to 145 minutes by the stored records, it needs an agent each time, and it sees only the scenes the check plays), or a writer's rule alone (the fault happened without a check either way).

Cost: one coder ticket, size normal and not small as first written: two parts, a first list of about 47 lines to judge, four map files. Risks: a list that grows into a way to wave faults through, so every entry carries its reason and the reviewer reads the list's diff; words like HM or UNION need a short list of exceptions. First: TXT-035 lands (it edits the same generator's lines), and the trade lines' own ticket lands or its lines stand in the list as known faults until it does. It asks for the owner's yes because it adds a check; whether the push gate asks for the script is a second question for the owner and no part of this ticket.

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** Review must-fixes are put right. 45 a/an-before-slot lines in 18 files and the 208 px limit hold. Depends on TXT-035, still in testing. Should fix: 'Each is reworded, or listed' conflicts with 'Stays as it is: every word a player reads', and paths cover rewording only for the trade houses; narrow one. The trade ticket it mentions is not filed. Own research: Inform 7 has an author-settable article per noun, another way to do this.

## Accepted when
- python3 tests/text_check.py fails on its own stored copies of today's trade lines of Rustboro and Fortree and of the two lines of TXT-035 as they stood before their correction, and passes on the tree once those are corrected or listed.
- The unit tests fail when a made-up line with an article before a type slot is built for ICE, and when a made-up trade text fits with a short species name and overflows with the longest.
- The script runs in under a minute without a build, is listed in tests/README.md and docs/WORKFLOWS.md, and its first lines say what it cannot see.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-player-experience.md.
- 2027-01-01, the orchestrator: paths set to 'tests/text_check.py, tests/README.md, tests/unit/monotype/, docs/WORKFLOWS.md, agents/teams/text.md, agents/teams/known_not_faults.md, app/data/maps/RustboroCity_House1/scripts.inc, app/data/maps/FortreeCity_House1/scripts.inc, app/data/maps/PacifidlogTown_House3/scripts.inc, app/data/maps/BattleFrontier_Lounge6/scripts.inc' (it was 'tests/text_check.py, tests/README.md, tests/unit/monotype.c, docs/WORKFLOWS.md, agents/teams/text.md, agents/teams/known_not_faults.md, app/data/maps/RustboroCity_House1/scripts.inc, app/data/maps/FortreeCity_House1/scripts.inc, app/data/maps/PacifidlogTown_House3/scripts.inc, app/data/maps/BattleFrontier_Lounge6/scripts.inc').
