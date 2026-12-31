---
id: TLS-214
team: tools
owner_team: engineering
title: The page of the ticket states also follows the rule that says what a document is
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from an accident on the orchestrator's machine and from five reviews
evidence: TLS-172's Log (Dec 30): the reviewer's note and the orchestrator's decision (2); `agents/orchestrator/reference.py` keeps a fingerprint of `ticket.py`'s `move()` (`MOVE_SHA256`) and of `set_field()`, not of `documents_only()` or of the lists it reads; `docs/ops/reference/ticket-states.md` says which tickets close without QA's `ready`
depends_on: -
paths: agents/orchestrator/reference.py, agents/orchestrator/tests/test_reference.py, docs/ops/reference/ticket-states.md
assignee: coder-209
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_reference test_tickets; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
Since TLS-172 a ticket closes without QA's `ready` only when every one of its paths is a document or a record,
and `documents_only()` in `agents/tickets/ticket.py` says what those are. The generated page of the ticket
states repeats that in a sentence. The script that writes the page notices a change of `move()` by its
fingerprint; a change of `documents_only()` or of its lists would leave the page's sentence stale, and no
check would say so.

## Expected outcome
A change of what counts as a document or a record makes `reference.py --check` fail until the page's sentence
has been read again and the fingerprint renewed, as it does for `move()` today.

## Proposed change
`agents/orchestrator/reference.py`: one fingerprint more, over `documents_only()` and the names it reads, with
its row in the test that holds the fingerprints to the code (`test_reference.py`). The page itself changes only
if its sentence is found untrue when read against the function. No rule of the ticket tool changes.

## Accepted when
- A changed `documents_only()` (a made-up edit in a test) makes the check fail with a line that names it.
- On the repository: "6 reference pages checked, 0 differ".

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ap.md.
- 2026-12-30, orchestrator: Filed from TLS-172's reviewer (its note, Dec 30). Approved by the orchestrator under the owner's answer of Dec 30, 16:25 UTC (the ledger, O29: a follow-up is self-approved only when it changes no rule): it gives the script that writes the reference pages one fingerprint more, of the kind it holds for `move()` today; no rule of the ticket tool, of the gate or of a check changes. `reference.py` and its test are under the guards `check-scripts` and `test-folders`: the push that carries it needs a second party's word. Built after TLS-172 is merged (it reads that ticket's function).
- 2026-12-30, orchestrator: proposed to approved. one fingerprint more for a generated page, as the script holds for move() today; no rule changes (O27, O29)
- 2026-12-30, orchestrator: A correction of the orchestrator's line above that begins 'Filed from TLS-172's reviewer': `reference.py` is under no guard of the push gate; only its test file is (the guard `test-folders`). Found by QA of TLS-172 on Dec 30. So the push that carries this ticket needs a second party's word for the test file alone.
- 2026-12-31, orchestrator: assignee set to 'coder-209' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. one builder (coder-209) in a worktree of its own; its three paths are no other ticket's that is being built (TLS-216, which changed two of them, is in review)
