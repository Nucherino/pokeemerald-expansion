---
id: UI-009
team: ui
title: Start menu: the quest log hides on SELECT, the Trainer Card is listed under your name
status: approved
needs_owner: yes
size: small
seen: 79
found_by: the look after 18 finished games (Dec 24)
evidence: git history: IDEAS.md at e6375810e8
tokens: 253676
---

## What
QUESTS sits in its own box, and the Trainer Card is listed under the player's name.

## Proposed change
Three options to draw: (A) QUESTS as a line in the list and the card listed as CARD, OPTION moved to the bottom; (B) the list as now, with a larger QUESTS box at the top left that also shows the Next Step in one line; (C) a small icon beside every entry, QUESTS and CARD among them, cursor starting on POKeMON.

## Log
- Dec 24: the owner did not pick it. Open it again if players keep asking.
- Round of 54 games (ui lead): players keep asking. 20 games: the card is listed as the player's name (15), the QUESTS hint is easy to miss (11), the cursor's remembered place leads to Options or Save (5). Picture: screens.py START menu. agents/results/agent_reports.md 'Screens and menus'.
- Dec 26: options drawn (sheet UI-009.png from app/dev_scripts/monotype_ui_options.py). A: QUESTS and CARD as lines in
  the list, no corner box; eight rows fill the height exactly. OPTION is already last (EXIT is hidden once you have a
  Pokemon). B: the corner box widened and given a second line, 'Next: WATTSON in MAUVILLE CITY'; the quest log's full
  two-line goal does not fit one line, so short wordings are needed (all nine fit). C: an icon on every row, window one
  tile wider, cursor on POKeMON. Suggested: A, it answers both big complaints (card under your name 15, hint missed
  11) with the least new art. Guess: A small, B small, C normal.
- Dec 26, round 2 (tag r2x54, 48 games): 22 games more. Card listed under the player's name: 13; the cursor reopens on
  SAVE or OPTION: 9; the SELECT QUESTS box is easy to miss: 5. "the trainer card entry is labelled with the player's
  name ("Aaa") instead of "CARD" or "TRAINER", so it is easy to miss" (poison-1). "Aaa" is the name the players' tool
  gives; a person sees their own name.
- Dec 26, round 3 (tag r3x54, 51 games, 49 finished): 37 games more. Card listed under the player's name: 26; QUESTS behind SELECT easy to miss: 24; the cursor's remembered place (Save, Options): 14. "the 'Aaa' entry (the trainer card) gives no hint of what it opens, so I had to guess" (bug-0).
- Dec 26, the owner's picks from the three-round report: U1 option C: an icon by each line, QUESTS and CARD in the list, the cursor starts on POKéMON.
