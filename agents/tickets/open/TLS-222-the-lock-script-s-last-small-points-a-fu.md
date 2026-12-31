---
id: TLS-222
team: tools
owner_team: engineering
title: The lock script's last small points: a full disk at the first write, a record without a session, a shell of another checkout
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews, QA and the fourth landing's guard readers (Dec 30, 20:40 to 21:20 UTC)
evidence: the two code reviews of TLS-127 (accepted at `4b06b6ca`, Dec 30) and the review of its documents at `d756d139`: `agents/orchestrator/locks.py`, `run()` (its `finally` with `leave()`; the first write of the holders file in `acquire()` is not caught; the line that begins "no locks:" adds "and what it left running was stopped" also when programs are alive), `starting()` (matches a shell, `setsid` or `nohup` by the job's id alone, whatever its checkout), `alive()` (a survivor in a detached program's session that is not itself in the kind's list is not counted), the opening text of the file
depends_on: TLS-127
paths: agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py
assignee: coder-199
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_locks test_scheduler test_run_job
tokens: 0
---

## What
Five points that the reviews of TLS-127 read from the code and none of which that ticket had to solve. (1) A
full disk at the first write of the holders file ends `run` in a traceback, not in one true line. (2) When
`bind` failed and the command also cannot be stopped, the record that `leave()` keeps has no session, so the
holder reads as gone while the command runs: two rare faults at once. (3) `starting()` knows a starting shell
by the job's id alone and stops its whole session, whatever checkout it belongs to. (4) The line "no locks:"
says that what was left running was stopped also when something is still alive. (5) A program that survives in
a detached program's session but is not in the kind's list is not counted, so the next job takes the holder
over. The opening text of the file says the locks stay held in cases (2) and (5), where they are not.

## Expected outcome
Each of the five either holds the lock or says in one true line what it left, and the file's opening text says
what the code does.

## Proposed change
Catch the first write like the later ones. Keep the command's process id in the record when `bind` fails, so
that `alive()` can still see it. Let `starting()` also ask for this checkout's lock folder in the shell's
environment before it counts it. Word the "no locks:" line from what `stop` returned. Count every live program
of a session that a detached program of the job leads. Then correct the opening text.

## Accepted when
- A test for each point in made-up lock folders that fails on the script before.
- The tests of TLS-127 pass unchanged; old script against new: no holder that was held is free now.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ar.md.
- 2026-12-30, orchestrator: proposed to approved. a follow-up that changes no rule (the owner's O29: the orchestrator approves such a ticket itself; it is built with a builder, a reviewer and QA, and listed for the owner in the final report)
- 2026-12-30, orchestrator: For this ticket's builder and writer, from QA of TLS-127 (Dec 30, at 56ca01e6): (1) should-fix: the sentence 'after a restart, or when a process number was given out again, another program does not count as the holder' (agents/orchestrator/locks.py, its opening text near lines 42-43, with session_held near 214-215; docs/WORKFLOWS.md, 'Jobs and locks') is untrue when the reused number heads a session whose first program has already ended, as after a daemon's double fork: started(session) is then None, the number alone is kept, and the stranger holds the lock (it is not stopped; no looser than the script before). Handle the case or make the sentence say it. (2) notes for the writer: docs/ops/how-to/11-triage-a-failed-lock.md (the row 'could not stop all that was left of the job') and docs/learn/diagrams/4-locks-and-failures.md say flatly that the lock stays held, while in the decided limit (this ticket's point 5) the same call says 'could not stop all' and then takes over; docs/ops/reference/lock-states.md (the row 'gone (the next job takes over)') leaves out the exception for a record the old script wrote; docs/ops/diagrams/2-locks-in-time.md, case 3, shows the locks freed after a time-out although they stay held if a program of the command's session survives. (3) the lock tests print 'ResourceWarning: subprocess N is still running' (no process was left alive; QA did not find which test).
- 2026-12-31, the orchestrator: assignee set to 'coder-199' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. built by coder-199 in a worktree of its own (a second coder, coder-200, only if the review asks); the two files of the lock script; no file of a ticket in work
- 2026-12-31, coder-199: TLS-222 built at 4b6db1c3 (locks.py, test_locks.py): the five points and QA's (1) (stated, not changed); 230 tests of test_locks, test_scheduler, test_run_job OK, gate_parts and sim_jobs OK, quick checks 0 faults; old against new: nothing held is freed, no new signal. Unsure: a leftover of a players' program now holds the lock until it ends and no script stops it.
- 2026-12-31, code-reviewer: verdict accept for commit 4b6db1c3013524f91d3f314e7633260a32da0700: Review of TLS-222 at 4b6db1c3: accept. All six points are built and their tests fail when broken; the listed checks pass. One should-fix: past the limit, a shell a player left behind is now stopped where the old script only took over; fix it or accept it knowingly. Notes on the opening text, the record's session and the documents.
- 2026-12-31, coder-200: TLS-222 review fix (2f25b94e): past its limit, a holder held only by what outlived a session is no longer signalled (a shell there had its whole session stopped, which BASE did not do); 1 new test, failing on 4b6db1c3 and BASE; test_locks, test_scheduler, test_run_job 231 OK; gate_parts, sim_jobs, evidence, config, reference, docs and ticket checks pass.
- 2026-12-31, code-reviewer: verdict accept for commit 2f25b94ebe865fbe10cfb0e475417c3e87229bae: Review of TLS-222 at 2f25b94e: accept. The should-fix is fixed and its test fails without the fix; old against new on 18 made-up states shows nothing freed that was held and no new signal; all listed checks pass, test_locks three times; only the two ticket files changed. Notes: one wording point, the documents for the writer, guard words `gate` and `test-folders` at the merge.
- 2026-12-31, orchestrator: The four lines above are the agents' own (builder, reviewer, a second coder, a second reviewer: four agents, 533,345 tokens by the workflow's own count). The first reviewer accepted with one should-fix: in one state the new script sent a signal the old one did not (past the limit, a shell a player left behind had its session stopped), and the builder's report had said there was no new signal. A second coder took the signal away again (2f25b94e, with a test that fails without it), and a second reviewer compared old and new on 18 made-up states: nothing that was held is freed, no new signal. What this leaves, and the documents will say it: what outlived a players' program holds the players' lock until it ends, also past the job's limit, and no script stops it. The reviewers' notes that are not built (the record's session written over with nothing when only detached programs are left; an older `run` nested in a new job; one sentence of the opening text; the words "could not stop all" where nothing is tried) go to a follow-up ticket of low priority. The four empty queue lock files the builder saw in the machine's real lock folder come from the listed test command itself: TLS-223 (approved) is that fault.
