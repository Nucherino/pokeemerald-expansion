---
id: UI-012
team: ui
title: Quest log: NEW stays on every row until each one is selected
status: open
needs_owner: yes
size: small
seen: 4
found_by: players, night 1 (18 fresh games)
evidence: app/src/monotype/quest_log.c:181, 304, 407; picture: 7 open, all rows NEW; notes of fighting, poison, fairy
tokens: 91142
---

## What
Every open quest carries a NEW tag until the cursor has been on it and moved away, so a player who reads only the next step sees NEW on everything, the row he is reading included. Three players took the tags for never clearing. It works as written; the complaint is the design.

## Proposed change
Pictures for the owner: (a) NEW only on quests that appeared since the log was last opened; (b) the tag goes as soon as a row is selected; (c) a small dot instead of the word. Same pass: the header '7 open 0 done' could say 'Open / Done'.

## Log

- Night 1 bugs round: filed from the notes; code read.
- Variants for the owner, built and pictured, not merged (app/include/monotype_looks.h; 0 is today).
  `LOOK_QUEST_NEW`: 1 NEW only on quests added since the log was last opened; 2 the tag goes as soon as its row is
  selected; 3 a dot, with the rule of 1. `LOOK_QUEST_HEADER`: 1 "Open 7 / Done 0". Pictured state: an Ice save with
  7 open quests, the first five read, then Harbor Mail given (its flag set).
- Pick: 1, with the header. NEW then means new. Against it: a new quest below the five rows loses its tag at the next
  opening even if it was never scrolled to. 2 alone would still leave NEW on every row not yet visited.
- Cost for real: a few lines each, no save change (the same two variables then mean "listed" for 1 and 3). Needs a
  step in tests/play/story_check.py or tests/unit/monotype.c, and the quest log's words in the docs checked.
- Night 1 bugs round, second half: ice reports it too.
