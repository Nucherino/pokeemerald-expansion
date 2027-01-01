---
id: TLS-318
team: tools
owner_team: engineering
title: A lock test counts a shell's child before it has become sleep
status: discovered
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: -
depends_on: -
paths: -
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What
On Jan 1, 2027, 19:06 UTC the check orchestrator-tests failed once on a queue commit (eefc2ef1) with 1 of 1028 tests: test_locks.Run.test_a_jobs_own_folder_decides_also_inside_another_job, 'Lists differ: [23406, 23407] != [23406]'. The test starts 'sh -c "sleep 60; true"' and asserts that locks.starting() names the shell alone; the second pid is the shell's child in the moment between fork and exec, when it still looks like sh with the same marks. The machine was busy (two coders ran tests beside the check). Alone, the test passed three times of three. The change under test touched only the queue file. A failed run that passes when repeated hides real failures, so the test (or locks.starting) should not depend on that moment. Changing a test of a gate check: the owner's to allow.

## Expected outcome


## Proposed change


## Accepted when


## Decided


## Log
- 2027-01-01, the orchestrator: section 'What' written.
- 2027-01-01, the orchestrator: needs_owner set to 'yes' (it was 'no').
