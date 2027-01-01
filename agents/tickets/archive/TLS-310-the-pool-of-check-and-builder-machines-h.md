---
id: TLS-310
team: tools
owner_team: engineering
title: The pool of check and builder machines holds ten at once, on the owner's word
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: The owner, Jan 1, 2027, about 10:45 UTC, after allowing the variety tickets to be built side by side: 'You have free rein to as manyVMs as you need'. The orchestrator then told the owner it would raise the pool from five to ten through a ticket.
size: small
seen: 1
found_by: orchestrator
evidence: -
depends_on: -
paths: agents/config/resources.yaml, agents/orchestrator/job_auth.py, agents/orchestrator/scheduler.py, agents/orchestrator/build_parts.py, agents/orchestrator/check_config.py, agents/orchestrator/reference.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_build_parts.py, agents/orchestrator/tests/test_check_config.py, agents/orchestrator/tests/test_reference.py, agents/orchestrator/tests/test_run_job.py, agents/orchestrator/tests/test_gate_parts.py, agents/orchestrator/BUILDER.md, agents/orchestrator/CHECKER.md, CLAUDE.md, agents/teams/README.md, docs/WORKFLOWS.md, docs/ops/, agents/README.md, agents/orchestrator/tests/test_locks.py, docs/learn/
assignee: coder-15
reviewer: tools.reviewer-6
tests: python3 agents/orchestrator/check_config.py; cd agents/orchestrator/tests && python3 -m unittest discover; python3 tests/docs_check.py
tokens: 0
---

## What
Builders' machines and check machines share one pool of five (agents/config/resources.yaml, spending.covers.machines and spending.builders.machines). On Jan 1, 2027 the owner allowed the nine variety tickets to be built side by side and said: 'You have free rein to as manyVMs as you need'. With five slots nine tickets take two waves, and no check machine can start while builders hold the pool.

## Expected outcome
Ten machines may hold pool slots at once, builders and checks counted together; the story check is still split in five parts. Nothing else of the spending approval changes: the kinds it covers, the end days, the marks, the dated yes each job needs.

## Proposed change
Both numbers become 10, with the owner's words of Jan 1 added to spending.builders.owner_words and to spending.owner_words where the checks' number is explained, each marked with its day and what it answered; as_of stays the day of the change. Every place that states five as the pool's size says ten: CLAUDE.md (rules for the teams), agents/teams/README.md, docs/WORKFLOWS.md, agents/orchestrator/BUILDER.md and CHECKER.md where they name it, docs/ops pages, comments in job_auth.py, scheduler.py and build_parts.py. Tests that pin five as the settings' number pin ten; tests that use five as an example of a limit stay. No script's logic changes: the number is read from the settings.

## Accepted when
python3 agents/orchestrator/check_config.py reports 0 faults; the whole folder of the orchestrator's tests passes; a test shows ten builders and checks together may hold slots and an eleventh job is held; python3 tests/docs_check.py is clean; no document still says five for the pool.

## Decided
2027-01-01: complete. On dev since the twelfth landing (Jan 1, 2027): the pool of builders' and check machines holds ten.


## Log
- 2027-01-01, the orchestrator: section 'What' written.
- 2027-01-01, the orchestrator: section 'Expected outcome' written.
- 2027-01-01, the orchestrator: section 'Proposed change' written.
- 2027-01-01, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: paths set to 'agents/config/resources.yaml, agents/orchestrator/job_auth.py, agents/orchestrator/scheduler.py, agents/orchestrator/build_parts.py, agents/orchestrator/check_config.py, agents/orchestrator/reference.py, agents/orchestrator/tests/, agents/orchestrator/BUILDER.md, agents/orchestrator/CHECKER.md, CLAUDE.md, agents/teams/README.md, docs/WORKFLOWS.md, docs/ops/, agents/README.md' (it was '-').
- 2027-01-01, the orchestrator: tests set to 'python3 agents/orchestrator/check_config.py; cd agents/orchestrator/tests && python3 -m unittest discover; python3 tests/docs_check.py' (it was '-').
- 2027-01-01, orchestrator: the owner's yes of 2027-01-01 recorded: "The owner, Jan 1, 2027, about 10:45 UTC, after allowing the variety tickets to be built side by side: 'You have free rein to as manyVMs as you need'. The orchestrator then told the owner it would raise the pool from five to ten through a ticket."
- 2027-01-01, the orchestrator: discovered to analyzed.
- 2027-01-01, the orchestrator: analyzed to proposed.
- 2027-01-01, orchestrator: the owner's yes of 2027-01-01 recorded: "The owner, Jan 1, 2027, about 10:45 UTC, after allowing the variety tickets to be built side by side: 'You have free rein to as manyVMs as you need'. The orchestrator then told the owner it would raise the pool from five to ten through a ticket."
- 2027-01-01, the orchestrator: assignee set to 'coder-15' (it was '-').
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: needs_owner set to 'yes' (it was 'no').
- 2027-01-01, orchestrator: the owner's yes taken back, approved to proposed: "2027-01-01: The owner, Jan 1, 2027, about 10:45 UTC, after allowing the variety tickets to be built side by side: 'You have free rein to as manyVMs as you need'. The orchestrator then told the owner it would raise the pool from five to ten through a ticket.". Reason: The orchestrator named the whole folder of tests in the paths minutes before, which collides with TLS-248 being built; the test files are named one by one and the owner's words are recorded again unchanged.
- 2027-01-01, the orchestrator: paths set to 'agents/config/resources.yaml, agents/orchestrator/job_auth.py, agents/orchestrator/scheduler.py, agents/orchestrator/build_parts.py, agents/orchestrator/check_config.py, agents/orchestrator/reference.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_build_parts.py, agents/orchestrator/tests/test_check_config.py, agents/orchestrator/tests/test_reference.py, agents/orchestrator/tests/test_run_job.py, agents/orchestrator/tests/test_gate_parts.py, agents/orchestrator/BUILDER.md, agents/orchestrator/CHECKER.md, CLAUDE.md, agents/teams/README.md, docs/WORKFLOWS.md, docs/ops/, agents/README.md' (it was 'agents/config/resources.yaml, agents/orchestrator/job_auth.py, agents/orchestrator/scheduler.py, agents/orchestrator/build_parts.py, agents/orchestrator/check_config.py, agents/orchestrator/reference.py, agents/orchestrator/tests/, agents/orchestrator/BUILDER.md, agents/orchestrator/CHECKER.md, CLAUDE.md, agents/teams/README.md, docs/WORKFLOWS.md, docs/ops/, agents/README.md').
- 2027-01-01, orchestrator: the owner's yes of 2027-01-01 recorded: "The owner, Jan 1, 2027, about 10:45 UTC, after allowing the variety tickets to be built side by side: 'You have free rein to as manyVMs as you need'. The orchestrator then told the owner it would raise the pool from five to ten through a ticket."
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, the orchestrator: implementing to approved.
- 2027-01-01, orchestrator: the owner's yes taken back, approved to proposed: "2027-01-01: The owner, Jan 1, 2027, about 10:45 UTC, after allowing the variety tickets to be built side by side: 'You have free rein to as manyVMs as you need'. The orchestrator then told the owner it would raise the pool from five to ten through a ticket.". Reason: The builder found a test outside the paths that pins the settings' number five (test_locks.py) and two pages of docs/learn that state it; both are added to the paths, and the owner's words are recorded again unchanged.
- 2027-01-01, the orchestrator: paths set to 'agents/config/resources.yaml, agents/orchestrator/job_auth.py, agents/orchestrator/scheduler.py, agents/orchestrator/build_parts.py, agents/orchestrator/check_config.py, agents/orchestrator/reference.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_build_parts.py, agents/orchestrator/tests/test_check_config.py, agents/orchestrator/tests/test_reference.py, agents/orchestrator/tests/test_run_job.py, agents/orchestrator/tests/test_gate_parts.py, agents/orchestrator/BUILDER.md, agents/orchestrator/CHECKER.md, CLAUDE.md, agents/teams/README.md, docs/WORKFLOWS.md, docs/ops/, agents/README.md, agents/orchestrator/tests/test_locks.py, docs/learn/' (it was 'agents/config/resources.yaml, agents/orchestrator/job_auth.py, agents/orchestrator/scheduler.py, agents/orchestrator/build_parts.py, agents/orchestrator/check_config.py, agents/orchestrator/reference.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_build_parts.py, agents/orchestrator/tests/test_check_config.py, agents/orchestrator/tests/test_reference.py, agents/orchestrator/tests/test_run_job.py, agents/orchestrator/tests/test_gate_parts.py, agents/orchestrator/BUILDER.md, agents/orchestrator/CHECKER.md, CLAUDE.md, agents/teams/README.md, docs/WORKFLOWS.md, docs/ops/, agents/README.md').
- 2027-01-01, orchestrator: the owner's yes of 2027-01-01 recorded: "The owner, Jan 1, 2027, about 10:45 UTC, after allowing the variety tickets to be built side by side: 'You have free rein to as manyVMs as you need'. The orchestrator then told the owner it would raise the pool from five to ten through a ticket."
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-15: Built on branch t/TLS-310 (88c3c4c4, after a merge of the session branch): both numbers of the settings are 10, the owner's new words stand beside the earlier ones, which are unchanged; CLAUDE.md, agents/teams/README.md, docs/WORKFLOWS.md, six pages of docs/ops and two of docs/learn say ten; test_build_parts.py and test_scheduler.py show ten held and the eleventh held, builders and checks together; test_locks.py's pinned number is ten. check_config 0 faults; docs_check clean; reference pages 0 differ; the whole folder of the orchestrator's tests: 1002 tests, OK.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-6' (it was '-').
- 2027-01-01, tools.reviewer-6: verdict accept for commit 88c3c4c47c77dd2c34eea787e2daf63f906589fb: Review of 3c147f05 and 88c3c4c4: accept, no must-fix. Both numbers are 10 and nothing else of the settings moved (pool.slots, test_slots, marks, end days, kinds, the story check's five parts); the earlier quotes are unchanged and the new words match the owner_yes; no five-slot limit in code or hook, and the branch patterns take two digits; only the pool's sentences of CLAUDE.md changed; no test loosened; with the number at 5 or 11 the new tests fail. Notes: the owner's words name no number, ten is the orchestrator's choice and the entries say so; if the two numbers differ the smaller holds, and only one test asks that they agree; one lock test failed once under load and passed on the second run (a process-timing test of TLS-248).
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit 548fcff6aeed0aa28198f3af297ebb8f1024ef9d: QA of the batch (548fcff6): with 5 put back the new tests fail, with 10 they pass; check_config 0 faults; reference pages 0 differ; the whole folder 1002 OK; docs_check clean.
- 2027-01-01, the orchestrator: review to complete. On dev since the twelfth landing (Jan 1, 2027): the pool of builders' and check machines holds ten.
