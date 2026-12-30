---
id: DOC-030
team: docs
owner_team: documentation
title: The check machine's brief and the landing's steps, after the first run on real machines
status: implementing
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
reviewer: -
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


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-aa.md.
- 2026-12-30, orchestrator: proposed to approved. a correction of two documents after the first run on real machines (the second landing of Dec 30); the tests of the scripts are unchanged; approved under CLAUDE.md (documents are built without asking) and reported to the owner in the questions page, point 26
- 2026-12-30, the orchestrator: assignee set to 'doc-keeper-84' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
