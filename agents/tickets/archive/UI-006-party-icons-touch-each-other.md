---
id: UI-006
team: ui
owner_team: art
title: Party icons touch each other
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 1
found_by: the machines' pictures
evidence: the players' reports of Dec 24 (agents/results/agent_reports.md)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 57051
---

## What
32-pixel icons in 24-pixel rows: only the first was moved off the edge.

## Proposed change
Left as it is on Dec 24; a new row layout would fix it.

## Log

Drawn with UI-001 as one redesign (three layouts as pictures for the owner; nothing built).

- **A, six rows, icons left and right:** only sprite positions and the text windows move, all screens with rows follow; neighbours' icons no longer sit on each other, though a tall or wide one can still meet the next by a few pixels.
- **B, two columns of three:** 48-pixel cards hold the whole 32-pixel icon, so nothing can touch; costs a new layout (card tiles, windows, grid cursor, switch animation).
- **C, lead card and five rows:** the five rows show the icon's lower 24 pixels, so they cannot touch, but tall species lose the top of the head; the lead's icon is whole.
- **Would build B** (see UI-001).
- Built with UI-001: the owner picked layout B.
- Built: every icon stands whole inside its own card and bounces 2 pixels at most; none touches another or a word in the pictures.
