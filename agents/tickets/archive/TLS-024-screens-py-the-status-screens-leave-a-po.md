---
id: TLS-024
team: tools
owner_team: engineering
title: screens.py: the status screens leave a Pokémon fainted, so two later pictures are wrong
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: coder
evidence: A full run of tests/play/screens.py: choose-3.png is black and tag-showcase.png shows a summary screen; seen while fixing TLS-023, older than it
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What


## Proposed change


## Log
- Cause: `status()` leaves Blastoise fainted in memory, so `choose` cannot pick it (choose-3.png black) and the tag pictures are of the wrong screen.
- Fix: the party is read before and written back after. Reproduced with `--run water-average-0-all54 status choose`; the sheet after the fix was looked at (all nine pictures right). No check_play step: the pictures are the check.
