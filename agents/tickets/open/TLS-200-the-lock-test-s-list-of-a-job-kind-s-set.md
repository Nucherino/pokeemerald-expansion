---
id: TLS-200
team: tools
owner_team: engineering
title: The lock test's list of a job kind's settings knows `reads`
status: implementing
resume: -
priority: high
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: found by the push gate's own run for the third landing
evidence: the gate's run of the check `orchestrator-tests` at the third landing's candidate `6cb9ff45` (Dec 30, 14:42 to 14:48 UTC, in a checkout of its own): "Ran 595 tests in 319.533s", "FAILED (failures=1)"; `test_locks.py`, `test_what_the_owner_set_and_what_must_agree`: "AssertionError: Lists differ", "First differing element 8: 'reads' 'retries'". The orchestrator ran that one test alone in the main checkout: it fails the same way in 0.004 s, so it is no fault of load. The setting came with TLS-186's merge `7ed9a17e`
depends_on: -
paths: agents/orchestrator/tests/test_locks.py
assignee: coder-122
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_locks; cd agents/orchestrator/tests && python3 -m unittest test_run_job test_scheduler test_check_config
tokens: 0
---

## What
TLS-186 gave the kind of job `script-check` a new setting in `agents/config/resources.yaml`, `reads: everything`.
A test of the locks, `test_what_the_owner_set_and_what_must_agree`, holds the names of every kind's settings
in one list, and that file was not among TLS-186's paths. Its builder, its reviewer and QA each ran the test
files of the change, and none ran the whole folder on the merged state (the agents were told not to, for the
machine's load). So the check `orchestrator-tests` has failed since that merge, and the gate's own run for the
third landing was the first to say so. The setting is wanted and stays; the test's list is what is out of date,
as it was for `commit` until TLS-137 added that name to it.

## Expected outcome
The test knows the setting the way it knows the others: a kind may have `reads` or not, the one word defined
for it is `everything`, and the kinds that have it are named in the test. A kind with a setting the test does
not know, another word under `reads`, or `reads` on a kind the test does not name still fails it. Nothing
else of the test, and no other file, changes.

## Proposed change
- `agents/orchestrator/tests/test_locks.py`, the one test: `reads` is left out of the compared names as
  `detached` is; where a kind has it, the value is `everything` (the only word `run_job.py` defines); the list
  of kinds that have it is `script-check` alone.
- No change of `agents/config/resources.yaml`, of `run_job.py` or of another test.

## Accepted when
- The test fails at `6cb9ff45` as recorded and passes after the change; the builder shows that it still
  fails for each of: a made-up extra setting on a kind, another word under `reads`, `reads` on a second kind.
- A reviewer that did not build it confirms that no other expectation of the file changed.
- On the merged state the whole folder passes (`python3 -m unittest discover -s agents/orchestrator/tests`);
  a test that fails only under load is named and shown to pass alone.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ad.md.
- 2026-12-30, orchestrator: proposed to approved. a red check is put right before anything else (CLAUDE.md, rule 1; the owner's O14): the gate's own run for the third landing failed on this test. A correction of one test whose list a reviewed and accepted change (TLS-186) made out of date; it changes no rule of a push, no setting and no script; built by a coder, read by a reviewer, checked by QA on the merged state, and named for the second party of the guard `test-folders`
- 2026-12-30, orchestrator: assignee set to 'coder-122' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
