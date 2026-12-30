---
id: TLS-145
team: tools
owner_team: engineering
title: A Log line cannot pass for the ticket tool's own, and a ticket's text holds still after the owner's yes
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: the Log of TLS-124, QA's line of Dec 30 (two should-fix points and a note)
depends_on: -
paths: agents/tickets/ticket.py, agents/tickets/README.md, agents/orchestrator/tests/test_tickets.py
assignee: coder-40
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_tickets.py; python3 agents/tickets/ticket.py check
tokens: 0
---

## What
QA of TLS-124 showed two things on a scratch copy. A Log text that quotes the tool's own words (`assignee set to`
with the reviewer's name) is accepted by `log`, and `check` then reports an earlier builder as reviewer: a fault
that only a hand edit cures. And `section` still rewrites the text of a proposed ticket after the owner's yes is
recorded, so a yes can stand over words the owner did not see.

## Expected outcome
`check` reads who built a ticket only from lines the tool itself wrote, and a ticket's text cannot change under a
recorded yes.

## Proposed change
- `check` and the move to `review` tell the tool's own lines from a text given to `log`, or `log` refuses a text
  that reads as one of the tool's own lines; the builder picks the one that needs no change to old tickets.
- `section` on a ticket with a recorded yes is refused, with a line that says how the text is changed (the yes is
  taken back and asked again).
- The README's row for `assignee` and the refusal for a bad `--by` name the underscore.

## Accepted when
- New tests: the Log text of QA's probe makes no fault; `section` after `yes` is refused and the ticket's file is
  byte for byte as before; every archived ticket still passes `check`.
- `python3 agents/tickets/ticket.py check`: 0 faults on the repository's tickets.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, orchestrator: assignee set to 'coder-40' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
