---
id: DOC-045
team: docs
owner_team: documentation
title: The commands document says that a yes for one job also serves once the standing yes is over
status: proposed
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: the last follow-ups that reviewers passed on (the interviewer between two sessions, the team digest, a proposal round's guide, one sentence on the standing yes)
evidence: `docs/WORKFLOWS.md`, "Balance": "a later job needs a new dated yes, which the owner gives by renewing the standing one"; the third reviewer of DOC-040 at 7804da21 on Dec 31: the sentence reads as the only way, and a yes for one job would serve as well
depends_on: -
paths: docs/WORKFLOWS.md
assignee: -
reviewer: -
tests: python3 tests/docs_check.py
tokens: 0
---

## What
The paragraph on the standing yes for simulator jobs says how a job is approved after its last day, and
names only one of the two ways the owner has.

## Expected outcome
A reader knows that after the last day a job needs a new dated yes, which is either a renewed standing yes
or a yes for that one job.

## Proposed change
The sentence in "Balance" names both.

## Accepted when
- The sentence names both ways, and nothing else in the paragraph changes.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bi.md.
