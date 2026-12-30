---
id: DOC-022
team: docs
owner_team: engineering
title: The pool machine's brief says how to get the commit, and the fleet's brief has the numbers the queue has
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-up tickets from the four group audits, the seat probe, and the reviews of the gate's and the check machines' tickets
evidence: agents/results/audit-dec30/audit/groups.json (the caretaker group's finding 3: `agents/orchestrator/WORKER.md` gives no checkout commands; `agents/teams/fleet_machine.md` says about 19 machines, the queue has 18 slots and the approval of Dec 30 allows 5)
depends_on: -
paths: agents/orchestrator/WORKER.md, agents/players/fleet_machine.md
assignee: doc-keeper-39
reviewer: -
tests: python3 tests/docs_check.py; python3 agents/orchestrator/scheduler.py status
tokens: 0
---

## What
A pool machine's brief tells it to run `run_job.py` for the job it was given, but not how to get the job's
commit into its checkout; the check machines' brief (`CHECKER.md`, TLS-114) has those steps. The fleet's brief
gives a number of machines that neither the queue's slots nor the approval in force has.

## Expected outcome
A pool machine can follow its brief from a fresh checkout to the job's start without a guess, and no brief names
a number of machines that a file of the repository contradicts.

## Proposed change
- `WORKER.md`: the fetch and checkout of the job's commit, as `CHECKER.md` has them, and what the machine does
  when the commit is not there.
- `fleet_machine.md`: the number of machines points to `agents/config/resources.yaml` (slots, and `spending`)
  and gives none of its own.

## Accepted when
- Every command in both briefs exists with its options (`--help` of the script, or its parser), read by the
  reviewer; no step starts a job, a session or a player.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-l.md.
- 2026-12-30, orchestrator: paths set to 'agents/orchestrator/WORKER.md, agents/players/fleet_machine.md' (it was 'agents/orchestrator/WORKER.md, agents/teams/fleet_machine.md').
- 2026-12-30, orchestrator: The paths named `agents/teams/fleet_machine.md`, a file that never existed: the fleet machine's brief is `agents/players/fleet_machine.md`. Put right before the approval.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: assignee set to 'doc-keeper-39' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
