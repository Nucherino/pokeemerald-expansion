---
id: TLS-105
team: tools
title: One folder per round with a manifest, proven on round 4
status: open
needs_owner: no
size: hard
seen: 1
found_by: the owner
evidence: the owner's instructions after the phase 1 report (Dec 29); agents/results/architecture-audit.md, sections 11, 13, 15
tokens: 0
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

## Log
