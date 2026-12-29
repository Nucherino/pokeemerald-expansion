---
id: TLS-106
team: tools
owner_team: engineering
title: The balanced draw of players, and a digest of interview answers proven on round 4
status: approved
resume: -
priority: normal
needs_owner: no
owner_yes: 2026-12-29: Build the centralized ticket system, resource configuration, locks, scheduler dry-run, collection system, testing routing, pre-push gate and evidence aggregation.
size: normal
seen: 1
found_by: the owner
evidence: the owner's instructions after the phase 1 report (Dec 29); agents/results/architecture-audit.md, sections 11, 13, 15
depends_on: -
paths: `agents/orchestrator/draw.py`, `agents/orchestrator/digest.py`, `agents/orchestrator/tests/`, `agents/results/rounds/`, `docs/WORKFLOWS.md`
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
The audit's steps 5.2 and 5.3 (the part without a model): a game's temper follows from its type and starter; interview answers are read by hand.

## Proposed change
`agents/orchestrator/draw.py`: a seeded, balanced draw for a fleet of 54 games with the counts of the audit's section 13. `agents/orchestrator/digest.py`: reads the stored answers of round 4 and writes counts by Badge, type and theme; the twelve scaled questions are written down as a proposal for the owner and asked of nobody.

## Accepted when
- The draw's tests: every count of section 13, the same seed gives the same draw, another seed another.
- Round 4's stored answers go through the digest, and their number is reported as found.
- Nothing about novice or expert players is built.

## Paths
`agents/orchestrator/draw.py`, `agents/orchestrator/digest.py`, `agents/orchestrator/tests/`, `agents/results/rounds/`, `docs/WORKFLOWS.md`

## Log
- 2026-12-29, the orchestrator: the owner's yes of 2026-12-29 recorded: "Build the centralized ticket system, resource configuration, locks, scheduler dry-run, collection system, testing routing, pre-push gate and evidence aggregation."
- 2026-12-29, the orchestrator: depends_on set to '-' (it was 'unknown').
- 2026-12-29, the orchestrator: priority set to 'normal' (it was 'unknown').
- 2026-12-29, the orchestrator: discovered to analyzed.
- 2026-12-29, the orchestrator: analyzed to proposed.
- 2026-12-29, the orchestrator: proposed to approved.
