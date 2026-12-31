# The player-experience lead (team text), round ideas-1

## The rules a player plans by are told inside the game, in one place that can be read again
team: text
owner_team: player-experience
priority: high
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/audit/text-2-game-words.md, findings 2 and 6, read with its part of agents/work/ideas-1/checks.md; agents/work/ideas-1/research/text-writing.md, findings 9 and 12; agents/work/ideas-1/research/owner-retention-and-two-hoenn-hacks.md, parts 1.8 and 6 (P1.1)
paths: app/src/monotype/quest_log.c, app/src/monotype/data/quests.h, app/data/scripts/monotype_quests.inc, app/src/battle_message.c

### What
What is missing. The game explains what happens to the player at the moment it happens (the off-type catch, the evolution warning, field moves by Badge, the Exp. Share, Mega Evolution). What a player needs to plan with is said nowhere: wild levels follow the team, experience is scaled, there is no level cap, an off-type Pokémon is twice as easy to catch, a shiny of the type is twice as likely, a lost boss fight costs no money, some species have another type than in Emerald. The exchange aide, the hack's main way to widen a team, is explained only by the aide when spoken to; the message at an off-type catch (app/src/battle_message.c, line 911) does not name the aide.

How sure. One auditor's keyword search of the hack's scripts, its two dialogue generators and its C strings found no line on the seven rules; the checker's own search found none either and marks the claim not settled, because a search cannot prove that a line is absent. No player was ever asked: round 4's players were AI and no interview question was about rules. So that the rules are untold is likely; that players miss them is a guess.

What other hacks do, and what players say. Most hacks keep such rules in documents outside the game; changed types surprised two reviewers and a wrong outside guide was reported once (3 voices, seen through search). Emerald Seaglass by Nemo622 puts its level caps in a notebook in the game, named as a plus by one blogger: https://bioactivesolstice.blogspot.com/2024/11/a-look-back-at-pokemon-emerald-seaglass.html . Against forced teaching: one player each on instructions said once with no way to see them again ( https://eeveeexpo.com/pivot/ ), on tutorials that cannot be skipped, and on a forced Mega explanation (fan games, not GBA hacks). The owner's paper finds hidden information a repeated signal in one PokéCommunity thread of which four of five pages were read by the owner's researcher, not by this round: https://www.pokecommunity.com/threads/what-quit-moment-made-you-drop-a-large-pokemon-fangame-hack.524956/ .

Monotype and the 18 types. The rules are the same for every type, so the text is written once; only the list of species whose type was changed differs by type and can be read from the game's own tables. A player runs this game up to 18 times, so nothing may be forced on a second run. It holds under each campaign direction A, B and C: the rules are the game's, not the story's. A longer way to level 90 makes the rules of levels and experience matter more.

### Expected outcome
A player who wonders why wild Pokémon are suddenly stronger, or whether training past a boss is allowed, finds the answer inside the game in under a minute, on a first run and on the tenth, without a wiki and without a lecture.

### Proposed change
Three whole options for the owner.

Option 1, the usual practice of hacks: a rules page outside the game (the patch's read-me and the showcase). Cost: a document, no game change. Weak: it is what the research found complaints about, and a phone player does not open it.

Option 2, my pick: one entry RULES in QUESTS, one text for all 18 types, about eight short lines, plus one pointing line at the first need: the off-type catch message names the exchange aide in the Pokémon Center. Why: QUESTS already holds the mentor, field moves, trials and legends (the audit), it can be read again at any time, it forces nothing, and it costs one text. Numbers that the balance of a longer campaign will move are not typed in: the text states the rule, or reads the number from the game's data.

Option 3: a person asked. The exchange aide who stands in every Pokémon Center gets a second answer (how levels, catching and experience work here). No change to a screen, but the rules are then spread over a conversation and nothing shows them at a glance.

Cost of option 2: one coder ticket, size normal; a picture of the entry for the owner. Risks: more text in a log that players may not open (see the proposal on naming QUESTS); a rule stated wrongly is worse than none, so balance signs each sentence. First: the owner's pick; the ui team's word on room in the log (the audit counts 9 spare seen bits of 32); balance's wording of scaled experience and wild levels.

### Accepted when
- A unit test or a story-check step fails when the entry is missing or does not fit its panel for any of the 18 types.
- Each sentence of the entry is matched to the code or table it describes, by a reviewer who did not write it.
- A picture of the entry and of the changed catch message was looked at for the longest type and species names.
- The next play round asks its one question on the rules, and the answers are read against what the entry says.

## Before each required boss that is not a Gym, the League among them, the game tells its highest level
team: text
owner_team: player-experience
priority: high
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/audit/text-2-game-words.md, finding 5 (app/data/scripts/monotype_mentor.inc, lines 273 to 330; app/src/monotype/mentor.c, line 504); agents/work/ideas-1/research/text-writing.md, finding 12; agents/work/ideas-1/research/owner-retention-and-two-hoenn-hacks.md, parts 1.1 and 5 (R-01, R-02); agents/work/ideas-1/campaign-brief.md, the owner's paper
paths: app/src/monotype/data/quests.h, app/src/monotype/mentor.c, app/data/scripts/monotype_mentor.inc, app/src/monotype/loss.c

### What
What is missing. A Gym's guide and the mentor's talk after a lost Gym or rival fight say the level to meet (Their strongest is Lv N; Aim for Lv N). No such line was found for any other boss. In the League's hall the mentor says only to stock up on Revives (mentor.c, line 504). Villain bosses, the trial guardians and the five of the League give no number.

Why it matters now. Each campaign direction raises the League's aces from 67 to 72 today toward 90 and adds bosses without a Badge. The campaign brief says a party stands at 58 when Juan falls and at 71 at the League: the 13 levels between Juan's ace and Wallace's are climbed with no number told.

What other hacks do, and what players say. The owner's paper names a boss above what the way gives in levels as a repeated reason to stop (one thread, read by the owner's researcher), and one early player of Emerald EX met a first boss 3 to 6 levels above the party. Seaglass shows caps in a notebook (one blogger's praise). No hack was found that tells the level after the eighth Badge, and nothing shows whether players would read a number as a cap; this game has none, so the word is the boss's highest level, never a limit.

Monotype and the 18 types. One sentence serves all types. The number must come from the team the game really builds against the player's type, not from a typed figure. Not verified: whether a boss's highest level differs by type, and whether the function behind the Gym guide's number serves other bosses. It holds under A, B and C: every direction has a League and bosses outside the Gyms, wherever it puts them. Related and not the same: the archived ticket on hints after a lost boss fight left the League out by its own words.

### Expected outcome
A player always knows how strong the next required boss is before walking in, so a loss is about the fight and not about a number nobody told. The owner's wish that the six reach the League's level through play can then be seen by the player too.

### Proposed change
Three whole options for the owner.

Option 1, the usual practice (Emerald's own Gym guide): a person at each boss's door says the number when spoken to. Fits Gyms; a villain's hideout or a guardian's cave has no such person, so the story team would have to place one for every boss.

Option 2, my pick: the Next Step line of the step that leads to a required boss ends with Their strongest is Lv N, read from the game's data, and the League's hall mentor says the five aces' levels in one box. Why: one rule for every boss wherever a direction puts it, no new person, readable again, and a new chapter gets it by adding its row. Weak: a player who never opens QUESTS misses it outside the League.

Option 3: only after a loss, as today for Gyms and the rival, widened to every boss. Cheapest and gives nothing away before the first try, but the first loss stays a surprise, and after a loss in the League the way back is the longest of the game.

Cost of option 2: one coder ticket, size normal. Risks: Next Step holds four lines of 220 pixels and some rows are full; a number read as a cap. First: the chosen direction's list of required bosses; balance's word on levels by type; the ui team's word on the panel.

### Accepted when
- A unit test walks every required boss of the campaign and fails where no text before the fight holds its highest level, or where the number differs from the built team's.
- The story check reads the line at the League's hall for at least three types, and a picture of it was looked at.
- The next play round asks its one question on how players learn a boss's strength.

## What the story demands is said when its first piece opens, with the reason
team: text
owner_team: player-experience
priority: high
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/audit/text-2-game-words.md, findings 3 and 4 (app/data/scripts/monotype_trials.inc; app/data/maps/SootopolisCity_Gym_1F/scripts.inc; app/data/maps/EverGrandeCity/scripts.inc, line 76), read with its part of agents/work/ideas-1/checks.md; agents/work/ideas-1/research/owner-retention-and-two-hoenn-hacks.md, summary and part 1.4
paths: app/data/scripts/monotype_trials.inc, app/src/monotype/data/quests.h, tests/play/story_check.py

### What
What is wrong. The first of the three trials opens at Badge 3 with a phone call that gives an order and no reason (It's guarding something old. That is your trial.). That all three are required is first said after Badge 7 (The PILLAR stays silent until you have passed them all.). The League's two demands, three of the six legendary places and four Gym rematches, are told all at once after Badge 8, by Juan and by the official at the gate.

How sure. The texts and their places were read in the scripts and hold. That players learn of both too late to plan rests on AI players of round 4 whose tools showed them the Next Step line: the largest group of their hints, about 69 of 206 by a rough keyword match, asked about the legends and the gate, and 10 about the trials. The checker calls the conclusion too strong on that base. Two comments in the code record earlier play: a run that stood two hours at a Gym door with two of three trials, and an entry moved up because 52 games missed it.

What other hacks do, and what players say. The owner's paper lists a rule the game does not tell among the reasons players stop a long hack, and names critical information placed in one line that can be missed as a likely mistake (one thread; the owner's own research). Emerald Legacy's makers publish a checklist in play order with the optional goals listed where they open: https://mryakobo.github.io/poke-emerald-legacy-docs/ (their own document; three player voices on the hack in all). No hack was found that tells a gate's demands inside the game.

Monotype, the 18 types, and the directions. The trials, their places and the legendary places differ by type; the sentence that says they are required does not. Directions A, B and C may each move the trials, the Totem and the League's gate, so this proposal fixes no wording today. It fixes the rule each direction is written to and the check that holds it.

### Expected outcome
Whatever the chosen direction requires before a door opens, the player hears it from a person the first time a piece of it can be done, with why it is asked, and can read it again in QUESTS from that moment. Nobody reaches a shut door and learns there what was needed three Badges ago.

### Proposed change
Three whole options for the owner.

Option 1, my pick: tell it at the first piece. The person who opens the first piece (today the mentor's call at Badge 3) says that it counts toward a named door and why; the QUESTS entry of the requirement appears then, with what is done and what is left. The League's demands are named by a person no later than the first legendary place or the first rematch a player can reach. Why: it is the only option in which the telling and the doing meet, and it costs sentences, not scenes.

Option 2, the usual practice of games with a log: no change to any conversation; one entry in QUESTS, there from the first Badge, lists everything the League will ask, greyed until it opens. Cheapest, but nobody speaks of it, so it rests on players opening the log, and it shows the late game early.

Option 3: keep the late telling and soften the door. The gate's official and Wallace name each missing piece with its place, and the nearest Pokémon Center's people repeat it. No early spoilers, but the planning problem stays.

Cost of option 1: two to four changed texts and their QUESTS rows once the direction is chosen, one coder ticket; under direction C it is part of the rewrite. Risks: an early word on the League's demands gives away that legendaries exist for the type. First: the owner's choice of direction; the story team's list of what each direction requires, and who says it.

### Accepted when
- The story check has a step that stands at the scene where the first piece of each requirement opens and fails when neither the text there nor the QUESTS entry names the door it counts for.
- The step runs for at least three types with different trial places.
- The next play round asks its one question on the League's demands, at whatever point each player stands.

## A check builds every line of the hack for all 18 types and both rivals, and fails on a wrong article or a line too wide
team: text
owner_team: player-experience
priority: high
size: small
needs_owner: yes
evidence: agents/work/ideas-1/audit/text-1-story-words.md, finding 5 and its list of what is not known (app/dev_scripts/monotype_boss_text.py; app/src/monotype/lines.c), confirmed in agents/work/ideas-1/checks.md, the table of faults; agents/work/ideas-1/research/text-writing.md, findings 2 and 7
paths: app/dev_scripts/monotype_boss_text.py, app/dev_scripts/monotype_mentor_text.py, tests/unit/monotype.c

### What
What is wrong. A sentence written once and filled with a type name can come out wrong for some types: A ICE-type TRAINER and Now a ELECTRIC type, six cases of type and foe that the audit derived from the code and the round's checker confirmed. Those lines are being corrected today under a ticket of their own. The class of fault is not guarded: the unit tests check that mentor, type and boss lines fit their box; they check neither grammar nor truth, and the scenes rewritten in map scripts have no fit test at all when a name or a number is filled in.

Why it matters now. The campaign brief counts what a direction must rewrite at the least: about 98 text boxes under A, 145 under B, 543 under C, with the lines that exist once for each type and the mentor's 18 voices on top. Every new sentence with a type in it can break in the same way, and nobody reads 18 versions of 543 boxes by eye.

What other hacks do, and what players say. Errors in the text are the complaint the research met most often, though mainly in one old thread where makers and players are mixed: 8 posters over two pages name typos or grammar ( https://eeveeexpo.com/threads/214/ ). The rule against building a sentence around a word that changes its article is Microsoft's guide for translators: https://learn.microsoft.com/en-us/globalization/internationalization/concatenation . No hack was found that tests its text this way.

Monotype and the 18 types. This is the one fault only a game with a chosen type has, and it shows for a few types only, so a player of ICE or ELECTRIC meets what the other sixteen never see. It holds under A, B and C and changes nothing a player sees.

### Expected outcome
A line that reads wrong for one type, one foe type or one of the two rivals, or that runs out of its box with the longest name filled in, stops the build of the text before anybody plays it. A writer of a new chapter gets the answer in seconds.

### Proposed change
One check, no tokens: the two generators build each of their strings for every type, every foe type the code can fill in and both rivals, and the check fails on a or an that does not fit the word after it, on a doubled word across a filled slot, and on a width over the box's 208 pixels with the longest contents; the same width measure runs over the hack's texts in map scripts with their filled names and numbers. It also lists, without failing, every box that names the type more than once, for the writer to see. Why this and not reading: it costs one small coder ticket and then nothing, and it is what makes 18 versions affordable. Other ways: an inspector reading the story check's sheets for all 18 types (a whole run took 97 to 145 minutes by the stored records, it needs an agent each time, and it sees only the scenes the check plays), or a writer's rule alone (the research reports such a rule in the hack's scripts; my search of the two generators found none, and the fault happened either way). Risks: a check that knows only a and an misses other grammar; say so in its first lines. First: nothing; it can be built before the direction is chosen. It asks for the owner's yes because it adds a check.

### Accepted when
- The check fails on the two faulty lines as they stood before today's correction, and passes on the corrected ones.
- It fails on a made-up map-script text that fits with a short name and overflows with the longest.
- It runs with the unit tests or the generators, takes under a minute, and its first lines say what it cannot see.

## Before a chapter is written: a writer's sheet of the voices as they are, and a list of Emerald's lines left around each rewritten scene
team: text
owner_team: player-experience
priority: normal
size: normal
needs_owner: no
evidence: agents/work/ideas-1/audit/text-1-story-words.md, the table of voices, findings 7 to 10 and the ten points a writer must know first, read with its part of agents/work/ideas-1/checks.md; agents/work/ideas-1/research/text-writing.md, findings 1, 4 and 6; agents/work/ideas-1/research/owner-retention-and-two-hoenn-hacks.md, parts 1.3 and 6 (P1.4)
paths: agents/teams/text.md, app/dev_scripts/monotype_boss_text.py

### What
What is missing. The hack's new scenes carry the story and were quoted with praise by a few of round 4's AI players (Maxie's speech in 4 games, Archie's in 2, by narrow word match). Beside them stand Emerald's own lines in another register, and lines that the new story made untrue: the lines about a green Pokémon that are being corrected today were all of this kind. The audit found by search, not by a full reading, Emerald lines that cackle beside a rewritten sober speech at three villain call sites (the checker corrects one attribution: Fufufu is Archie's at Mt. Pyre, It will be savage is Maxie's), Archie, Wallace and Birch each in two registers, Steven with one new line, and all nine hack-written opening lines of the three admins beginning with a laugh and naming no motive. What a writer must know about the box (two lines of about 34 characters, a press for each line past the second, one box in a fight, a 1,000-byte buffer, which mentor boxes must stand alone) exists only in that audit paper.

Why it matters now. The three directions rewrite at the least 13, 19 or 72 scenes, and the owner is shown a few lines of sample dialogue for each before choosing. Without one sheet each writer learns the box and the voices anew, and every rewritten scene can leave lines of the old story around it.

What other hacks do, and what players say. The owner's paper asks for voice sheets, notes on continuity and a proofreading pass, and reports two single players who stopped: one over a familiar Pokémon replaced without a reason, one over Hoenn's people written out of character. Gaia's second half was found weaker in its small lines and its developer said they had tired of writing so many (seen through search, a few voices). A darker tone told by people in their own words is advised by one maker's post and a few reviews; the checker calls that base thin.

Monotype and the 18 types. The sheet says for each kind of line whether it is written once, three times (ahead, even, behind) or 18 times, so a writer sees what a new line costs before writing it. It also holds the audit's count that 58 of 60 boss lines before a fight and 100 of 122 lines during one say the type in the same shape, with the rule that follows for new bosses: the type is named once a boss, where it matters. It changes no line of today's game, and it serves A, B and C alike.

### Expected outcome
Whoever writes for the next version starts from one page and one list: how each person speaks today with two lines as proof, what is open about them and waits for the owner's direction, what a box holds, what a line costs in versions, and for each scene to be rewritten the Emerald lines that stand in the same map and in later calls. No second batch of green lines.

### Proposed change
Two pieces, neither of which changes the game. First, a page for writers beside the text team's brief: the voices as the audit recorded them, with the checker's corrections; the ten points on the box; the cost of a line in versions; the count of boxes of today's longest scenes as a measure, not a limit (the two speeches players praised are also the two longest, 12 boxes each, so the evidence speaks for no hard limit); and a short list headed open, for the owner: what the admins want, which Archie stays, whether the mentors' comedy sits beside a darker last act. Second, a script that only reads: for a map or a scene it prints every text of that map and every phone call after it that the hack did not write, so the writer and the reviewer of a rewritten scene check them in the same ticket. The full reading of Emerald's people, signs and trainers on the story's way, which neither audit reached, is done once with that list by one agent. Other ways: leave it to each ticket's reviewer (that is how the green lines stayed), or rewrite every Emerald line on the story's way (that is direction C's size, whatever direction is chosen). Cost: one writer of documents and one small tool ticket, and one reading agent. Risk: a sheet nobody keeps current; it changes in the same commit as the generators. First: nothing.

### Accepted when
- The page exists, each voice has two lines quoted with their file, and a reviewer who did not write it finds every statement in the audit or the files.
- The script, run on the maps of the four files of today's green-line correction, prints each line that ticket had to change.
- The reading pass hands in a list of lines by map, each marked true, stale or wrong for a one-type run.

## QUESTS and its Next Step are named in the first hour
team: text
owner_team: player-experience
priority: normal
size: small
needs_owner: yes
evidence: agents/work/ideas-1/audit/text-2-game-words.md, finding 1 (app/data/scripts/monotype_trials.inc, line 282; app/data/maps/EverGrandeCity/scripts.inc, line 76; app/data/scripts/monotype_quests.inc, line 20), with the correction in agents/work/ideas-1/checks.md; agents/work/ideas-1/research/text-writing.md, findings 10 and 11; agents/work/ideas-1/research/ui-2-look-and-comfort.md, part 5 (one voice, not yet checked by a second agent)
paths: app/dev_scripts/monotype_boss_text.py, app/data/scripts/monotype_quests.inc

### What
What is missing. The quest log holds the next step of the story for every one of its steps, the mentor, the field moves, the trials and the legends. The menu shows QUESTS from the first Pokémon, and no scene of the first hours names it. The word is spoken in the mentor's call after the third Badge (Your QUESTS list has the details.), by the League's official after the eighth, and in the notice of a side quest the player happens to accept. The checker confirms the three places and corrects the audit's word never: not early, but not never.

How sure of the effect. Not at all. Round 4's AI players got the Next Step line from their tools, so no round has shown whether a player finds the log alone. That is a guess until a person plays or a play round hides that line from the players' tools.

What other hacks do, and what players say. In Syvin, a small fan game without a log, four players asked within about a week where to go and one asked for a quest system: https://eeveeexpo.com/syvin/ . Solar Eclipse lets the player phone the rival for the next step: https://eeveeexpo.com/threads/9048/page-2 . One designer refuses logs because they turn a story into a checklist. This evening's paper on three Emerald hacks found a log in none of them and a checklist on paper in one; it reads this game's log as ahead of all three (one researcher, makers' documents, not yet checked).

Monotype and the 18 types. One sentence serves every type. The log matters more for a one-type run, since its steps for trials and legends differ by type, and more under A, B and C alike, since each adds steps that are not a Badge, and round 4's largest group of hints was asked at such steps.

### Expected outcome
A first-time player knows before the first Gym that the menu holds a page that says where to go next, and a returning player after a week away knows where to look.

### Proposed change
Three whole options for the owner.

Option 1, my pick: Professor Birch says it in the lab, in one box, where he already names the mentor. One sentence for all 18 types, written in the boss-text generator like his line on the mentor. Why: it is the place where the game already introduces its own additions, and it costs one line.

Option 2, the usual practice of games with a log: a notice without a speaker the first time the menu is opened or the first step is set (in the style of Added to QUESTS). No person's voice is touched; easy to press through.

Option 3: the mentor says it in Oldale, each in their own voice. Warmest, and 18 lines to write and keep, in the scene that is already the longest of the mentor's (6 boxes, about 20 lines).

Cost of option 1: a small coder ticket. Risk: one more box in the opening. First: nothing; it holds whatever direction is chosen.

### Accepted when
- The story check's opening scene reads the new box for at least two types and both rivals, and a picture of it was looked at.
- The width test passes with the longest player name.
- If the owner allows a play round whose tools hide the Next Step line, its players are counted: how many opened QUESTS before the first Badge.

## The mentor's repeated talk: one shared body, and each mentor's own first line that says who is speaking
team: text
owner_team: player-experience
priority: normal
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/audit/text-1-story-words.md, findings 2, 3 and 10 (app/src/monotype/mentor.c, lines 354 to 393; app/data/scripts/monotype_mentor.inc, lines 264 to 315), read with its part of agents/work/ideas-1/checks.md; agents/work/ideas-1/research/text-writing.md, findings 5, 6 and 8
paths: app/src/monotype/mentor.c, app/data/scripts/monotype_mentor.inc, app/dev_scripts/monotype_mentor_text.py

### What
What is wrong. Each of the 18 mentors sounds like one person in the six written scenes, the goodbye and the practice fight (the checker's correction of the audit). The advice before Gyms 2 to 8, the talk after a lost fight, the trial calls and the storm lines are one text for all 18, with only the name filled in: Jasmine, Karen and Lt. Surge say the same sentences. In 5 of 126 games of round 4 an AI player reported the name before the talk after a loss as a wrong name (LT. SURGE: WINONA's team is FLYING-type). The audit reads that as a speaker who is not remembered; it does not show that people would be confused. How often a player hears the shared texts was not counted: an advice can be heard once, the other talk only after a loss.

Why it matters now. Every boss a direction adds brings one more advice and one more talk after a loss. Written per mentor that is 18 texts a boss; written once it is the template again, in more places. The owner noted on Dec 28 that the mentor takes part too often.

What other hacks do, and what players say. No hack was found that gives one companion many voices at low cost, and none on a companion's voice over a long game. The nearest case is an official game: two named critics say the companion of Sword and Shield shows up too often and grates, more so because he also carries the tutorials: https://en.wikipedia.org/wiki/Hop_(Pok%C3%A9mon) . A craft guide, not player evidence, advises a distinct first line and a plain pool after it. The engine has a box of its own for a speaker's name that the hack's scripts do not use ( https://expansion-docsite-kildemal.pages.dev/tutorials/how_to_namebox ); its behaviour in a battle and on the phone was not checked, and a name box alone would not tell a player who Lt. Surge is.

Monotype and the 18 types. The mentor is the type's face: one for each type. This is the part of the text where a second run with another type should feel most different, and where it now feels most alike.

### Expected outcome
When the mentor speaks outside the written scenes, the first line is theirs alone and makes plain that it is the player's mentor; the advice itself stays one checked text. A new boss costs no new line for any mentor.

### Proposed change
Three whole options for the owner.

Option 1, my pick: a small pool for each mentor, three openings and three closings in their voice (108 short lines, written once), drawn in turn before and after the shared body; each opening carries the tie to the player (your mentor, or the mentor's own way of saying it). The shared body loses its name prefix where the opening has named the speaker. Why: voice where it is heard most, the wrong-name reading answered in words, and no growth with the number of bosses under A, B or C.

Option 2, the fullest: every advice and every talk after a loss written for each mentor. Today 7 advices and the loss talk times 18; every added boss adds 18 more. Best voice, and the cost the Gaia developer's remark warns of.

Option 3, the smallest: keep the template; its first sentence says It's your mentor, NAME, once, for all 18 alike. One line changed. The voices stay as they are.

Beside each of the three, as a question of the look and not of the words: the speaker's name in a box of its own. That is the ui team's to show in three pictures before the owner decides.

Cost of option 1: one writer's pass of 108 lines of at most two box lines each, one coder ticket in the generator; the width test covers them. Risks: a pool heard often can grate like the template; lines must stand before any body. First: the owner's pick. It can be written before the direction is chosen, since no opening names a place or an event.

### Accepted when
- A unit test builds the talk before a Gym and after a loss for all 18 mentors and fails when the first box is the same text for two of them, or when a box does not fit.
- The story check's mentor and loss scenes show the new first lines for at least three types, and their pictures were looked at.
- The next play round asks its one question on the mentor.
