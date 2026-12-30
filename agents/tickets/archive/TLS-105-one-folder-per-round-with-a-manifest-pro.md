---
id: TLS-105
team: tools
owner_team: engineering
title: One folder per round with a manifest, proven on round 4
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
paths: `agents/orchestrator/aggregate.py`, `agents/orchestrator/tests/`, `agents/results/rounds/`, `tests/evidence_check.py` (the new folder may grow), `docs/WORKFLOWS.md`, `docs/README.md`
assignee: orchestrator
reviewer: code-reviewer
tests: agents/orchestrator/tests/test_aggregate.py (14 tests: round 4's stored games read where they lie, and a made-up round with three machines' branches, a job left out and a failed one); aggregate.py r4 --check; tests/evidence_check.py
tokens: 555038
---

## What
The audit's steps 3.6 and 5.4: a round's results are spread over two folders and collected by hand; nothing says whether a round is complete.

## Proposed change
`agents/orchestrator/aggregate.py`: collects a round's jobs, takes the newest try of each, checks that the round is complete and comparable (one commit, one ROM, the planned models), never drops a failed run, writes `agents/results/rounds/ROUND/manifest.json` with every value it cannot know marked `unknown`. Proven on round 4's stored data, read where it lies (no stored file is moved or changed), and on a made-up round of three branches with one job left out.

## Accepted when
- Round 4 goes through it: its manifest lists every stored game, and the audit's expected gaps as gaps.
- The made-up round reports the missing job as missing, and a failed job as failed.
- No file under `agents/saved_runs` or of the earlier results changes (`tests/evidence_check.py`).

## Paths
`agents/orchestrator/aggregate.py`, `agents/orchestrator/tests/`, `agents/results/rounds/`, `tests/evidence_check.py` (the new folder may grow), `docs/WORKFLOWS.md`, `docs/README.md`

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
- 2026-12-29, the orchestrator: tests set to 'agents/orchestrator/tests/test_aggregate.py (10 tests: round 4's stored games read where they lie, and a made-up round with three machines' branches, a job left out and a failed one); aggregate.py r4 --check; tests/evidence_check.py' (it was 'unknown').
- 2026-12-29, the orchestrator: implementing to testing.
- 2026-12-29, the orchestrator: reviewer set to 'code-reviewer' (it was 'unknown').
- 2026-12-29, orchestrator: built it: agents/orchestrator/aggregate.py and agents/results/rounds/r4/ (round.json written after the fact, manifest.json). Round 4: 126 of 126 planned games found with their files, 959 interview answers, 2,186 pictures, all done with 8 Badges; commit, ROM, model, effort, temper, machine, start and end are unknown for every game and are written as unknown; the round is complete and not shown comparable, and --check does not pass it. No stored file changed (evidence_check: 0 changed or missing). Not built: a game's launcher still writes none of those facts (that touches the players' scripts and waits for the owner's word), and run_round.py (the report's draft) is a later step.
- 2026-12-29, the orchestrator: testing to review.
- 2026-12-29, orchestrator: Review: accept with fixes. Must-fix: a game still playing or parked counted as done, and the round's own commit and ROM were never compared. Fixed: a game is done only with state done and its four files not empty, a job only with done and exit code 0; the round's own commit and ROM are compared; a game in another type's folder and a round that plans nothing are faults; a game's own facts are read from its status.json when it holds them (no launcher writes them yet). Outside its paths, its commit also changed agents/README.md.
- 2026-12-30, orchestrator: Second look: accept. Test gap closed: an exit code of false or 0.0 is not 0.
- 2026-12-30, the orchestrator: tests set to 'agents/orchestrator/tests/test_aggregate.py (14 tests: round 4's stored games read where they lie, and a made-up round with three machines' branches, a job left out and a failed one); aggregate.py r4 --check; tests/evidence_check.py' (it was 'agents/orchestrator/tests/test_aggregate.py (10 tests: round 4's stored games read where they lie, and a made-up round with three machines' branches, a job left out and a failed one); aggregate.py r4 --check; tests/evidence_check.py').
- 2026-12-30, orchestrator: QA: ready. The reviewer on the one-line test change: accept.
- 2026-12-30, orchestrator: review to complete. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.
