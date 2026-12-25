---
id: TLS-002
team: tools
title: grind.py and fleet_bosses.py still read the deleted fleet branches
status: done
needs_owner: no
size: small
seen: 1
found_by: the orchestrator
evidence: agents/players/grind.py
tokens: 0
---

## What
Both list `origin/claude/playtest-fleet-N`. Those branches are gone; their games are in agents/saved_runs.

## Proposed change
Read agents/saved_runs only; merge the two scripts.

## Log
- Dec 24, orchestrator: `fleet_bosses.py` removed, `grind.py` reads `agents/saved_runs` only. Checked: its table prints for the `sonnet3` games.
