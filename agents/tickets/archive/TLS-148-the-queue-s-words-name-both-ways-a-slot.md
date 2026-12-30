---
id: TLS-148
team: tools
owner_team: engineering
title: The queue's words name both ways a slot comes free, and a record names its slot
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: the Log of TLS-113, the reviewer's notes (Dec 30)
depends_on: -
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/WORKER.md
assignee: coder-82
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_scheduler.py; python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json
tokens: 0
---

## What
Since TLS-113 a job's own record frees its slot. The refusal for an event without a record and the STOP order of a
plan still name only `--session-ended`. The record's slot is not compared with the entry's, and `WORKER.md` does
not say how a kept session pushes after its second job.

## Expected outcome
The queue's own lines tell the orchestrator both ways, a record made on another slot does not count, and the
worker's brief covers the second job.

## Proposed change
The two lines name `--record FILE` for `done` and `failed`; `record_fault` compares the record's slot with the
entry's; `WORKER.md` gains the step for a kept session's next push. The replay's output changes in those two
lines only, and the report shows the difference.

## Accepted when
- New tests: a record that names another slot is refused; the refusal and the STOP order name both ways.
- The replay of `lost-slot.json` differs from today's output only in the lines that name the ways.

## Decided
2026-12-30: complete. built, reviewed by an agent that did not build it, its documents written and reviewed by two others, merged as 756fee1d, and found ready by QA on the merged state 0f5d5bf5


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, orchestrator: also, from QA and review of the lessons (Dec 30): the refusal that event prints for a pool job ('a slot is free only when its session has been ended') and the 'about' text of agents/orchestrator/tests/lost-slot.json still say that only an ended session frees a slot; since TLS-113 a done or failed job's own record frees it too. Make both say so (the replay's expected lines change with it; the student's lesson 2 shows those lines and is run again then).
- 2026-12-30, orchestrator: From the review of the documents of TLS-150 (Dec 30, at `bf3e1954`): this script's opening text, in its rule on the same work, still says that a simulator share's key is "its experiment hash and its lines, which sim.py prints". Since TLS-150 the key is made by `agents/orchestrator/sim_jobs.py` from the planner's line (without `-j` and the result files), the commit and the ROM's hash, as `docs/WORKFLOWS.md` says. This ticket changes the queue's words: put that sentence right with them.
- 2026-12-30, orchestrator: From the last review of DOC-022 (Dec 30, at `899a5a95`), two notes on step 1 of `agents/orchestrator/WORKER.md`, for this ticket, which changes that brief next: (1) "a source file among them stops this session" is narrower than the stop rule of the next sentence, which stops on any path outside the three folders: a newer commit that differs only in a document also stops the session, though `run_job.py` would accept it (the reviewer's made-up run: `Already up to date.`, the listing named `docs/x.md`, the comparison of the sources returned 0). (2) "(the orchestrator gives it to another session)": the queue puts a failed or lost job back only while it has tries left; for a kind with `retries: 0` the job is stopped and a ticket is asked for, so no other session gets it (`scheduler.py`: `waiting` if tries <= retries, else `stopped`). Soften both sentences to what the code does.
- 2026-12-30, orchestrator: From the build and the review of TLS-182 (Dec 30, `1a3bf628`), for the next tickets of the queue's script: (1) `plan` and every event but `withdrawn` still end in a traceback on a whole entry whose `history` is not a list (`event started`: AttributeError). (2) `failed` and `slot-lost` still store a reason with line breaks, which `status` prints; `withdrawn` now refuses one. (3) A reason with terminal escape sequences is one line to the check and is printed raw by `status`. (4) A whole entry for this machine written by hand as `assigned` is withdrawn without `--session-ended` (the ticket spoke only of entries that are not whole). None is built here unless this ticket's own text asks for it: the builder says which of them fall inside its change.
- 2026-12-30, orchestrator: assignee set to 'coder-82' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-82: TLS-148 built (225fbb5e): the done/failed refusal and the STOP order name --record beside --session-ended; a record must name the entry's slot ("here" on this machine); the script's opening text and lost-slot.json's 'about' corrected. test_scheduler.py 72 OK (4 new, all fail on the old script), orchestrator folder 513 OK, replay differs in two lines, reference and docs checks 0 faults. Left: documents (writer), TLS-182's four notes.
- 2026-12-30, code-reviewer: verdict accept for commit 225fbb5e12a685179ccd2e7d9ec1315bdbb075bc: Review of TLS-148 at 225fbb5e: accept. The new tests fail without the change, the replay differs in two lines only, and 513 orchestrator tests pass. For the merge: WORKFLOWS "Jobs and locks" still says the record's slot is not compared, and the WORKER.md sentence on a kept session's next push is not written.
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-82, `225fbb5e`) and its reviewer's own (accept: the new tests fail without the change, the replay differs in two lines only). Decided on what they left: the four notes this Log carries from TLS-182 are not built here; they are TLS-194 (filed and approved today). A record that names no slot is refused now, which the ticket asks. The documents (the sentence of 'Jobs and locks' on the record's slot, and the brief's sentence on a kept session's next push if the ticket asks for it) are written by a doc-keeper on the integration branch and read by a reviewer before the merge.
- 2026-12-30, code-reviewer: verdict accept for commit 4d6f103d39e6e5b66ea3a8e8200cfab0d153fdd5: Review of the documents of TLS-148 at 4d6f103d: accept; WORKFLOWS.md and WORKER.md match record_fault and the push behaviour.
- 2026-12-30, orchestrator: The line above is the own line of the reviewer of this ticket's documents (written by doc-keeper-57 on the integration branch; the reviewer wrote none of it and built nothing). The writer left out the builder's optional sentence for the page of the lock states (nothing there is untrue) and wrote the brief's sentence on a kept session's next push shorter. Merged on the audit's branch as `756fee1d`: the code as its reviewer accepted it and the documents as accepted at `4d6f103d`; reference --check 0 differ, docs_check 0 missing, check_config 0 faults, the ticket check 0 faults and the evidence check 0 changed before the commit. The whole folder of the orchestrator's tests passed on the integration branch with all six fixes together (558 tests, at `a4ca1ef7`).
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing. merged with its documents as 756fee1d; QA follows in a checkout of its own
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 0f5d5bf5cbea9ac17d53831ba782b66552bcf91e: QA of TLS-148 at 756fee1d: ready; 72 tests OK, 4 new fail on the old script; made-up queues, old vs new: nothing newly accepted; replay differs in 2 lines; no line of authorize, approval or job start changed. Note: opening text does not name 'here'.
- 2026-12-30, orchestrator: The line above is QA's own (the agent qa-d2, which built and reviewed none of the batch, in a checkout of its own at `0f5d5bf5`): every claimed result was reproduced, the new tests fail on the old code, and nothing that was refused before passes now. One note, text only: the script's opening text does not name `here`; given to TLS-194's builder in that ticket's Log.
- 2026-12-30, orchestrator: review to complete. built, reviewed by an agent that did not build it, its documents written and reviewed by two others, merged as 756fee1d, and found ready by QA on the merged state 0f5d5bf5
