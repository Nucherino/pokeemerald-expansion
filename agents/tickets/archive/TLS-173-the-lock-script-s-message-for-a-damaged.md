---
id: TLS-173
team: tools
owner_team: engineering
title: The lock script's message for a damaged file says what can be checked
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-up tickets from the four group audits, the seat probe, and the reviews of the gate's and the check machines' tickets
evidence: the Log of DOC-014 (the writer's and the reviewer's note of Dec 30 on guide 11); agents/orchestrator/locks.py (the message for a status file it cannot read)
depends_on: -
paths: agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py, docs/ops/how-to/11-triage-a-failed-lock.md
assignee: coder-93
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_locks.py; python3 tests/docs_check.py; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
When the file that says who holds a lock cannot be read, `locks.py` tells the reader to delete it "only when
nothing that `locks.py status` could not show you is running". But `status` then shows only that message and no
holder, so the sentence asks for a check that the script itself has just made impossible.

## Expected outcome
The message names what the reader can look at instead: the processes that hold the lock file open, by the
operating system's own list.

## Proposed change
- The message names a read-only command that lists the processes holding the lock file (the one the script's
  own tests use, or `fuser`/`lsof` where the machine has it), and says to delete the status file only when that
  list is empty.
- Guide 11 quotes the new message.

## Accepted when
- A new test, failing without the change: a damaged status file under a held lock gives the new message, and
  the command it names, run in the test, lists the holder.
- The existing tests pass; `python3 agents/orchestrator/reference.py --check`: 0 differ after the pages are
  written again.

## Decided
2026-12-30: complete. built, reviewed by an agent that did not build it, its documents written and reviewed by two others, merged as fc95ffab, and found ready by QA on the merged state 0f5d5bf5


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-l.md.
- 2026-12-30, orchestrator: proposed to approved. a fault of a tool shown by a run of Dec 30 (its evidence line); tool fixes are built without asking (CLAUDE.md, Who decides); no decision about the game or about paid work; not started under the audit's present scope
- 2026-12-30, orchestrator: assignee set to 'coder-92' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-92: TLS-173: the damaged-holders-file message now names a `grep` (processes of jobs) and a `find` (who has guard.lock open) over /proc, with the delete condition kept and tightened, because a job keeps no lock file open; new test fails on d0b45bbc; test_locks 32 OK, reference --check 0 differ, docs_check clean (5551a5e2). Guide 11 still to be written at the merge.
- 2026-12-30, code-reviewer: verdict accept for commit 5551a5e2dbaa6a0a600eeda01c0a32aee9d7c727: Review of 5551a5e2: accept; 32 tests OK and the new test fails without the change; to do: guide 11 quotes the new message at the merge, and the new test should wait for bind() before it damages holders.json (a narrow timing window).
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-92, `5551a5e2`) and its reviewer's own (accept). The builder found the ticket's premise wrong, and the reviewer confirmed it by runs in made-up locks folders: a job does not keep the lock file open (`guard.lock` is open only while the holders file is read or written), so 'delete it when the list of who holds the lock file is empty' would have made deleting easier, not safer. The builder therefore named a `grep` over /proc that lists the processes of jobs, kept the old condition word for word, and added the `find` the ticket asked for with the warning that an empty list is not enough. Decided for a fix round (coder-93), both inside the ticket's paths: (1) the reviewer's should-fix: the new test can fail by timing, since the command's pid file can be there before `run` has bound its lock; the test waits for the holder's entry before it damages the file (the folder's load-dependent tests are TLS-127's trouble already, and no new one is added). (2) The orchestrator's decision, after the builder's and the reviewer's findings: the `find` command leaves the message. Under a held lock its list is empty, it prints 'Permission denied' lines beside it, and what it can show (a process inside a read or write of the holders file for a moment) does not answer the reader's question, which is whether a job runs. The message keeps the old condition, the `grep`, that it only reads, and the sentence that an empty list alone is not enough. This departs from the ticket's 'Proposed change' (it named the processes holding the lock file) for the reason above. Guide 11 is the writer's at the merge, from the message as it stands after the fix.
- 2026-12-30, orchestrator: assignee set to 'coder-93' (it was 'coder-92').
- 2026-12-30, coder-93: coder-93: TLS-173: `find` left the damaged-holders message (old condition, the jobs' `grep`, read-only and empty-list sentences stay); the new test waits for bind before damaging the file (10/10 with a 0.05 s delay in bind, 20/20 without); it fails on d0b45bbc; test_locks 32 OK, reference --check 0 differ, docs_check clean (0be16297). Guide 11 still to be written at the merge.
- 2026-12-30, code-reviewer: verdict accept for commit 0be162975fbbf7f8589a20a1c7d347c51613f5eb: 2026-12-30, reviewer: TLS-173 fix 0be16297 accepted. Both findings are fixed; test_locks.py 32 OK, the new test 20 of 20, and 10 of 10 with bind delayed (0 of 10 without the wait); the printed grep lists the holder. Guide 11 is still to be written at the merge.
- 2026-12-30, orchestrator: The two lines above are the fixer's (coder-93, `0be16297`; it did not build the first round) and the second look's own (accept: both findings fixed; the new test 20 of 20, and 10 of 10 with bind delayed, 0 of 10 without the wait). Decided on the notes: the printed `grep` also lists a process whose command line only mentions the names; that errs towards not deleting and stays. That `run` ends in a traceback when the holders file is damaged before bind reads it (LocksDamaged is not caught there) is older than this change: passed to TLS-127, the next ticket on this script. Guide 11 is written on the integration branch before the merge.
- 2026-12-30, code-reviewer: verdict accept for commit 4d6f103d39e6e5b66ea3a8e8200cfab0d153fdd5: Review of the documents of TLS-173 at 4d6f103d: accept; guide 11 shows the message the script prints.
- 2026-12-30, orchestrator: The line above is the own line of the reviewer of this ticket's documents (written by doc-keeper-57 on the integration branch; the reviewer wrote none of it and built nothing). The guide shows the message as the script prints it, got by damaging the status file of a made-up locks folder. Merged on the audit's branch as `fc95ffab`: the code as accepted at the second look (`0be16297`) and guide 11 as accepted at `4d6f103d`; reference --check 0 differ, docs_check 0 missing, check_config 0 faults, the ticket check 0 faults and the evidence check 0 changed before the commit. The whole folder of the orchestrator's tests passed on the integration branch with all six fixes together (558 tests, at `a4ca1ef7`).
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing. merged with its documents as fc95ffab; QA follows in a checkout of its own
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 0f5d5bf5cbea9ac17d53831ba782b66552bcf91e: QA of TLS-173 at fc95ffab: ready; new test fails on the old script; 7 kinds of damage: status, run, busy exit codes as before; the named grep only reads, lists made-up job processes, not unrelated ones. A damage before bind still ends run in a traceback (older, on TLS-127).
- 2026-12-30, orchestrator: The line above is QA's own (the agent qa-d2, which built and reviewed none of the batch, in a checkout of its own at `0f5d5bf5`): every claimed result was reproduced, the new tests fail on the old code, and nothing that was refused before passes now. One note, older than this ticket and already in TLS-127's Log: a holders file damaged before `bind` ends `run` in a traceback.
- 2026-12-30, orchestrator: review to complete. built, reviewed by an agent that did not build it, its documents written and reviewed by two others, merged as fc95ffab, and found ready by QA on the merged state 0f5d5bf5
