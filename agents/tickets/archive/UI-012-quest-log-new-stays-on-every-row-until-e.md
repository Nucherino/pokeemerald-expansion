---
id: UI-012
team: ui
owner_team: art
title: Quest log: NEW stays on every row until each one is selected
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 26
found_by: players, night 1 (18 fresh games)
evidence: app/src/monotype/quest_log.c:181, 304, 407; picture: 7 open, all rows NEW; notes of fighting, poison, fairy
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 68722
---

## What
Every open quest carries a NEW tag until the cursor has been on it and moved away, so a player who reads only the next step sees NEW on everything, the row he is reading included. Three players took the tags for never clearing. It works as written; the complaint is the design.

## Proposed change
Pictures for the owner: (a) NEW only on quests that appeared since the log was last opened; (b) the tag goes as soon as a row is selected; (c) a small dot instead of the word. Same pass: the header '7 open 0 done' could say 'Open / Done'.

## Log

- Night 1 bugs round: filed from the notes; code read.
- Night 1 bugs round, second half: ice reports it too.
- The owner picked A: NEW stays as it is today. The header's wording is still asked.
- The owner's answer: the header becomes 'Open 7 / Done 0'; NEW stays as today. Built with the other picks (TXT-003's branch).
- Built the header only: "Open 7 / Done 0" (src/monotype/quest_log.c). NEW is unchanged. Looked at with 8/1 and 11/11.
- Dec 26, round 2 (48 games), after this was built: 12 games remarked on NEW on every row or on the header. The owner's
  choice stands for NEW; the header's 'Done 0' is filed as UI-023.
- Dec 26, round 3 (tag r3x54, 51 games, 49 finished): 10 games remarked on NEW on every row (dragon-0, fairy-0, fairy-1, fairy-2, fighting-0, fire-2, ground-2, ice-2, poison-0, rock-0). The owner's choice (NEW as it is) stands. "every entry carries a NEW tag that never clears" (dragon-0).
