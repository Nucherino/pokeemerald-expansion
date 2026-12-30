---
id: TLS-201
team: tools
owner_team: engineering
title: The page of the queue shows each kind's `commit` and `reads`
status: complete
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
reviewer: code-reviewer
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
2026-12-30: complete. QA found it ready on the merged state (`12f784b2`, a checkout of its own, an agent that built and reviewed none of it): no must-fix; the page equals the settings for all 14 kinds and the new test fails without the change


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ae.md.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes): a generated page gains two columns that the settings file already holds; its paths name no frozen surface of the audit and no rule changes
- 2026-12-30, orchestrator: For the builder (coder-128, a worktree of its own): in `reference.py` only the function that writes the page of the queue changes; the page is written by the script, and it must be the only one of the six that differs; `agents/config/resources.yaml` is not changed; one or two tests are added and none changed.
- 2026-12-30, the orchestrator: assignee set to 'coder-128' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
- 2026-12-30, coder-128: TLS-201: the page of the queue has the columns Commit and Reads with a sentence for each (2e1ffab4); test_reference 42 OK, the new test fails on the old script; reference.py --check 0 differ; all 14 kinds match resources.yaml; docs_check and check_config clean; the sample row in how-to 11 needs the two new cells.
- 2026-12-30, code-reviewer: verdict accept for commit 2e1ffab469f4d49010da5e90e4800e2bd0e727db: Review of TLS-201 (2e1ffab4): accept. The page matches resources.yaml for all 14 kinds, the new test fails without the change, and scope is the three files. To do at the merge: update the sample row in docs/ops/how-to/11-triage-a-failed-lock.md, "5. The kind's limit".
- 2026-12-30, orchestrator: The two lines above are their agents' own. The reviewer's one finding lies outside the ticket's paths: the sample row in guide 11 (`docs/ops/how-to/11-triage-a-failed-lock.md`, "5. The kind's limit") shows the page's row for `story-check` without the two new cells. The builder and the reviewer each gave the same new row; the orchestrator puts it in with the merge (rule 6), and QA reads it against the page. The reviewer's two notes change nothing: the sentence on `on dev` repeats the settings file's comment, and a backtick in a `reads` word cannot come past the job runner. Merged after the third landing's cut, so that the landing holds only what QA has read.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, the orchestrator: implementing to testing.
- 2026-12-30, orchestrator: The orchestrator's checks on the merged state of this batch's four tickets (the whole folder of the orchestrator's tests once, under the third landing's load: 645 tests, three failed, all three among the tests TLS-127 names, each passed alone): written out in the Log of TLS-151.
- 2026-12-30, the orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 12f784b24276313a12acfeed12317d8c4cd9045d: QA of TLS-201 at f9b07f2e: ready; Commit and Reads equal the settings for all 14 kinds in name and order (0 differ), the new test fails on the old script, odd made-up values give rows with no traceback, the two sentences and guide 11's row are true.
- 2026-12-30, orchestrator: The line above is QA's own (in a checkout of its own at `12f784b2`, an agent that built and reviewed none of it): ready, no must-fix and no should-fix; the page's Commit and Reads cells equal the settings for all 14 kinds, and the new test fails on the script before (ValueError: 'Commit' is not in list). One note kept: a `commit:` or `reads:` written with no value shows as a dash in backticks, close to the bare dash of a setting left out, although the job runner refuses a job with empty `reads`; only made-up settings show it.
- 2026-12-30, the orchestrator: review to complete. QA found it ready on the merged state (`12f784b2`, a checkout of its own, an agent that built and reviewed none of it): no must-fix; the page equals the settings for all 14 kinds and the new test fails without the change
