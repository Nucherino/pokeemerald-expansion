---
id: TLS-252
team: tools
owner_team: engineering
title: The gate asks the settings check when a file appears beside a script the build runs
status: proposed
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: the last follow-ups, from the reviews of TLS-218, TLS-219 and TLS-230, the writers and reviewers of DOC-018, and the audit's own way of working
evidence: the build and the review of TLS-230 (Dec 31; its Log): since TLS-230 `agents/orchestrator/check_config.py` faults a file with the name of a module of Python's standard library in six folders of `app/` where the build runs a script, but the gate's table does not ask the check `config` for such a path (the reviewer: `needs('app/json.py')` has no `config`; `needs('app/tools/misc/Makefile')` is build, docs, evidence, smoke, story, tickets, unit-tests), so a push that adds such a file is not asked for the check that would name it; a build script started from a new folder through a tool's make file is caught by the list test only at its next run
depends_on: TLS-230
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md, docs/WORKFLOWS.md
assignee: -
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing test_check_config test_reference; python3 agents/orchestrator/reference.py --check; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
TLS-230 taught the settings check to fault a file that would shadow a standard module beside a script of the
build. The gate decides from a change's paths which checks a push needs, and for those folders it does not
ask for the settings check. So the fault exists, but a push that brings it is not asked to run it.

## Expected outcome
A push that adds or changes a Python file in one of the build's script folders, or a tool's make file, is
asked for the settings check (and the orchestrator's tests where the list test lives).

## Proposed change
`agents/config/test-routing.yaml`: the check `config` (and `orchestrator-tests` for the make files) also
names those paths; a test in `test_routing.py` holds them against the folders `check_config.py` lists; the
generated page follows; one row of the commands document's table "Which checks for which change".

## Accepted when
- `needs('app/json.py')` and `needs('app/tools/misc/Makefile')` hold `config`; no path loses a check (old
  against new over all tracked paths).
- The new test fails on the table before and passes after.
- A second party's word is recorded for the guard `gate` at the push.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bd.md.
- 2026-12-31, orchestrator: Passed on from TLS-230's documents (its reviewer's note at dd6012a7): docs/WORKFLOWS.md, 'Which checks for which change', the row that begins 'anything but a document in `app/dev_scripts/`' gives the reason the settings check is asked as 'the names of the tracked Python files outside `app/`'; since TLS-230 the check also reads the names directly in the six folders of `BUILD_FOLDERS`. This ticket changes that row: say it there.
