---
id: DOC-030
team: docs
owner_team: documentation
title: The check machine's brief and the landing's steps, after the first run on real machines
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: found by the reviewers of TLS-183, TLS-175 and TLS-182, and by the second landing
evidence: the second landing of Dec 30 (`agents/results/audit-dec30/ledger.md`, the log from 11:37 to 12:57; `agents/results/rounds/landing-dec30-2/`; the commits of the five branches `claude/check-slot-1` to `claude/check-slot-5`): each of five check machines ended its job and published its record; each one's report by message (step 8 of `agents/orchestrator/CHECKER.md`) waited in the machine's own session for a permission that only the owner can give, and the orchestrator read the branches instead; `agents/results/audit-dec30/owner-questions.md`, changed on the candidate's branch after the cut, was named as changed by `tests/evidence_check.py` once `dev` held it; after the push every worktree behind `dev` showed that check red until it took `dev` in
depends_on: -
paths: agents/orchestrator/CHECKER.md, docs/WORKFLOWS.md
assignee: doc-keeper-84
reviewer: code-reviewer
tests: python3 tests/docs_check.py; python3 agents/orchestrator/reference.py --check; python3 -m unittest agents/orchestrator/tests/test_gate_parts.py
tokens: 0
---

## What
The check machine's brief and the landing's steps were written before any machine had followed them. The first
run showed four things they do not say:
1. A machine's report by message does not arrive: sending it waits in the machine's own session for a
   permission, and the session then shows as waiting for a person. The record on the machine's branch is the
   report. A machine that is kept for a second job has that question open.
2. The brief still says that it has not been followed on a real machine.
3. A file under `agents/results/` that the candidate holds must not be changed on the candidate's branch
   between the cut and the push, unless the evidence check's own list allows it: once `dev` holds the file,
   the check names it as changed.
4. After a landing, the evidence check is red in every worktree that is behind `dev`, until it takes `dev` in.
   The script's opening text says so; the landing's steps do not.

## Expected outcome
A person or an agent who follows the two documents lands a change with check machines without learning these
four things again.

## Proposed change
- `CHECKER.md`: the machine sends no message. After publishing (or when it stops early, after writing what it
  would have reported as its last words in its own session) it ends its turn. The steps are numbered again
  where needed, and every "go to step 8" says where to go.
- `docs/WORKFLOWS.md`, the landing's steps: the orchestrator learns that a part has ended from the machine's
  branch (the command that lists the branches, and what a branch must hold), and from the session's state when
  a part may be lost; what was run on Dec 30 (five machines, one job each) and what has not been tried (a kept
  session's second job); the rule of point 3 with the line the check prints; point 4 in one sentence.
- The sentence of `CHECKER.md` that says the brief has not been followed says what was followed on Dec 30 and
  names the round's folder. `agents/orchestrator/WORKER.md` is not changed: that brief has still not been
  followed on a real machine.

## Accepted when
- Read with only `CHECKER.md`, a machine never calls a tool that sends a message, and every step that sent it
  to the report says what to do instead.
- Every command the changed sentences name is in the repository and runs as written (`--help`, or a made-up
  repository for the listing of branches).
- `python3 tests/docs_check.py` finds 0 missing paths and 0 stale commands, and
  `python3 -m unittest agents/orchestrator/tests/test_gate_parts.py` passes unchanged.

## Decided
2026-12-30: complete. QA: ready at ec07588b, no must-fix; the merge reviewer accepted at the same commit


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-aa.md.
- 2026-12-30, orchestrator: proposed to approved. a correction of two documents after the first run on real machines (the second landing of Dec 30); the tests of the scripts are unchanged; approved under CLAUDE.md (documents are built without asking) and reported to the owner in the questions page, point 26
- 2026-12-30, the orchestrator: assignee set to 'doc-keeper-84' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
- 2026-12-30, doc-keeper-84: doc-keeper-84, part 1: CHECKER.md sends no message (step 8 is the machine's last words) and says what was followed on Dec 30 and what was not (74fcf28e, 302ef129); docs, config, reference and gate-parts checks pass.
- 2026-12-30, doc-keeper-85: doc-keeper-85, part 2: DOC-030 points 3-6 written in docs/WORKFLOWS.md (d10c764b..95112bfd): branch not message, Dec 30 run and untried, stored files after step 1, red evidence check behind dev. All checks pass. 'No pool machine has run a job yet' is still untrue.
- 2026-12-30, code-reviewer: verdict fix for commit 95112bfdc043a05732315dac69ffd292ec9a8e22: Review of DOC-030 at 95112bfd: fix. CHECKER.md and the Dec 30 facts hold, checks pass. WORKFLOWS.md: name the files ALLOWED lets differ (the table row's "documents of the audit" would allow owner-questions.md); no test reads CHECKER.md, so do not call its changes tested.
- 2026-12-30, doc-keeper-114: Fix pass of DOC-030: the landing's steps name the files that may differ after the cut, and say made-up repositories test the scripts and the orchestrator's side, not the brief's changed sentences (5ceff73c, 50bc03eb).
- 2026-12-30, code-reviewer: verdict accept for commit 50bc03eb9c6b3cdaddc68e06999dade59d953f17: Second look at DOC-030 at 50bc03eb: accept. Both findings are put right: the named files match ALLOWED (tried in a made-up repository), and the tests claimed are only for scripts and the orchestrator's side. The notes' checks pass.
- 2026-12-30, orchestrator: The five lines above are the agents' own: two writers, one after another on one branch (part 2's line has its writer's name put before it by the orchestrator: the writer gave none), the reviewer, a third writer that put the two should-fix findings right, and the second look (5 agents, 464,737 tokens). Accepted at 50bc03eb. Merged onto the audit's branch as ONE commit (b86a0cb4): both files are the same as at the commit the second look read (compared). On the merged state: the documents check clean, reference 0 differ, the settings check's four lines 0 faults, the evidence check 0 changed or missing, `test_gate_parts`: 'Ran 15 tests', OK. No guard is named by the gate's list for this change. Notes kept for other work: (1) 'No pool machine has run a job yet' in the commands document, 'Jobs and locks', is untrue since the five jobs of Dec 30; and 'The first run on real machines is one machine, then the others' reads as ahead of us: both go to the last documents pass (DOC-018's Log); (2) the pool machine's brief (agents/orchestrator/WORKER.md, step 6) still tells a machine to report by a message: a ticket of its own, before the one simulator job's run on a cloud machine; (3) the brief's list of what was not tried leaves out publishing a failed part's record (the commands document names it); (4) the sentence that names the five files of the audit that may differ goes when those lines leave the evidence check at the audit's end; (5) the documents check takes a folder's path with a placeholder for missing where the same path with a file name passes (a note for TLS-195's line, which changes that check's tests).
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, the orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit ec07588b2312fe181e1c6c413d3648307c3638d1: QA of DOC-030 at b86a0cb4: ready; every path of CHECKER.md ends in step 8 and 9, no message; landing sentences and both git commands hold; test_gate_parts 15 OK. Follow-up: calibration/MACHINE.md and HANDOFF still ask for messages.
- 2026-12-30, orchestrator: The line above is QA's own (the QA seat, as in DOC-031's Log of the same minute): ready, no must-fix. Two should-fix points, both older texts outside this ticket's paths: `agents/sim/calibration/MACHINE.md`, step 4, still asks a machine for a message (the file lies in the calibration folder, which is frozen in this audit: it goes to the owner's page and into no ticket's paths), and one sentence of docs/HANDOFF.md's standing recipe said check machines report by message (the orchestrator's own file: put right in its next commit). One note: CHECKER.md says a test plays the brief's commands, and the test plays four of them (to DOC-034, whose paths gain that file). NOT closed yet: the merges of TLS-185 and DOC-033 changed docs/WORKFLOWS.md after this ticket's reviewer's verdict, so a reviewer that wrote none of the batch reads it at `ec07588b` first (the orchestrator had not asked the batch's merge reviewer for this ticket: its slip, found when the tool refused TLS-204).
- 2026-12-30, code-reviewer: verdict accept for commit ec07588b2312fe181e1c6c413d3648307c3638d1: Merge review of DOC-030 at ec07588b: accept. TLS-185 and DOC-033 changed other sentences only; CHECKER.md unchanged since b86a0cb4; tried sentences match the scripts and agree with DOC-033's new text; 15 gate-parts tests OK, checks clean.
- 2026-12-30, orchestrator: The line above is a reviewer's own (the code-reviewer seat, as in TLS-204's Log of the same minute): the merge review at the batch's tip; the later merges changed other sentences of docs/WORKFLOWS.md only, and it tried this ticket's sentences in a made-up repository. With QA's `ready` at the same commit: closed.
- 2026-12-30, the orchestrator: review to complete. QA: ready at ec07588b, no must-fix; the merge reviewer accepted at the same commit
