---
id: TLS-251
team: tools
owner_team: engineering
title: The guard over paid work: what the players' starters load beyond the files it names
status: proposed
resume: -
priority: low
needs_owner: yes
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 31: the last follow-ups, from the reviews of TLS-218, TLS-219 and TLS-230, the writers and reviewers of DOC-018, and the audit's own way of working
evidence: the review of TLS-218 (Dec 31; its Log) and the review of DOC-018's last corrections (Dec 31; its Log): `agents/players/interview.py`, lines 25 and 26, puts `agents/mcp` on the module path and imports `play.common` (so `agents/mcp/play/common.py` and `agents/mcp/play/__init__.py` run in a guarded starter), and no guard of `agents/config/test-routing.yaml` names either (the reviewers asked the gate's own pattern function: an empty list for both); a new package `agents/players/backup/__init__.py` would be loaded in place of the guarded `backup.py` and asks no guard either. The owner named exactly four files for this guard on Dec 30 (the ledger of the audit, section 4, rows O52 and O67), so widening it is the owner's
depends_on: -
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md, docs/WORKFLOWS.md
assignee: -
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing test_pre_push test_reference; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
The push gate asks a second party's word when a file changes that decides whether paid work may start, or
that starts it. Since TLS-218 it names fourteen files. Two things a guarded starter loads are still outside:
the shared names and tables of the play tools, which the interviewer imports directly, and a folder that
could take the place of the backup script. Both sets of documents say so openly since DOC-018.

## Expected outcome
The owner decides whether the guard grows again, and how far: the two named files, the whole folder of the
play tools that a starter imports, or nothing (the limit stays written where it is).

## Proposed change
If the owner says yes: the guard `approvals` gains the lines the owner chose, the test that holds the list
follows, the generated page is written again by its script, and the commands document's list and the two
sets' sentences on what the guard does not name are corrected in the same commit (their writers are told).

## Accepted when
- The owner's choice is recorded on this ticket with its date.
- The test that holds the guard's list fails on the table before and passes after; old against new over all
  tracked paths: only the chosen paths gain the guard, no check is lost.
- A second party's word is recorded for the guards `gate` and `approvals` at the push.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bd.md.
