---
id: TLS-190
team: tools
owner_team: engineering
title: The queue gives no START to a job whose kind is held to `dev` and whose commit `dev` does not hold
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: found by QA of TLS-137 and of DOC-027
evidence: QA of TLS-137, Dec 30, at `3ea38f80`, in made-up repositories: with the `commit:` settings on `dev` and a job commit that carries the `run_job.py` from before TLS-137, a `targeted-play` job at a commit that no remote branch held ended "done" on a slot; by reading `agents/orchestrator/scheduler.py`, neither `add` nor `plan` looks at whether `dev` holds a job's commit, so such a job gets a START and a session is paid for before the machine refuses
depends_on: -
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/lost-slot.json
assignee: coder-102
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_scheduler.py; python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
Since TLS-137 a pool slot runs a job only on a commit that `dev` holds, unless the job's kind says `commit: any`.
The rule lives in `run_job.py`, and a pool machine runs the `run_job.py` of the job's own commit (the script
holds the checkout's sources to that commit). So the rule is applied by the very commit it is meant to judge: a
commit cut before the rule carries a script without it, and a slot would run a players job or a simulator job at
such a commit. The queue itself, which only the orchestrator writes and which always runs from the `dev`
checkout, does not look: it gives the job a slot, a session is started and paid for, and only then does the
machine refuse (a new commit) or run the job (an old one).

## Expected outcome
A job of a kind that says `commit: on dev` (or says nothing) whose commit `dev` does not hold never gets a slot:
the queue says why, in one line, before any session is started. The machine's own refusal stays as the second
line of defence.

## Proposed change
- `plan` holds such a job, as it holds a job without the owner's yes, with a line that names the commit and the
  kind; `add` refuses it or takes it as held (the builder says which, and why).
- "`dev` holds it" is asked of this repository only, without a network: the commit is an ancestor of `dev` as
  the checkout that runs the queue has it. A commit the repository does not have is not held.
- `replay`, which plays a made-up queue with no repository, keeps working: say what it does for such a job.
- A job of a kind that says `commit: any` is planned as today, whatever its commit.
- Nothing that is held or refused today is planned afterwards.

## Accepted when
- New tests with made-up repositories and queues, failing without the change: a `sim-share` job at a commit off
  `dev` gets no START and the line names why; the same job at a commit on `dev` is planned as before; a
  `gate-part` job at a merge commit off `dev` is planned as before; a kind that names no `commit` is held like
  `on dev`.
- The existing tests pass unchanged, and the replay of `lost-slot.json` prints what it prints today.
- The orchestrator's five live jobs are not touched: every run is on a made-up queue.
- `docs/WORKFLOWS.md`, "Jobs and locks", says where the rule is applied (the queue first, the machine second)
  and names the limit that is left, if one is (the writer's, at the merge).

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-y.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix filed after the owner's answer O27 and of the kind it names: it adds a refusal to the queue and loosens none (nothing that is held or refused today may be planned afterwards); found by QA of TLS-137 with a run in made-up repositories; approved under CLAUDE.md (tool fixes are built without asking) and reported to the owner in the questions page, point 26, as outside the set that was put before them; its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json); it waits for the other tickets of scheduler.py, one after the other
- 2026-12-30, orchestrator: assignee set to 'coder-102' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
