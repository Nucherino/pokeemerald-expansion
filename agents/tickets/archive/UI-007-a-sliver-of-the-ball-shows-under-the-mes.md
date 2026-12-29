---
id: UI-007
team: ui
owner_team: art
title: A sliver of the Ball shows under the message while a move is taught
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: the machines' pictures
evidence: the players' reports of Dec 24 (agents/results/agent_reports.md)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 170855
---

## What
Seen on the party screen when a TM is used.

## Proposed change
Hide the Ball's sprite while the message window is up.

## Log
Cause: the sliver is the Ball before CANCEL (under the sixth row), not a slot's Ball. It reaches below the message
window, whose frame is clear along its bottom edge.

Fix (`app/src/party_menu.c`): while the message window is at the bottom, CANCEL's Ball stays hidden (and in a
choose-a-team screen CONFIRM's too); it comes back when the message is cleared, also after the level-up stats box.
With the message at the top (about the sixth Pokémon) the Ball stays.

Checks: `make -j4`; `uv run tests/play/smoke.py` 54/54. Looked at pictures: TM learned and "not compatible", a new
move after a Rare Candy, Potion, stone with no effect, item given and taken, party of one and of six, "already in
battle". The full `make check` and the story check are left to the orchestrator. Not tried: a choose-a-team screen
(Battle Frontier), Softboiled.
