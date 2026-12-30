---
id: TLS-145
team: tools
owner_team: engineering
title: A Log line cannot pass for the ticket tool's own, and a ticket's text holds still after the owner's yes
status: complete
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
reviewer: code-reviewer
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
2026-12-30: complete. built by coder-40 (`a325aff9`), accepted by a reviewer that did not build it; its documents written by doc-keeper-27 and accepted by another reviewer; merged on the audit's branch as `a41ade7a`; QA in a checkout of its own: ready, both acceptance lines hold. Not yet on `dev`: the second landing brings it, after all checks. A clean run of the whole test folder is owed with that landing (three load failures outside this change, TLS-127). Follow-ups: TLS-179 (two texts), TLS-180 (needs the owner).


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, orchestrator: assignee set to 'coder-40' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-40: built by coder-40 (a325aff9): check reads a builder only from the whole line set writes and log refuses a text that is that line; section is refused under a recorded yes and names the way back (reject, then reopen); the --by refusal and the assignee row name the underscore; no old ticket changes. 4 new tests, one expected message changed; test_tickets 46 OK, all orchestrator tests 428 OK, check 360 tickets 0 faults, docs_check, reference --check and evidence_check 0. Open: set title still works under a yes; no tool word only takes a yes back
- 2026-12-30, code-reviewer: Review of a325aff9: ACCEPT. The new tests fail without the change, 46 tests OK, check 360 tickets 0 faults; to fix at merge: docs/learn/explanation/1 and how-to guides 02, 03 and 09 are now out of date.
- 2026-12-30, orchestrator: The two lines above are the builder's and the reviewer's own (the second wave's run). Built in a worktree of its own on the audit's branch at f16ea921; not merged yet: it is merged after the first landing's candidate is fixed. At the merge a writer brings up to date what the builder and the reviewer name, and a reviewer reads it: docs/WORKFLOWS.md ('Tickets'), the engineer's guides 02, 03, 09 and 14, and the student's page 1 (its sentence on `section`). What the two left open is filed: TLS-179 (a yes on a ticket without 'Accepted when' leaves it stuck; one refusal does not name the underscore) and TLS-180 (title, paths and tests still change under a recorded yes, and no word takes a yes back: the owner chooses how strict, so it needs the owner's yes).
- 2026-12-30, doc-keeper-27: TLS-145: WORKFLOWS "Tickets", engineer's guides 02, 03, 09 (grep output copied again) and 14 (rollback), student page 1.
- 2026-12-30, code-reviewer: Review of the documents of TLS-145 at 214ec0b2: accept. The changed sentences match ticket.py (tried on made-up tickets); 46 tests OK; notes: ticket.py's first lines and commands.md omit the recorded-yes condition on `section`, and TLS-179's paths miss guides 04 and 05.
- 2026-12-30, orchestrator: The two lines above are the writer's and the reviewer's own, about this ticket's documents: one writer brought the documents of three merged fixes up to date on an integration branch (one commit a ticket), and a reviewer that wrote none of it read every changed sentence against the code. Merged on the audit's branch as `a41ade7a`: the builder's change as its reviewer accepted it (`a325aff9`) and this ticket's documents, in one commit. `214ec0b2` is the integration branch's last commit, which the reviewer read; outside the ticket files and the audit's own records its tree is the tree of `ccffd199`, the last of the three merges (`git diff --stat` prints nothing). QA has not looked yet. The reviewer's two notes go to TLS-179 (its Log and its paths).
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of TLS-145 at a41ade7a: ready; both acceptance lines hold, 46 tests pass and 365 tickets check with 0 faults; the notes on stale help and refusal wording go to TLS-179.
- 2026-12-30, orchestrator: The line above is QA's own, from a checkout of its own at `7f283828` (the audit's branch after the three merges). QA also ran the whole folder of the orchestrator's tests once on the merged state (`7f283828`): 437 tests, 2 failures and 1 error, which QA calls "not a pass". All three are in the tests of the queue and the locks, which none of the three merged changes touches; each failed again alone, and QA traced them to the four emulators of the first landing's check run, which fill this machine's count of four (two pass with a process list of their own; the third passes when the count is raised; TLS-127 holds all three). A clean run of the whole folder is still owed: it comes with the checks of the second landing, which must pass before `dev` takes any of this. QA found that one of the four new tests (`test_every_builder_of_an_archived_ticket_is_still_read`) passes on the old script too: it pins what holds today, so "the new tests fail without the change" is true of three of the four.
- 2026-12-30, orchestrator: review to complete. built by coder-40 (`a325aff9`), accepted by a reviewer that did not build it; its documents written by doc-keeper-27 and accepted by another reviewer; merged on the audit's branch as `a41ade7a`; QA in a checkout of its own: ready, both acceptance lines hold. Not yet on `dev`: the second landing brings it, after all checks. A clean run of the whole test folder is owed with that landing (three load failures outside this change, TLS-127). Follow-ups: TLS-179 (two texts), TLS-180 (needs the owner).
