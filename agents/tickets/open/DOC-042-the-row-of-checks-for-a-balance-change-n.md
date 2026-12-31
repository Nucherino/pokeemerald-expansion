---
id: DOC-042
team: docs
owner_team: documentation
title: The row of checks for a balance change no longer says to delete a results file
status: proposed
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: the picture of the rounds after the owner's answers of Dec 31, and follow-ups that reviewers and builders passed on
evidence: `docs/WORKFLOWS.md`, "Which checks for which change", the row "teams, moves, stats, levels" ("delete `agents/results/sim.csv`"), against "Balance" of the same document (a job writes into its own folder; `sim.csv` and `summary.csv` are written by no job); found by the reviewer of DOC-024 on Dec 31
depends_on: -
paths: docs/WORKFLOWS.md
assignee: -
reviewer: -
tests: python3 tests/docs_check.py
tokens: 0
---

## What
The table of checks tells whoever changes a team, a move, a stat or a level to delete
`agents/results/sim.csv`. Since the owner's rule of Dec 30 every simulation is a job that writes into its own
folder, and stored results are held to their bytes by the evidence check: the instruction is out of date and
asks for something the check would fault.

## Expected outcome
The row names what is done today after a balance change: the sets check and a simulator job for the fights
touched.

## Proposed change
Rewrite the row's last part after "Balance" of the same document. No other row changes.

## Accepted when
- The row names only commands and files that exist and agrees with "Balance"; `python3 tests/docs_check.py`
  finds 0 missing paths and 0 stale commands.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bh.md.
