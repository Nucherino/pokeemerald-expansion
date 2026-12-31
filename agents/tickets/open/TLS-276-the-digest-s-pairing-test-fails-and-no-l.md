---
id: TLS-276
team: tools
owner_team: engineering
title: The digest's pairing test fails, and no longer skips, when the interviewer's table of topics is missing
status: proposed
resume: -
priority: low
needs_owner: yes
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: three notes of the last landing's second readers
evidence: The second reader of the guard `test-folders` at the audit's last landing (Dec 31; QA, range 531e5929..d0984785), in its own words: "The new test keeps a skip for a missing TOPICS table, which interview.py now has: if the table were renamed, this pairing would be skipped, not failed. tools_check.py's Interviewer tests would still fail then." The test is `test_every_opener_of_the_interviewer_has_a_row` in `agents/orchestrator/tests/test_team_digest.py`: it calls `skipTest` when `agents/players/interview.py` holds no line that begins with `TOPICS`; the table is there since TLS-261.
depends_on: -
paths: agents/orchestrator/tests/test_team_digest.py
assignee: -
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_team_digest
tokens: 0
---

## What
The test that pairs each opener of the interviewer with a row of the team digest was written before the
interviewer had its table of topics, and skips when the table is missing. The table is there now. If it were
renamed or taken out, the pairing would be skipped where it should fail.

## Expected outcome
The test fails when the table is missing.

## Proposed change
The skip becomes a failure with the same sentence. A test that fails where it skipped is a new fault of a check,
so the ticket waits for the owner (the owner's rule for follow-up tickets, Dec 30).

## Accepted when
- On a made-up copy of the interviewer without the table the test fails; on the real file it passes.
- A second party gives its word for the test folder at the push (guard `test-folders`).

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bo.md.
