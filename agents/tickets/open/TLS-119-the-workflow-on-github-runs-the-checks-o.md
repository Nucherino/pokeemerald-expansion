---
id: TLS-119
team: tools
owner_team: engineering
title: The workflow on GitHub runs the checks of the routing table
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: the checks on GitHub
evidence: agents/results/implementation-status.md, section 9, item 5; .github/workflows/ci.yml; agents/config/test-routing.yaml
depends_on: TLS-112
paths: .github/workflows/ci.yml, agents/orchestrator/tests/test_ci.py
assignee: coder-24
reviewer: -
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/docs_check.py
tokens: 0
---

## What
`.github/workflows/ci.yml` was written before the routing table and names its own steps: nothing says that it
runs every check `agents/config/test-routing.yaml` defines, or runs each as the table does. GitHub's checks are
off (the last run was on Dec 25), so the workflow cannot be proven by a run today.

## Expected outcome
The workflow runs every check of the table with the table's command (the story check as one job a type, which is
the table's command with one of its parts), ready for the day the owner turns the checks on; and a test on this
machine fails as soon as the table and the workflow part ways.

## Proposed change
- `.github/workflows/ci.yml`: one step for every check of the table, with the table's command words. Where GitHub
  needs another form (the number of cores, a display for the emulator) the step still contains the table's words
  in order. Nothing about when the workflow runs or what it may do changes (`on`, `permissions`).
- `agents/orchestrator/tests/test_ci.py`: reads both files and fails, naming the check, when a check of the table
  has no step, when a step runs other words than the table's, or when the workflow's story job does not cover
  exactly the table's parts.
- The workflow is NOT run: turning the checks on is the owner's decision (D3). The report says so.

## Accepted when
- The new test passes on the changed workflow and fails on today's (the report shows that run).
- The workflow still reads as one YAML document with the jobs `build`, `unit`, `play`, `story` and `all`.
- Every test of `agents/orchestrator/tests` passes.
- The builder's report gives the text for docs/WORKFLOWS.md ("The checks on GitHub"); the orchestrator puts it in
  with the merge.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-b.md.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-112' (it was '-').
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, the orchestrator: assignee set to 'coder-24' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
