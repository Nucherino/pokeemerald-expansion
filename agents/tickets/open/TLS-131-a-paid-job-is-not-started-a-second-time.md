---
id: TLS-131
team: tools
owner_team: engineering
title: A paid job is not started a second time by itself, and its yes has an end
status: proposed
resume: -
priority: high
needs_owner: yes
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, unsafe items 8 and 14 and finding queue-4 (all confirmed)
depends_on: -
paths: agents/orchestrator/scheduler.py, agents/orchestrator/job_auth.py, agents/config/resources.yaml, agents/orchestrator/tests/test_scheduler.py
assignee: -
reviewer: -
tests: python3 -m unittest discover -s agents/orchestrator/tests
tokens: 0
---

## What
The owner's yes on a queued job has no end and is not tied to the job: a probe changed a job's command and
commit under a yes a year old and the queue did not hold it. The two kinds that start players have one retry,
so a paid job that failed or ran out of time goes back to waiting and is planned again under the same yes. And
the queue would plan a players job onto a pool machine once a yes and the approval are there, though none has
ever run that way and the kinds' minutes (120, 300) are placeholders.

## Expected outcome
A yes covers the job it was given for, until a day; a paid job that failed waits for the owner; a players job
goes to a pool machine only after one has been measured.

## Proposed change
`owner_yes` carries an end day and a digest of the job's kind, command, commit and ROM, both checked by `held()`;
the players kinds get no retry; `held()` refuses a players kind on a pool slot while the settings say that no
such run has been measured. Each is a rule about paid work: the owner decides.

## Accepted when
- A test for each rule; the probe of the audit is one of them.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
