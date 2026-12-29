---
id: TLS-002
team: tools
owner_team: engineering
title: grind.py and fleet_bosses.py still read the deleted fleet branches
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: the orchestrator
evidence: agents/players/grind.py
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
Both list `origin/claude/playtest-fleet-N`. Those branches are gone; their games are in agents/saved_runs.

## Proposed change
Read agents/saved_runs only; merge the two scripts.

## Log
- Dec 24, orchestrator: `fleet_bosses.py` removed, `grind.py` reads `agents/saved_runs` only. Checked: its table prints for the `sonnet3` games.
