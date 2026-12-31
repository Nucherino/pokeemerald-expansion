---
id: DOC-044
team: docs
owner_team: engineering
title: What becomes of a proposal that its review rejected or QA found not ready
status: proposed
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: the last follow-ups that reviewers passed on (the interviewer between two sessions, the team digest, a proposal round's guide, one sentence on the standing yes)
evidence: `agents/teams/README.md`, "A proposal round": proposals reach the owner reviewed and checked, and no sentence says what happens to one the reviewer rejected or QA found not ready (dropped, sent back to its lead, or shown to the owner with the reasons); `agents/orchestrator/workflows/README.md` is silent too; found when TLS-258 was reviewed on Dec 31
depends_on: -
paths: agents/teams/README.md, agents/orchestrator/workflows/README.md, agents/orchestrator/workflows/proposal-round.js
assignee: -
reviewer: -
tests: python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py
tokens: 0
---

## What
In a proposal round a reviewer and QA read every proposal before the owner sees it. The guide does not say
what becomes of one they turn down. Without a rule the owner cannot know whether an idea they never saw was
weak or was only written badly. It is the owner's choice, because it decides which ideas reach them.

## Expected outcome
One rule, written in the teams' guide and followed by the round's script: what happens to a turned-down
proposal, and where the owner can see it.

## Proposed change
The owner picks one: (1) the usual practice: a turned-down proposal goes back to its lead once with the
reasons, and one turned down a second time is listed for the owner as "turned down, with the reasons" and
not filed; (2) the best fit here: no second try; it is listed for the owner in the round's report with the
reviewer's reasons and not filed, and the owner may ask for it; (3) it is dropped and only counted. The
guide and the round's script then say and do that.

## Accepted when
- The owner's answer is recorded on this ticket, dated.
- "A proposal round" in the teams' guide and the script's guide say the rule in one sentence each, and the
  script's result names each turned-down proposal with its reasons (or its count, under option 3).
- `python3 agents/orchestrator/check_config.py` and `python3 tests/docs_check.py` pass (the two checks the
  round's script was accepted with, TLS-258).

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bi.md.
- 2026-12-31, orchestrator: tests set to 'python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py' (it was 'python3 tests/docs_check.py; python3 tests/tools_check.py').
- 2026-12-31, orchestrator: section 'Accepted when' written.
