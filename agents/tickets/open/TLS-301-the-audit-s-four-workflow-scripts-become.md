---
id: TLS-301
team: tools
owner_team: engineering
title: The audit's four workflow scripts become tools of the repository
status: proposed
resume: -
priority: low
needs_owner: yes
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, Dec 31, 2026: the part of TLS-256 that is not built today
evidence: TLS-256 (approved by the owner on Dec 31, 12:26 UTC, with ten others) names them beside the helpers in Python; `agents/results/audit-dec30/tools/README.md` says of them that the texts that describe the machine are the audit's and must be written anew
depends_on: -
paths: agents/orchestrator/workflows/, agents/orchestrator/README.md
assignee: -
reviewer: -
tests: python3 tests/docs_check.py
tokens: 0
---

## What
The audit ran its tickets with scripts for the Workflow tool: one ticket from its builder to its documents, a documents ticket in parts and in
lanes, and QA of a batch. They are stored as records. TLS-256 brings the helpers in Python into the repository; these four are left out of it.

## Expected outcome
A session that has the owner's word for the Workflow tool can run many tickets side by side with a script of the repository instead of a
record it first has to rewrite.

## Proposed change
`ticket-line.js` (with the two scripts it starts), `doc-parts.js`, `doc-lanes.js` and `qa-batch.js` in `agents/orchestrator/workflows/`, with the
session's folders and the text on the machine as arguments, each tried with stand-ins as `proposal-round.js` was, and described in the folder's guide.

## Accepted when
- Each script runs with `dry` agents and returns its fixed form; a missing argument is named and ends the run before an agent starts.
- The folder's guide describes the arguments of each; `python3 tests/docs_check.py` finds nothing.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-m.md.
