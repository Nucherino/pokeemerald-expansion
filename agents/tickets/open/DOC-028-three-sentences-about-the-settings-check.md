---
id: DOC-028
team: docs
owner_team: documentation
title: Three sentences about the settings check say what the check does
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-ups from QA of TLS-167, TLS-135 and TLS-171
evidence: QA of TLS-135 at eebcf072 (its Log, Dec 30): in made-up folders a model set in a script under `agents/sim/tests` or `agents/sim/calibration/tests` is a fault, while `agents/teams/README.md` says the check leaves out "the two folders of tests"; `python3 agents/orchestrator/check_config.py` prints three lines, and two pages show two
depends_on: -
paths: agents/teams/README.md, docs/learn/explanation/1-who-may-start-and-decide.md, docs/ops/reference/teams.md
assignee: doc-keeper-49
reviewer: -
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
Three sentences written with TLS-135 are not exact:
- `agents/teams/README.md` says the settings check does not read "the two folders of tests". It leaves out
  `tests/` and `agents/orchestrator/tests/` only; the simulator's two test folders are read.
- The lesson "who may start and decide" and `docs/ops/reference/teams.md` show two of the lines the check
  prints. It prints three.

## Expected outcome
A reader who runs the check sees what the page shows, and knows which folders the check leaves out.

## Proposed change
- The guide names the two folders that are left out, as the script's own list has them.
- Both pages show the three lines as the command prints them on the repository, or say that a third line follows.

## Accepted when
- Each changed sentence is true of `agents/orchestrator/check_config.py` and of what the command prints.
- `python3 tests/docs_check.py` finds nothing.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-w.md.
- 2026-12-30, orchestrator: proposed to approved. A document fix: three sentences are made true of the script. O27.
- 2026-12-30, orchestrator: assignee set to 'doc-keeper-49' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
