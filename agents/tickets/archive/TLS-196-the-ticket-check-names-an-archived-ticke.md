---
id: TLS-196
team: tools
owner_team: engineering
title: The ticket check names an archived ticket it cannot read, and goes on
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: found by QA of nine merged tool fixes and by the reviewers of TLS-154 and TLS-129
evidence: QA of TLS-138, Dec 30, at `0f5d5bf5`, in a made-up tickets folder: one byte 0xff added to an archived ticket; the check before TLS-138 printed `TLS-003-done.md: its fields are not ...` and `3 tickets, 1 faults`; the check now prints nothing on its output and `refused: 'utf-8' codec can't decode byte 0xff in position 1114`, names no file, gives no count, and does not report a wrong `BOARD.md` beside it; a folder named like a ticket does the same; exit code 1 in every case (`unread_builders` calls `body_of` on every archived file, `agents/tickets/ticket.py` line 799)
depends_on: -
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/tickets/README.md
assignee: coder-110
reviewer: code-reviewer
tests: cd agents/orchestrator/tests && python3 -m unittest test_tickets; python3 agents/tickets/ticket.py check
tokens: 0
---

## What
Since TLS-138 `ticket.py check` reads the Log of every archived ticket. An archived ticket that is not UTF-8
(a file cut in the middle of a character, as the owner's PC with its faulty RAM can leave one), or a folder
named like a ticket, now ends the whole check in one line `refused:` that names no file; the other faults of
the same run are not printed. The exit code is still 1, so nothing passes, but the line no longer says what to
look at, and `agents/tickets/README.md` says the check names a header that cannot be read.

## Expected outcome
`check` names every ticket file it cannot read as one fault with the file's name, counts it, and still prints
the other faults and the count line.

## Proposed change
- The reading of an archived ticket's Log in `check` treats a file that cannot be read as text, or that is not
  a file, as a fault of that file, as the reading of the fields already does.
- The same for an open ticket's file, if a test shows the same end there.
- `agents/tickets/README.md`: the sentence on what `check` names is true of the script.
- Nothing that is a fault today passes.

## Accepted when
- New tests, each failing without the change: an archived ticket with a byte that is not UTF-8; a folder named
  like a ticket in the archive; each with a wrong `BOARD.md` beside it: both faults are printed, with the count
  line, exit code 1.
- The existing tests pass unchanged; `python3 agents/tickets/ticket.py check` on the repository: 0 faults.

## Decided
2026-12-30: complete. QA found it ready on the merged state (`fd73b723`, a checkout of its own, an agent that built and reviewed none of it): no must-fix; the checks gave what was claimed and the new tests fail without the change


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ab.md.
- 2026-12-30, orchestrator: proposed to approved. a follow-up of the kind the owner's answer O27 names (a tool fix or a document that needs no yes), found by QA of the merged batch on Dec 30 with runs in made-up folders; approved under CLAUDE.md (tool fixes and documents are built without asking) and reported to the owner in the questions page, point 26; its paths name no frozen surface of the audit; built under the three-party rule
- 2026-12-30, orchestrator: assignee set to 'coder-110' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-110: built: `check` names an unreadable archived ticket (not UTF-8, or a folder) and goes on to the other faults and the count; 2 new tests fail on the old script, test_tickets 59 OK, check 391 tickets 0 faults, reference and docs checks clean; open: a migrated unreadable ticket also gets the "its file is gone" line, and a non-UTF-8 migration.tsv still ends the run.
- 2026-12-30, code-reviewer: verdict accept for commit 263c3cabd4442579cba4cbffe7de1f81b68a08d1: Review of TLS-196 at 263c3cab: accept. Both new tests fail on the 30b7026a script and pass with the change; in made-up folders the check refuses everything it refused before and names more (the word for check-scripts); 59 tests OK, 391 tickets 0 faults. Notes only: a FIFO named like a ticket hangs the check as before; an unreadable ticket that others depend on adds a 'not a ticket' line.
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-110, `263c3cab`) and its reviewer's own (accept: the skip happens only for a file that the first read has already made a fault; narrowing the exception either way fails one of the two new tests; three unreadable archived files at once are all named). Decided on the notes: a migrated ticket that cannot be read keeps its second line ('its file is gone'), and an unreadable ticket that another depends on keeps the line 'is not a ticket': both are true faults of the folder and removing a fault line is not this ticket's; a `migration.tsv` that is not UTF-8 and a pipe named like a ticket still end or hang the check as before: both go to TLS-179's builder, whose paths hold the script.
- 2026-12-30, code-reviewer: verdict accept for commit ace6bd58b2842d76fc334e5d9dc37b7df258be17: Review of the documents of TLS-196 at ace6bd58: accept. No document commit is needed: agents/tickets/README.md matches what check does with a non-UTF-8 ticket and a folder named like one (tried in a made-up folder), and no searched document says otherwise; test_tickets 59 OK.
- 2026-12-30, orchestrator: The line above is the documents reviewer's own: accept; the writer (doc-keeper-64) and the reviewer each searched the documents and found no sentence outside the tool's README that became untrue, so there is no documents commit. Merged on the audit's branch as `8160b738`: the three files as reviewed at `263c3cab`. After the merge: `test_tickets` 59 tests OK, `ticket.py check` 391 tickets and 0 faults, reference pages 0 differ, documents check clean.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit fd73b723f1847a063ce8b5d9a7be32a3f183b6b3: QA of TLS-196 at 8160b738: ready; 63 made-up cases old against new: none went from exit 1 to 0, unreadable files are named and the count printed; healthy folder the same; 59 tests OK, both new ones fail on the old script; check 391 tickets 0 faults.
- 2026-12-30, orchestrator: The line above is QA's own (in a checkout of its own at `fd73b723`): ready, no must-fix, no should-fix; in 63 made-up cases, old script against new, none went from exit 1 to 0. A correction of this ticket's 'What' and of the merge's message, from QA's note: for a folder named like a ticket the old line did name the file, inside the system's error text; 'no file name' was true of the ticket that is not UTF-8 only.
- 2026-12-30, orchestrator: review to complete. QA found it ready on the merged state (`fd73b723`, a checkout of its own, an agent that built and reviewed none of it): no must-fix; the checks gave what was claimed and the new tests fail without the change
