---
id: TLS-128
team: tools
owner_team: engineering
title: The locks: waiting and counting
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, findings lk-2, lk-3, lk-4, lk-5 (all confirmed)
depends_on: TLS-127
paths: agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py, agents/config/resources.yaml, agents/orchestrator/reference.py, docs/ops/reference/queue-and-locks.md
assignee: coder
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests
tokens: 0
---

## What
Four faults in how the locks wait and count. A players job's emulators run in sessions of their own and are
counted a second time as emulators outside the locks, so a job that would fit is refused ("6 of 4"). A `build`
job may start beside a `unit-tests` job and is then refused by the build's own guard: it fails where it should
wait. The limit of a wait is measured on the wall clock, so a clock set back stretches it. And a job that asks
for the locks from inside a job that holds them waits the whole limit for its own parent, then fails.

## Expected outcome
An emulator is counted once, a job waits where waiting helps, and fails at once where it cannot.

## Proposed change
An emulator that carries the mark of a holder is not counted as outside; `unit-tests` and `build` share a group;
waits are measured with a clock that only runs forward; a job that would wait for the job named in its own
environment is refused at once and told why.

## Accepted when
- One test for each line that fails on today's code.
- Every test of `agents/orchestrator/tests` passes.

## Decided
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json). `app/Makefile` calls `locks.py busy`: its words and exit codes stay as they are (the Makefile is frozen).
- 2026-12-31, orchestrator: From the tracing of the audits' findings (Dec 31, finding lk-4, carried in part): this ticket names the waits only. A job's time limit has the same fault: the holder writes an 'until' from the wall clock (agents/orchestrator/locks.py, line 344 at 522d1aa4), so a clock set back or forward moves the limit. The builder of this ticket meets the same lines; whether that is built with it is the next orchestrator's to say when the ticket is started.
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: The job's own time limit (the `until` written from the wall clock, the line above) is not built with this ticket: it is held to its four faults. The builder says in the report how many lines it would take, so that the next orchestrator can judge a ticket of its own.
- 2026-12-31, orchestrator: approved to implementing. built after the audit's end, in the same session; lands on dev only
- 2026-12-31, orchestrator: paths set to 'agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py, agents/config/resources.yaml, agents/orchestrator/reference.py, docs/ops/reference/queue-and-locks.md' (it was 'agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py, agents/config/resources.yaml').
- 2026-12-31, orchestrator: Two files added to the ticket's own: the script that writes the reference pages holds a fingerprint of the function that changes, and its page is written from it; without both, its check and its tests fail. No owner's yes is recorded here, so the list may gain them. The orchestrator put the new fingerprint in and ran the script in the builder's worktree, before the review.
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit ff9d7a5a452a880ff37561bdf7b95f874c7320ab: The must-fix is fixed: a holder takes no more marked emulators than its number has room for, and the rest are counted. Both made-up cases now count rightly; test_locks.py and test_reference.py pass.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. The first look (12:43 UTC) had found one must-fix: a job's emulators beyond its declared number were counted nowhere. The orchestrator put the new fingerprint into reference.py and re-wrapped one line of the opening text at the merge; the words for four documents are the builder's.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, code-reviewer: verdict accept for commit ecde1e1961121562c55a6ef2e50f104ec83e6f50: A marked emulator older than its holder is now counted as outside the locks. The new test passes with the change and fails without it; two old emulators plus two new ones count as four.
- 2026-12-31, orchestrator: The line above: the reviewer's own words, on the correction QA asked for at the merge of 12:55 UTC (an emulator left by an earlier try of the same job id let one job in past the cap). The builder: 68 tests of the locks pass, the new one fails on the code before. QA looks at this commit.
- 2026-12-31, qa-release: verdict ready for commit ecde1e1961121562c55a6ef2e50f104ec83e6f50: QA at ecde1e19: my orphan case is now refused; the new test fails on ff9d7a5a's locks.py; test_locks, test_reference, test_scheduler, reference.py and docs_check pass. Small should-fix: WORKFLOWS.md does not yet say the start-time condition.
- 2026-12-31, orchestrator: The line above: QA's own words. The sentence in docs/WORKFLOWS.md is put right in the commit after this one, with QA's own words. The whole test folder and tools_check are left to the landing.
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
