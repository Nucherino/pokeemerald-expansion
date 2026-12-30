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
- 2026-12-30, coder-120: built (coder-120, d774d37a): yes refused without "Accepted when"; the name refusal names the underscore; the opening text says section is refused under a yes; ready/not-ready only --by qa-release; a verdict from before a paths change counts for its own commit only; check writes notes before the count, faults a non-UTF-8 migration.tsv and never opens a pipe or device named like a ticket. test_tickets 67 OK, test_reference 41 OK, check 391 tickets 0 faults, reference 0 differ, docs_check 0 missing. Open: the verdict sentence in reference.py (fingerprints only allowed) and guides 05, 06, 09, 14.
- 2026-12-30, code-reviewer: verdict accept for commit d774d37ad80b59285a0b98b88c2f16317a166004: Review of TLS-179 at d774d37a: accept. 67 and 41 tests pass, check 391 tickets 0 faults, reference 0 differ; the 8 new tests fail on 459ddd8c's ticket.py. Notes: the `yes` refusal's advice is a dead end on a migrated ticket past approval (none open is one); ticket-states.md lacks the paths-change exception; guides 14 and 03 do not list the new refusals.
- 2026-12-30, code-reviewer: verdict accept for commit 9b7733e5abad9e150ce31ee6ea0c801725f79b4e: Review of the documents of TLS-179 at 9b7733e5: accept. Changed sentences held against the code and made-up repositories; reference --check 0 differ, docs_check 0 missing, ticket check 391 tickets 0 faults, test_tickets 67 OK. Open: ticket-states.md (from reference.py) omits that a verdict logged before a change of paths counts only for its own commit.
- 2026-12-30, code-reviewer: verdict fix for commit 9b7733e5abad9e150ce31ee6ea0c801725f79b4e: Second look at the documents of TLS-179 at 9b7733e5: fix. ticket-states.md line 11 (its sentence is in reference.py) still lacks the exception for a verdict logged before the paths were last set; the rest of the documents' diff since d774d37a holds, including the migration.tsv sentence (tried in a made-up folder); docs_check 0 missing and 0 stale, reference.py --check 0 differ, ticket.py check 391 tickets 0 faults; no code or generated page was touched by the documents commit.
- 2026-12-30, orchestrator: The four lines above are their agents' own: the builder's (coder-120, `d774d37a`), its reviewer's (accept: the eight new tests and the changed name expectation fail on the base's tool; old tool against new, no folder where the check ended with a fault and now ends without one, and no writing word newly accepted), the documents' reviewer's about what a writer (doc-keeper-68) wrote on the same branch (`9b7733e5`, ten documents: accept), and that reviewer's second look (fix: one point is still open, and the second writer could not close it, because its sentence is in a script). Decided: a second coder (coder-121) closes two points on the branch, and a reviewer reads them. (1) The generated page of a ticket's states gives the verdict rule without the new exception; its sentence is in `reference.py`, where the builder was allowed the fingerprints only: the one sentence is allowed now, and the page is written by the script. (2) Found by all three readers: for a ticket of the old form that is past approval and has nothing under 'Accepted when', the new refusal of `yes` advises a `section` that the tool then refuses. The refusal stays; its words become true for that case (such a ticket takes no yes as it is, and the work goes into a new ticket), with a test and the two sentences that quote it. No ticket of the repository is in that state. Left as they are: a pipe in the place of `migration.tsv` or of the board still makes the check wait (neither is named like a ticket; the older tool did the same), and a `paths set to` line counts also when it sets the same value (only stricter).
