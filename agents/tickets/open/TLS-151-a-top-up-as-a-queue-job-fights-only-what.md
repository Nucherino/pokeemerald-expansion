---
id: TLS-151
team: tools
owner_team: balance
title: A top-up as a queue job fights only what is new
status: approved
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, balance: BAL-F2 and BAL-O2 (partly: the verifier's corrections), and the verifier's missed point on packed result files
depends_on: TLS-150, TLS-121
paths: agents/orchestrator/run_job.py, agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_run_job.py, agents/orchestrator/tests/test_scheduler.py
assignee: -
reviewer: -
tests: python3 -m unittest discover -s agents/orchestrator/tests
tokens: 0
---

## What
A top-up adds fights to an earlier run and skips what the earlier result file holds. A queue job may write only
into its own folder, so the earlier file is not there unless a hand puts it there; and the stored result files are
packed (`.csv.gz`) while the stored top-up lines name a plain `.csv`, so a rerun finds nothing to skip. One stored
line asks for 63 fights to add 3.

## Expected outcome
A top-up job names the earlier results it builds on, and fights only what they lack.

## Proposed change
A job may name earlier result files of its own round with their sha1. `run_job.py` copies each into the job's
folder before the start (unpacked where it is packed), and only when its sha1 is the one named; the queue checks
the names as it checks every other word. A job without the field runs as today.

## Accepted when
- A test with a made-up round: the second job's file holds the first job's rows, and its command is asked only
  for the new ones; a wrong sha1 refuses the job before anything is written.
- No stored result changes; `python3 tests/evidence_check.py` passes.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-150, TLS-121' (it was '-').
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: From QA of DOC-019 (Dec 30, code read only): a top-up line moved into a new job's folder fights that cell again from zero (`agents/sim/calibration/plan.py`, line 24, counts what the folder already holds); `data.py` counts each fight once, so only time is lost, no fight is counted twice. The builder of TLS-150 says the same of its script: a top-up job fights all of `-n`.
