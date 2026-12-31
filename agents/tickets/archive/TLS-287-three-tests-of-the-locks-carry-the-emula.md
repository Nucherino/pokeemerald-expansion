---
id: TLS-287
team: tools
owner_team: engineering
title: Three tests of the locks carry the emulator count they need themselves
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, Dec 31, from the builder of TLS-130 and from QA of TLS-267
evidence: agents/orchestrator/tests/test_locks.py, class Waiting (test_an_emulator_that_carries_the_mark_of_a_holder_is_counted_once, test_a_job_accounts_for_no_more_emulators_than_its_number, test_an_emulator_older_than_the_holder_is_not_one_of_its_number); with TLS-130's change of agents/config/resources.yaml they end with three errors
depends_on: -
paths: agents/orchestrator/tests/test_locks.py
assignee: coder
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests -p "test_locks.py"
tokens: 0
---

## What
Three tests of the locks show what happens when a players' job counts three emulators and a fourth starts beside it. They read the number
from the real settings. The owner's answer to point 46 (TLS-130, ledger O105) makes it four there, so nothing fits beside such a job any
more and the three tests end with an error, though the rule they show is unchanged.

## Expected outcome
The tests show the same rule whatever number the settings hold for a real players' job.

## Proposed change
The three tests write the count of three into their own copy of the settings before they begin. What they assert does not change.

## Accepted when
- The three tests pass with four in the real settings, and with three.
- No assertion of the file is changed or removed.

## Decided
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-e.md.
- 2026-12-31, orchestrator: proposed to approved. It changes no rule and no assertion: three tests carry the number they need
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. Built by TLS-130's builder in its scratch folder; lands with TLS-130, without which three tests end with errors
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit e75c2995b621a62f528c0122700a9e5c599f9e89: The helper now replaces whatever count stands there, in exactly one place. The class Waiting's 8 tests pass with four and with three in the real settings. No assertion of the file was changed or removed.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. First look: fix (the helper asked for the number four); second look: accept.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was 'code-reviewer').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, qa-release: verdict ready for commit e75c2995b621a62f528c0122700a9e5c599f9e89: QA at b7568a2f: the three tests pass with four and with three in the settings; the old test_locks.py ends with three errors at four. No assertion line removed or changed. test_locks.py: 68 ran, OK. The tickets' own lines are unchanged since their closing commits; later edits are TLS-286's or in other WORKFLOWS.md sections. Their tests passed here and failed on the parents' files. Whole test files and document checks were run at b7568a2f only, not at those two commits.
- 2026-12-31, orchestrator: The line above: QA's own words. QA judged b7568a2f; asked whether its word holds for the closing commit, it said yes. test_locks.py differs between the two only by TLS-286's pin of its entry, in another class.
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
