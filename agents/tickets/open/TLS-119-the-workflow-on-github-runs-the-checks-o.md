---
id: TLS-119
team: tools
owner_team: engineering
title: The workflow on GitHub runs the checks of the routing table
status: review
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
reviewer: code-reviewer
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
- 2026-12-30, orchestrator: coder-24 (94007668): the workflow runs every check of the routing table with its command words; test_ci.py, 6 tests, fails on the old workflow with 19 faults. coder-26 (2419d0df): the checks that need no build in a job of their own (scripts), which the job 'all' requires; the test holds the top-level env, the checkout's settings, the whole history for the evidence check, the verdict of 'all' and one job a check. coder-26 (3fda7673): a check that needs the build runs only in a job that has it; a step that writes GITHUB_ENV or GITHUB_PATH is refused but for the one line that puts uv on the path; 9 tests.
- 2026-12-30, code-reviewer: Review: ACCEPT with three should-fix points at 94007668; FIX asked at 2419d0df (one point: a check that needs the build could move into the job without one); ACCEPT at 3fda7673: the four moves into 'scripts', a check placed before the build step, a wrong cache key, a pack never unpacked, the GITHUB_ENV line and three spellings of it, an extra directory on the uv line are each named; 'on' and 'permissions' are byte for byte those of 987194af. Notes: the test reads text, so it guards against drift, not against someone hiding a change (contrived spellings of GITHUB_ENV, tar with -C elsewhere, a step that replaces make pass); the first failing check in 'scripts' leaves the later ones there unrun; a failure of palettes, sets or tools in 'build' still skips the jobs that play. The workflow has not been run.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: merged as 84a4281d with the section 'The checks on GitHub' of docs/WORKFLOWS.md (a table of six jobs, no time stated as measured since Dec 25). In the main checkout: test_ci.py 9 OK, documents' check 67 documents 0 faults, config check 0 faults. The push of the session's branch with the changed workflow file was accepted by GitHub (the risk noted in the plan did not occur on this branch). Nothing ran on GitHub: the workflow starts on a push to master or by hand, and the checks there are off.
