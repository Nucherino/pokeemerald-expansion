---
id: TLS-128
team: tools
owner_team: engineering
title: The locks: waiting and counting
status: proposed
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, findings lk-2, lk-3, lk-4, lk-5 (all confirmed)
depends_on: TLS-127
paths: agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py, agents/config/resources.yaml
assignee: -
reviewer: -
tests: python3 -m unittest discover -s agents/orchestrator/tests
tokens: 0
---

## What
Four faults in how the locks wait and count. A players job's emulators run in sessions of their own and are
counted a second time as emulators outside the locks, so a job that would fit is refused ("6 of 4"). A `build`
job may start beside a `unit-tests` job and is then refused by the build's own guard: it fails where it should
wait. The limit of a wait is measured on the wall clock, so a clock set back stretches it. And a job that asks
for the locks from inside a job that holds them waits the whole limit for its own parent, then fails.

## Expected outcome
An emulator is counted once, a job waits where waiting helps, and fails at once where it cannot.

## Proposed change
An emulator that carries the mark of a holder is not counted as outside; `unit-tests` and `build` share a group;
waits are measured with a clock that only runs forward; a job that would wait for the job named in its own
environment is refused at once and told why.

## Accepted when
- One test for each line that fails on today's code.
- Every test of `agents/orchestrator/tests` passes.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
