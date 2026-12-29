---
id: DOC-006
team: docs
title: The five lever families and the rule on who starts agents, the same in every document
status: open
needs_owner: no
size: small
seen: 1
found_by: the owner
evidence: the owner's instructions after the phase 1 report (Dec 29); agents/results/architecture-audit.md, sections 11, 13, 15
tokens: 0
---

## What
The owner: keep the five lever families of Dec 29 (availability; mentor guidance; move and TM progression; boss construction and progression; boss AI strategy; levels are a measured dimension, not a sixth lever) consistent in the documents, without changing hashed simulator files. And: a rule for how many agents a kind of work may start.

## Proposed change
The documents outside the simulator's hashed files name the five families the same way and say where the calibration folder's older words differ. `agents/teams/README.md` gets the owner's rule on delegation (script work without agents; one lead per team in a normal round; all four teams with prepared summaries in a full review; the whole fleet only for a major play test).

## Accepted when
- `tests/docs_check.py` passes; no file of the experiment hash and no stored calibration result changes (`tests/evidence_check.py`).
- One document states the five families; the others point to it.

## Paths
`docs/`, `agents/teams/`, `agents/README.md`, `agents/sim/README.md`

## Log
