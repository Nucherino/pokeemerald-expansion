---
id: DOC-015
team: docs
owner_team: documentation
title: How to check evidence and limits: a round's manifest, work that needs the owner, a frozen surface
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: two sets of documents for two readers
evidence: agents/results/audit-dec30/plan.md, section 7; docs/WORKFLOWS.md, "A round's evidence"; CLAUDE.md, "Who decides"
depends_on: -
paths: docs/ops/how-to/13-verify-a-rounds-evidence.md, docs/ops/how-to/14-escalate-owner-gated-work.md, docs/ops/how-to/15-verify-a-frozen-surface.md
assignee: doc-keeper-6
reviewer: code-reviewer
tests: python3 tests/docs_check.py
tokens: 0
---

## What
Three things an engineer must get right on the first day have no recipe: checking that a round's stored evidence
is whole, bringing work to the owner that only the owner may decide, and showing that a surface nobody may change
was not changed.

## Expected outcome
The start page of the engineer's set and three guides that keep a newcomer from taking an empty list, a ready
ticket or a successful dry run for a yes.

## Proposed change
- `docs/ops/README.md`: who the set is for, the sixteen guides and the reference in one list, and first of all
  what is never run without the owner's dated yes.
- `docs/ops/how-to/13-verify-a-rounds-evidence.md` (`aggregate.py ROUND --check`, `tests/evidence_check.py`),
  `14-escalate-owner-gated-work.md` (what needs the owner by `CLAUDE.md`, `needs_owner` and `ticket.py yes`, the
  spending approval, how to ask: plain words, what it changes, one decision a question),
  `15-verify-a-frozen-surface.md` (the game's source, the ROM, the simulator's files, calibration data, saved
  games, stored results, `.claude/settings.json`: the command that shows each is unchanged).
Each guide has the eight headings (Preconditions; Command or action; Expected result; Evidence to inspect; If it
fails; Blast radius; Rollback; Escalation).

## Accepted when
- Every command exists and was run by the builder (all of them only read); each output quoted is what it printed.
- Guide 14 says that none of these is a yes: an earlier recommendation, an empty or permissive setting, a ticket
  marked ready, a successful dry run, an agent's suggestion, an earlier conversation, an allowance that is there.
- Guide 15 names no way of changing a frozen file, and says that a change through a generator, a fixture or a
  build step counts as a change of the file.
- The eight headings are in every guide; no rollback command is made up.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided
2026-12-30: complete. written, reviewed by an agent that wrote none of it, fixed after QA's first look, and found ready by QA on the merged state (b86dc1b3)


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-g.md.
- 2026-12-30, orchestrator: proposed to approved. a document the owner's brief of Dec 30 asks for (phase 8); documents are built without asking (CLAUDE.md, Who decides); no decision about the game or about paid work
- 2026-12-30, the orchestrator: paths set to 'docs/ops/how-to/13-verify-a-rounds-evidence.md, docs/ops/how-to/14-escalate-owner-gated-work.md, docs/ops/how-to/15-verify-a-frozen-surface.md' (it was 'docs/ops/README.md, docs/ops/how-to/13-verify-a-rounds-evidence.md, docs/ops/how-to/14-escalate-owner-gated-work.md, docs/ops/how-to/15-verify-a-frozen-surface.md').
- 2026-12-30, orchestrator: Decision: the set's start page is written by DOC-018, after every page of the set is merged, because a link to a page that another ticket writes cannot be checked in this ticket's checkout. This ticket writes the three guides only (its paths say so now). A guide of another ticket is named by its number and title in plain words, without a link or a code span, and listed in the builder's report.
- 2026-12-30, the orchestrator: assignee set to 'doc-keeper-6' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: doc-keeper-6 (3e60383a): guides 13, 14 and 15 in docs/ops/how-to/. doc-keeper-12 (b19d713f): guide 13 also shows moved files and files turned into links.
- 2026-12-30, code-reviewer: Review: FIX asked at 3e60383a (1 must-fix), then ACCEPT at b19d713f: 28 commands run again with no difference, 55 statements read against their source; guide 14 lists all seven things that are not a yes; no way of changing a frozen file is given.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: merged as ac594dd1; in the main checkout the documents' check reads 52 documents with 0 missing paths and 0 stale commands. Not yet done, and DOC-018's: the reviewer's notes, and every shown output run again on the merged state (scripts changed after these pages' base: TLS-113, TLS-121, TLS-125).
- 2026-12-30, qa-release: QA of the merged guides, read at fa64aab4 in a checkout of its own: NOT READY. Must-fix: guides 13 and 15 describe the evidence check as it was before it compared with origin/dev as well (what it watches, its two output lines, counts that move with each fetch, origin/dev as a precondition); guide 14 lacks the ledger's first list (what stays closed without an explicit, dated approval), so a newcomer who reads only CLAUDE.md's 'tool fixes' could change the settings file or the play line's rule unasked. Should-fix: exit 3 has two messages now; the gate asks for the evidence check's record and does not run it on a push; three GAP lines are cut, not four. What held: all seven 'not a yes' items with true examples, every frozen surface of the ledger with matching hashes, no step changes a frozen file, no made-up rollback, 25 read-only commands run.
- 2026-12-30, orchestrator: review to implementing. QA found statements about the evidence check that the merged TLS-125 made false, and a missing list in guide 14; one fix round
- 2026-12-30, orchestrator: doc-keeper-12 (e0fb2eee): QA's seven points on guides 13 to 15 put right: what the evidence check watches (the audit's commit and origin/dev as last fetched, and PINNED), its two-line output and counts that move with each fetch, origin/dev as a precondition, both exit-3 messages, the push gate reads the check's record and runs no check, three GAP lines; guide 14 shows the ledger's list of what stays closed word for word and says it is stricter than 'tool fixes' and wins. One correction of QA: a missing origin/dev is not exit 3 (the check says it compared with the audit's commit only and can end with 0).
- 2026-12-30, code-reviewer: review of e0fb2eee: ACCEPT. All seven points fixed and checked against the scripts and the ledger; in a scratch copy: origin/dev deleted gives 'compared with the audit's commit only' and exit 0, a ref holding garbage gives 'not run' and exit 3, a copy one commit behind reports missing files; guide 14's list is byte for byte what the ledger holds; guide 15 still has all seven frozen surfaces with matching fingerprints and no step changes a frozen file. One should-fix (the 'only reads' sentences are no longer true where 'If it fails' says to fetch and merge) and two notes.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: merged as 886ce777. At the merge the orchestrator applied the reviewer's should-fix and both notes with the reviewer's words (guides 13 and 15: the commands under 'Command or action' only read, the fetch and the merge under 'If it fails' write to the clone and the branch and have no rollback defined here; 'origin/dev' where a branch takes dev in; what a branch holds beyond the fetched origin/dev). QA reads the merged guides again.
- 2026-12-30, qa-release: QA of the merged guides, read at b86dc1b3 in a checkout of its own (second look): READY. All four must-fix points are fixed; the writer's correction holds (QA ran the evidence check with its refs swapped: no origin/dev gives 'compared with the audit's commit only' and exit 0; a ref that is not a commit and an absent audit commit give exit 3); guide 14 holds the ledger's list word for word, as the owner's and as stricter than 'tool fixes'; every read-only command of guides 13 to 15 run again and as shown. The scope sentence of guide 13, the rollback wording and the title numbers go to DOC-018.
- 2026-12-30, orchestrator: review to complete. written, reviewed by an agent that wrote none of it, fixed after QA's first look, and found ready by QA on the merged state (b86dc1b3)
