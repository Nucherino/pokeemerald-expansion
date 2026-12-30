---
id: TLS-106
team: tools
owner_team: engineering
title: The balanced draw of players, and a digest of interview answers proven on round 4
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: 2026-12-29: Build the centralized ticket system, resource configuration, locks, scheduler dry-run, collection system, testing routing, pre-push gate and evidence aggregation.
size: normal
seen: 1
found_by: the owner
evidence: the owner's instructions after the phase 1 report (Dec 29); agents/results/architecture-audit.md, sections 11, 13, 15
depends_on: -
paths: agents/orchestrator/draw.py, agents/orchestrator/digest.py, agents/orchestrator/tests/test_draw.py, agents/orchestrator/tests/test_digest.py, agents/config/questions.proposed.yaml, agents/results/rounds/r4/interviews.json, docs/WORKFLOWS.md, agents/README.md
assignee: orchestrator
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests (test_draw.py: 8 tests, test_digest.py: 5 tests); python3 agents/orchestrator/digest.py r4 --check; python3 tests/docs_check.py; python3 tests/evidence_check.py
tokens: 555038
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

## Decided
2026-12-30: complete. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.

## Log
- 2026-12-29, the orchestrator: the owner's yes of 2026-12-29 recorded: "Build the centralized ticket system, resource configuration, locks, scheduler dry-run, collection system, testing routing, pre-push gate and evidence aggregation."
- 2026-12-29, the orchestrator: depends_on set to '-' (it was 'unknown').
- 2026-12-29, the orchestrator: priority set to 'normal' (it was 'unknown').
- 2026-12-29, the orchestrator: discovered to analyzed.
- 2026-12-29, the orchestrator: analyzed to proposed.
- 2026-12-29, the orchestrator: proposed to approved.
- 2026-12-29, the orchestrator: paths set to 'agents/orchestrator/draw.py, agents/orchestrator/digest.py, agents/orchestrator/tests/test_draw.py, agents/orchestrator/tests/test_digest.py, agents/config/questions.proposed.yaml, agents/results/rounds/r4/interviews.json, docs/WORKFLOWS.md, agents/README.md' (it was '`agents/orchestrator/draw.py`, `agents/orchestrator/digest.py`, `agents/orchestrator/tests/`, `agents/results/rounds/`, `docs/WORKFLOWS.md`').
- 2026-12-29, the orchestrator: assignee set to 'orchestrator' (it was 'unknown').
- 2026-12-29, the orchestrator: approved to implementing.
- 2026-12-29, the orchestrator: tests set to 'python3 -m unittest discover -s agents/orchestrator/tests (test_draw.py: 7 tests, test_digest.py: 5 tests); python3 agents/orchestrator/digest.py r4 --check; python3 tests/docs_check.py; python3 tests/evidence_check.py' (it was 'unknown').
- 2026-12-29, the orchestrator: implementing to testing.
- 2026-12-29, the orchestrator: reviewer set to 'code-reviewer' (it was 'unknown').
- 2026-12-29, the orchestrator: Built: draw.py (seeded, balanced; forty seeds tested against every count; today's rule fails its check with 24 faults), digest.py (round 4: 959 answers, the manifest's number, none unread; 139 of 194 answers about how a fight looked are second-hand), the twelve scaled questions as a proposal no script reads. The launcher does not read a draw yet. Nothing for novice or expert players.
- 2026-12-29, the orchestrator: testing to review.
- 2026-12-29, orchestrator: Review: accept with fixes, now made: the seed printed for an empty seed; a seed that is not UTF-8 is a refusal; tests for the last check before a draw is given out and for a type with four games; the guide no longer says travel follows from type and starter today (it does only with TRAVEL=mixed), and says the 139 is a floor.
- 2026-12-30, orchestrator: Second look: accept.
- 2026-12-30, the orchestrator: tests set to 'python3 -m unittest discover -s agents/orchestrator/tests (test_draw.py: 8 tests, test_digest.py: 5 tests); python3 agents/orchestrator/digest.py r4 --check; python3 tests/docs_check.py; python3 tests/evidence_check.py' (it was 'python3 -m unittest discover -s agents/orchestrator/tests (test_draw.py: 7 tests, test_digest.py: 5 tests); python3 agents/orchestrator/digest.py r4 --check; python3 tests/docs_check.py; python3 tests/evidence_check.py').
- 2026-12-30, orchestrator: review to complete. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.
