---
id: TLS-122
team: tools
owner_team: engineering
title: The queue can withdraw a job
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, finding queue-3 (partly: `started` is allowed for a waiting job that runs here)
depends_on: TLS-113
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py
assignee: coder-46
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json
tokens: 0
---

## What
No command takes a job out of the queue. A waiting or assigned job that is no longer wanted (a check of a commit
that has been replaced), or an assigned entry that a change of settings made invalid, stays until `queue.json` is
edited by hand, and an invalid entry blocks every start.

## Expected outcome
The orchestrator withdraws a job with one command, and the queue's history says who and why.

## Proposed change
`scheduler.py event withdrawn --job ID --reason TEXT [--session-ended]`: for a job that is waiting, assigned,
failed or invalid; refused for a running job (that is `slot-lost` or `failed`) and for a done one. An assigned
pool job's slot is freed as the queue's rule for sessions says. The entry stays in the file as `withdrawn` with
its reason and is never planned again.

## Accepted when
- Tests: each state above; the refusals; an invalid assigned entry no longer blocks the others once withdrawn;
  `status` shows withdrawn jobs apart; a replay of a file with the event gives the same queue.
- Every test of `agents/orchestrator/tests` passes.

## Decided
2026-12-30: complete. built by coder-46 (`9be46eec`), accepted by a reviewer that did not build it; its documents and one usage line of the script's opening text by doc-keeper-37, accepted by another reviewer, who showed the code unchanged; merged on the audit's branch as `6438eb65`; QA in a checkout of its own: READY, the 9 tests fail without the change and the replay of the stored queue is unchanged. Not yet on `dev`. A clean run of the whole test folder is owed with the second landing (TLS-127). Follow-up: TLS-182 (`add` after a withdrawal; two refusals that end in a traceback).


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix found by the audit of Dec 30 and confirmed by a verifier that did not find it; no decision about the game or about paid work
- 2026-12-30, orchestrator: From the review of TLS-113 (Dec 30): a job's record is not compared with the entry's slot; with today's commands a try number is not reused on another slot. Withdrawing a job must keep it so, or TLS-148 (the record names its slot) is built first.
- 2026-12-30, orchestrator: assignee set to 'coder-46' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-46: coder-46: `scheduler.py event withdrawn` added (commit 9be46eec, two files, 9 new tests); replay unchanged, check_config, docs_check and reference --check pass; full folder 432 of 433, the one failure is test_locks seeing the concurrent gate's emulators; docs text and commands.md regeneration left to the orchestrator.
- 2026-12-30, code-reviewer: Review of TLS-122 (9be46eec): accept. The new tests fail without the change; scope is the two ticket paths. To do with the merge: update WORKFLOWS.md and lock-states.md. Should fix: `add` still fails after withdrawing an entry whose command is not a list. Full folder: 431 of 433 passed, with one known load timeout and one test_locks failure caused by the gate's emulators.
- 2026-12-30, orchestrator: The two lines above are the builder's and the reviewer's own (the review at `9be46eec`, verdict accept with two points to fix). The first point is the documents, written at the merge by a writer and read by another reviewer; with it the usage line of `event withdrawn` moves into the first block of the script's opening text, so that the generated page of commands shows it. The second point is a fault of the code that was there before: after a withdrawal of an entry whose `command` is not a list, `add` still fails. It is filed as a ticket of its own with the reviewer's four notes. The reviewer's run of the whole folder: 431 of 433, with one known timeout under load and the lock status test (TLS-127).
- 2026-12-30, doc-keeper-37: doc-keeper-37: documents of TLS-122 written on the integration branch (commit b2c7a99d): the event, the state, a rule for withdrawing and the way out of an entry that is not whole in docs/WORKFLOWS.md; three rows in lock-states.md; the student's lesson 2; the usage line of `event withdrawn` moved up in scheduler.py's opening text and commands.md written again by reference.py. Nothing says a withdrawal frees `add`.
- 2026-12-30, code-reviewer: Review of the documents of TLS-122 at bf3e1954: accept; event and state rules tried in made-up queues, scheduler.py code unchanged, Withdrawn 9 OK; follow-up: add still crashes after withdrawing an entry whose command is not a list.
- 2026-12-30, orchestrator: The two lines above are the documents' writer's own report in short (from its hand-back; the orchestrator's wording of it) and the documents' reviewer's own line. Merged on the audit's branch as `6438eb65`: the code as its reviewer accepted it (`9be46eec`), the usage line moved inside the script's opening text (the documents' reviewer compared the script's code with and without that change: the same), and the documents, in one commit; the merged tree is the integration branch's tree (`bf3e1954`) outside the ticket files and the records. The fault of `add` after a withdrawal, which both reviewers found, is TLS-182.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: A correction of this Log: the line above that is marked doc-keeper-37 is not that writer's own wording. The orchestrator wrote it from the writer's report and should have put it under its own name. The writer's own words for this ticket, from its report, are: "TLS-122: added the event, the state, a withdraw rule and the new way out of an INVALID entry; three rows in lock-states; lesson 2; the usage line moved up in scheduler.py and commands.md regenerated." The reviewer's line and the facts are as they stand.
- 2026-12-30, qa-release: QA of TLS-122 at 6438eb65: READY; 9 tests fail without the change, the replay of lost-slot.json is unchanged, made-up queues behave as documented; notes on a damaged history and a newline in --reason.
- 2026-12-30, orchestrator: The line above is QA's own. QA read the three in a checkout of its own at `7909f130` (the audit's branch after the three merges) and ran the whole folder of the orchestrator's tests once there: 462 tests, `FAILED (failures=2, errors=1)`, the three tests known to fail while another run's four emulators play (TLS-127). With a process list of their own the lock test and the simulator job's test passed; the players' test still failed, 18 ms over its limit of 20 seconds at a load of 13. A clean run of the whole folder is still owed: it comes with the checks of the second landing, which must pass before `dev` takes any of this. QA's two notes (a `history` damaged by hand gives a traceback and writes nothing; a line break in `--reason` adds a line to `status` that looks like one of the tool's) are the two that TLS-182 already holds from this ticket's first review: confirmed now by a second agent.
- 2026-12-30, orchestrator: review to complete. built by coder-46 (`9be46eec`), accepted by a reviewer that did not build it; its documents and one usage line of the script's opening text by doc-keeper-37, accepted by another reviewer, who showed the code unchanged; merged on the audit's branch as `6438eb65`; QA in a checkout of its own: READY, the 9 tests fail without the change and the replay of the stored queue is unchanged. Not yet on `dev`. A clean run of the whole test folder is owed with the second landing (TLS-127). Follow-up: TLS-182 (`add` after a withdrawal; two refusals that end in a traceback).
