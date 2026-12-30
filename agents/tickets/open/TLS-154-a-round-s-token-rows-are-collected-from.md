---
id: TLS-154
team: tools
owner_team: player-experience
title: A round's token rows are collected from every machine
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, player-experience: PLA-F5 and PLA-O5 (partly: no existing ticket covers it), ART-F6
depends_on: TLS-152
paths: agents/orchestrator/aggregate.py, agents/orchestrator/tests/test_aggregate.py
assignee: coder-96
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_aggregate.py; python3 agents/orchestrator/aggregate.py r4 --check
tokens: 0
---

## What
A round's cost is an estimate. The players' rows of `playthrough_runs.csv` reach the repository only when a
machine's branch is merged by hand, the interviewers' file was never stored, and the caretakers' tokens (41% of
round 4's Haiku players) are counted by no script. Round 5's players are "not totalled".

## Expected outcome
A round's manifest totals the tokens of its players, interviewers and caretakers from files, per machine and per
model family.

## Proposed change
The collection takes each machine's rows of the two token files from its branch; the manifest totals them and
names every machine without rows as a GAP. Where a caretaker's tokens are recorded nowhere, the manifest says so
instead of leaving them out.

## Accepted when
- A test with two made-up branches: the totals are the sums of the rows, and a machine without rows is a GAP.
- No stored row of the two tables of games changes; `python3 tests/evidence_check.py` passes.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-152' (it was '-').
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, orchestrator: For this ticket's builder, from the second look at TLS-152 (Dec 30), which changes the same script before it: a job record (not a settings file) that is nested too deep would probably still end the collection in a traceback, because `command_of` and `tries_of` do not catch RecursionError; and one line of `runs_in` (the depth line) fails no test when it is taken out.
- 2026-12-30, orchestrator: From QA of TLS-152 (qa-release, at 8f013533), for the builder: (1) in aggregate.py's reading of a job's settings file (runs_in), a file with one run on another ROM and a second run with a bad config reads 'unknown': comparable yes, --check 0, only the general gap line; (2) a job whose command is spelled ./agents/sim/sim.py gets no simulator entry and needs no settings file (complete yes), while the planner writes agents/sim/sim.py. Say for each whether this ticket's change covers it; if it does not and it is small, build it with a test, else name it as left.
- 2026-12-30, the orchestrator: assignee set to 'coder-96' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
