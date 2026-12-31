---
id: DOC-049
team: docs
owner_team: documentation
title: One sentence of the next session's prompt and the order in the architecture picture
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: the third look's last wording points
evidence: The third look and QA of DOC-039 and DOC-048 (Dec 31; their lines in those tickets' Logs). `docs/NEXT_SESSION.md`, the paragraph on the scripts that exist: it sends a reader to `agents/tickets/BOARD.md` for a ticket's state today, and the board lists open tickets only (`agents/tickets/BOARD.md` ends with the count of closed ones "in CLOSED.md"); it says the register's rows name their time, and only the "Since" rows do; its sentence on QA's own research names no web rules. `docs/ARCHITECTURE.md`, the picture "How a change travels": the box added by DOC-048 draws QA before the orchestrator's review, while QA checks a merged batch (`agents/teams/README.md`, "A round", step 6; `.claude/agents/qa-release.md`); the owner's branch names neither public things nor what costs tokens, nor a change of a rule, a check or the push gate (`CLAUDE.md`, "Who decides").
depends_on: -
paths: docs/NEXT_SESSION.md, docs/ARCHITECTURE.md
assignee: orchestrator
reviewer: code-reviewer
tests: python3 tests/docs_check.py
tokens: 0
---

## What
Two places are a little off after the last corrections. The prompt for the next session names the board as
the place of a ticket's state, which holds for an open ticket only. The architecture picture shows QA one
step too early and leaves three things out of what the owner decides.

## Expected outcome
The prompt names both pages of the ticket tool, says which rows of the register carry a time, and puts QA's
own research under the research guide's web rules. The picture shows the reviewer, then the orchestrator,
then QA on the merged batch, and its owner's branch names what `CLAUDE.md` names.

## Proposed change
Three clauses in `docs/NEXT_SESSION.md`. In `docs/ARCHITECTURE.md` the box of DOC-048 is split in two (the
reviewer before the orchestrator, QA after) and the owner's label gains the missing things.

## Accepted when
- Each new clause is true to the file it names, and no rule of the owner's draft is weaker.
- The picture of `docs/ARCHITECTURE.md` still draws, and each arrow holds against `CLAUDE.md` and the teams' guide.
- `python3 tests/docs_check.py` finds 0 missing paths and 0 stale commands.

## Decided
2026-12-31: complete. QA's ready at d0984785 and the reviewer's accept at 3a288d45; the two files did not change between them


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bm.md.
- 2026-12-31, orchestrator: proposed to approved. a follow-up of documents that changes no rule (the owner's O29): the third look's last wording points
- 2026-12-31, orchestrator: assignee set to 'orchestrator' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. written by the orchestrator itself at the audit's end; the reviewer and QA of the audit's records read it with them
- 2026-12-31, orchestrator: implementing to testing. written by the orchestrator in 3a288d45; the documents' checks pass and the picture draws
- 2026-12-31, code-reviewer: verdict accept for commit 3a288d45d91861223d3ed2d8ac3f0bb05bf3b4db: Review of DOC-049 at 3a288d45: accept; the new clauses hold against ticket.py, risks.md and research.md, and the picture's arrows against CLAUDE.md and the teams' guide; docs_check 0 missing, 0 stale; the picture was not drawn by me.
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review.
- 2026-12-31, qa-release: verdict ready for commit d0984785a88c111514a09c9b9d5389998bbe43ae: QA of DOC-049 at d0984785: ready; the prompt's clauses hold against ticket.py, risks.md and research.md; the picture draws, its order and owner's branch hold; six light checks pass; one wording note ('not in either page').
- 2026-12-31, orchestrator: The two lines above are the reviewer's and QA's own words (the audit's pass 2a, Dec 31; a reviewer and a QA agent that wrote none of it, each in a checkout of its own at d0984785). The two files are the same at 3a288d45 and at d0984785. Their two notes stay notes: the words 'not in either page' in the prompt can be read as the board and the closed list where the register and its generated page are meant; the picture's owner branch says of every finding what CLAUDE.md says of follow-up tickets, which is stricter, not looser.
- 2026-12-31, orchestrator: review to complete. QA's ready at d0984785 and the reviewer's accept at 3a288d45; the two files did not change between them
