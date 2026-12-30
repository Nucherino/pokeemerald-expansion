---
id: TLS-179
team: tools
owner_team: engineering
title: The ticket tool refuses a yes that would leave a ticket stuck
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-ups from the builds and reviews of three tool fixes (TLS-145, TLS-168, TLS-169)
evidence: the review of TLS-145 (its Log, Dec 30, commit a325aff9): since that change `section` is refused under a recorded yes, so a yes recorded on a proposed ticket that has no "Accepted when" can no longer be approved (the move to approved asks for that section) and can no longer be given the section: it must be rejected, reopened and asked again. No open ticket is in that state. The builder of TLS-145 (same Log): the refusal of a builder's or a reviewer's name in `set_field` lists letters, digits, spaces, dots and dashes, and not the underscore that the name may hold since TLS-145; `set_field` is one of the functions whose fingerprint `agents/orchestrator/reference.py` holds
depends_on: TLS-145
paths: agents/tickets/ticket.py, agents/tickets/README.md, agents/orchestrator/tests/test_tickets.py, agents/orchestrator/reference.py, docs/ops/reference/ticket-states.md, docs/ops/reference/commands.md, docs/ops/how-to/04-assign-a-builder.md, docs/ops/how-to/05-assign-a-reviewer.md
assignee: coder-120
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_tickets.py; python3 agents/tickets/ticket.py check; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py
tokens: 0
---

## What
Two small faults that TLS-145 left, both found by its builder or its reviewer. A yes can be recorded on a ticket
that then cannot move: the owner's words are on it, and the only way on is to reject it and ask again. And one
refusal of the tool lists the characters of a name without the underscore it accepts.

## Expected outcome
The tool never records a yes that it will not be able to act on, and its refusals say what it accepts.

## Proposed change
- `yes` is refused on a ticket that has no "Accepted when", with the words that say how to add it first.
- The refusal of a name in `set_field` names the underscore.
- The fingerprint of `set_field` in `agents/orchestrator/reference.py` and the generated pages are written again
  by the script.

## Accepted when
- New tests, each failing without the change: `yes` on a proposed ticket without "Accepted when" is refused and
  the ticket's file is byte for byte as before; the refusal of a name names the underscore.
- `python3 agents/tickets/ticket.py check`: 0 faults on the repository's tickets.
- `python3 agents/orchestrator/reference.py --check`: 0 differ.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-o.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix filed after the owner's answer O27 and of the kind it names; approved under CLAUDE.md (tool fixes are built without asking), and reported to the owner as outside the set that was put before them; its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: paths set to 'agents/tickets/ticket.py, agents/tickets/README.md, agents/orchestrator/tests/test_tickets.py, agents/orchestrator/reference.py, docs/ops/reference/ticket-states.md, docs/ops/reference/commands.md, docs/ops/how-to/04-assign-a-builder.md, docs/ops/how-to/05-assign-a-reviewer.md' (it was 'agents/tickets/ticket.py, agents/tickets/README.md, agents/orchestrator/tests/test_tickets.py, agents/orchestrator/reference.py, docs/ops/reference/ticket-states.md, docs/ops/reference/commands.md').
- 2026-12-30, orchestrator: From the review of TLS-145's documents (Dec 30, at `214ec0b2`): (1) the first lines of `ticket.py`, which `reference.py` copies into the commands page, still say that `section` writes "a ticket that is not yet approved" and leave out that it is refused under a recorded yes of the owner: put right here, with the page written again by the script. (2) The engineer's guides 04 and 05 quote the refusal of a builder's or a reviewer's name as the script prints it today, without the underscore: both are added to the paths so that they change with the text.
- 2026-12-30, orchestrator: From the review of TLS-171 (Dec 30, at `cd1f2ac9`), three notes for this ticket's builder, the next on `agents/tickets/ticket.py`: (1) `set ID paths ...` after a verdict lets that verdict count for a commit whose first-listed files differ (the reviewer tried it: accept for A, paths changed, `move ID complete --commit B` passed); decide whether a change of `paths` after a verdict line refuses, or makes the verdicts before it count for the same commit only. (2) A QA verdict logged under another name than `qa-release` (`qa`, `qa-release-2`) is not asked at the move to complete. (3) `check` prints its notes on the error stream after the count line; a reader that joins both streams sees a note as the last line, and the gate's record keeps the notes among its last lines.
- 2026-12-30, orchestrator: From the review of TLS-196 (Dec 30, at `263c3cab`), for this ticket's builder, both in `agents/tickets/ticket.py check` and both as before that change: (1) a `migration.tsv` that is not UTF-8 ends the check with `refused:` and no file name; (2) a pipe named like a ticket makes the check wait for ever (a ticket's file is a regular file: anything else is a fault that names it). A test each, in a made-up folder.
- 2026-12-30, orchestrator: Decided, on the three notes from the review of TLS-171 (the lines above ask for it): (1) after a change of a ticket's `paths` (the tool's own Log line 'paths set to'), a verdict logged BEFORE that line counts only for the commit it names: the rule 'every file under the paths is the same in both commits' is not used for it. (2) The verdicts `ready` and `not-ready` are QA's: `log --verdict ready` or `not-ready` under another name than `qa-release` is refused, with words that say whose verdicts these are; `accept`, `fix` and `reject` stay as they are; `check` faults no line that is already in a Log. (3) `check` writes its notes before the count line, so that the count line is the last line also for a reader that joins both streams; exit codes do not change. The two points from the review of TLS-196 are built as that line says. If a new rule would fault a ticket file that the repository holds today, the builder stops and reports: no ticket file is changed to fit a rule.
- 2026-12-30, orchestrator: assignee set to 'coder-120' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
