---
id: DOC-058
team: docs
owner_team: engineering
title: The next session's prompt and the handoff say what is done and begin with the game
status: review
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: Two documents of the audit's second close-out (Dec 31, 2026)
evidence: agents/results/audit-dec30/ledger.md
depends_on: -
paths: docs/NEXT_SESSION.md, docs/HANDOFF.md, docs/README.md, agents/orchestrator/workflows/README.md, agents/work/ideas-1/campaign-brief.md, agents/work/ideas-1/next-steps.md
assignee: the orchestrator
reviewer: code-reviewer
tests: python3 tests/docs_check.py
tokens: 0
---

## What
`docs/NEXT_SESSION.md` still asks the next session for the audits and the research that were done on Dec 31, and it
puts ten questions to the owner that are answered since 12:43 UTC. `docs/HANDOFF.md` describes the morning.

## Expected outcome
The next session reads for half an hour and then works on the campaign, with the findings, the answers and the tools
of Dec 31 in hand.

## Proposed change
The prompt written anew on the owner's own draft: its order and its rules kept, what is done taken out, the owner's
later answers built in, the findings team by team, and the way from three directions to the owner's choice. The
handoff's start block, its tools and its lists brought to the audit's end. The workflow guide says which steps ran for
real, and that a round's question for players must make sense at any point of the game.

## Accepted when
- Two readers who did not write it find no wrong path, command, number or quote left, and no sentence that allows more
  than the owner's words do.
- `python3 tests/docs_check.py` names no missing path.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-g.md.
- 2026-12-31, orchestrator: proposed to approved. a ticket of documents that changes no rule; the owner's word of Dec 31, 12:12 UTC asks for these files
- 2026-12-31, orchestrator: assignee set to 'the orchestrator' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. the prompt's draft is written; the handoff follows
- 2026-12-31, orchestrator: paths set to 'docs/NEXT_SESSION.md, docs/HANDOFF.md, docs/README.md, agents/orchestrator/workflows/README.md, agents/work/ideas-1/campaign-brief.md, agents/work/ideas-1/next-steps.md' (it was 'docs/NEXT_SESSION.md, docs/HANDOFF.md, docs/README.md, agents/orchestrator/workflows/README.md').
- 2026-12-31, orchestrator: implementing to testing. the points of its reader's second look are in; the last numbers and a third look come
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review. its reader looks a third time when the last numbers are in
