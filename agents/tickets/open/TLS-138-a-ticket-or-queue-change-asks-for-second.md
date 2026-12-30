---
id: TLS-138
team: tools
owner_team: engineering
title: A ticket or queue change asks for seconds of checks, not a minute
status: proposed
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, finding gate-5 (partly: the board is compared with the tickets only in the orchestrator's tests)
depends_on: TLS-124, TLS-120
paths: agents/config/test-routing.yaml, agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py
assignee: -
reviewer: -
tests: python3 -m unittest discover -s agents/orchestrator/tests
tokens: 0
---

## What
Every push of a ticket file or of the queue's file runs the orchestrator's tests, about 60 seconds, because the
only comparison of the board with the tickets lives there. The always-run checks take 3 seconds.

## Expected outcome
`ticket.py check` compares the board with the tickets itself, and a change of ticket files or of the queue's
file asks for the always-run checks only.

## Proposed change


## Accepted when
- A board that lacks a ticket fails `ticket.py check`; `needed()` for a ticket file holds no `orchestrator-tests`.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
