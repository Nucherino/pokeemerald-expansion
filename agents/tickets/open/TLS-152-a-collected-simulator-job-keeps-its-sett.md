---
id: TLS-152
team: tools
owner_team: balance
title: A collected simulator job keeps its settings file, and the manifest sets the jobs side by side
status: approved
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, balance: BAL-F4 and BAL-O3 (partly: the verifier's corrections), BAL-F6
depends_on: TLS-134
paths: agents/orchestrator/aggregate.py, agents/orchestrator/tests/test_aggregate.py
assignee: -
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_aggregate.py; python3 agents/orchestrator/aggregate.py r4 --check
tokens: 0
---

## What
`sim.py` writes a settings file beside its results. The collection from a machine's branch (TLS-111) takes the
results and leaves that file, so a collected run loses its expanded settings and the hash of its seeds. Nothing
sets two jobs' configurations side by side.

## Expected outcome
Every collected table can be told apart by ROM and configuration and fought again from its settings.

## Proposed change
The collection also takes the settings file beside each result file; the manifest lists each simulator job's
configuration hash and ROM; `--check` reports jobs of one lever setting that differ in configuration or ROM (not
jobs of different settings, which differ on purpose).

## Accepted when
- A test with made-up branches: the settings file arrives, the manifest lists hash and ROM, and two jobs of one
  setting with different ROMs are a GAP.
- `python3 agents/orchestrator/aggregate.py r4 --check` prints what it prints today.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-134' (it was '-').
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
