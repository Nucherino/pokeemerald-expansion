---
id: DOC-032
team: docs
owner_team: documentation
title: The teams' guide says who counts toward the three that build at once
status: implementing
resume: -
priority: low
needs_owner: yes
owner_yes: 2026-12-30: B (best fit): three coders, plus document writers beside them when their files don't overlap. (The owner's "3) B" of Dec 30, 16:25 UTC, to the orchestrator's question of 16:21 UTC, "How many agents build at once (CLAUDE.md says three coders)"; the audit's ledger, section 4, O31.)
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from the owner's answers of 16:25 UTC
evidence: the owner's answer of Dec 30, 16:25 UTC ("3) B") to point 27 of `agents/results/audit-dec30/owner-questions-2.md` (the ledger of the audit, section 4, O31); `agents/teams/README.md`, "A round's steps", step 5 ("three at most on one machine"); `CLAUDE.md`, "Rules for the teams" ("at most three at once, and side by side only when their tickets' paths do not overlap"); in the audit three coders worked at times beside one to three writers of documents, each in a worktree of its own on files no other touched (the ledger's log)
depends_on: -
paths: agents/teams/README.md
assignee: doc-keeper-106
reviewer: -
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
`CLAUDE.md` and the teams' guide say that at most three coders work at once. Neither says whether a coder that
puts a review's findings right counts, nor whether a writer of documents does. In the audit of Dec 30 three
coders worked at times beside one to three writers, and the orchestrator counted a fixer as a coder and a writer
not. The owner was asked and chose: "three coders, plus document writers beside them when their files don't
overlap."

## Expected outcome
The teams' guide says who counts toward the three, in the owner's sense, so that the next orchestrator does not
have to decide it again.

## Proposed change
- `agents/teams/README.md`, where it gives the limit of three: a coder that puts a review's findings right is one
  of the three; writers of documents work beside the coders while no file of theirs is a coder's or another
  writer's; reviewers and QA change nothing and are not counted.
- `CLAUDE.md` is not changed by this ticket: its sentence holds as it stands.

## Accepted when
- The guide says the three points, and no other page says otherwise (the pages that give the limit are named in
  the ticket's Log with what each says).
- `python3 tests/docs_check.py` ends with 0 missing paths and 0 stale commands.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ai.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "B (best fit): three coders, plus document writers beside them when their files don't overlap. (The owner's "3) B" of Dec 30, 16:25 UTC, to the orchestrator's question of 16:21 UTC, "How many agents build at once (CLAUDE.md says three coders)"; the audit's ledger, section 4, O31.)"
- 2026-12-30, the orchestrator: proposed to approved. The owner's choice of Dec 30 (O31): three coders, and writers of documents beside them while their files do not overlap.
- 2026-12-30, the orchestrator: assignee set to 'doc-keeper-106' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
