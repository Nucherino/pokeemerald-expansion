---
id: DOC-019
team: docs
owner_team: balance
title: The balance brief sends a simulation through the queue, as the teams' guide says
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, balance: BAL-F7 and BAL-O4 (confirmed), and the verifier's missed point on agents/teams/README.md
depends_on: -
paths: agents/teams/balance.md
assignee: doc-keeper-29
reviewer: -
tests: python3 tests/docs_check.py; python3 tests/tools_check.py
tokens: 0
---

## What
Step 3 of `agents/teams/balance.md` tells the lead to start `sim.py` by hand. Started so, a simulation takes no
lock and needs no yes, while the queue holds every simulator job until the owner's dated yes, and the teams' guide
forbids an analyst to start a simulator run at all.

## Expected outcome
A simulation has one way to start: the one that is recorded, locked and held for the owner's yes.

## Proposed change
Step 3 becomes: the lead names the fights and the `plan.py` call in its report, and the orchestrator queues them
(a simulator job starts on the owner's dated yes). The tools paragraph says the same.

## Accepted when
- The brief names no line that starts `sim.py`; it points to "Balance" and "Jobs and locks" in
  `docs/WORKFLOWS.md`.
- `python3 tests/docs_check.py` and `python3 tests/tools_check.py` pass.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, orchestrator: assignee set to 'doc-keeper-29' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
