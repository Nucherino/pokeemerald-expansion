---
id: UI-019
team: ui
title: Pokedex list: mostly '----------' rows, the type's own kinds are hard to find
status: open
needs_owner: yes
size: normal
seen: 5
found_by: ui lead
evidence: agents/results/agent_reports.md 'Screens and menus' (fairy-0, fairy-1, fighting-2, flying-0, steel-1); screens.py dex-list-1.png
tokens: 0
---

## What
5 games asked. The list runs through every number, so in a one-type game most rows are dashes or other types, and the rows carry no type mark. The header already says '<type> caught N/M' (UI-014).

## Proposed change
Three options to draw: (A) a small dot or chip in the type's colour on the rows of your type, the list otherwise as it is; (B) the list opens showing only your type's kinds (unseen ones as number and '???'), another key shows all; (C) as now, plus a progress bar for your type's kinds under the header.

## Log
