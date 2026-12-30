---
id: TLS-119
team: tools
owner_team: engineering
title: The workflow on GitHub runs the checks of the routing table
status: complete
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
2026-12-30: complete. QA's second look found the merged workflow and its hardened test ready, with no must-fix; the workflow itself has not run on GitHub, which is the owner's to turn on; the should-fix on non-ASCII spaces goes to a follow-up ticket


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
- 2026-12-30, qa-release: QA of the merged change (84a4281d), read at fa64aab4 in a checkout of its own: NOT READY. The merged workflow is right today: each of the 19 checks in exactly one job with the table's words, 18 story types, the release build, on/permissions/concurrency equal to dev's, no new action, no secret. But the test does not hold it: each of these plain edits, made alone in a copy, still ends OK: a top-level permissions of write-all or contents: write, or the block removed; pull_request_target, a schedule or every branch added to 'on', or 'push' removed; an upload of the ROM as an artifact; a git push step; a third-party action; a step that uses a secret; a fixed cache key or BUILT name (later runs would play an old ROM); the compiler install removed (the Makefile test is then skipped); 'git checkout HEAD~1' or 'rm -rf tests/unit' before the checks; a second workflow file; runs-on: self-hosted. Also: a push of ci.yml alone runs only docs, evidence and tickets, so no push runs this test (TLS-120). Notes: 28 faults on the old workflow with the final test; a failure of colours, sets or tools in 'build' skips play and story; check_sets is also judged by empty output; the cache sentence and 'about two hours' are older and not measured again.
- 2026-12-30, orchestrator: review to implementing. QA: the workflow is right, but its test lets plain edits through that widen what the workflow may do or could turn a red check green; one fix round on the test
- 2026-12-30, orchestrator: coder-26 (6a20028b): test_ci.py writes out the expected workflow and names each refused edit (triggers, permissions, secrets, actions, unlisted steps, if, runner, cache key, compiler, extra files in .github/); 15 tests OK, 28 of 28 edits named; the push gate still does not run it for a change of .github/ alone. The reviewer's look at it is asked for now.
- 2026-12-30, code-reviewer: TLS-119 second round: hardened test accepted; my edits of the workflow were all named except harmless ones; fix the docs sentence's list of exceptions.
- 2026-12-30, orchestrator: The line above is the reviewer's own, on 6a20028b. Its report also says: only test_ci.py changed and ci.yml is the same blob as at 84a4281d; 15 tests OK; its own edits were named (a step between checks, a step's env, if: always() on a job, a removed matrix entry, persist-credentials, ref, a check's option, defaults, a new job, artifact retention, cancel-in-progress, a timeout, reordered checks, a comment inside run); a full-line comment, a blank line in run and a reordered matrix pass, all harmless; a new check needs the table, the step and the test's own EXPECTED. Not checked by the reviewer: the builder's 28 edits, docs_check, check_config, the whole folder, a run on GitHub. Merged into the audit's branch as 3352bc17 with the sentence for docs/WORKFLOWS.md, its list of exceptions as the reviewer worded it; on the merged state: test_ci 15 OK, docs_check 69 documents 0/0, reference --check 0 differ, check_config 0 faults.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA second look at d5f322e7: ready; every edit QA got through before now fails with a reason, `ci.yml` is unchanged; left: non-ASCII spaces can hide `|| true` where PyYAML is missing.
- 2026-12-30, orchestrator: The line above is QA's own, on the merged 3352bc17 read in a checkout of its own. Its report also says: no must-fix; all edits of its first report fail with a reason that names the line, step, block or file; eight more of its own fail too (restore-keys, fail-on-cache-miss, submodules, environment, container, || true on the sets verdict and the release build, a second YAML document, ci.yml as a link); a comment in the types list and CRLF pass, harmless; test_ci 15 OK, docs_check, check_config and reference --check pass. Should-fix, for a follow-up ticket: a line of U+3000 or U+2003 and then '# || true' under a check counts as a comment in the test where PyYAML is missing, and bash would then end with 0 on a failure. Notes: the comment exception of docs/WORKFLOWS.md holds for whole-line comments only (an end-of-line comment fails the test, the safe side). Not checked: anything on GitHub, make, emulators, the whole folder.
- 2026-12-30, orchestrator: review to complete. QA's second look found the merged workflow and its hardened test ready, with no must-fix; the workflow itself has not run on GitHub, which is the owner's to turn on; the should-fix on non-ASCII spaces goes to a follow-up ticket
