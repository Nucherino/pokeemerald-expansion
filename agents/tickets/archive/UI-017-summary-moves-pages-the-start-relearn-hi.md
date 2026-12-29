---
id: UI-017
team: ui
owner_team: art
title: Summary, moves pages: the '(START) RELEARN' hint is washed out
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: ui lead
evidence: agents/results/agent_reports.md 'Screens and menus' (grass-average-0, rock-average-2); tests/play/screens.py summary-3.png
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
On BATTLE MOVES the word RELEARN is pale outlined letters on a pale bar beside the MOVES heading; two players read it as one smear.

## Proposed change
Give the word dark ink, or put it on the blue bar, in app/dev_scripts/monotype_summary_gfx.py or the prompt's text colours. Look at it in both move pages.

## Log
- Cause: the hint's window used background palette 15, which the summary screen never loads, so it took whatever the screen
  before had left there (white letters after the party menu).
- Change: `app/src/pokemon_summary_screen.c`, the window uses palette 7, the summary's own dark text colours.
- Looked at before and after on BATTLE MOVES and CONTEST MOVES: RELEARN is now dark on the white card and the START mark
  dark with white letters. No unit test: colours only.
