---
id: TLS-126
team: tools
owner_team: engineering
title: The agents' cost by model, and labels that name several tickets
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, findings cost-1 and cost-4 (confirmed) and the verifier's "missed" 2
depends_on: TLS-117
paths: agents/orchestrator/agent_cost.py, agents/orchestrator/tests/test_agent_cost.py
assignee: coder-12
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests
tokens: 0
---

## What
`agent_cost.py` adds the weighted tokens of Opus, Sonnet, Haiku and Fable agents as if they cost the same, also
within one ticket's row, while `agents/teams/README.md` says the rule for coders changes on these numbers. A
label that names several tickets in a short form ("TLS-097..106", "TLS-097, 098") books the whole cost to the
first. An agent that has waited on a command for more than two minutes is counted as finished.

## Expected outcome
The table shows the tokens of each model apart, a label that names several tickets is shared out or marked, and
an agent whose last message is a call without a result is marked as still running.

## Proposed change
- A line for each model under the sum, in the table and in `--json`; `--by-ticket` shows each model's part of a
  ticket's row. No prices are invented: the tokens are shown by model, not turned into money.
- Labels that name several tickets in the short forms above are shared out evenly, like a label that names them
  in full, or marked "not shared out" when the form is not understood.
- A transcript whose last message is a tool call with no result gets the note the tool gives a running agent.

## Accepted when
- One test for each line above that fails on today's script.
- Every test of `agents/orchestrator/tests` passes.

## Decided
2026-12-30: complete. built by a coder (829a1884), accepted by a code-reviewer that did not build it, found ready by QA in its own checkout; merged as 092d367e. The sentence QA found too wide is corrected by the orchestrator in the documents


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix found by the audit of Dec 30 and confirmed by a verifier that did not find it; no decision about the game or about paid work
- 2026-12-30, orchestrator: decision before the build: no cost is shared out between tickets. A short form (a range like TLS-097..106, a list like 'TLS-097, 098') is read as the ids it names, and the label gets the row '(several: ...)' that a label naming them in full gets today; a form that is not understood is marked 'not shared out' and booked to no ticket. The orchestrator's own row (TLS-117) stays apart
- 2026-12-30, orchestrator: assignee set to 'coder-12' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, code-reviewer: built by coder-12 (829a1884): a line for each model family under the sum and under a row with several, the parts under models with --json, short forms read (a range, a list), the row (not shared out), the note for a call without a result; 11 new tests (59), one earlier test renamed and extended. Review: accept; four one-line breaks each failed a test; sums by hand on made-up transcripts of two families matched; only the two files changed. Its should-fix (forms such as TLS-097-98 or 'and/or 098' are booked to the first ticket) is decided by the orchestrator as it is built: the tool writes every id with three digits, so a shorter number after an id is a count ('TLS-110, 3 findings'), and docs/WORKFLOWS.md now says so; the first lines of agent_cost.py say 'its further numbers in three digits'. Notes kept: a range has no size limit; with tiny made-up numbers a family's part can be -1 by rounding. Merged as 092d367e with the text for docs/WORKFLOWS.md, section Tickets. After the merge: test_agent_cost.py 59 OK, docs_check 0 faults, and a run over this session's own records gives the family lines (the rows add up to the sum)
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of the merged commit 092d367e, read at 55f1ed44 in a checkout of its own: READY. No must-fix. 59 tests OK; made-up transcripts with two families, both kinds of cache and the session's row matched sums done by hand, but for rounding (a family's part can differ by one token from its own weight; the parts add up to the row). Should-fix: the sentence in docs/WORKFLOWS.md, 'Tickets', and the script's first lines say more than the script does: a label such as 'TLS-097 and/or 098' or 'TLS-097 (098)' is booked wholly to the first ticket, not to '(not shared out)'.
- 2026-12-30, orchestrator: review to complete. built by a coder (829a1884), accepted by a code-reviewer that did not build it, found ready by QA in its own checkout; merged as 092d367e. The sentence QA found too wide is corrected by the orchestrator in the documents
- 2026-12-30, orchestrator: After QA: the sentence in docs/WORKFLOWS.md, 'Tickets', and the script's first lines now say exactly which forms go to '(not shared out)' (two dots before a number that is no ticket's, a range that runs backwards, an arrow, a bar, a semicolon or a word such as 'to' before three digits) and that any other word before a further number is not read: such an agent is booked to the first ticket alone. Only words changed: test_agent_cost.py 59 tests OK.
