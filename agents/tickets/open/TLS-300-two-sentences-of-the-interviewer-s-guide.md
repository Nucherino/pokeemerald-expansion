---
id: TLS-300
team: tools
owner_team: engineering
title: Two sentences of the interviewer's guide have no test: the pause under `--once`, and a changed fault said again
status: proposed
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, Dec 31, 2026: what the last two tool tickets of the day left behind
evidence: QA of TLS-291 (Dec 31, commit 262395a2): with `--once` made to set EVERY = 0 all 38 tests of the class Interviewer and check_interview() still pass; with `UNREADABLE.get(name) != repr(error)` made to `name not in UNREADABLE` too. Both behaviours hold today, tried by hand
depends_on: -
paths: tests/tools_check.py
assignee: -
reviewer: -
tests: python3 -m unittest tests.tools_check.Interviewer
tokens: 0
---

## What
The players' guide says that `agents/players/interview.py --once` keeps the pause of twenty minutes for a game, and that a game's data that
cannot be read is said again when the fault changes. Both are true, and no test would notice if they stopped being true. The first one is
about money: each call is paid.

## Expected outcome
A change that loses one of the two fails a test.

## Proposed change
One case more in two tests of the class Interviewer.

## Accepted when
- A run asked five minutes ago gets no call with `--once`, one asked twenty-one minutes ago does; the test fails when `--once` takes the pause away.
- An unreadable game whose fault changes is said a second time; the test fails when only the game's name is remembered.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-l.md.
