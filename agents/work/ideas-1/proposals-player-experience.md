# The player-experience lead (team text), round ideas-1, corrected once after the review

## A check finds a wrong article or a line too wide in every text the game fills with a type, a species or a name
team: text
owner_team: player-experience
priority: high
size: normal
needs_owner: yes
depends_on: TXT-035
evidence: agents/work/ideas-1/audit/text-1-story-words.md, finding 5 and its list of what is not known, confirmed in agents/work/ideas-1/checks.md, the table of faults; the review, agents/results/ideas-1/review-player-experience.md (until the round ends agents/work/ideas-1/review-player-experience.md), its finding on the trade lines; looked up for this correction: app/data/maps/RustboroCity_House1/scripts.inc lines 39 and 47, app/data/maps/FortreeCity_House1/scripts.inc lines 45 and 60, app/src/monotype/monotype.c line 430 (GetMonotypeTrade), app/src/monotype/data/starters.h line 31, tests/unit/monotype.c lines 1833 (TextFits) and 2466; agents/work/ideas-1/research/text-writing.md, findings 2 and 7
paths: tests/text_check.py, tests/README.md, tests/unit/monotype.c, docs/WORKFLOWS.md, agents/teams/text.md, agents/teams/known_not_faults.md, app/data/maps/RustboroCity_House1/scripts.inc, app/data/maps/FortreeCity_House1/scripts.inc, app/data/maps/PacifidlogTown_House3/scripts.inc, app/data/maps/BattleFrontier_Lounge6/scripts.inc
tests: python3 tests/text_check.py; make check -j4 TESTS=Monotype

### What
What is wrong. A sentence written once and filled in by the game can come out wrong for some fill-ins. Two kinds are known. First, the hack's own lines with a type in them: A ICE-type TRAINER and Now a ELECTRIC type, six cases of type and foe, derived by the audit, confirmed by the round's checker, and being corrected under TXT-035. Second, found by the review and looked up again for this correction: Emerald's trade lines, which the hack now fills with a species of the player's type. Rustboro's trader says a (species) twice and is given the type's first early Pokémon, which is ODDISH for Grass and ELECTRIKE for Electric; Fortree's is given the second, EKANS for Poison. That fault shows in the game today (read in the code, not seen on screen) and gets a ticket of its own from the orchestrator; it is not proposed here.

What is not guarded. The unit tests check that mentor, type, boss and quest lines fit their box (TextFits, 208 pixels, with the fill-ins of every type). Nothing checks an article, and nothing checks a map-script text that the hack fills in. The first version of this proposal would have run its article test over the two generators' strings only and would have missed the trade lines; the review was right.

Why it matters now. The campaign brief counts what a direction must rewrite at the least: about 98 text boxes under A, 145 under B, 543 under C, with the lines that exist once for each type and the mentor's 18 voices on top. Every new sentence with a slot in it can break in the same way, and nobody reads 18 versions of 543 boxes by eye.

What other hacks do, and what players say. Errors in the text are the complaint the research met most often, though mainly in one old thread where makers and players are mixed: 8 posters over two pages name typos or grammar ( https://eeveeexpo.com/threads/214/ ). The rule against building a sentence around a word that changes its article is Microsoft's guide for translators: https://learn.microsoft.com/en-us/globalization/internationalization/concatenation . Neither the researcher nor the reviewer found a hack that tests its text across fill-ins; that is no evidence that none does.

Monotype and the 18 types. This is the one fault only a game with a chosen type has. It shows for a few types only, so a player of ICE, ELECTRIC, GRASS or POISON meets what the others never see. It holds under A, B and C and changes no word a player reads.

### Expected outcome
A line that reads wrong for one type, one foe type, one species or one of the two rivals, or that runs out of its box with the longest name filled in, is stopped before anybody plays it, wherever it is written: in a generator, in the hack's C code or in a map script. A writer of a new chapter gets the answer in seconds and without a build.

### Proposed change
Two parts, both without tokens.

Part 1, a script that only reads, tests/text_check.py, no build needed. It joins the pieces of every text under app/data (map scripts, shared scripts, match calls) and every string of app/src/monotype with its generated headers, reads a line break inside a text as a space (one of TXT-035's two lines breaks exactly between the article and the slot), and fails on a or an that stands directly before a slot the game fills in, unless the line is in the script's own list with what fills that slot and why the article is right. A search of mine finds 45 such lines under app/data in 18 files today (21 in shared scripts, 8 in text files, the rest in eight map folders, the four trade houses among them) and two more in the hack's lines (the two of TXT-035); I counted them and did not read each. Each is reworded, or listed with its reason; a line that is wrong in Emerald itself goes to agents/teams/known_not_faults.md and not on the board. The script's first lines say what it cannot see: grammar other than a and an, and widths.

Part 2, inside the game's own tests, where the real fill-ins and pixel widths are. Beside TextFits, a second look at the filled-in text: a before a word that begins with a vowel, an before one that does not, and the same word twice across a slot. It runs wherever TextFits runs today, so every mentor scene, type line, boss line and quest entry gets it for all 18 types at once. One new test fills the four trade houses' texts with both species of every type and checks width and article; for that the labels of those texts are made visible to the tests (the colons only, no word).

Stays as it is: every word a player reads (the corrections are TXT-035's and the trade ticket's), and the box width of 208 pixels.

Why this and not the first version. The review named the cheaper way: the unit tests already build every story line for every type, so the article look is added there instead of teaching the generators pixel widths; the generators wrap at 34 characters, know no widths and are run by hand, not by the build. Other ways: an inspector reading the story check's sheets for all 18 types (a whole run took 97 to 145 minutes by the stored records, it needs an agent each time, and it sees only the scenes the check plays), or a writer's rule alone (the fault happened without a check either way).

Cost: one coder ticket, size normal and not small as first written: two parts, a first list of about 47 lines to judge, four map files. Risks: a list that grows into a way to wave faults through, so every entry carries its reason and the reviewer reads the list's diff; words like HM or UNION need a short list of exceptions. First: TXT-035 lands (it edits the same generator's lines), and the trade lines' own ticket lands or its lines stand in the list as known faults until it does. It asks for the owner's yes because it adds a check; whether the push gate asks for the script is a second question for the owner and no part of this ticket.

### Accepted when
- python3 tests/text_check.py fails on its own stored copies of today's trade lines of Rustboro and Fortree and of the two lines of TXT-035 as they stood before their correction, and passes on the tree once those are corrected or listed.
- The unit tests fail when a made-up line with an article before a type slot is built for ICE, and when a made-up trade text fits with a short species name and overflows with the longest.
- The script runs in under a minute without a build, is listed in tests/README.md and docs/WORKFLOWS.md, and its first lines say what it cannot see.

## Before the League and before each villain boss, the game tells the highest level the player will meet
team: text
owner_team: player-experience
priority: high
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/audit/text-2-game-words.md, finding 5; the review, agents/results/ideas-1/review-player-experience.md (until the round ends agents/work/ideas-1/review-player-experience.md); looked up for this correction: app/src/monotype/mentor.c lines 497 to 512 (BufferLeagueStep), app/src/monotype/monotype.c lines 624 to 647 (GetMonotypeBossLevelShift) and 779 to 795 (GetMonotypeGymAceLevel), app/src/monotype/loss.c line 87, app/src/monotype/data/quests.h lines 35 and 167, app/data/scripts/monotype_mentor.inc lines 271 to 332, app/data/maps/EverGrandeCity/scripts.inc lines 78 to 88, docs/DESIGN.md line 116; agents/work/ideas-1/research/text-writing.md, finding 12; agents/work/ideas-1/research/owner-retention-and-two-hoenn-hacks.md, parts 1.1 and 5 (R-01, R-02); agents/work/ideas-1/campaign-brief.md
paths: app/src/monotype/monotype.c, app/include/monotype.h, app/src/monotype/mentor.c, app/src/monotype/data/quests.h, app/src/monotype/quest_log.c, app/data/maps/EverGrandeCity/scripts.inc, tests/unit/monotype.c, tests/play/story_check.py, docs/STORY.md, agents/mcp/play/story.py
tests: make check -j4 TESTS=Monotype; uv run tests/play/story_check.py -j 4

### What
What is missing. A Gym's guide says the level to meet before the first try (Their strongest is Lv N), and the mentor's talk after a lost Gym or rival fight says it again (Aim for Lv N). For the League and for the villains' bosses the audit found no number anywhere. Inside the League's hall the quest log's Next Step says only that there is no shop beyond the door and to stock up on REVIVES; the official at Victory Road's gate says the same when he lets the player through.

Corrected against the first version. There is no mentor in the League's hall: the line I cited is the quest log's text (the review, confirmed in mentor.c). And a boss's highest level does differ with the player's type, for the League and the Gyms: the game shifts their levels by type, the Gym guide's number comes from a function that takes a Gym only, and nothing computes the League's number for a text today.

Why it matters now. Each campaign direction raises the League's aces from 67 to 72 today toward 90 and adds bosses without a Badge. The campaign brief says a party stands at 58 when Juan falls and at 71 at the League: the 13 levels between Juan's ace and Wallace's are climbed with no number told.

What other hacks do, and what players say. The owner's paper names a boss above what the way gives in levels as a repeated reason to stop (one thread, read by the owner's researcher), and one early player of Emerald EX met a first boss 3 to 6 levels above the party. Emerald Seaglass shows its caps in a notebook (one blogger's praise). The review found what I had missed: Radical Red is reported to show its live level cap, the Elite Four's included, in a readout the player can open ( https://pokefirered.com/pokemon-radical-red-walkthrough/ , one walkthrough by a third party). That is a cap, which this game does not have; so the word here is the boss's highest level, never a limit. Nothing shows whether players would still read the number as a cap.

Monotype and the 18 types. The sentence is one for all types; the number is not, so it is read from the team the game builds against the player's type and never typed in. It holds under A, B and C: every direction has a League and bosses outside the Gyms, wherever it puts them.

Related and not the same: the archived TXT-012 gave hints after a lost boss fight and left the League out by its own words.

### Expected outcome
A player knows how strong the League and the next villain boss are before walking in, so a loss is about the fight and not about a number nobody told. The owner's wish that the six reach the League's level through play can then be seen by the player too.

### Proposed change
Which bosses this covers, and what happens to the others.

Covered, with a number before the fight: the League's five; the villains' bosses and admins that a Next Step row leads to (the rows name SHELLY, MAXIE and ARCHIE; the whole list is the coder's first table and was not counted by me); Wally in Mauville and in Victory Road; the rival on Route 103 and at the League's door, the two rival fights that have a row.

Covered, with a rule and no number: the three trial guardians. They have no fixed level: a guardian meets the player at the party's average level, 25, 36 or 46 at the least (docs/DESIGN.md). The Three Trials entry says that in one sentence.

Not covered, and why. The rival's fights in Rustboro, on Route 110, on Route 119 and in Lilycove have no Next Step row: the rival stops the player on the way. They stay as today, with the number told by the mentor after a loss. The cost of that first loss is small there: the team is healed before every rival fight, a lost boss fight costs no money, and the rival waits where the player stands (docs/STORY.md). The four Gym rematches after the eighth Badge: what the Gym's guide says then was not looked up; the coder's table records it. The six legendary places and the Totem Den are not required one by one and are left out.

Three whole options for the owner.

Option 1, the usual practice (Emerald's own Gym guide): a person at each boss's door says the number when spoken to. It fits Gyms and the League's gate; a villain's hideout has no such person, so the story team would have to place one for every boss.

Option 2, my pick: a readout and one person. The Next Step text of a row that leads to a covered boss ends with Their strongest is Lv N, added by the code from the built team and not typed into the row. Inside the League the same text names the level of the one who waits next. And the official at Victory Road's gate, a person who already speaks there, says the range of the five in his go-ahead, before the longest walk of the game. Why: one rule for every boss wherever a direction puts it, no new person, readable again, and a new chapter gets it by marking its row. It is the kind of readout Radical Red is reported to have. Weak: a player who never opens QUESTS hears only the official.

Option 3: only after a loss, as today for Gyms and the rival, widened to every boss. Cheapest and gives nothing away before the first try, but the first loss stays a surprise, and after a loss in the League the way back is the longest of the game.

What option 2 needs in code: one function that gives the highest level of the team the game builds for any trainer and the player's type (today's serves the eight Gyms only); a mark on the Next Step rows that lead to a boss; the League's part of Next Step; one changed text of the official. Stays as it is: the Gym guide's line, the level lines of the talk after a loss, the saved ids of the quest log, every boss's team and level, and the fact that there is no cap.

Cost: one coder ticket, size normal. Risks: the fullest Next Step rows have five lines already, so the added line may need a row shortened or the panel's word from the ui team; a number read as a cap. It cannot be built side by side with the proposals on the rules and on the trials: all three change mentor.c. First: the owner's pick; the chosen direction's list of required bosses from the story team; balance's word that a text may show the shifted level.

### Accepted when
- A unit test walks the table of covered bosses for all 18 types and fails where the text before the fight does not hold the highest level of the team the game builds for that type. It fails today for every row.
- The same test fails when a boss of the game's own lists (the League, the villains, Wally, the rival) stands neither in the table nor in the list of those left out with their reason.
- The Three Trials entry says, while a trial is open, at which level its guardian fights, and fits its panel for all 18 types.
- The story check reads the official's line and the Next Step text in the League's hall for at least three types, and a picture of each was looked at.
- The next play round asks its one question on how players learn a boss's strength.

## The rules a player plans by are told inside the game, in one place that can be read again
team: text
owner_team: player-experience
priority: high
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/audit/text-2-game-words.md, findings 2 and 6, read with its part of agents/work/ideas-1/checks.md; the review, agents/results/ideas-1/review-player-experience.md (until the round ends agents/work/ideas-1/review-player-experience.md); looked up for this correction: app/src/monotype/mentor.c line 891 (BufferMonotypeQuestEntry), app/include/constants/monotype_quests.h (the ids, 23 of them), app/src/monotype/quest_log.c lines 154 to 161 (the seen marks: two variables of 16 bits), app/src/battle_message.c lines 911 and 912, app/data/scripts/monotype_mentor.inc line 308; agents/work/ideas-1/research/text-writing.md, findings 9 and 12; agents/work/ideas-1/research/owner-retention-and-two-hoenn-hacks.md, parts 1.8 and 6 (P1.1)
paths: app/include/constants/monotype_quests.h, app/src/monotype/mentor.c, app/src/monotype/quest_log.c, app/src/battle_message.c, tests/unit/monotype.c, tests/play/story_check.py, docs/DESIGN.md
tests: make check -j4 TESTS=Monotype; uv run tests/play/story_check.py -j 4

### What
What is missing. The game explains what happens to the player at the moment it happens (the off-type catch, the evolution warning, field moves by Badge, the Exp. Share, Mega Evolution). What a player needs to plan with is said nowhere that the audit or the checker could find: wild levels follow the team, experience is scaled, there is no level cap, an off-type Pokémon is twice as easy to catch, a shiny of the type is twice as likely, a lost boss fight costs no money, some species have another type than in Emerald.

The exchange aide, the hack's main way to widen a team. Corrected against the first version: the aide is not the only one who explains the exchange. The mentor names it after a lost fight when a swap is the answer (PROF. BIRCH's aide here will swap three of your others for a new partner of the type), and Next Step tells of the Petalburg aide's gift. What is still missing is the word at the moment it is needed: the message at an off-type catch says where the Pokémon went and does not name the aide.

How sure. One auditor's keyword search of the hack's scripts, its two dialogue generators and its C strings found no line on the seven rules; the checker's own search found none either and marks the claim not settled, because a search cannot prove that a line is absent. No player was ever asked: round 4's players were AI and no interview question was about rules. So that the rules are untold is likely; that players miss them is a guess. The reviewer did not check whether the shiny rule works as docs/DESIGN.md says.

What other hacks do, and what players say. Most hacks keep such rules in documents outside the game; changed types surprised two reviewers and a wrong outside guide was reported once (3 voices, seen through search). Emerald Seaglass by Nemo622 puts its level caps in a notebook in the game, named as a plus by one blogger: https://bioactivesolstice.blogspot.com/2024/11/a-look-back-at-pokemon-emerald-seaglass.html . Against forced teaching: one player each on instructions said once with no way to see them again ( https://eeveeexpo.com/pivot/ ), on tutorials that cannot be skipped, and on a forced Mega explanation (fan games, not GBA hacks). The owner's paper finds hidden information a repeated signal in one PokéCommunity thread of which four of five pages were read by the owner's researcher, not by this round: https://www.pokecommunity.com/threads/what-quit-moment-made-you-drop-a-large-pokemon-fangame-hack.524956/ . The reviewer read none of these pages again.

Monotype and the 18 types. The rules are the same for every type, so the text is written once; only the list of species whose type was changed differs by type. A player runs this game up to 18 times, so nothing may be forced on a second run. It holds under each campaign direction A, B and C: the rules are the game's, not the story's. A longer way to level 90 makes the rules of levels and experience matter more.

### Expected outcome
A player who wonders why wild Pokémon are suddenly stronger, or whether training past a boss is allowed, finds the answer inside the game in under a minute, on a first run and on the tenth, without a wiki and without a lecture.

### Proposed change
Three whole options for the owner.

Option 1, the usual practice of hacks: a rules page outside the game (the patch's read-me and the showcase). Cost: a document, no game change. Weak: it is what the research found complaints about, and a phone player does not open it.

Option 2, my pick: one entry RULES in QUESTS, one text for all 18 types, about eight short lines, there from the first Pokémon; and one pointing line at the first need: the first off-type catch names the exchange aide in the Pokémon Center. Why: QUESTS already holds the mentor, field moves, trials and legends, it can be read again at any time, it forces nothing, and it costs one text. Numbers that the balance of a longer campaign will move are not typed in: the text states the rule, or reads the number from the game's data.

Option 3: a person asked. The exchange aide who stands in every Pokémon Center gets a second answer (how levels, catching and experience work here). No change to a screen, but the rules are then spread over a conversation and nothing shows them at a glance.

What option 2 needs in code, looked up after the review. An entry is built in mentor.c and has an id in monotype_quests.h; both were missing from the first version's paths. The new id is added after the last one, because the ids are kept in the save; the marks for a read entry have room for 32 ids and 23 are taken. The existing test that every entry fits its panel in every state then covers the new one by itself. The catch message is one of two battle strings; whether the pointing words fit that box or need a box of their own, and whether they show once or every time, is decided on the picture (once would cost one saved flag, which the coder names).

Stays as it is: the ids and the order of today's entries, every other entry's text, and the catch message's words on where the Pokémon went.

Cost: one coder ticket, size normal; a picture of the entry and of the catch message for the owner. Risks: more text in a log that players may not open (see the proposal on naming QUESTS); a rule stated wrongly is worse than none, so balance signs each sentence. It cannot be built side by side with the proposals on levels and on the trials: all three change mentor.c. First: the owner's pick; balance's wording of scaled experience and wild levels; the ui team's word on where the entry stands in the list.

### Accepted when
- A unit test fails when the entry is not listed from the first Pokémon for any of the 18 types, or when its text lacks the word that stands for one of the seven rules. It fails today: there is no such entry.
- The existing test of every quest entry's fit passes with the new entry for all 18 types.
- Each sentence of the entry is matched to the code or table it describes, by a reviewer who did not write it.
- A picture of the entry and of the changed catch message was looked at for the longest type and species names.
- The next play round asks its one question on the rules, and the answers are read against what the entry says.

## QUESTS and its Next Step are named in the first hour
team: text
owner_team: player-experience
priority: normal
size: small
needs_owner: yes
evidence: agents/work/ideas-1/audit/text-2-game-words.md, finding 1 (app/data/scripts/monotype_trials.inc, line 282; app/data/maps/EverGrandeCity/scripts.inc, line 76; app/data/scripts/monotype_quests.inc, line 20), with the correction in agents/work/ideas-1/checks.md; the review, which accepts it, agents/results/ideas-1/review-player-experience.md (until the round ends agents/work/ideas-1/review-player-experience.md); agents/work/ideas-1/research/text-writing.md, findings 10 and 11; agents/work/ideas-1/research/ui-2-look-and-comfort.md, part 5 (one voice, not yet checked by a second agent)
paths: app/dev_scripts/monotype_boss_text.py, app/src/monotype/data/boss_text.h, app/include/constants/monotype_lines.h, app/data/maps/LittlerootTown_ProfessorBirchsLab/scripts.inc, tests/unit/monotype.c, tests/play/story_check.py, docs/STORY.md
tests: python3 app/dev_scripts/monotype_boss_text.py; make check -j4 TESTS=Monotype; uv run tests/play/story_check.py -j 4

### What
What is missing. The quest log holds the next step of the story for every one of its steps, the mentor, the field moves, the trials and the legends. The menu shows QUESTS from the first Pokémon, and no scene of the first hours names it. The word is spoken in the mentor's call after the third Badge (Your QUESTS list has the details.), by the League's official after the eighth, and in the notice of a side quest the player happens to accept. The checker confirms the three places and corrects the audit's word never: not early, but not never.

How sure of the effect. Not at all. Round 4's AI players got the Next Step line from their tools, so no round has shown whether a player finds the log alone. That is a guess until a person plays or a play round hides that line from the players' tools.

What other hacks do, and what players say. In Syvin, a small fan game without a log, four players were stuck or asking within about a week (one of them about an item and not about the way, by the reviewer's reading) and one asked for a quest system: https://eeveeexpo.com/syvin/ . Solar Eclipse lets the player phone the rival for the next step: https://eeveeexpo.com/threads/9048/page-2 . One designer refuses logs because they turn a story into a checklist. A precedent the researcher missed and the review found: Pokémon Unbound hands the player its Mission Log in an early scene of the story, from the player's mother ( https://unboundwiki.com/walkthrough/part-1/ , a fan wiki). This evening's paper on three Emerald hacks found a log in none of them and a checklist on paper in one; it reads this game's log as ahead of all three (one researcher, makers' documents, not yet checked).

Monotype and the 18 types. One sentence serves every type. The log matters more for a one-type run, since its steps for trials and legends differ by type, and more under A, B and C alike, since each adds steps that are not a Badge, and round 4's largest group of hints was asked at such steps.

### Expected outcome
A first-time player knows before the first Gym that the menu holds a page that says where to go next, and a returning player after a week away knows where to look.

### Proposed change
Three whole options for the owner.

Option 1, my pick: Professor Birch says it in the lab, in one box, where he already names the mentor. One sentence for all 18 types, written in the boss-text generator like his line on the mentor. Why: it is the place where the game already introduces its own additions, it is what Unbound does with its log, and it costs one line.

Option 2, the usual practice of games with a log: a notice without a speaker the first time the menu is opened or the first step is set (in the style of Added to QUESTS). No person's voice is touched; easy to press through. It would change app/data/scripts/monotype_quests.inc and not the files named above.

Option 3: the mentor says it in Oldale, each in their own voice. Warmest, and 18 lines to write and keep, in the scene that is already the longest of the mentor's (6 boxes, about 20 lines).

What option 1 touches, completed after the review: the generator and the header it writes, a new line id, the lab's script that shows the line, the story check and the story document. Stays as it is: Birch's line on the mentor and every other box of the lab.

Cost of option 1: a small coder ticket. Risk: one more box in the opening. First: nothing; it holds whatever direction is chosen.

### Accepted when
- A unit test fails when no line of Professor Birch in the lab holds the word QUESTS for any of the 18 types; the existing test of every type line's fit covers its width. It fails today.
- The story check's lab scene reads the new box for at least two types and both rivals, and a picture of it was looked at.
- The width test passes with the longest player name.
- If the owner allows a play round whose tools hide the Next Step line, its players are counted: how many opened QUESTS before the first Badge.

## Before a chapter is written: a writer's page of the voices as they are, and a script that lists Emerald's lines left around a rewritten scene
team: text
owner_team: player-experience
priority: normal
size: normal
needs_owner: no
evidence: agents/work/ideas-1/audit/text-1-story-words.md, the table of voices, findings 7 to 10 and the ten points a writer must know first, read with its part of agents/work/ideas-1/checks.md; the review, agents/results/ideas-1/review-player-experience.md (until the round ends agents/work/ideas-1/review-player-experience.md); looked up for this correction: app/data/text/match_call.inc lines 2315 and 2330, the paths of TXT-034; agents/work/ideas-1/research/text-writing.md, findings 1, 4 and 6; agents/work/ideas-1/research/owner-retention-and-two-hoenn-hacks.md, parts 1.3 and 6 (P1.4)
paths: agents/teams/text-voices.md, agents/teams/text.md, agents/teams/base_lines.py, tests/tools_check.py, docs/WORKFLOWS.md
tests: python3 tests/tools_check.py; python3 tests/docs_check.py

### What
What is missing. The hack's new scenes carry the story and were quoted with praise by a few of round 4's AI players (Maxie's speech in 4 games, Archie's in 2, by narrow word match). Beside them stand Emerald's own lines in another register, and lines that the new story made untrue: the lines about a green Pokémon that TXT-034 corrects were all of this kind. The audit found by search, not by a full reading, Emerald lines that cackle beside a rewritten sober speech at three villain call sites (the checker corrects one attribution: Fufufu is Archie's at Mt. Pyre, It will be savage is Maxie's), Archie, Wallace and Birch each in two registers, Steven with one new line, and all nine hack-written opening lines of the three admins beginning with a laugh and naming no motive. What a writer must know about the box (two lines of about 34 characters, a press for each line past the second, one box in a fight, a 1,000-byte buffer, which mentor boxes must stand alone) exists only in that audit paper.

Why it matters now. The three directions rewrite at the least 13, 19 or 72 scenes, and the owner is shown a few lines of sample dialogue for each before choosing. Without one page each writer learns the box and the voices anew, and every rewritten scene can leave lines of the old story around it.

What other hacks do, and what players say. The owner's paper asks for voice sheets, notes on continuity and a proofreading pass, and reports two single players who stopped: one over a familiar Pokémon replaced without a reason, one over Hoenn's people written out of character. Gaia's second half was found weaker in its small lines and its developer said they had tired of writing so many (seen through search, a few voices). A darker tone told by people in their own words is advised by one maker's post and a few reviews; the checker calls that base thin.

Monotype and the 18 types. The page says for each kind of line whether it is written once, three times (ahead, even, behind) or 18 times, so a writer sees what a new line costs before writing it. It also holds the audit's count that 58 of 60 boss lines before a fight and 100 of 122 lines during one say the type in the same shape (the reviewer did not count these again), with the rule that follows for new bosses: the type is named once a boss, where it matters. It changes no line of today's game, and it serves A, B and C alike.

Related and not the same: DOC-052 asks for a brief of the player-experience team's seats after a play test; this is a page for whoever writes lines.

### Expected outcome
Whoever writes for the next version starts from one page and one list: how each person speaks today with two lines as proof, what is open about them and waits for the owner's direction, what a box holds, what a line costs in versions, and for each scene to be rewritten the Emerald lines that stand in the same map and in the calls and shared scripts that speak of the same thing. No second batch of green lines.

### Proposed change
Two pieces, neither of which changes the game; both now stand in the paths, which the first version left out.

First, the page agents/teams/text-voices.md, linked from the text team's brief: the voices as the audit recorded them, with the checker's corrections; the ten points on the box; the cost of a line in versions; the count of boxes of today's longest scenes as a measure, not a limit (the two speeches players praised are also the two longest, 12 boxes each, so the evidence speaks for no hard limit); and a short list headed open, for the owner: what the admins want, which Archie stays, whether the mentors' comedy sits beside a darker last act. The brief gets the rule that the page changes in the same commit as a change to a voice.

Second, the script agents/teams/base_lines.py, which only reads. It answers the review's two questions this way. Which lines the hack did not write: this checkout has no history of the base project and no tag for it, so the script is given a folder with the base project at the version the hack is frozen on (the orchestrator fetches it once; app/README.md names the project); a text whose label and words are the same there is Emerald's, every other is the hack's. Without that folder it prints every text of the map and says that it could not tell them apart. Which phone calls belong to a scene: nothing ties a call to a map, so the script has a second mode that takes words (green, a name, a place) and prints every text of the match calls and the shared scripts that holds one of them.

Not part of this ticket: the full reading of Emerald's people, signs and trainers on the story's way, which neither audit reached. It needs one reading agent with that list and so the owner's yes for its cost; it is asked in my report.

Other ways: leave it to each ticket's reviewer (that is how the green lines stayed), or rewrite every Emerald line on the story's way (that is direction C's size, whatever direction is chosen). Cost: one writer of documents and one small tool ticket. Risk: a page nobody keeps current. First: nothing; TXT-034 need not land first, since the script is tried on the state before it.

### Accepted when
- The page exists, each voice has two lines quoted with their file, and a reviewer who did not write it finds every statement in the audit or the files.
- tests/tools_check.py fails when the script, run on a made-up map folder beside a made-up base folder, does not mark the changed text as the hack's and the unchanged one as Emerald's. It fails today: there is no script.
- Run on the three map folders of TXT-034 (Sootopolis City, Mt. Pyre's summit, Fortree City) as they stood before that ticket, it prints each line the ticket had to change there as Emerald's; run with the word green it prints the rival's two calls in app/data/text/match_call.inc.
- Its command stands in docs/WORKFLOWS.md, and the documents check passes.

## The first trial's call says what the three trials are for, and a later demand before a door is told when its first piece opens
team: text
owner_team: player-experience
priority: normal
size: small
needs_owner: yes
evidence: agents/work/ideas-1/audit/text-2-game-words.md, findings 3 and 4, read with its part of agents/work/ideas-1/checks.md; the review, agents/results/ideas-1/review-player-experience.md (until the round ends agents/work/ideas-1/review-player-experience.md); looked up for this correction: app/data/scripts/monotype_trials.inc lines 265 to 296 (the two calls) and 505 to 521 (Wallace), app/src/monotype/mentor.c lines 926 to 962 (the Three Trials entry), app/src/braille_puzzles.c line 98, the Gym scripts' NoRematch, app/data/maps/EverGrandeCity/scripts.inc lines 61 to 76, agents/tickets/archive/TXT-031 (the owner, Dec 28)
paths: app/data/scripts/monotype_trials.inc, app/src/monotype/mentor.c, tests/unit/monotype.c, tests/play/story_check.py, docs/STORY.md, agents/mcp/play/story.py
tests: make check -j4 TESTS=Monotype; uv run tests/play/story_check.py -j 4

### What
What is wrong, and it is less than the first version said. The first of the three trials opens at Badge 3 with a phone call that gives an order and no reason (It's guarding something old. That is your trial.). The Three Trials entry appears in QUESTS with that call, as the owner decided on Dec 28, and says where the guardian is and when the next trial opens. Neither says what the trials are for or that anything waits on them. The first person to say so is Wallace, in the Cave of Origin and at the Sky Pillar's door (The PILLAR stays silent until you have passed them all.), with how many are left and where the next one is.

What is not wrong: the League's demands. The first version said they are told too late. The review showed, and the code confirms, that every piece of them opens only with the eighth Badge: the sealed ruins, the Cave of Origin and the Leaders' rematches all ask for it, and Juan names the demands at that moment; the gate's official repeats them with the player's counts. So today the telling and the first piece already meet, and nothing changes there.

How sure. The texts were read in the scripts and hold. The play evidence does not show a harm. Of round 4's 206 hint requests the reviewer matched 61 to the legends or the gate; all 61 ask where, which or how, and 59 came with eight Badges, after Juan's speech: they show AI players who could not find places, not players told too late. About 10 hints were on the trials by the audit's rough match, not counted again. The two code comments the first version offered record faults that the same code has since put right. So the case for today's game is one of sense: a task given without a reason. The larger case is the next version: directions A, B and C may each open trials, legendary places or other demands earlier, and then a late telling would become real.

What other hacks do, and what players say. The owner's paper lists a rule the game does not tell among the reasons players stop a long hack, and names critical information placed in one line that can be missed as a likely mistake (one thread; the owner's own research). Emerald Legacy's makers are said to publish a checklist in play order with the optional goals listed where they open: https://mryakobo.github.io/poke-emerald-legacy-docs/ (the reviewer's reader was cut off before the checklist, so this is not confirmed). Neither the researcher nor the reviewer found a hack that tells a gate's demands inside the game.

Monotype and the 18 types. The trials, their places and their guardians differ by type; the sentence that says what they are for does not, and both calls are one text for all 18 mentors.

### Expected outcome
From the first trial on a player knows that there are three and that something later in the story waits on them. And whatever the chosen direction requires before a door opens, the player hears it from a person the first time a piece of it can be done, and can read it again in QUESTS from that moment.

### Proposed change
Three whole options for the owner.

Option 1, my pick: the call says it. Both versions of the Badge 3 call get one sentence: there are three trials, and what stays shut without them. The Three Trials entry says the same while a trial is open. With it the rule is written into the story check, so that it holds for whatever the next version adds: at the scene where the first piece of a requirement opens, the text there or the QUESTS entry names what it counts for. The League's demands pass that step today.

Option 2, the entry only: no word is added to the call, and the Three Trials entry alone gets the sentence. Nobody speaks more than today, which fits the owner's remark that the mentor takes part too often; it rests on players opening the log.

Option 3: no change to today's words. Only the rule and its step in the story check, for the next version's chapters.

Taken out after the review: an entry in QUESTS from the first Badge that lists everything the League will ask. It goes against the owner's decision of Dec 28 that the Three Trials entry stays hidden until the mentor first speaks of the trials, and it shows the late game early.

How much the sentence may give away at Badge 3 is the story team's and the owner's: the legendary of the type is first named after Badge 6. The least it says is that there are three and that a way later in the story stays shut without them. Stays as it is: Juan's speech, the official's two texts, Wallace's lines, the entry's place in the list and when it appears.

Cost of option 1: two changed texts and one entry, a small coder ticket. Risk: one more line in a call of the mentor. It cannot be built side by side with the proposals on levels and on the rules: all three change mentor.c. First: the owner's pick and the wording from the story team; under direction C it is part of the rewrite.

### Accepted when
- A unit test fails when the Three Trials entry, with the first trial open and none passed, does not say that there are three and what waits on them, or does not fit its panel, for any of the 18 types. It fails today.
- The story check has a step that stands at the scene where the first piece of each requirement opens and fails when neither the text there nor the QUESTS entry names what it counts for; it runs for at least three types with different trial places, fails for the Badge 3 call as it is today and passes for the League's demands.
- docs/STORY.md and the hints of agents/mcp/play/story.py say the same as the new text.
- The next play round asks its one question on the tasks that are not a Gym.

## Outside the written scenes each mentor opens in their own voice: one own first line for the Gym advice, the talk after a loss and the trial call
team: text
owner_team: player-experience
priority: normal
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/audit/text-1-story-words.md, findings 2, 3 and 10, read with its part of agents/work/ideas-1/checks.md; the review, agents/results/ideas-1/review-player-experience.md (until the round ends agents/work/ideas-1/review-player-experience.md); looked up for this correction: app/src/monotype/mentor.c lines 352 to 393 (the advice), app/data/scripts/monotype_mentor.inc lines 263 to 270 (the first box after a loss), app/data/scripts/monotype_trials.inc lines 265 to 296 (the calls), app/dev_scripts/monotype_boss_text.py line 497 (the storm line), agents/tickets/archive/TXT-031 (the owner, Dec 28); agents/work/ideas-1/research/text-writing.md, findings 5, 6 and 8
paths: app/dev_scripts/monotype_mentor_text.py, app/src/monotype/data/mentor_text.h, app/src/monotype/mentor.c, app/src/monotype/loss.c, app/include/monotype.h, app/data/scripts/monotype_mentor.inc, app/data/scripts/monotype_trials.inc, tests/unit/monotype.c, tests/play/story_check.py, docs/STORY.md
tests: python3 app/dev_scripts/monotype_mentor_text.py; make check -j4 TESTS=Monotype; uv run tests/play/story_check.py -j 4

### What
What is wrong. Each of the 18 mentors sounds like one person in the six written scenes, the goodbye and the practice fight (the checker's correction of the audit). Four other talks are one text for all 18, with only the name filled in: the advice before Gyms 2 to 8, the talk after a lost Gym or rival fight, the two trial calls, and the line in the storm. Jasmine, Karen and Lt. Surge say the same sentences. In 5 of 126 games of round 4 an AI player reported the name before the talk after a loss as a wrong name (LT. SURGE: WINONA's team is FLYING-type). The audit reads that as a speaker who is not remembered; it does not show that people would be confused. How often a player hears the shared texts was not counted: an advice can be heard once, the talk after a loss only after a loss.

Why it matters now. Every boss a direction adds brings one more advice and one more talk after a loss. Written per mentor that is 18 texts a boss; written once it is the same text again, in more places. The owner noted on Dec 28 that the mentor takes part too often, and that cuts are theirs to pick.

What other hacks do, and what players say. Neither the researcher nor the reviewer found a hack that gives one companion many voices at low cost. The nearest case is an official game: two named critics say the companion of Sword and Shield shows up too often and grates, more so because he also carries the tutorials: https://en.wikipedia.org/wiki/Hop_(Pok%C3%A9mon) (the reviewer read it again, and it holds). A craft guide, not player evidence, advises a distinct first line and a plain text after it. The engine has a box of its own for a speaker's name that the hack's scripts do not use ( https://expansion-docsite-kildemal.pages.dev/tutorials/how_to_namebox ); its behaviour in a battle and on the phone was not checked by anyone, and a name box alone would not tell a player who Lt. Surge is.

Monotype and the 18 types. The mentor is the type's face: one for each type. This is the part of the text where a second run with another type should feel most different, and where it now feels most alike.

### Expected outcome
When the mentor speaks before a Gym, after a loss or on the phone for a trial, the first line is theirs alone and makes plain that it is the player's mentor; what follows stays one checked text. No talk before a Gym or on the phone is longer than today. A new boss costs no new line for any mentor.

### Proposed change
Corrected after the review, which found three faults in the first version: one pool of 108 lines could not serve both the advice and the talk after a loss; the trial calls and the storm line were named and then left out; and every talk would have grown, against the owner's remark.

Three whole options for the owner.

Option 1, my pick: one own first line for each mentor in each of three situations, 54 short lines written once, and no pool. Before a Gym it takes the place of the shared first box (Good, I caught you before the GYM.), so the advice has as many boxes as today. On the phone it takes the place of the shared greeting (it's me.) in both calls, so the call is no longer. After a loss it is one new box before the shared first one, which then drops its name: the talk after a loss grows by one box, the only place where anything grows. Each line carries the tie to the player (your mentor, or the mentor's own way of saying it). No line is drawn in turn, so nothing is stored and nothing is random. Why: voice at the three places where the shared text is heard, the wrong-name reading answered in words, no growth with the number of bosses under A, B or C. If the owner wants a second line for the advice, so that seven Gyms do not open alike, it is picked by the Gym's number: 18 lines more, still nothing stored.

Option 2, the fullest: every advice and every talk after a loss written for each mentor. Today 7 advices and the talk after a loss times 18; every added boss adds 18 more. Best voice, and the cost the Gaia developer's remark warns of.

Option 3, the smallest: keep the shared texts; their first sentence says It's your mentor, NAME, once, for all 18 alike. Three lines changed. The voices stay as they are.

Left out on purpose: the mentor's line in the storm. It is a scene of the climax, which every direction rewrites or moves, so who the mentor is in that scene is a need of the story team and no part of this ticket. Also left out: how often the mentor appears; the cuts are the owner's to pick.

Beside each of the three, as a question of the look and not of the words: the speaker's name in a box of its own. That is the ui team's to show in three pictures before the owner decides.

What option 1 needs in code: the 54 lines in the mentor's generator and its header; the advice, the talk after a loss and the two calls each read their first line from there (the calls use all three of their slots today, so the call text is cut in two or gets a fourth slot). Stays as it is: the body of the advice (the Pokémon, the TMs, the Mart), the level lines after a loss, the six written scenes, the goodbye, the practice fight, and the save.

Cost of option 1: one writer's pass of 54 lines of at most one box each, one coder ticket, size normal. Risks: a line heard before seven Gyms can grate as the shared one does today; the lines must stand before any body. First: the owner's pick. It can be written before the direction is chosen, since no line names a place or an event.

### Accepted when
- A unit test builds the advice before a Gym, the first box after a lost Gym fight and the trial call for all 18 mentors, and fails when the first box of any of the three is the same words for two mentors once the name is taken out, or when a box does not fit. It fails today for all three.
- The same test fails when the advice for a Gym has more boxes than it has today, or the call more.
- The story check's mentor and loss scenes show the new first lines for at least three types, and their pictures were looked at.
- The next play round asks its one question on the mentor.
