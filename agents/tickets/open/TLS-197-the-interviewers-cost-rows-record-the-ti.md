---
id: TLS-197
team: tools
owner_team: engineering
title: The interviewers' cost rows record the time in UTC
status: approved
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: found by QA of nine merged tool fixes and by the reviewers of TLS-154 and TLS-129
evidence: the review of TLS-154, Dec 30, at `9dbe55eb`, and its second look at `c3d0b9d2`, read from the code and not run under another time zone: `agents/players/interview.py` writes `time.strftime("%Y-%m-%d %H:%M")`, the machine's local time, into `agents/results/interview_cost.csv`; `agents/orchestrator/aggregate.py` (`minute_of`, the bounds of `tokens_of`) compares those rows with the games' `started` and `ended`, which are UTC and end in `Z`; on a machine that is not set to UTC a round's own calls near its start or after its end are left out or let in wrongly, and the gap that counts them gives the wrong reason
depends_on: -
paths: agents/players/interview.py, agents/orchestrator/aggregate.py, agents/orchestrator/tests/test_aggregate.py, tests/tools_check.py
assignee: -
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_aggregate; python3 tests/tools_check.py; python3 agents/orchestrator/aggregate.py r4 --check
tokens: 0
---

## What
A round's manifest totals the interviewers' tokens from the rows whose time lies between the round's first
start and its machine's last end (TLS-154). The games record those times in UTC. The interviewers' script
writes its rows in the machine's local time, with nothing that says so. The cloud machines are set to UTC, so
today both agree; the owner's PC is not a cloud machine.

## Expected outcome
A new row of the interviewers' table carries a time that names its zone (UTC, ending in `Z`, as the games
write theirs), and the manifest compares like with like. A row in the old form is counted as before and a gap
says that its time names no zone.

## Proposed change
- `interview.py` writes the time of a new row in UTC, in the form the games use. No row that is already in a
  table is rewritten, and the script is not run for this ticket: its change is tried with a stand-in for the
  model's call, as `tests/tools_check.py` tries the players' other scripts.
- `aggregate.py` reads both forms; where a round's interviewer rows are in the old form, a gap says that
  their times name no zone.
- No stored table and no stored manifest changes; `aggregate.py r4 --check` prints what it prints today.

## Accepted when
- New tests, each failing without the change: a row in the new form on a made-up machine whose zone is not
  UTC is compared rightly with the games' times; a row in the old form is counted and named in a gap.
- A test with a stand-in shows the form of the row `interview.py` writes; nothing real is started.
- `python3 tests/evidence_check.py` says 0 changed or missing.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ab.md.
- 2026-12-30, orchestrator: proposed to approved. a follow-up of the kind the owner's answer O27 names (a tool fix or a document that needs no yes), found by QA of the merged batch on Dec 30 with runs in made-up folders; approved under CLAUDE.md (tool fixes and documents are built without asking) and reported to the owner in the questions page, point 26; its paths name no frozen surface of the audit; built under the three-party rule
- 2026-12-31, orchestrator: For the builder, when this ticket changes agents/orchestrator/aggregate.py (Dec 31, a writer and a reviewer of DOC-037, tried in a made-up round): the script's opening text says 'A link where a result file belongs, or on the way to it, is a fault with the field and without it', which is wider than the script: a link at a file that only a branch's record names (the record here changed by hand, `--from-branch`) is neither a fault nor a line (`results_from_branch`). The commands document says it correctly since DOC-037; the opening text should say the same, or the script should name such a link.
