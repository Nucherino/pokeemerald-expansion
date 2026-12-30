---
id: TLS-201
team: tools
owner_team: engineering
title: The page of the queue shows each kind's `commit` and `reads`
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: found by the reviewer of TLS-200
evidence: the review of TLS-200 (`5bf9c50e`), a note: in `agents/orchestrator/reference.py`, `queue_and_locks`, the table "Kinds of job" has the columns Kind, Priority, Emulators, Cores, Groups, Time limit, Retries, Needs a model, Left running and May run, and none for a kind's `commit` (TLS-137) or `reads` (TLS-186); `agents/config/resources.yaml` gives every one of the fourteen kinds a `commit` (`any` for seven, `on dev` for seven) and the kind `script-check` `reads: everything`
depends_on: -
paths: agents/orchestrator/reference.py, agents/orchestrator/tests/test_reference.py, docs/ops/reference/queue-and-locks.md
assignee: coder-128
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_reference; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
The generated page `docs/ops/reference/queue-and-locks.md` lists every kind of job with its settings, read from
`agents/config/resources.yaml`. Two settings that decide whether a pool machine runs a job are not on it: `commit`
(`any`: a slot may run the kind on a commit that `dev` does not hold yet; `on dev`: the queue holds the job until
`dev` holds its commit) and `reads` (`everything`: the job runner compares every tracked file with the job's commit).
A reader of the page cannot tell which kinds a slot runs before a landing, and the page did not change when either
setting was added.

## Expected outcome
The table of kinds shows both settings for every kind, read from the settings file like the other columns, and the
text above or below the table says in one sentence each what the two words do, in the words the settings file's own
comments use. A kind without `reads` shows an empty cell. The page is written by its script, never by hand.

## Proposed change
- `agents/orchestrator/reference.py`, `queue_and_locks`: two more columns, "Commit" and "Reads", and one sentence
  for each; nothing else of the page changes.
- `agents/orchestrator/tests/test_reference.py`: a test that a made-up settings file with each word gives the
  matching cells, and that a kind without `reads` gives an empty one.
- `docs/ops/reference/queue-and-locks.md`: written by `python3 agents/orchestrator/reference.py`.

## Accepted when
- The page's table holds, for each of the fourteen kinds, the `commit` and `reads` that the settings file holds
  (compared by a few lines of python3, not by eye), and `reference.py --check` says 0 differ.
- The new test fails without the change; the other tests of test_reference.py pass unchanged.
- No other page of the six changes.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ae.md.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes): a generated page gains two columns that the settings file already holds; its paths name no frozen surface of the audit and no rule changes
- 2026-12-30, orchestrator: For the builder (coder-128, a worktree of its own): in `reference.py` only the function that writes the page of the queue changes; the page is written by the script, and it must be the only one of the six that differs; `agents/config/resources.yaml` is not changed; one or two tests are added and none changed.
- 2026-12-30, the orchestrator: assignee set to 'coder-128' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
