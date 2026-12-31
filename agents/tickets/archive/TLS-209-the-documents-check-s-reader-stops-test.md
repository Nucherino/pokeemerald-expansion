---
id: TLS-209
team: tools
owner_team: engineering
title: The documents check's reader-stops test holds on a machine that sets PYTHONUNBUFFERED
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from QA of batch I
evidence: QA of DOC-026 at `a02565ae` (its line in that ticket's Log, Dec 30): with `PYTHONUNBUFFERED=1`, which the cloud machine sets, `test_a_reader_that_stops_early` of `tests/tools_check.py` still passes with `flush=True` taken out of `tests/docs_check.py`; without the variable it fails, as it should
depends_on: -
paths: tests/tools_check.py
assignee: coder-207
reviewer: code-reviewer
tests: python3 tests/tools_check.py DocumentsSince; python3 tests/tools_check.py
tokens: 0
---

## What
`tests/docs_check.py --since` ends with exit 0 and no traceback when its reader stops early (DOC-026); a final
flush makes that so. The test that holds it hands the machine's own environment to the script. Where the
machine sets `PYTHONUNBUFFERED`, the one-line case never reaches the flush, so the test passes whether the
flush is there or not. The behaviour is right; the test cannot see it break on such a machine.

## Expected outcome
The test fails without the flush on every machine, whatever the machine's environment says about buffering.

## Proposed change
The test's run of the script takes `PYTHONUNBUFFERED` out of the environment it hands on (and runs the case
once with the variable set, where the script must also end with 0). Nothing else changes: no expectation is
loosened, no test is removed, the script is not touched.

## Accepted when
- With `flush=True` taken out of a scratch copy of `tests/docs_check.py`, the test fails with the variable set
  in the machine's environment and without it; with the script as it is, it passes both ways.
- `python3 tests/tools_check.py`: the same tests as before pass; none is removed or skipped anew.

## Decided
2026-12-31: complete. QA ready at f59783a3 (QA N, Dec 31); a reviewer's look at the later changes under its paths: accept; closed on QA's word on the audit's branch (O71), not yet on dev


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-am.md.
- 2026-12-30, orchestrator: Filed from QA of DOC-026 (its should-fix, Dec 30). Approved by the orchestrator under the owner's answer of Dec 30, 16:25 UTC (the ledger, O29): it makes one test stronger and changes no rule, no script and no expectation of another test. The file is under the guards `check-scripts` and `test-folders`: the push that carries it needs a second party's word. Built in the line of the tickets that change the same file (TLS-195, TLS-197, TLS-153, TLS-161), one after another.
- 2026-12-30, the orchestrator: proposed to approved. a test made stronger, which a QA finding asks for; no rule, script or other expectation changes (O27, O29)
- 2026-12-31, orchestrator: assignee set to 'coder-207' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. one builder (coder-207) in a worktree of its own; its one path is no other ticket's that is being built (TLS-216, which changed the same file, is in review)
- 2026-12-31, coder-207: 54a31741, tests/tools_check.py only: the reader-stops test runs each case without PYTHONUNBUFFERED and again with it set; without flush=True (scratch copy) it now fails with the variable set or unset, with the script as is it passes; 184 tests, 4 skipped (3 as root, 1 unbuilt worktree); quick checks 0 faults; orchestrator-tests not run; guard check-scripts needs a second party's word.
- 2026-12-31, code-reviewer: verdict accept for commit 54a317413ec8f16b0192c4b1e2e17aee6ec51c11: Review of TLS-209 at 54a31741: accept. With the final flush removed in a scratch copy of docs_check.py, the new test fails with PYTHONUNBUFFERED unset, empty and 1 (BASE's test passed with 1); with the script as it is it passes; 184 tests, OK (4 skipped: 3 as root, 1 for the unbuilt worktree); one file changed, no expectation weakened.
- 2026-12-31, orchestrator: The two lines above are the agents' own (two agents, 126,345 tokens by the workflow's own count; no fix round; no document's sentence changes). One file, one test: each case of the reader-stops test now runs once with PYTHONUNBUFFERED taken out of the environment and once with it set, with the same expectation (exit 0, nothing on stderr); builder and reviewer each showed, with a scratch copy of the documents check that lacks the final flush, that the test now fails whatever the machine's environment says, where the test before passed on a machine that sets the variable. The guard `check-scripts` asks a second party's word at the landing: QA's sentence is asked for with the batch. Merged as one commit.
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: implementing to testing. merged as one commit dfee64b1 (the one test file is the blob accepted at 54a31741); its tests run on the merged state
- 2026-12-31, orchestrator: Merged as ONE commit dfee64b15066c4e84465a443766ab84a9d37d077 (Dec 31, 02:13 UTC): tests/tools_check.py is the blob the reviewer accepted at 54a31741. Tests on the merged state, run by the orchestrator in the main checkout, which holds a build (02:13:51 to 02:14:56 UTC): `python3 tests/tools_check.py DocumentsSince`: Ran 13 tests in 1.066s, OK; `python3 tests/tools_check.py`: Ran 184 tests in 63.247s, OK (skipped=3), exit 0. Documents check 0 missing, evidence check 0 changed or missing.
- 2026-12-31, orchestrator: testing to review. its tests passed on the merged state; the file is the blob accepted at 54a31741; QA follows in the next batch
- 2026-12-31, code-reviewer: verdict accept for commit f59783a36cb4391777c0878019cecd6c127fae93: Look at the later changes under TLS-209's paths at f59783a3: accept; test_a_reader_that_stops_early is byte for byte unchanged; DocumentsSince 13 OK; with flush=True taken out of the made-up copy of docs_check.py it fails with PYTHONUNBUFFERED set and unset.
- 2026-12-31, qa-release: verdict ready for commit f59783a36cb4391777c0878019cecd6c127fae93: QA of TLS-209 at dfee64b1: ready; without flush=True (scratch copy) the test fails with PYTHONUNBUFFERED 1, empty and unset; the old one passed with 1; the real script passes; 184 tests at the merge as before (186 at f59783a3); none removed or weakened.
- 2026-12-31, orchestrator: The two lines above are the look's and QA's own. QA N ran at f59783a3 in checkouts of its own: five QA agents for fourteen tickets and two reviewers' looks at nine of them, 1,435,122 tokens by the workflow's own count. QA's note corrects this Log: the line of Dec 30 that says the file is under the guards check-scripts and test-folders is wrong; only check-scripts names tests/tools_check.py (agents/config/test-routing.yaml). No effect on the landing: the gate's script works the guards out itself.
- 2026-12-31, orchestrator: review to complete. QA ready at f59783a3 (QA N, Dec 31); a reviewer's look at the later changes under its paths: accept; closed on QA's word on the audit's branch (O71), not yet on dev
