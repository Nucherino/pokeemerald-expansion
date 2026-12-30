---
id: TLS-104
team: tools
owner_team: engineering
title: Which checks a change needs, run before a push, with a record per check
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: 2026-12-29: Build the centralized ticket system, resource configuration, locks, scheduler dry-run, collection system, testing routing, pre-push gate and evidence aggregation.
size: hard
seen: 1
found_by: the owner
evidence: the owner's instructions after the phase 1 report (Dec 29); agents/results/architecture-audit.md, sections 11, 13, 15
depends_on: -
paths: `agents/config/test-routing.yaml`, `agents/orchestrator/pre_push.py`, `agents/orchestrator/tests/`, `.githooks/`, `agents/results/checks/`, `tests/evidence_check.py` (the new folder may grow), `docs/WORKFLOWS.md`, `tests/README.md`
assignee: orchestrator
reviewer: code-reviewer
tests: agents/orchestrator/tests/test_pre_push.py (29 tests: the real routing table on fifteen made-up changes, the judging of output, and a made-up repository with the real script, the real hook and a made-up origin); pre_push.py --list on this phase's change; tests/docs_check.py
tokens: 555038
---

## What
The audit's step 4.1: the table of checks by path is prose; nothing runs the checks before a push; a result is a sentence in the handoff.

## Proposed change
`agents/config/test-routing.yaml`: paths to checks in three tiers; a path with no rule gets the whole set. `agents/orchestrator/pre_push.py`: lists and runs the checks a change needs, judges a check by what it printed as well as its exit code, and writes one record per check under `agents/results/checks/COMMIT/`. A missing record is never a pass; a skip needs a second party's recorded reason. `.githooks/pre-push`: calls it for pushes to `dev` and `master` and refuses one that is not a fast-forward. The documents say that this is a local hook, not GitHub's protection.

## Accepted when
- For twelve made-up changes it names the checks the table names; an unknown path gets the whole set; a failed check stops the push; a check that exits 0 and prints a fault is a failure; a missing record is not a pass (tests).
- The hook refuses a push to `dev` that is not a fast-forward (tried on a made-up repository).

## Paths
`agents/config/test-routing.yaml`, `agents/orchestrator/pre_push.py`, `agents/orchestrator/tests/`, `.githooks/`, `agents/results/checks/`, `tests/evidence_check.py` (the new folder may grow), `docs/WORKFLOWS.md`, `tests/README.md`

## Decided
2026-12-30: complete. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.

## Log
- 2026-12-29, the orchestrator: the owner's yes of 2026-12-29 recorded: "Build the centralized ticket system, resource configuration, locks, scheduler dry-run, collection system, testing routing, pre-push gate and evidence aggregation."
- 2026-12-29, the orchestrator: depends_on set to '-' (it was 'unknown').
- 2026-12-29, the orchestrator: priority set to 'normal' (it was 'unknown').
- 2026-12-29, the orchestrator: discovered to analyzed.
- 2026-12-29, the orchestrator: analyzed to proposed.
- 2026-12-29, the orchestrator: proposed to approved.
- 2026-12-29, the orchestrator: assignee set to 'orchestrator' (it was 'unknown').
- 2026-12-29, the orchestrator: approved to implementing.
- 2026-12-29, the orchestrator: tests set to 'agents/orchestrator/tests/test_pre_push.py (18 tests: the real routing table on fifteen made-up changes, the judging of output, and a made-up repository with the real script, the real hook and a made-up origin); pre_push.py --list on this phase's change; tests/docs_check.py' (it was 'unknown').
- 2026-12-29, the orchestrator: implementing to testing.
- 2026-12-29, the orchestrator: reviewer set to 'code-reviewer' (it was 'unknown').
- 2026-12-29, orchestrator: built it: agents/config/test-routing.yaml (19 checks in three tiers, 21 rules, three checks for every change, every check for a path no rule names, master closed to pushes until the owner opens it); agents/orchestrator/pre_push.py (--list, run with one record per check, --skip by a second party, --gate); .githooks/pre-push (dev and master: a fast-forward, a passing record for every needed check in the pushed commit; no push to master, no deletion). A kind of job for the build that holds every group of run folders. Installed in the orchestrator's checkout. Said in the documents: this is a hook on the pushing machine, not GitHub's protection; --no-verify, a checkout without the hook or a record written by hand get past it.
- 2026-12-29, the orchestrator: testing to review.
- 2026-12-29, the orchestrator: Second review, fix: the routing test reads each check's command as the queue would, to its last word; the smoke check names its -j.
- 2026-12-29, orchestrator: Review (code-reviewer, did not build it): accept with fixes. Must-fix 1: a commit was judged by its own table alone, so it could empty the rules or open master for itself. Must-fix 2: a play check's record was not tied to the ROM that was built. Fixed: the pushed table and the branch's table both judge; a branch without a table gets every check; a check taken out or changed needs a second party's word; a record is judged again from its command, exit code and lines; a play record counts only with the build record's ROM; master takes only what the remote's dev already holds; a later run or skip writes for the commit the gate reads; a merge is a commit of its own. Outside its paths, its first commit also changed locks.py, test_locks.py, resources.yaml (the build kind) and agents/README.md.
- 2026-12-30, orchestrator: Second look (the same reviewer, on the fixes): accept, all nine findings fixed. One gap closed after it: a push of the table alone could redefine a check or drop a rule that its own paths did not need, and the next push was judged by the weaker table. Now a push that changes the table (anything but its comments) needs every check of both tables, each as the branch has it. Said in the script and the guide, not closed: a commit that changes the gate's own script, and opening master, which takes every check but no second party. Test gap closed: a check's fault line dropped.
- 2026-12-30, the orchestrator: tests set to 'agents/orchestrator/tests/test_pre_push.py (29 tests: the real routing table on fifteen made-up changes, the judging of output, and a made-up repository with the real script, the real hook and a made-up origin); pre_push.py --list on this phase's change; tests/docs_check.py' (it was 'agents/orchestrator/tests/test_pre_push.py (18 tests: the real routing table on fifteen made-up changes, the judging of output, and a made-up repository with the real script, the real hook and a made-up origin); pre_push.py --list on this phase's change; tests/docs_check.py').
- 2026-12-30, orchestrator: QA: the fix after the second look had been read by no reviewer. Read then by the same reviewer: accept with fixes. It closes the two-step change of the table, but a check that a push adds was refused without a second party's word although it ran and passed. Fixed, with a test. QA's own finding, said in the script, the guide and the status report and not closed: the script a check runs can change in the same push as what it checks.
- 2026-12-30, orchestrator: The reviewer's confirm of the last change (commit 223e065c3b): holds, accept. A check a push adds runs and passes without a second party; a redefined check is still refused at both steps.
- 2026-12-30, orchestrator: The push gate's second real run (Dec 30, commit d8f436bde8) stopped at the check sets: the table's pass line for it was another check's, and check_sets.py prints nothing when all is well. The entry now passes an empty output and fails on any line; a test judges the real table's entry. The other checks' pass lines were compared with what their scripts print.
- 2026-12-30, orchestrator: The third reviewer on the sets entry (commit f721b62ebf): holds, accept. Its note taken up as it proposed: the palettes entry now needs a count above zero and fails on a FAIL line. Kept as it is and said by the reviewer: a script that prints nothing when all is well cannot be told from one that checked nothing.
- 2026-12-30, orchestrator: review to complete. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.
