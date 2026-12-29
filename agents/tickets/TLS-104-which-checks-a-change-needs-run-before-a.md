---
id: TLS-104
team: tools
title: Which checks a change needs, run before a push, with a record per check
status: open
needs_owner: no
size: hard
seen: 1
found_by: the owner
evidence: the owner's instructions after the phase 1 report (Dec 29); agents/results/architecture-audit.md, sections 11, 13, 15
tokens: 0
---

## What
The audit's step 4.1: the table of checks by path is prose; nothing runs the checks before a push; a result is a sentence in the handoff.

## Proposed change
`agents/config/test-routing.yaml`: paths to checks in three tiers; a path with no rule gets the whole set. `agents/orchestrator/pre_push.py`: lists and runs the checks a change needs, judges a check by what it printed as well as its exit code, and writes one record per check under `agents/results/checks/COMMIT/`. A missing record is never a pass; a skip needs a second party's recorded reason. `.githooks/pre-push`: calls it for pushes to `dev` and `master` and refuses one that is not a fast-forward. The documents say that this is a local hook, not GitHub's protection.

## Accepted when
- For twelve made-up changes it names the checks the table names; an unknown path gets the whole set; a failed check stops the push; a check that exits 0 and prints a fault is a failure; a missing record is not a pass (tests).
- The hook refuses a push to `dev` that is not a fast-forward (tried on a made-up repository).

## Paths
`agents/config/test-routing.yaml`, `agents/orchestrator/pre_push.py`, `agents/orchestrator/tests/`, `.githooks/`, `agents/results/checks/`, `tests/evidence_check.py` (the new folder may grow), `docs/WORKFLOWS.md`, `tests/README.md`

## Log
