---
id: DOC-033
team: docs
owner_team: engineering
title: The pool machine's brief sends no message: its branch is the report
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from the writing and the review of DOC-030
evidence: DOC-030's Log (Dec 30): its first writer and its reviewer each named `agents/orchestrator/WORKER.md`, step 6 ("Report once to the session that created you (`send_message`, session_id `@parent`)"); the ledger of the audit, section 10, 11:37 to 12:52: the five check machines' reports by message did not arrive (each waited in its own session for a permission), and the orchestrator read their branches
depends_on: -
paths: agents/orchestrator/WORKER.md, docs/WORKFLOWS.md
assignee: doc-keeper-117
reviewer: code-reviewer
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; cd agents/orchestrator/tests && python3 -m unittest test_scheduler test_run_job
tokens: 0
---

## What
A machine of the pool that runs one job follows `agents/orchestrator/WORKER.md`. Its step 6 tells the machine
to report by a message to the session that created it, and four earlier steps say "report" for a stop. On Dec
30 the same call from the five check machines did not arrive: it waited in each machine's own session for a
permission, and the session then showed as waiting for a person. The check machines' brief was corrected
(DOC-030); this brief still asks for the message. No job has been run by this brief on a real machine yet.

## Expected outcome
Read with only this file, a pool machine never calls a tool that sends a message. Each step that sent it to
the report says what to do instead: the pushed branch holds the job's record, and the machine says how the job
ended as the last words of its own session. The orchestrator's side says where it reads the result.

## Proposed change
`agents/orchestrator/WORKER.md`: step 6 and every step that says "report" are written as DOC-030 wrote the
check machines' brief (the branch is the report; the last words in the machine's own session; no message; the
session is not ended by the machine). The sentence that says what has been tried on a real machine says so:
nothing yet by this brief. `docs/WORKFLOWS.md`, "Jobs and locks": the sentences on how the orchestrator learns
that a pool job has ended say the branch, not a message. No script and no test changes.

## Accepted when
- Following the brief from its first line, by every "go to" and every stop: no path ends in a message being
  sent, in a step that does not exist, or in no instruction.
- Every command the brief names is in the repository and runs as written (`--help`, or a made-up repository).
- The tests that read the brief or name it pass unchanged; the documents check and the settings check are
  clean.

## Decided
2026-12-30: complete. QA: ready at ec07588b, no must-fix


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ao.md.
- 2026-12-30, orchestrator: Filed from DOC-030's writer and reviewer, who both named this brief. Approved by the orchestrator under the owner's answer of Dec 30, 16:25 UTC (the audit's ledger, O29: a follow-up is self-approved only when it changes no rule): it is the correction DOC-030 made to the check machines' brief, for the brief beside it; no script, test, setting or rule changes, and nothing is started. It must be on `dev` before the one approved simulator job's run on a cloud machine, whose machine follows this brief. Named to the owner in the questions' page 3, point 36.
- 2026-12-30, the orchestrator: proposed to approved. a document's correction that changes no rule (O27, O29): the pool machine's brief no longer asks for a message that does not arrive
- 2026-12-30, the orchestrator: assignee set to 'doc-keeper-117' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
- 2026-12-30, doc-keeper-117: doc-keeper-117: Writer: points 1-5 written in WORKER.md and docs/WORKFLOWS.md (5 commits, last 1ee44bf7); docs and settings checks clean; test_run_job OK; test_scheduler 82 of 84, the 2 load failures the notes name. Not tried on a real machine.
- 2026-12-30, code-reviewer: verdict fix for commit 1ee44bf79488f89a63d9c3aa7e8279e27a80229d: Review of DOC-033 at 1ee44bf7: fix. The five points hold and no path in WORKER.md sends a message; its sentence "The first real slot belongs to the validation round" is untrue since Dec 30 and is in the ticket's paths. Note: fleet_machine.md still asks for messages.
- 2026-12-30, doc-keeper-118: Fix pass of DOC-033: the brief no longer says the first real slot is the validation round's (pool slots 1 to 5 have run jobs); the open players-job point names that round as where it is settled (121c1aba); checks pass.
- 2026-12-30, code-reviewer: verdict accept for commit 121c1abad179884eedb1af62c369cf02f90203f9: Second look at DOC-033 at 121c1aba: accept. The untrue sentence on the first real slot is gone, the open point reads right against run_job.py and WORKFLOWS.md, only the two files changed, and all checks pass.
- 2026-12-30, orchestrator: The four lines above are the agents' own: the writer (five points, one commit each; the orchestrator put its name before its line), the reviewer (fix: one sentence beside the rewritten ones was untrue since Dec 30, 'The first real slot belongs to the validation round'), a second writer that put it right, and the second look (accept at 121c1aba; 4 agents, 309,679 tokens). Merged onto the audit's branch as ONE commit (fa231e72): both files are the same as at the commit the second look read (compared). On the merged state: reference 0 differ, the documents check clean, the settings check's four lines 0 faults, the evidence check 0 changed or missing; the gate's list names no guard for the change. The orchestrator's decisions on the notes: (1) agents/players/fleet_machine.md still tells a machine with a players job to send a message, against this brief's 'never'; no players job is given to a slot today (the brief says so): a documents ticket of its own, with the next point; (2) the brief's step 4 does not say what the machine does when the push of `still-running.json` is refused (older than this ticket): the same follow-up; (3) two wordings that are slightly wide ('these words are all there is of the job' where `still-running.json` may already be on the branch; 'when its command is cut off there is not written here yet', which means a players job and can be read against step 5): kept for the last documents pass (DOC-018). This brief must be on `dev` before the one approved simulator job's run on a cloud machine.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, the orchestrator: implementing to testing.
- 2026-12-30, orchestrator: On the merged state (fa231e72 with the ticket records on top), by the orchestrator: `cd agents/orchestrator/tests && python3 -m unittest test_run_job test_scheduler`: "Ran 142 tests in 55.489s", OK (18:40:33 to 18:41:29 UTC, no emulator playing). To review; QA reads it with the batch's other documents.
- 2026-12-30, the orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit ec07588b2312fe181e1c6c413d3648307c3638d1: QA of DOC-033 at fa231e72: ready; every path of WORKER.md ends in step 6 but the known step 4 push refusal; its git and run_job steps ran in a made-up repo; test_run_job 58 OK, test_scheduler 84 OK; no message asked.
- 2026-12-30, orchestrator: The line above is QA's own (the QA seat, as in DOC-031's Log of the same minute): ready, no must-fix: every path of the brief ends in its step 6 but the known one (a refused push in step 4), which is DOC-034, filed at 19:05 UTC with the players' machine brief. Two notes for the cloud run of the approved simulator job: the job's commit must hold this brief as the session's branch does, so the job is queued only after the landing that carries this ticket to `dev` (as planned); and the brief names one of the two test files of run_job.py (to DOC-034). Closed on QA's word.
- 2026-12-30, the orchestrator: review to complete. QA: ready at ec07588b, no must-fix
