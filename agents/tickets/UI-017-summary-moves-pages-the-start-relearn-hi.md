---
id: UI-017
team: ui
title: Summary, moves pages: the '(START) RELEARN' hint is washed out
status: open
needs_owner: no
size: small
seen: 2
found_by: ui lead
evidence: agents/results/agent_reports.md 'Screens and menus' (grass-average-0, rock-average-2); tests/play/screens.py summary-3.png
tokens: 0
---

## What
On BATTLE MOVES the word RELEARN is pale outlined letters on a pale bar beside the MOVES heading; two players read it as one smear.

## Proposed change
Give the word dark ink, or put it on the blue bar, in app/dev_scripts/monotype_summary_gfx.py or the prompt's text colours. Look at it in both move pages.

## Log
