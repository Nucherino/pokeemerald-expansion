---
id: TLS-149
team: tools
owner_team: engineering
title: The job runner says what happened when starts collide or a record cannot be written
status: approved
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: the Log of TLS-121, the reviewer's notes (Dec 30)
depends_on: TLS-121
paths: agents/orchestrator/run_job.py, agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_run_job.py, agents/orchestrator/tests/test_scheduler.py
assignee: -
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_run_job.py
tokens: 0
---

## What
Four `run_job.py --slot` starts at once on one checkout: one runs, one is refused as running, and two print "could
not be fetched or has no queue.json", because the fetches race for one ref. And when writing the record fails
after the command ran, the line still says the job "does not run". Both refuse safely; both mislead the reader.
A limit on minutes or emulators that `dev` tightened does not reach a machine either: the locks read the
checkout's kinds.

## Expected outcome
Each refusal says what really happened, and it is decided and written down whether a pool machine takes a kind's
limits from `dev` or from the job's commit.

## Proposed change
The fetch is retried once after a short wait, or the line says that another start was fetching; a failed write of
the record says that the command ran and names what could not be written. The limits' source is decided in the
ticket (from `dev`, as the other three sections, unless a reason is found) and built with a test.

## Accepted when
- New tests: four starts at once give one run and three lines that say the job is taken; a record that cannot be
  written ends with a line that says the command ran.
- The decision about the limits is in the ticket's Log, with the test that shows it.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-121' (it was '-').
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, orchestrator: From the second review of TLS-121 (Dec 30): also in this ticket's scope: scheduler.py's settings_fault() does not check the shape of retired_profiles, so --here, add and plan take a text or a mapping from the checkout and retire nothing (the pool path refuses it since TLS-121). The proposed line: a retired_profiles that is not a list of names is a fault of the settings. scheduler.py then joins this ticket's paths.
- 2026-12-30, the orchestrator: paths set to 'agents/orchestrator/run_job.py, agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_run_job.py, agents/orchestrator/tests/test_scheduler.py' (it was 'agents/orchestrator/run_job.py, agents/orchestrator/tests/test_run_job.py').
