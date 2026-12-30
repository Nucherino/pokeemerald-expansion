---
id: TLS-159
team: tools
owner_team: player-experience
title: A fleet job plays with Haiku unless the owner's yes names another model and why
status: proposed
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, player-experience: PLA-F2 and PLA-O4 (confirmed)
depends_on: -
paths: agents/orchestrator/scheduler.py, agents/orchestrator/job_auth.py, agents/orchestrator/tests/test_scheduler.py
assignee: -
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_scheduler.py
tokens: 0
---

## What
In round 4, 18 Sonnet games cost $61 and 108 Haiku games $56, for 17.7 against 17.3 reports a game. A job already
names its model; nothing asks why a costlier one was chosen.

## Expected outcome
A costlier player is a decision the owner made for a stated reason, not a default.

## Proposed change
`scheduler.py authorize` refuses a play job with another model than Haiku unless the owner's words name the model.
Whether a stronger player is worth its price for some question is the owner's.

## Accepted when
- A test: a play job with another model and words that do not name it is refused; with words that name it, it is
  written as today.
- The owner's yes for the rule is recorded in the ticket.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, orchestrator: The owner's answer of Dec 30 on which model plays (asked at 19:47 UTC; the owner first asked back, at 19:50 UTC: 'You say the same number of reports but is the quality of the reports/recommendations higher for one models?'; the answer was that report quality by model was never measured; then, at 19:52 UTC): Heavily recommended: measure first. I compare the two models' reports from round 4's stored evidence (how many became tickets, how many only one model found, per game and per dollar) and bring this point back to you with the numbers. No players run; nothing is built for it before. So this ticket stays proposed, and nothing of it is built, until the owner has seen those numbers.
