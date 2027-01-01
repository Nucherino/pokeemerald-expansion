---
id: SPR-015
team: sprites
owner_team: art
title: With the kit and the reviewer: the three new Leaders are proposed again, and small adjustments to the old Leaders
status: approved
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: Art option 1 and 2 together. Shelf Sorrel until better methods are obtained then resuggest fixes for all the new gym leader sprites and small adjustments to any old gym leader sprites. [the owner's own words, Jan 1, 2027, about 18:30 UTC; option 1 was pieces made by people with verified rights and credit, option 2 a style kit, a style reviewer seat on Opus and the rule to edit the game's own pictures first; choosing 2 was said to include the yes to the new seat]
size: normal
seen: 1
found_by: The engineering lead, round ideas-1, for the tools team: the Art team's methods
evidence: agents/work/ideas-1/ledger.md, "Jan 1, 2027, 18:30 UTC: the Art team's methods": "Shelf Sorrel until better methods are obtained then resuggest fixes for all the new gym leader sprites and small adjustments to any old gym leader sprites."; agents/work/ideas-1/leaders/README.md
depends_on: TLS-315, TLS-316, DOC-067
paths: agents/work/ideas-1/leaders/
assignee: -
reviewer: -
tests: python3 agents/orchestrator/style_kit.py score on each proposed picture; python3 tests/docs_check.py
tokens: 0
---

## What
Sorrel (Grass) is shelved. Lumi (Fairy) and Mote (Bug) are picked, each as one battle picture and one map figure that stands and looks down. The owner wants all three proposed again once the methods exist, and small adjustments to the old Leaders' pictures. This ticket proposes; nothing under app/ changes. What the owner picks for a new Leader goes in with the ticket that builds the Gym; an adjusted old Leader gets a ticket of its own.

What to expect of the old Leaders: their eight are the yardstick itself, so the kit will find little in them, and a picture that differs from the others is not wrong for it. The reviewer has to name a fault a player can see. For some of the eight, perhaps most, the honest answer is "leave it".

Sorrel's earlier pictures (rounds 1 to 3, with the rope splicer, option F, as the direction) lie only in a session's scratch folder, which can go at any time. The orchestrator stores the sheets and option F in agents/work/ideas-1/leaders/ before that; otherwise the artist starts from the words in the README.

Waits for: three tickets of this same file, which must have landed: "The style kit...", "A style reviewer on Opus..." and "The Art briefs name the order of sources...". It does not wait for the trial of programs. The round starts on the owner's word and costs tokens: four artists' runs (one for each new Leader, one for the old eight) and up to three short reviewer's runs a picture. If the papers of round ideas-1 have moved to agents/results/ by then, a new round's folder takes the place of the path here, because stored results may not change.

## Expected outcome
The owner sees, on sheets beside the game's own people, one improved proposal or more for each new Leader, and for each old Leader either a small adjustment beside today's picture or the word that it stays. Every one has passed the reviewer or carries its open faults.

## Proposed change
- First, the reviewer's first task: two sheets, one with Mote's picked picture and one with a less known picture of the game (expert_f.png) shown as a candidate. If it accepts both or sends both back, its brief is put right before any new picture goes to it.
- Lumi and Mote: start from the picked pictures, and keep what the owner picked (Lumi the silent lamp keeper with option B's map figure, Mote the gruff lamp bearer). First the two faults the measures already show: the black ring and the crowded frame. The picked picture stands beside the new one.
- Sorrel: the rope splicer's direction, two different takes, from an edit of the game's own pictures.
- Each of the three: the whole map sheet, nine frames, laid out by the kit's `walk` and redrawn.
- The old eight: one sheet, today's and the adjusted picture side by side at 1x and 4x, at most a few dozen pixels changed in each, colours kept.
- The order of sources and the rights rows as the Art page says; the picks of Jan 1 stand until the owner picks anew.

## Accepted when
- For Sorrel, Lumi and Mote there is a battle picture (64x64) and a map sheet (144x32) on which the kit finds no format fault; each measure still missed is listed with the reviewer's reason.
- No frame of a map sheet is still the pattern's, by the list `walk` prints and by a pixel comparison with the pattern.
- For every proposed picture the README names: its source, what was changed, the reviewer's rounds and last word, and the open faults if the third round did not accept it.
- Each of the eight old Leaders has a line: adjusted (with the fault a player can see) or left as it is.
- The sheets lie in agents/work/ideas-1/leaders/, and git shows no change under app/.
- The owner has picked, or said none, for each picture; the picks and their day stand in the README. Only then may a ticket put a picture into the game.

## Decided


## Log
- 2027-01-01, the orchestrator: filed as proposed from art-methods.md.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "Art option 1 and 2 together. Shelf Sorrel until better methods are obtained then resuggest fixes for all the new gym leader sprites and small adjustments to any old gym leader sprites. [the owner's own words, Jan 1, 2027, about 18:30 UTC; option 1 was pieces made by people with verified rights and credit, option 2 a style kit, a style reviewer seat on Opus and the rule to edit the game's own pictures first; choosing 2 was said to include the yes to the new seat]"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: depends_on set to 'TLS-315, TLS-316, DOC-067' (it was '-').
- 2027-01-01, orchestrator: The engineering lead's measure while writing the tickets: both picked battle pictures (Mote, Lumi) are ringed in black, 95 in 100 of the top-edge pixels, where the game's own Leaders have 31 to 55. The round starts on the owner's word once the kit, the reviewer and the briefs are on dev.
- 2027-01-01, orchestrator: Pieces made by people, the owner's word of Jan 1, 2027, about 19:15 UTC: 'I privately message Tuxemon and that was the response I got so either use them or keep searching for sprites you can more easily verify their licenses yourself' (the response: unlisted sprites are CC BY-SA 4.0). The orchestrator's choice inside that: Tuxemon's Granny, Fisher and Disciple may be used as bases under CC BY-SA 4.0, with a row each in the rights table before a file is taken (maker by the published name from ATTRIBUTIONS.md, the wiki's public sentence 'Content is available under Creative Commons Attribution-ShareAlike unless otherwise noted.', and the owner's private confirmation with its date), credit in the hack's credits, and the edited pictures kept under the same licence with a note beside them. Miner is left alone: it is adapted from another game's sprite (Catch Challenger), the least clear of the four, and only its lamp was wanted. The search goes on for pieces whose licence stands on their own line.
