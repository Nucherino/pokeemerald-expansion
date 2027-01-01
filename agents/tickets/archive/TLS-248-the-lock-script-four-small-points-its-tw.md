---
id: TLS-248
team: tools
owner_team: engineering
title: The lock script: four small points its two reviewers left as notes
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: two follow-ups from the reviews of TLS-222 (the lock script) and TLS-216 (the spending approval)
evidence: the two reviews of TLS-222 (Dec 31; its Log, and the reviewers' findings as the orchestrator stored them with the audit's records): in `agents/orchestrator/locks.py`, `run()` calls `leave(job, child.pid if rest else None, ...)`, so a holder kept only for detached or outlived programs has the session that `bind()` recorded written over with nothing, where the script before TLS-222 kept it (read from the diff, the race not reproduced); `of_this_folder()` lets an outer `MONOTYPE_JOB_LOCKS` outrank a job's own `MONOTYPE_LOCKS`, so an older `run` started inside a new job has its starting shells judged to be of the outer folder (shown with one made-up shell: counted before, not counted now); the opening text's sentence that begins "Without such a program, a session whose first" says more than the code if read alone (the command's own session is still counted by its number without a mark); `living()` prints "could not stop all that was left of the job" for a holder held only by what outlived a session, where nothing is tried (the second reviewer's probe printed it for two such states)
depends_on: -
paths: agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py
assignee: coder-12
reviewer: merge.reviewer
tests: cd agents/orchestrator/tests && python3 -m unittest test_locks test_scheduler test_run_job
tokens: 0
---

## What
TLS-222 was accepted with four notes that change no verdict of today's jobs. Two are about what the script
remembers or counts in a narrow case, two about its own words. Left as they are, a later reader of a lock's
record or of the script's lines can be told something that is not so.

## Expected outcome
A holder's recorded session is written over only when a session is given. A job's own lock folder decides
which starting shells are its own, also when it runs inside another job. The opening text says which sessions
its sentence means. The line for a holder that is only outlived says that nothing was tried, and why.

## Proposed change
`agents/orchestrator/locks.py`: `leave()` keeps the recorded session when it is given none; `of_this_folder()`
reads the job's own folder first; one sentence of the opening text; the wording of the one line of `living()`.
One test for each of the first two points in `test_locks.py`. No signal is sent that is not sent today, and no
holder that is held today is read as gone.

## Accepted when
- The two new tests fail on the script before and pass after; the script before against the script after over
  made-up holders (as TLS-222's builder and reviewers did): no state changes its verdict but the two named.
- No new signal: a try with a shell and a program left behind by a killed `run` ends as it does today.
- The documents that quote the changed line (`docs/ops/how-to/11-triage-a-failed-lock.md`,
  `docs/ops/reference/lock-states.md`) are named for the writer, with the old and the new words.

## Decided
2027-01-01: complete. On dev since the twelfth landing (Jan 1, 2027); the first ticket built on a cloud machine of its own.


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bc.md.
- 2026-12-31, orchestrator: proposed to approved. a follow-up of a review that changes no rule (the owner's O29 of Dec 30); low priority, not built in this audit (O60)
- 2026-12-31, orchestrator: From QA N (Dec 31, at f59783a3), three more small points of the lock script, for this ticket's builder to put right or to name as left: (a) run()'s line 'no locks: ... and what it left running was stopped' can still be printed while a program runs that a players' launcher started in a session of its own that is not listed (as the old script; inside the stated limit of what is not seen); (b) of_this_folder(): when the lock folder's path is not valid UTF-8, a starting shell of this very folder is not counted (the old script counted it); (c) alive(): while a detached program still leads its session, `status` lists only that program and not the others in it; they are counted in run's 'N still alive' line.
- 2027-01-01, the orchestrator: assignee set to 'coder-12' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-5' (it was '-').
- 2027-01-01, coder-12: Built on a cloud machine of its own, the first (the trial of TLS-307): branch claude/build-slot-1, last commit 82eeaf12, 2 files changed (locks.py and test_locks.py), 15 minutes from start to the published branch. Its checks: 7 of 8 ended with 0; the eighth is the new tests run on the old locks.py, which must fail and does (4 of 5). The machine's reviewer: accept after 0 fix rounds. Left by the reviewer, not must-fix: three pages (the lock states, the how-to on a failed lock, one line of docs/WORKFLOWS.md) are untrue for a holder that is only outlived and should change with this landing; a starting shell marked for another folder is now counted for both; QA's three earlier points stay as they were, as the ticket allows.
- 2027-01-01, tools.reviewer-5: verdict accept for commit 82eeaf12db6649b1d3eb54a5245420d108d63e1d: The machine's reviewer (a second agent on the builder's machine): accept, 0 fix rounds, no must-fix.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit 548fcff6aeed0aa28198f3af297ebb8f1024ef9d: QA of the batch (548fcff6): the old locks.py fails 4 of the 5 tests and the new passes; test_locks 70, test_scheduler 109, test_run_job 78 OK; the whole folder 1002 OK. Recorded, not a reason to hold it: 'no signal is sent that is not sent today' is not true to the letter. In one narrow case (a run that ended with only outlived programs, its session number given out again, a shell with the job's mark started afterwards, the limit past) the new script stops that shell, which carries the job's own mark, where the old one left it. Three pages are untrue for a holder that is only outlived and get a ticket of their own.
- 2027-01-01, the orchestrator: reviewer set to 'merge.reviewer' (it was 'tools.reviewer-5').
- 2027-01-01, merge.reviewer: verdict accept for commit 548fcff6aeed0aa28198f3af297ebb8f1024ef9d: Merge review at 548fcff6: locks.py is the same as at the reviewed commit 82eeaf12; test_locks.py differs by one hunk, the pool's number in the settings test, which is TLS-310's; both tests the ticket added are there, 70 tests at both commits; test_locks at 548fcff6: 70 tests, OK.
- 2027-01-01, the orchestrator: review to complete. On dev since the twelfth landing (Jan 1, 2027); the first ticket built on a cloud machine of its own.
