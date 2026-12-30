---
id: DOC-014
team: docs
owner_team: documentation
title: How to work with the queue and a change: the dry run, a change that costs nothing, review and QA, a lock that failed
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: two sets of documents for two readers
evidence: agents/results/audit-dec30/plan.md, section 7; docs/WORKFLOWS.md, "Jobs and locks"
depends_on: TLS-113, TLS-121
paths: docs/ops/how-to/07-run-the-queue-dry-run.md, docs/ops/how-to/08-stage-a-zero-cost-change.md, docs/ops/how-to/09-pass-review-and-qa.md, docs/ops/how-to/11-triage-a-failed-lock.md
assignee: doc-keeper-28
reviewer: code-reviewer
tests: python3 tests/docs_check.py
tokens: 0
---

## What
How a change that needs no tokens beyond the session and no decision of the owner goes from a ticket to `dev`,
and what to do when a job could not have its locks, is told in pieces across `CLAUDE.md`, the teams' guide and
`docs/WORKFLOWS.md`.

## Expected outcome
Four guides: see what the queue would do without starting anything; prepare a change that costs nothing on a
short branch; take it through a reviewer that did not build it and QA; find out why a lock failed and what is
safe to do about it.

## Proposed change
Four new guides in `docs/ops/how-to/`: `07-run-the-queue-dry-run.md`, `08-stage-a-zero-cost-change.md`,
`09-pass-review-and-qa.md`, `11-triage-a-failed-lock.md`, each with the eight headings (Preconditions; Command or
action; Expected result; Evidence to inspect; If it fails; Blast radius; Rollback; Escalation). Guide 07 uses only
`scheduler.py status`, `plan --dry-run` and `replay`. Guide 11 starts from `locks.py status` and the exit codes
74 and 76, and says plainly which recovery the repository defines and which it does not.

## Accepted when
- Every command and option exists in the scripts named, and each output quoted was printed by a run that only
  reads, or is shown by a test the guide names.
- No guide starts a job, a player, a simulator or a session as a step, and none deletes a lock or a record by
  hand unless the repository's own documents say that this is the way.
- The eight headings are in every guide; no rollback command is made up.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided
2026-12-30: complete. Writer (doc-keeper-22, fixes by doc-keeper-28), reviewer (accept at bba02111) and QA (ready at 5fdf0802, third look) agree on the last state of the four guides; docs_check 0 missing paths, 0 stale commands


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-g.md.
- 2026-12-30, orchestrator: proposed to approved. a document the owner's brief of Dec 30 asks for (phase 8); documents are built without asking (CLAUDE.md, Who decides); no decision about the game or about paid work
- 2026-12-30, the orchestrator: depends_on set to 'TLS-113, TLS-121' (it was '-').
- 2026-12-30, the orchestrator: assignee set to 'doc-keeper-22' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, doc-keeper-22: guides 07, 08, 09 and 11 written (0c47baee); docs_check 0 missing paths, 0 stale commands; read-only steps run, lock tests and make not run; for the orchestrator: index rows, and guide 05's 'ticket is in testing' against the ledger's review rule.
- 2026-12-30, code-reviewer: review of 0c47baee: ACCEPT WITH FIXES, no must-fix, four should-fix (guide 09 against guide 05 on when the reviewer starts; guide 11's hand-started-tool limit attributed to TLS-127, its rerun bullet lacks who may run it, a quoted status line that status does not print). Read-only commands matched; docs_check 0 missing paths, 0 stale commands; only the four files changed.
- 2026-12-30, doc-keeper-23: the review's four should-fix findings fixed in guides 09 and 11 (771c5fa5); docs_check 0 missing paths, 0 stale commands; guides 03 and 05 still need the reviewer-before-testing order (outside this ticket's paths).
- 2026-12-30, code-reviewer: review of 771c5fa5: ACCEPT. The four should-fix findings are fixed and true; docs_check 0 missing, 0 stale; only the four new guides changed; two notes (one citation in guide 11; guides 03 and 05 lack the ledger's reviewer rule, outside the paths).
- 2026-12-30, orchestrator: The four lines above are the writers' and the reviewer's own. Merged as edfbcec2 with two wordings of the orchestrator's, which QA is asked to read: guide 09, step 2, point 3, now says that the verdict must be about the last commit and that the tool allows the reviewer to read in review or earlier (so guides 03 and 05 stay as they are: they follow the ticket tool's table); guide 11 cites the first lines of locks.py for tools started by hand, as the reviewer's note asked. After the merge: docs_check 73 documents, 0 missing paths, 0 stale commands. QA comes with the last pass over the engineer's set (DOC-018), which follows these four guides by hand; the ticket waits in review for it. For DOC-018: rows for the four guides in docs/README.md and a start page of the set; a link from guide 10's lock-timeout row to guide 11.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of edfbcec2: NOT READY: 24 read-only commands matched, docs_check 0 missing, 0 stale; must-fix: guide 09 point 3 misstates guides 03/05 and the ledger's review rule, guide 11 still forbids a rerun for a record that dev holds (changed by d518b2c2); should-fix: guide 11 names only NAME.json, guide 08 has no step that builds or runs the ticket's checks.
- 2026-12-30, orchestrator: The line above is QA's own (a fresh QA agent in a checkout of its own at e0a50bfa). Both must-fix points are about text the orchestrator is answerable for: the two wordings it added to guide 09 at the merge (they say that guide 05 has the reviewer read in review, which it does not, and they give the ledger's rule in a weaker form), and guide 11's ban, which the gate's change d518b2c2 made untrue and which the orchestrator did not correct when it applied that ticket's text. QA's notes: guide 11 cites the first lines of locks.py for a statement about TLS-127 that they do not make; guide 07's table gives another prefix than the script prints for a settings file that cannot be read. Back to a writer that did not write these pages; then the reviewer, then QA again.
- 2026-12-30, orchestrator: review to implementing. QA: not ready, two must-fix and two should-fix points in the merged guides
- 2026-12-30, orchestrator: assignee set to 'doc-keeper-28' (it was 'doc-keeper-22').
- 2026-12-30, doc-keeper-28: DOC-014 guides 07-09 and 11 corrected to the code (review order, gate records, settings refusal, TLS-127 citation); guide 08 gains the build and tests step; commit 81d874ae.
- 2026-12-30, code-reviewer: Review of 81d874ae (DOC-014): FIX; no must-fix; guide 08's step 5 (a false "needs no build", the builder's checks), guide 07's dropped wrong-setting row and guide 09's weaker recording rule are should-fix; docs_check 0 missing, 0 stale.
- 2026-12-30, doc-keeper-28: DOC-014 guides 07-09 and 11 corrected to the code (review order, the build and checks step, settings refusals, gate records, TLS-127 citation); commits 023db1e2, c6cfc4cb, 5a8cc536.
- 2026-12-30, code-reviewer: Review of 5a8cc536 (DOC-014): ACCEPT; the five should-fix points and the note are answered; two notes on guide 08, step 5; docs_check 0 missing, 0 stale.
- 2026-12-30, orchestrator: The four lines above are the writer's and the reviewer's own (two looks; accept at 5a8cc536). Merged as 6160bb4c in one commit; the four pages on the audit's branch are the same as at 5a8cc536 (git diff: nothing). The orchestrator added no wording this time. The reviewer's two notes on guide 08, step 5 go to DOC-018 (the set's last pass). QA's second look is to come.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of 6160bb4c: NOT READY: both earlier must-fix points and the other findings fixed except in guide 08 step 5, which tells a builder not to run the story check that WORKFLOWS requires for dialogue fixes (must-fix) and wrongly puts step 6's three checks in the WORKFLOWS table (should-fix).
- 2026-12-30, orchestrator: review to implementing. QA's second look: not ready, two sentences of guide 08, step 5
- 2026-12-30, doc-keeper-28: DOC-014 guide 08 now names the story check as the builder's when a source names it, and gives the routing file's always list as the source of the three checks; commit bba02111.
- 2026-12-30, code-reviewer: Review of bba02111 (DOC-014): ACCEPT; the story check and `always` sentences match their sources; note: step 5 says "two things" above three bullets; docs_check 0 missing, 0 stale.
- 2026-12-30, orchestrator: The three lines above are QA's, the writer's and the reviewer's own. The sentence QA's second look found wrong (that the guide does not run the story check) was written on the orchestrator's instruction to the writer, which followed a reviewer's note and was not checked against the commands document: the third fault in these four guides that came from the orchestrator and not from a writer. Merged as 5fdf0802; guide 08 on the audit's branch is the same as at bba02111. The reviewer's question whether the story check as a builder's conditional step breaks 'no guide starts a job as a step': it does not; the step is a script the builder's role file asks for (.claude/agents/coder.md, step 3), it costs no tokens, and nothing is queued or started on another machine. QA's third look is to come.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of 5fdf0802: READY: guide 08 step 5 is true against its sources, docs_check 0 missing, 0 stale; two wording notes (step 5 says "two things" above three bullets; guide 11 uses N twice in a record's name).
- 2026-12-30, orchestrator: The line above is QA's own (the same QA agent, third look, in its own checkout at 76cf41bb; it says ready for the four guides as a whole). Writer: doc-keeper-22; the fixes after QA by doc-keeper-28; reviewer: accept at bba02111, which is what the audit's branch holds for these four pages; QA: ready at 5fdf0802. The two wording notes go to DOC-018.
- 2026-12-30, orchestrator: review to complete. Writer (doc-keeper-22, fixes by doc-keeper-28), reviewer (accept at bba02111) and QA (ready at 5fdf0802, third look) agree on the last state of the four guides; docs_check 0 missing paths, 0 stale commands
