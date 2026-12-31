---
id: DOC-057
team: docs
owner_team: engineering
title: The teams' guides hold the owner's answers of Dec 31
status: proposed
resume: -
priority: high
needs_owner: yes
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, Dec 31, after the audit's end: the trial, four documents, and the faults of the game that the idea round confirmed
evidence: agents/results/audit-dec30/ledger.md, section 4, O111, O117, O119, O123 and O124 (the owner's answers of Dec 31, 12:24 to 12:33 UTC)
depends_on: -
paths: agents/teams/README.md, agents/orchestrator/workflows/README.md, agents/players/README.md
assignee: -
reviewer: -
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
Five answers of the owner change how a round runs, and the guides still say the older rule or nothing: who plays a full test (six Haiku
games and one Sonnet game a type; a shorter round's model is asked for by name), what happens to an idea that is turned down (listed with
the reason, no second try, no ticket), who leads the documents in an idea round (the engineering lead), and when a simulation or a small
player test may run beside an idea round (only for a number nobody has; only where an idea cannot be judged without one, on its own yes).

## Expected outcome
An orchestrator who reads only the guides does what the owner decided.

## Proposed change
The sentences go where each rule lives; the older sentences go.

## Accepted when
- Each of the five answers is found in one place, with its date.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands; `python3 agents/orchestrator/check_config.py`: 0 faults.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-d.md.
