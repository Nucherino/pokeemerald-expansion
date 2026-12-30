---
id: TLS-180
team: tools
owner_team: engineering
title: What a recorded yes of the owner holds still: the title, the paths and the tests, and how a yes is taken back
status: implementing
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-30: Best for us: files only shrink. Title and checks are held still; the list of files may lose an entry but never gain one; a new command takes a yes back, with the reason. [The option the owner chose, as it was put to them on Dec 30; answered at 19:34 UTC.]
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-ups from the builds and reviews of three tool fixes (TLS-145, TLS-168, TLS-169)
evidence: the build and the review of TLS-145 (its Log, Dec 30, commit a325aff9): since that change the sections of a ticket cannot be written again once the owner's yes is recorded, but `set ID title`, `set ID paths` and `set ID tests` still change the ticket under the yes: the title is text the owner saw, and the paths say which files the approved work may touch. No word of the tool takes a yes back: a yes recorded in error is set aside only by rejecting the ticket and reopening it, which leaves "rejected" in its history
depends_on: TLS-145
paths: agents/tickets/ticket.py, agents/tickets/README.md, agents/orchestrator/tests/test_tickets.py, agents/orchestrator/reference.py, docs/ops/how-to/14-escalate-owner-gated-work.md, docs/ops/reference/ticket-states.md, docs/ops/reference/commands.md
assignee: coder-177
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_tickets.py; python3 agents/tickets/ticket.py check; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py
tokens: 0
---

## What
The owner says yes to a ticket as it reads at that moment. TLS-145 made the tool hold the ticket's text still
after that. Three fields can still be changed afterwards: the title, the list of files the work may touch, and
the checks it names. A wider list of files under an old yes is work the owner did not see. The other side of
the same question: when a yes was recorded by mistake, the tool has no clean way to take it back.

This is the owner's own approval, so how strict the tool is with it is the owner's choice.

## Expected outcome
After the owner's yes a ticket cannot grow past what the owner saw without the owner seeing it, and a yes
recorded in error can be taken back in a way that the ticket's history shows for what it was.

## Proposed change
One of three, as the owner chooses:
- **Strict (the usual practice).** Under a recorded yes the title, the paths and the tests cannot be changed at
  all. A change needs the yes taken back and asked again. A new word `unyes ID --why TEXT` takes a yes back: it
  moves the yes into the Log, word for word, with the reason.
- **Paths may shrink, never grow (suits this project).** Under a recorded yes the title and the tests are held
  still, and the list of files can lose an entry but not gain one; a file to be added needs the yes asked again.
  The same new word `unyes`.
- **Leave the fields free, add only the word.** The three fields stay as they are; every change of one under a
  yes is written to the Log as "changed after the owner's yes" (it is written to the Log today, without those
  words), and `unyes` is added.

## Accepted when
- New tests, each failing without the change, for the choice made: a change of a held field under a recorded
  yes is refused and the ticket's file is byte for byte as before; `unyes` moves the yes into the Log and the
  ticket can be asked again without a rejection in its history.
- `python3 agents/tickets/ticket.py check`: 0 faults on the repository's tickets.
- The guide to escalation (`docs/ops/how-to/14-escalate-owner-gated-work.md`) names the way back.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-o.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: files only shrink. Title and checks are held still; the list of files may lose an entry but never gain one; a new command takes a yes back, with the reason. [The option the owner chose, as it was put to them on Dec 30; answered at 19:34 UTC.]"
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, the orchestrator: paths set to 'agents/tickets/ticket.py, agents/tickets/README.md, agents/orchestrator/tests/test_tickets.py, agents/orchestrator/reference.py, docs/ops/how-to/14-escalate-owner-gated-work.md, docs/ops/reference/ticket-states.md, docs/ops/reference/commands.md' (it was 'agents/tickets/ticket.py, agents/tickets/README.md, agents/orchestrator/tests/test_tickets.py, agents/orchestrator/reference.py, docs/WORKFLOWS.md, docs/ops/how-to/14-escalate-owner-gated-work.md, docs/ops/reference/ticket-states.md, docs/ops/reference/commands.md').
- 2026-12-30, the orchestrator: assignee set to 'coder-177' (it was '-').
- 2026-12-30, orchestrator: approved to implementing. to coder-177 (fixer coder-178); the commands document's sentence is written by the batch's one writer, so that file leaves this ticket's paths
