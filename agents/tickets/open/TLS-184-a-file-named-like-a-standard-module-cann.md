---
id: TLS-184
team: tools
owner_team: engineering
title: A file named like a standard module cannot stand beside the gate's scripts unnoticed
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews of TLS-165, TLS-141 and TLS-182
evidence: the review of TLS-141 (its Log, Dec 30, commit c8f0b1eb): with a made-up `agents/orchestrator/json.py` in a clone, `guarded()` asked for no guard and `pre_push.py` itself ended with "module 'json' has no attribute 'loads'"; the orchestrator listed the tracked Python files on the audit's branch and found none named like a module of the standard library outside `app/`
depends_on: TLS-174, TLS-175
paths: agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py
assignee: coder-154
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_check_config.py; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
A Python script run by its path finds the modules beside it before the standard library's. A new file
`agents/orchestrator/json.py` therefore takes the place of `json` for the push gate, the queue, the job runner
and the check of a job's approval, and no guard asks a second party to read it: the guards name files, and the
table's own comment says that a guard does not cover what a guarded script imports. The reviewer's file made the
gate end with an error, which refuses the push. A file written with more care could change what one of those
scripts reads and leave it running.

## Expected outcome
A tracked Python file whose name is that of a module of the standard library is a fault of the settings check,
wherever a script is run from, so it cannot reach `dev` unnoticed.

## Proposed change
- The settings check gains one rule: no tracked `.py` file outside `app/` is named like a module of the
  standard library (Python's own list, `sys.stdlib_module_names`), and no folder that holds scripts has a
  package of such a name. A fault is one line that names the file. The builder says what it does about `app/`
  (the game's build scripts run from there) and why.
- The rule's own script cannot be fooled by the file it looks for: the builder says how (the standard modules it
  needs are loaded before its own folder is put on the path, or the names are compared without importing
  anything from that folder), with a test in a made-up folder that holds such a file.
- TLS-174 makes a change to any scanned script ask for the settings check, so the rule runs at the push that
  adds such a file; this ticket waits for it.

## Accepted when
- Tests in made-up folders, failing without the change: `json.py` beside the scripts, a package folder
  `subprocess/`, and a file beside the rule's own script are each one fault that names the file; a file named
  like no standard module is none.
- On the repository the check ends with 0 faults, and no existing test changes.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-u.md.
- 2026-12-30, orchestrator: Not approved by the orchestrator: this ticket adds a rule to the settings check (a file's name alone becomes a fault), so it changes what every later push is asked. The questions page, point 26, asks the owner whether a follow-up found in a review may be filed as approved only when it changes no rule; until that answer this ticket stays proposed. Nothing is built for it.
- 2026-12-30, the orchestrator: proposed to approved. The owner's answer of Dec 30, 16:25 UTC (O30, "2) B": "B (best fit): build all four now, with reviewer and QA as always.", of TLS-184, TLS-185, TLS-193 and TLS-199).
- 2026-12-30, the orchestrator: assignee set to 'coder-154' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
