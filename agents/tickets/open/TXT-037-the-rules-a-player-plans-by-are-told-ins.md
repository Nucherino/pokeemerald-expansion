---
id: TXT-037
team: text
owner_team: player-experience
title: The rules a player plans by are told inside the game, in one place that can be read again
status: proposed
resume: -
priority: high
needs_owner: yes
owner_yes: -
size: normal
seen: 1
found_by: The player-experience lead (text), round ideas-1
evidence: agents/results/ideas-1/audit/text-2-game-words.md, findings 2 and 6, read with its part of agents/results/ideas-1/checks.md; the review, agents/results/ideas-1/review-player-experience.md (until the round ends agents/results/ideas-1/review-player-experience.md); looked up for this correction: app/src/monotype/mentor.c line 891 (BufferMonotypeQuestEntry), app/include/constants/monotype_quests.h (the ids, 23 of them), app/src/monotype/quest_log.c lines 154 to 161 (the seen marks: two variables of 16 bits), app/src/battle_message.c lines 911 and 912, app/data/scripts/monotype_mentor.inc line 308; agents/results/ideas-1/research/text-writing.md, findings 9 and 12; agents/results/ideas-1/research/owner-retention-and-two-hoenn-hacks.md, parts 1.8 and 6 (P1.1); agents/results/ideas-1/qa-art-and-player-experience.md
depends_on: -
paths: app/include/constants/monotype_quests.h, app/src/monotype/mentor.c, app/src/monotype/quest_log.c, app/src/battle_message.c, tests/unit/monotype/, tests/play/story_check.py, docs/DESIGN.md
assignee: -
reviewer: -
tests: make check -j4 TESTS=Monotype; uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
What is missing. The game explains what happens to the player at the moment it happens (the off-type catch, the evolution warning, field moves by Badge, the Exp. Share, Mega Evolution). What a player needs to plan with is said nowhere that the audit or the checker could find: wild levels follow the team, experience is scaled, there is no level cap, an off-type Pokémon is twice as easy to catch, a shiny of the type is twice as likely, a lost boss fight costs no money, some species have another type than in Emerald.

The exchange aide, the hack's main way to widen a team. Corrected against the first version: the aide is not the only one who explains the exchange. The mentor names it after a lost fight when a swap is the answer (PROF. BIRCH's aide here will swap three of your others for a new partner of the type), and Next Step tells of the Petalburg aide's gift. What is still missing is the word at the moment it is needed: the message at an off-type catch says where the Pokémon went and does not name the aide.

How sure. One auditor's keyword search of the hack's scripts, its two dialogue generators and its C strings found no line on the seven rules; the checker's own search found none either and marks the claim not settled, because a search cannot prove that a line is absent. No player was ever asked: round 4's players were AI and no interview question was about rules. So that the rules are untold is likely; that players miss them is a guess. The reviewer did not check whether the shiny rule works as docs/DESIGN.md says.

What other hacks do, and what players say. Most hacks keep such rules in documents outside the game; changed types surprised two reviewers and a wrong outside guide was reported once (3 voices, seen through search). Emerald Seaglass by Nemo622 puts its level caps in a notebook in the game, named as a plus by one blogger: https://bioactivesolstice.blogspot.com/2024/11/a-look-back-at-pokemon-emerald-seaglass.html . Against forced teaching: one player each on instructions said once with no way to see them again ( https://eeveeexpo.com/pivot/ ), on tutorials that cannot be skipped, and on a forced Mega explanation (fan games, not GBA hacks). The owner's paper finds hidden information a repeated signal in one PokéCommunity thread of which four of five pages were read by the owner's researcher, not by this round: https://www.pokecommunity.com/threads/what-quit-moment-made-you-drop-a-large-pokemon-fangame-hack.524956/ . The reviewer read none of these pages again.

Monotype and the 18 types. The rules are the same for every type, so the text is written once; only the list of species whose type was changed differs by type. A player runs this game up to 18 times, so nothing may be forced on a second run. It holds under each campaign direction A, B and C: the rules are the game's, not the story's. A longer way to level 90 makes the rules of levels and experience matter more.

## Expected outcome
A player who wonders why wild Pokémon are suddenly stronger, or whether training past a boss is allowed, finds the answer inside the game in under a minute, on a first run and on the tenth, without a wiki and without a lecture.

## Proposed change
Three whole options for the owner.

Option 1, the usual practice of hacks: a rules page outside the game (the patch's read-me and the showcase). Cost: a document, no game change. Weak: it is what the research found complaints about, and a phone player does not open it.

Option 2, my pick: one entry RULES in QUESTS, one text for all 18 types, about eight short lines, there from the first Pokémon; and one pointing line at the first need: the first off-type catch names the exchange aide in the Pokémon Center. Why: QUESTS already holds the mentor, field moves, trials and legends, it can be read again at any time, it forces nothing, and it costs one text. Numbers that the balance of a longer campaign will move are not typed in: the text states the rule, or reads the number from the game's data.

Option 3: a person asked. The exchange aide who stands in every Pokémon Center gets a second answer (how levels, catching and experience work here). No change to a screen, but the rules are then spread over a conversation and nothing shows them at a glance.

What option 2 needs in code, looked up after the review. An entry is built in mentor.c and has an id in monotype_quests.h; both were missing from the first version's paths. The new id is added after the last one, because the ids are kept in the save; the marks for a read entry have room for 32 ids and 23 are taken. The existing test that every entry fits its panel in every state then covers the new one by itself. The catch message is one of two battle strings; whether the pointing words fit that box or need a box of their own, and whether they show once or every time, is decided on the picture (once would cost one saved flag, which the coder names).

Stays as it is: the ids and the order of today's entries, every other entry's text, and the catch message's words on where the Pokémon went.

Cost: one coder ticket, size normal; a picture of the entry and of the catch message for the owner. Risks: more text in a log that players may not open (see the proposal on naming QUESTS); a rule stated wrongly is worse than none, so balance signs each sentence. It cannot be built side by side with the proposals on levels and on the trials: all three change mentor.c. First: the owner's pick; balance's wording of scaled experience and wild levels; the ui team's word on where the entry stands in the list.

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** Review must-fixes are put right. Quest ids, the 32 seen bits and DESIGN's shiny and level-cap lines hold. If the pointing line shows only once, include/constants/flags.h must join paths. Order it with A1, which lays out 23 entries. Research: FireRed's L/R Help System is another approach, and some players called it an annoying screen; a quest-log entry avoids that.

## Accepted when
- A unit test fails when the entry is not listed from the first Pokémon for any of the 18 types, or when its text lacks the word that stands for one of the seven rules. It fails today: there is no such entry.
- The existing test of every quest entry's fit passes with the new entry for all 18 types.
- Each sentence of the entry is matched to the code or table it describes, by a reviewer who did not write it.
- A picture of the entry and of the changed catch message was looked at for the longest type and species names.
- The next play round asks its one question on the rules, and the answers are read against what the entry says.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-player-experience.md.
- 2027-01-01, the orchestrator: paths set to 'app/include/constants/monotype_quests.h, app/src/monotype/mentor.c, app/src/monotype/quest_log.c, app/src/battle_message.c, tests/unit/monotype/, tests/play/story_check.py, docs/DESIGN.md' (it was 'app/include/constants/monotype_quests.h, app/src/monotype/mentor.c, app/src/monotype/quest_log.c, app/src/battle_message.c, tests/unit/monotype.c, tests/play/story_check.py, docs/DESIGN.md').
