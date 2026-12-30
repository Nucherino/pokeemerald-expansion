---
id: TLS-107
team: tools
owner_team: engineering
title: A change to a check's own script needs a second party's word
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 2
found_by: The orchestrator, the audit of Dec 30: what is built first
evidence: agents/results/implementation-status.md, section 5, item 5, and section 9, item 5
depends_on: -
paths: agents/config/test-routing.yaml, agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py
assignee: coder-1
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/pre_push.py --list; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
The push gate guards a check's entry in the table (its command, its kind, its lines) but not the script the check
runs. A push can change `tests/evidence_check.py` (its ALLOWED list, for example) together with the files that
script watches, and the gate asks only for that script's own passing run. QA showed this on Dec 29.

## Expected outcome
A push that changes a guarded file (a script a check runs, the tests a check discovers, the gate's own files) is
refused unless the pushed commit holds a second party's word for exactly those changed files.

## Proposed change
- `agents/config/test-routing.yaml`: a list `guards`, each with a `name`, `paths` (patterns as in the rules) and a
  `why`. Guarded from the start: the gate itself (`agents/orchestrator/pre_push.py`, `conf.py`, `locks.py`,
  `.githooks/**`); every script a check's command names; the folders the three `unittest discover` checks read; and
  `tests/unit/**`. A table in which a check's script or test folder has no guard is not whole (`whole()` says which).
- `pre_push.py --approve NAME --by WHO --why "..."` writes `agents/results/checks/COMMIT/guard-NAME.json` (the
  guard, the commit, `approved`, by whom, why, the guarded paths this change touches, when). WHO is one of the
  branch's second parties; it refuses when the change touches no path of that guard.
- The gate: for every guard of the branch's table and of the pushed table with a changed path, the pushed commit
  must hold that record for the commit the records are for, by one of the branch's second parties, with a reason,
  and naming exactly the guarded paths the push changes. So a push cannot drop a guard for itself, and a word given
  before another guarded file changed does not count.
- `--list` names the guards a change asks for.
- Nothing else of the gate changes: which checks are needed, how a record is judged, the fast-forward rule.

## Accepted when
- New tests in `agents/orchestrator/tests/test_pre_push.py`, in a made-up repository with the real script and hook:
  a changed guarded script without a word is refused; with a second party's word it goes; a word by anyone else, for
  other paths, or for another commit is refused; a push that takes the guard out of the table is still asked; a
  table whose check script has no guard is refused as not whole; a push that touches no guarded path is judged as
  before. QA's case of Dec 29 (`tests/evidence_check.py` with a longer ALLOWED list) is one of the tests.
- Every test of `agents/orchestrator/tests` passes; `pre_push.py --list` runs.
- The builder's report gives the text for docs/WORKFLOWS.md ("Which checks for which change"); the orchestrator
  puts it in with the merge.

## Decided
2026-12-30: complete. built by a coder (44fcbe57), accepted by a code-reviewer that did not build it, found ready by QA in its own checkout (the rule proven end to end in a scratch clone); merged as bd2722c6 on the session's branch. What review and QA found beyond the ticket is TLS-140 and TLS-141. It reaches dev with the batch's own checks and the second party's words for the guards it changes

## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-a.md.
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, the orchestrator: assignee set to 'coder-1' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-1: built in its own worktree (commit 44fcbe57 on the ticket's branch): guards in test-routing.yaml, pre_push.py --approve, and the gate asks a second party's word for changed guarded files. test_pre_push.py: 36 tests pass; check_config 0 faults; docs_check clean; --list runs. The whole folder: 217 tests with 3 failures and 1 error, the same four as on the base commit (a story check ran beside it; the tickets test fails by the calendar, TLS-139)
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, code-reviewer: review of 44fcbe57: ACCEPT. All three files are in the ticket's paths, no frozen file, no earlier refusal removed. 36 gate tests pass; with the old script and the new table 31 fail and 14 error; the change broken in six ways made tests fail each time (gate ignoring guards, the older table's guards ignored, paths not compared, commit not compared, any signer accepted, whole() not checking guards). Should fix: the sentence 'every script and test folder' promises more than the rule catches (a folder named without a slash, --opt=path, -m module). Notes: a guard named with digits only cannot be approved; --approve with an empty name falls through and runs the checks; an unknown --base writes a word for every guarded file (the gate then refuses it); a file name that is not UTF-8 gives a traceback (the push is still refused). These go to a follow-up ticket after TLS-112, which changes the same file
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of the merged commit bd2722c6, in a checkout of its own: READY. The rule holds end to end in a scratch clone, asked directly and through the hook: a changed guarded file is refused with the guard's name; a word by the builder, the orchestrator, an empty or mis-cased name or without a reason is refused; a second party's word lets it through; after another change the old word is refused, also when copied to the new commit, and a word naming fewer paths is refused; a push that deletes the guards is still asked for them. 36 gate tests pass; eight breakages each failed tests. check_config, docs_check, evidence_check pass. Not met on that day by any commit: every test of the folder (the calendar test, fixed since by TLS-139, and two tests that depend on the machine's load, TLS-127). Should fix: the sentence in docs/WORKFLOWS.md promised more than the code (corrected in the next commit); the same sentence at the head of pre_push.py and the forms the rule does not catch are ticket TLS-140
- 2026-12-30, orchestrator: review to complete. built by a coder (44fcbe57), accepted by a code-reviewer that did not build it, found ready by QA in its own checkout (the rule proven end to end in a scratch clone); merged as bd2722c6 on the session's branch. What review and QA found beyond the ticket is TLS-140 and TLS-141. It reaches dev with the batch's own checks and the second party's words for the guards it changes
