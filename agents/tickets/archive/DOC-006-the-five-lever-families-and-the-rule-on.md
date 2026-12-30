---
id: DOC-006
team: docs
owner_team: documentation
title: The five lever families and the rule on who starts agents, the same in every document
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: 2026-12-29: Keep the D7 five-family balance terminology consistent in external documentation without casually modifying hashed simulator components.
size: small
seen: 1
found_by: the owner
evidence: the owner's instructions after the phase 1 report (Dec 29); agents/results/architecture-audit.md, sections 11, 13, 15
depends_on: -
paths: agents/sim/README.md, agents/teams/README.md, agents/teams/balance.md, docs/WORKFLOWS.md, docs/HANDOFF.md
assignee: orchestrator
reviewer: code-reviewer
tests: python3 tests/docs_check.py; python3 tests/evidence_check.py; sha1 of agents/sim/sim.py and agents/sim/real_teams.py unchanged
tokens: 555038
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

## Decided
2026-12-30: complete. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.

## Log
- 2026-12-29, the orchestrator: the owner's yes of 2026-12-29 recorded: "Keep the D7 five-family balance terminology consistent in external documentation without casually modifying hashed simulator components."
- 2026-12-29, the orchestrator: depends_on set to '-' (it was 'unknown').
- 2026-12-29, the orchestrator: priority set to 'normal' (it was 'unknown').
- 2026-12-29, the orchestrator: discovered to analyzed.
- 2026-12-29, the orchestrator: analyzed to proposed.
- 2026-12-29, the orchestrator: proposed to approved.
- 2026-12-29, the orchestrator: paths set to 'agents/sim/README.md, agents/teams/README.md, agents/teams/balance.md, docs/WORKFLOWS.md, docs/HANDOFF.md' (it was '`docs/`, `agents/teams/`, `agents/README.md`, `agents/sim/README.md`').
- 2026-12-29, the orchestrator: assignee set to 'orchestrator' (it was 'unknown').
- 2026-12-29, the orchestrator: approved to implementing.
- 2026-12-29, the orchestrator: tests set to 'python3 tests/docs_check.py; python3 tests/evidence_check.py; sha1 of agents/sim/sim.py and agents/sim/real_teams.py unchanged' (it was 'unknown').
- 2026-12-29, the orchestrator: implementing to testing.
- 2026-12-29, the orchestrator: reviewer set to 'code-reviewer' (it was 'unknown').
- 2026-12-29, the orchestrator: Built: the five families are stated in agents/sim/README.md, The switches, with each family's switches and the older words (the Dec 28 brief, BAL-029, calibration/pacing.py's lever 5) explained and left as written; the balance brief, the commands document and the handoff point there. agents/teams/README.md has the owner's rule on how many agents a kind of work may start, and step 6 of a round names the reviewer, the checks before dev and QA. No file of the experiment hash and nothing under agents/sim/calibration/ changed.
- 2026-12-29, the orchestrator: testing to review.
- 2026-12-29, orchestrator: Review: accept. One sentence corrected after it: the first line of calibration/pacing.py says lever 5 and does not count four.
- 2026-12-30, orchestrator: Second look: accept.
- 2026-12-30, orchestrator: review to complete. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.
