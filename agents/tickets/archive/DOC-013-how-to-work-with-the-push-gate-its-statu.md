---
id: DOC-013
team: docs
owner_team: documentation
title: How to work with the push gate: its status, running it, a refusal, a changed check script
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: two sets of documents for two readers
evidence: agents/results/audit-dec30/plan.md, section 7; docs/WORKFLOWS.md, "Which checks for which change", is the gate's reference and has no recipe for a refusal
depends_on: -
paths: docs/ops/how-to/01-check-branch-and-gate-status.md, docs/ops/how-to/10-run-the-push-gate.md, docs/ops/how-to/12-triage-a-failed-push-gate.md, docs/ops/how-to/16-investigate-a-check-script-change.md
assignee: doc-keeper-5
reviewer: code-reviewer
tests: python3 tests/docs_check.py
tokens: 0
---

## What
The push gate is described in one long section of `docs/WORKFLOWS.md`. What to do when it refuses, and how to
look into a change to a check's own script, is spread over that section, the routing table and the gate's source.

## Expected outcome
Four guides for an engineer new to the repository: read the state of a branch and its records, run the checks a
change needs, find out why the gate refused, and look into a changed check script without ever making a check
pass by changing it.

## Proposed change
Four new guides in `docs/ops/how-to/`: `01-check-branch-and-gate-status.md`, `10-run-the-push-gate.md`,
`12-triage-a-failed-push-gate.md`, `16-investigate-a-check-script-change.md`, each with the eight headings
(Preconditions; Command or action; Expected result; Evidence to inspect; If it fails; Blast radius; Rollback;
Escalation). Guide 10 says which checks cost minutes and which play the ROM, that the ROM is never rebuilt while
a simulation, a story check or a player runs, and how a check may be run in parts. Guide 12 goes through the
gate's refusal lines one by one. Guide 16 says what the guards are, who a second party is, and that a test or a
check is never changed only to turn it green.

## Accepted when
- Every command, option and refusal line quoted exists in `agents/orchestrator/pre_push.py` or
  `agents/config/test-routing.yaml`; a command that writes a record or an approval was tried only in a scratch
  repository, and the guide's evidence names the test in `agents/orchestrator/tests/test_pre_push.py` that shows it.
- No guide presents `--skip`, `--approve`, `git push --no-verify` or a hand-written record as a way to get past
  the gate; each says who may give a second party's word.
- The eight headings are in every guide; no rollback command is made up.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided
2026-12-30: complete. written, reviewed by an agent that wrote none of it, fixed after QA's first look, and found ready by QA on the merged state (b86dc1b3)


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-g.md.
- 2026-12-30, orchestrator: proposed to approved. a document the owner's brief of Dec 30 asks for (phase 8); documents are built without asking (CLAUDE.md, Who decides); no decision about the game or about paid work
- 2026-12-30, orchestrator: Decision: a page that another ticket writes is named in plain words, without a link or a code span (the documents' check fails a link whose target is not in this checkout), and listed in the builder's report; DOC-018 turns those into links.
- 2026-12-30, the orchestrator: assignee set to 'doc-keeper-5' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: doc-keeper-5 (0ed2a22c): guides 01, 10, 12 and 16 in docs/ops/how-to/. doc-keeper-11 (6a916b8c): the review's four findings. doc-keeper-13 (b0fe63f2): a failed check's record is copied out before a second run; 'no build now' comes from locks.py; a record dev holds is not run over.
- 2026-12-30, code-reviewer: Review: FIX asked at 0ed2a22c (four findings) and at 6a916b8c (one should-fix, one note); ACCEPT at b0fe63f2: the three points are fixed and true; every test name the guides quote exists in test_pre_push.py; no rollback is made up; one note (guide 10 does not say what to do when dev holds build.json, a ROM check is missing and this machine has no matching ROM: TLS-147). The newer evidence check was read, not run; no writing command was run.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: merged as 66f7aa8a; in the main checkout the documents' check reads 61 documents with 0 missing paths and 0 stale commands. DOC-018 runs every shown output once more on the merged state.
- 2026-12-30, qa-release: QA of the merged guides, read at fa64aab4 in a checkout of its own: NOT READY. Must-fix: guide 16 gives a false cause for 'its word is for other paths' (it comes from a word given against another start than the push has; a guarded file changed by a later commit gives 'holds no second party's word' instead), presents giving a word again as routine although that writes over a stored record when dev holds it (TLS-147), and shows the evidence check's old output; guide 10 says a push is refused after a record was written over (it is not: only a run of every check in between refuses). Should-fix: guide 10 (the ROM case that cannot be done yet, the look at git status in step 4, locks.py busy exits 0 when it could not read the locks). What held: every name, option, test and refusal line quoted exists (72 names in the four guides), eight parts in order, no made-up rollback, links resolve, 21 read-only commands run.
- 2026-12-30, orchestrator: review to implementing. QA found two false statements and one unsafe routine step in guides 16 and 10; one fix round
- 2026-12-30, orchestrator: doc-keeper-13 (f6473706): QA's points on guides 10 and 16 put right: the true cause of 'its word is for other paths' (a word given against another start than the push has), never write over a word or a record dev holds (with the look that shows it; report it, TLS-147), today's two-line output of the evidence check and today's counts, the paragraph on a stored record now follows the commands document, both cases that cannot be done yet named, locks.py busy exits 0 also when it could not read the locks. Guides 01 and 12 needed no change.
- 2026-12-30, code-reviewer: review of f6473706: FIX, two small edits; QA's eight points are fixed and true (unapproved() and its tests read; the git ls-tree look tried; both exit-0 lines of locks.py found; no contradiction with the commands document). To fix: guide 10's row and sentence '--only build, then the check' without the condition that dev does not hold build.json; a line of 157 characters in guide 16.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: merged as 886ce777. At the merge the orchestrator applied the reviewer's two edits with the reviewer's words (guide 10, the row and the sentence: not when dev holds build.json, report it; guide 16, the long line broken). QA reads the merged guides again.
- 2026-12-30, qa-release: QA of the merged guides, read at b86dc1b3 in a checkout of its own (second look): READY. All four must-fix points are fixed and the new sentences match pre_push.py, locks.py, the commands document and the ledger; no step gives a second party's word without saying who may; writing over a stored record is warned against in guides 10 and 16; every read-only command of guides 10 and 16 run again and as shown. Four wording points of guide 10 go to DOC-018.
- 2026-12-30, orchestrator: review to complete. written, reviewed by an agent that wrote none of it, fixed after QA's first look, and found ready by QA on the merged state (b86dc1b3)
