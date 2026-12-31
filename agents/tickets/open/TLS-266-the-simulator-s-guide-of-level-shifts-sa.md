---
id: TLS-266
team: tools
owner_team: balance
title: The simulator's guide of level shifts says what the script rewrites
status: proposed
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: the picture of the rounds after the owner's answers of Dec 31, and follow-ups that reviewers and builders passed on
evidence: `agents/sim/rival_shift.py`, the first line of its docstring ("Set the rival's, Wally's and the League's level shifts"), against `agents/sim/README.md`, the row of `rival_shift.py` ("rewrite the League's level shifts, not the rival's or Wally's"); found by the reviewer of DOC-024 on Dec 31
depends_on: -
paths: agents/sim/rival_shift.py
assignee: -
reviewer: -
tests: python3 agents/sim/check_sets.py
tokens: 0
---

## What
The script's own first line says it sets the rival's, Wally's and the League's shifts; the simulator's guide
and the commands document say it rewrites the League's only. One of the two is out of date. The file belongs
to the simulator; the audit of Dec 30 and 31 changed none of its files.

## Expected outcome
The script's first line and the guides say the same, and it is what the code does.

## Proposed change
Read what the script rewrites, correct the docstring (or the guides, if they are the ones that are wrong),
together with the next change of the simulator that moves its fingerprint anyway (the owner's choice of Dec
30 for such changes).

## Accepted when
- The docstring, the guide's row and the commands document agree with what the code rewrites; a reviewer has
  read the code path that writes.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bh.md.
