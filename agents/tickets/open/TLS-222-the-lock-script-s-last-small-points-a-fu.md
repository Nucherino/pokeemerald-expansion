---
id: TLS-222
team: tools
owner_team: engineering
title: The lock script's last small points: a full disk at the first write, a record without a session, a shell of another checkout
status: review
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews, QA and the fourth landing's guard readers (Dec 30, 20:40 to 21:20 UTC)
evidence: the two code reviews of TLS-127 (accepted at `4b06b6ca`, Dec 30) and the review of its documents at `d756d139`: `agents/orchestrator/locks.py`, `run()` (its `finally` with `leave()`; the first write of the holders file in `acquire()` is not caught; the line that begins "no locks:" adds "and what it left running was stopped" also when programs are alive), `starting()` (matches a shell, `setsid` or `nohup` by the job's id alone, whatever its checkout), `alive()` (a survivor in a detached program's session that is not itself in the kind's list is not counted), the opening text of the file
depends_on: TLS-127
paths: agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py, docs/WORKFLOWS.md, docs/ops/how-to/11-triage-a-failed-lock.md, docs/ops/reference/lock-states.md, docs/ops/diagrams/2-locks-in-time.md, docs/learn/diagrams/4-locks-and-failures.md, docs/learn/explanation/3-machines-that-fail.md
assignee: coder-199
reviewer: code-reviewer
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
- 2026-12-31, orchestrator: THE TOOL REFUSED to add docs/WORKFLOWS.md to this ticket's paths (Dec 31, 01:16 UTC): "TLS-216 and TLS-222 are both being built and share a path". Nothing was done to get around it. The tool's rule (two tickets that are being built never share a file) and rule 6 of CLAUDE.md (documents change in the commit of what they describe) meet in the commands document, which both tickets must change, and TLS-216's list of files is held still by the owner's recorded yes. What follows, by the guide's own words for the states (`testing`: built, its checks are run; `review`: waits for the reviewer and the orchestrator): this ticket's code is built and accepted, so it moves on now, and what it still waits for is the orchestrator's part: its documents and the merge. Its documents are written first, on an integration branch that holds the reviewed code; TLS-216's writer starts only when this ticket is merged, so that one writer at a time changes that document.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: implementing to testing. built at 4b6db1c3, put right once at 2f25b94e and accepted there by a reviewer that built none of it; its tests are run on the audit's tip with the reviewed code on top
- 2026-12-31, orchestrator: Tests (Dec 31, 01:18:21 to 01:22:13 UTC) on the integration commit 39c98509: the audit's branch (595a8d13) with this ticket's reviewed code on top as one commit; its two files there are the blobs accepted at 2f25b94e. `cd agents/orchestrator/tests && python3 -m unittest test_locks test_scheduler test_run_job`: "Ran 231 tests in 231.906s, OK", exit 0. Beside it on this machine: other agents' work, at times with emulators. NOT YET on the audit's branch: it is merged, code and documents as one commit, when its documents are accepted, and its tests are then run once more on the merged state.
- 2026-12-31, orchestrator: testing to review.
- 2026-12-31, orchestrator: paths set to 'agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py, docs/WORKFLOWS.md, docs/ops/how-to/11-triage-a-failed-lock.md, docs/ops/reference/lock-states.md, docs/ops/diagrams/2-locks-in-time.md, docs/learn/diagrams/4-locks-and-failures.md, docs/learn/explanation/3-machines-that-fail.md' (it was 'agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py').
- 2026-12-31, orchestrator: Paths: the six documents the builder and the second coder named are added (no recorded yes of the owner holds this ticket's list still), before a word of them is written. The documents' reviewer reads them at a commit that holds the code and the documents; that verdict is the one this ticket's last move rests on.
- 2026-12-31, doc-keeper-162: Documents part 1 of 3: points 1-9 written in docs/WORKFLOWS.md "Jobs and locks" (4, 8 and 9 narrowed to the code); 10 single tests and the docs checks pass.
- 2026-12-31, doc-keeper-163: TLS-222 documents part 2: points 10-16 written (triage how-to, locks-in-time diagram note); checks pass. Two bullets under 'What the locks do not hold' in the how-to are still untrue, outside points 10-16.
- 2026-12-31, doc-keeper-164: TLS-222 documents part 3: points 17-24 written (lock-states.md and the two student pages), several narrowed to the code; docs, reference and ticket checks pass; untrue sentences outside points 1-24 remain in the how-to and the student pages.
- 2026-12-31, code-reviewer: verdict fix for commit 7f03bf7ce74bac374465d1de61d9f99addbb6026: Review of TLS-222 at 7f03bf7c: fix. All 24 points written and checks pass; still untrue: both 'What the locks do not hold' bullets, the explanation page's Limits, the student pages on cut-loose daemons and past-limit leftovers, and the limit in the 'run is gone' rows.
- 2026-12-31, doc-keeper-165: Fix pass of TLS-222: the review's five findings written in four documents (lock folder for shells, daemons in players jobs, the leftover not stopped, records with no limit); docs checks clean; no code changed.
- 2026-12-31, code-reviewer: verdict accept for commit 25efc9ec817f889df0b8b85355c2076504ad11ff: Second look at TLS-222 at 25efc9ec: accept; all five document findings are put right, only the six documents differ from 39c98509, checks clean, six single lock tests OK; four wording notes, none blocking.
- 2026-12-31, orchestrator: The six lines above are the agents' own: three writers one after another (points 1 to 24 of the builders' proposals, several narrowed to what the code does), a reviewer that wrote none of it (fix: five places in the six documents that this ticket's code had made untrue and no point named), a fourth writer that put them right, and a second reviewer (accept at 25efc9ec, the commit that holds this ticket's code as reviewed at 2f25b94e and its six documents; six agents, 644,060 tokens by the workflow's own count). The second look's four wording notes block nothing and go to the documents' last pass (DOC-018's Log). The ticket is merged as ONE commit, code and documents together; its tests are run once more on the merged state.
- 2026-12-31, orchestrator: Merged as ONE commit c59a6d5f565e08ed082b3fffea5141ddc1366257 (code and its six documents; Dec 31, 01:41 UTC): all eight files are the blobs the second reviewer accepted at 25efc9ec. Tests on the merged state, run by the orchestrator in the main checkout when no emulator ran (01:46:46 to 01:49:21; the checkout's head moved from c1ed8514 to efe40b25 meanwhile, by commits of ticket files only): `cd agents/orchestrator/tests && python3 -m unittest test_locks test_scheduler test_run_job`: Ran 231 tests in 154.759s, OK, exit 0. Reference pages 0 differ, documents 0 missing, settings five lines 0 faults, tickets 0 faults, evidence 0 changed.
