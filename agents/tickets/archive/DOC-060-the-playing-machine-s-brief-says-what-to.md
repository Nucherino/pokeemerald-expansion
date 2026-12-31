---
id: DOC-060
team: docs
owner_team: engineering
title: The playing machine's brief says what to do with a game that is on another ROM than its job's
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, Dec 31, 2026: what the last two tool tickets of the day left behind
evidence: the reviewer of TLS-233 (Dec 31, its fifth finding); agents/players/fleet_machine.md, steps 3 and 4: since TLS-233 the launcher gives a game on another ROM no session and leaves its status as it was (usually `playing`); by step 3 a launcher that ends with games unfinished counts as dead, and the machine would report and wait instead of closing its round
depends_on: -
paths: agents/players/fleet_machine.md
assignee: orchestrator
reviewer: code-reviewer
tests: python3 tests/docs_check.py
tokens: 0
---

## What
Under a job, a game on another ROM than the job's gets no session (TLS-233). It stays `playing` in the table that the machine's brief tells
its session to look at. Step 3 of the brief reads a launcher that has ended with such a game unfinished as a launcher that died, so the
machine would wait for the orchestrator and never save, make its sheets and push.

## Expected outcome
The session on a playing machine closes its round, leaves the refused game alone, and names it with the launcher's line in its last report.

## Proposed change
Two sentences at the start of step 4: such a game counts as ended for steps 3 and 4; it is neither moved nor started; it is named with
its line in the last report.

## Accepted when
- The brief says so in step 4, and step 3 does not say the opposite.
- `python3 tests/docs_check.py` finds nothing.

## Decided
2026-12-31: complete. a ticket of documents closes on the reviewer's word


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-l.md.
- 2026-12-31, orchestrator: proposed to approved. a document that must match what TLS-233 changes; no rule changes
- 2026-12-31, orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. written with TLS-233's merge
- 2026-12-31, orchestrator: implementing to testing. written; docs_check finds nothing
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; a reader who did not propose the words looks at it
- 2026-12-31, code-reviewer: verdict fix for commit 2e90fd976f4223b5fd24157e8c017c39f7b13661: The new words hold against play() and not_the_jobs_rom(), and steps 3 and 4 agree. Two gaps remain: a start line whose games are all refused reads as a failed start, and the page never says how to find the refused lines.
- 2026-12-31, orchestrator: The line above: the reader's own words. Both gaps and its note are put right in the next commit: step 2 has the case, step 3 has the command, step 4 leaves the move to the orchestrator.
- 2026-12-31, code-reviewer: verdict accept for commit 6a25adaae37c8d3573de2fd8cdc5028563894fd0: The three points are settled. The new words match fleet.sh, the launcher and the refused-game lines, and steps 2 to 4 agree; one loose end in the closing paragraph remains as a note.
- 2026-12-31, orchestrator: The line above: the reader's own words. The loose end: the closing paragraph says to stop where no game starts, also where the only line's games are all refused; nothing was played then, so nothing is lost. It goes with the next change of the page.
- 2026-12-31, orchestrator: review to complete. a ticket of documents closes on the reviewer's word
