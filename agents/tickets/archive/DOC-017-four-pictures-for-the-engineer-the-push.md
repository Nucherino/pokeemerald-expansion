---
id: DOC-017
team: docs
owner_team: documentation
title: Four pictures for the engineer: the push gate, locks in time, who may start what, what to do when something fails
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: two sets of documents for two readers
evidence: agents/results/audit-dec30/plan.md, section 7; agents/results/audit-dec30/risks.md
depends_on: TLS-113
paths: docs/ops/diagrams/
assignee: doc-keeper-26
reviewer: code-reviewer
tests: python3 tests/docs_check.py
tokens: 0
---

## What
The gate's flow, the order in which locks are taken and given up, the line between what runs unasked and what
needs the owner, and the way from a failure to the right person are each described in words in several places.

## Expected outcome
Four diagrams an engineer can act on, each true line by line, each saying what is built today and what is only
proposed.

## Proposed change
Four new pages, each with one Mermaid diagram, a paragraph on how to read it and a table "where each line comes
from":
1. `docs/ops/diagrams/1-push-gate.md`, a flowchart: the changed files, the choice of checks by the routing
   table, the nineteen checks by tier, a check's run under its locks, the stored record, pass and fail, and every
   condition that stops a push.
2. `docs/ops/diagrams/2-locks-in-time.md`, a sequence: `agents/teams/worktree.sh` and the source file a commit
   took away, the build asking `locks.py busy`, a job taking its locks, another waiting, the time limits, the
   failure states and what the next job does about what was left behind.
3. `docs/ops/diagrams/3-who-may-start-what.md`: `fleet.sh play`, the empty list of authorized jobs, what
   `.claude/settings.json` lets run without a question, the queue's one command, the owner's approval, and the
   line between asking and running. What is in force today and what is proposed are labelled as such.
4. `docs/ops/diagrams/4-when-something-fails.md`, a decision tree: a broken test, a real fault in the change, a
   lock that failed, an approval that is missing, a check script changed without a second party's word, a push
   the gate refused: for each, what to look at and whom it goes to.

## Accepted when
- Each diagram is drawn without an error by mermaid-cli, and the builder and the reviewer each looked at the
  picture.
- Every arrow has a row in its table, and the reviewer read the place each row names.
- Diagram 3 shows nothing as in force that is only proposed, and nothing as proposed that is built.
- No path of diagram 4 ends in "change the test" or "skip the check" without the second party the gate asks for.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided
2026-12-30: complete. merged at 70b294e3; the reviewer accepted 8bd298ab (fifth look) and QA found the merge ready; one should-fix point and three notes go to DOC-018


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-g.md.
- 2026-12-30, orchestrator: proposed to approved. a document the owner's brief of Dec 30 asks for (phase 8); documents are built without asking (CLAUDE.md, Who decides); no decision about the game or about paid work
- 2026-12-30, the orchestrator: depends_on set to 'TLS-113, TLS-115' (it was '-').
- 2026-12-30, orchestrator: depends_on set to 'TLS-113' (it was 'TLS-113, TLS-115').
- 2026-12-30, orchestrator: depends_on no longer names TLS-115: that ticket is blocked on the owner's answer, and picture 3 does not need it built. It draws what is in force today (the settings let the play line run without a question) and labels the replacement as proposed and waiting for the owner, which is what the owner's brief asks of that picture (current implementation against proposed remediation).
- 2026-12-30, the orchestrator: assignee set to 'doc-keeper-26' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, doc-keeper-26: DONE, 22ead136: four pages in docs/ops/diagrams/, all drawn and looked at; docs_check 77 documents, 0 missing paths, 0 stale commands; open: the reviewer looks at the pictures and reads each table row's place.
- 2026-12-30, code-reviewer: DOC-017 reviewed at 22ead136: fix. Two must-fix (picture 4 asks the owner after the fix is built; picture 1 says a committed pass is never run again, but a build is), two should-fix (picture 3's coverage check is not on dev; phone width of pictures 2 to 4); docs_check 0/0, four diagrams drawn and looked at.
- 2026-12-30, doc-keeper-27: put right the review's findings in the four pictures (8a12bf05): picture 4 asks the owner before an owner's fix is built, picture 1 says a committed build can be run again, picture 3 says dev's scripts do not check what the approval covers; picture 2 is narrower; pictures 3 and 4 still need zoom on a phone (narrowing them means more than one diagram a page).
- 2026-12-30, code-reviewer: DOC-017 confirm review of 8a12bf05: fix. The earlier must-fix and should-fix findings hold as fixed (phone width only partly); picture 3 still says the settings rule waits for the owner, who answered at 07:22 UTC (O21: both play rules go, none added).
- 2026-12-30, orchestrator: The four lines above are the writers' and the reviewer's own (two looks; the second: fix, one must-fix that arose while the page was being written, because the owner answered meanwhile). Not merged. Picture 3 is brought up to date in one more commit when TLS-115 is merged (the settings then hold no rule: in force, not proposed), with wording that stays true once the branch is on dev (the reviewer's note), and the reviewer reads that commit and looks at the picture again. The width of pictures 2 to 4 on an upright phone stays as it is: the ticket asks for one diagram a page, and the reader is an engineer at a desk; it is named in the audit's report.
- 2026-12-30, doc-keeper-29: DOC-017 65959dbd: picture 3 redrawn, proposals labelled by ticket; pictures 1, 2, 4 fixed per notes; all four rendered and looked at; docs_check 0/0.
- 2026-12-30, code-reviewer: Review of 65959dbd (DOC-017): fix; picture 3 has dev wording that goes false at landing, a wrong "only one" hexagon sentence and TLS-137 on the wrong box; picture 4 sends an uncovered or expired approval away from the owner.
- 2026-12-30, doc-keeper-29: DOC-017 c075884f: picture 3 states what this checkout holds, dev's state is dated once, hexagons split per ticket, TLS-137 moved to the queue check; picture 4 sends an expired or uncovered yes to the owner; docs_check 0/0.
- 2026-12-30, code-reviewer: Review of c075884f (DOC-017): fix; the four findings are answered, but picture 3 now says "the branch" where the scripts and TLS-137 mean `dev`.
- 2026-12-30, doc-keeper-29: DOC-017 8bd298ab: picture 3 names dev where job_auth.py fixes it (BRANCH, line 55): hexagon, authorized-jobs row and queue row; pictures 1, 2, 4 checked, no change; docs_check 0/0.
- 2026-12-30, code-reviewer: Review of 8bd298ab (DOC-017): accept; picture 3 names `dev` where the scripts fix it, and earlier findings are answered; phone width of pictures 2 to 4 stays a note.
- 2026-12-30, orchestrator: The six lines above are the writer's and the reviewer's own (five looks in all; the fifth: accept, for the whole of the four pages at 8bd298ab). Between the second look and the third the orchestrator moved the branch onto the audit's tip c138c026: 8a12bf05 became 015f6df9, and `git diff 8a12bf05 015f6df9` over the four pages prints nothing. Merged at 70b294e3: each of the four files is byte for byte the one of 8bd298ab (`cmp`); docs_check 83 documents, 0 missing paths, 0 stale commands; the four pictures were drawn once more from the merged pages and each drew. The reviewer's remark outside this ticket, that guide 14 still says the settings let the play line run unasked, was looked up: line 18 says so of the time 'until Dec 30', in the past, as TLS-115's builder wrote it; nothing to change. Kept as a note for DOC-018: pictures 2 to 4 need zoom on a phone. Next: QA reads the merged pages and looks at the pictures.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of 70b294e3 (DOC-017): ready; four pictures drawn and read, arrows match, proposals unbuilt; should-fix: picture 3 does not say the play line and pool jobs read `dev`'s spending approval.
- 2026-12-30, orchestrator: The line above is QA's own (a checkout of its own at 639b8131; it drew and looked at all four pictures and checked all 29 arrows of picture 3). No must-fix. Not built here, for DOC-018: picture 3 (lines 7, 18, 115, 124) draws the approval node as this checkout holds it, while job_auth.py (`spending_on_dev`) and run_job.py --slot (`on_dev`) read `dev`'s: the arrows and rows should say which file is read from where; its text at line 78, 'Every agent also has a shell', is not true of players and the interviewer (agents/teams/README.md); picture 2's case 4 leaves out the line `living` writes to failures.jsonl, and says `status` and `busy` only read although both can create the locks folder.
- 2026-12-30, orchestrator: review to complete. merged at 70b294e3; the reviewer accepted 8bd298ab (fifth look) and QA found the merge ready; one should-fix point and three notes go to DOC-018
