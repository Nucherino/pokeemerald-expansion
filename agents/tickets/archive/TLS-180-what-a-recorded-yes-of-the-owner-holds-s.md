---
id: TLS-180
team: tools
owner_team: engineering
title: What a recorded yes of the owner holds still: the title, the paths and the tests, and how a yes is taken back
status: complete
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
reviewer: code-reviewer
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
2026-12-31: complete. QA: ready at 3674d175, no must-fix in the change; its reviewer's verdict counts for that commit; merged on the audit branch as 1c180c82; not yet on dev (it lands with the next landing)


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-o.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: files only shrink. Title and checks are held still; the list of files may lose an entry but never gain one; a new command takes a yes back, with the reason. [The option the owner chose, as it was put to them on Dec 30; answered at 19:34 UTC.]"
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, the orchestrator: paths set to 'agents/tickets/ticket.py, agents/tickets/README.md, agents/orchestrator/tests/test_tickets.py, agents/orchestrator/reference.py, docs/ops/how-to/14-escalate-owner-gated-work.md, docs/ops/reference/ticket-states.md, docs/ops/reference/commands.md' (it was 'agents/tickets/ticket.py, agents/tickets/README.md, agents/orchestrator/tests/test_tickets.py, agents/orchestrator/reference.py, docs/WORKFLOWS.md, docs/ops/how-to/14-escalate-owner-gated-work.md, docs/ops/reference/ticket-states.md, docs/ops/reference/commands.md').
- 2026-12-30, the orchestrator: assignee set to 'coder-177' (it was '-').
- 2026-12-30, orchestrator: approved to implementing. to coder-177 (fixer coder-178); the commands document's sentence is written by the batch's one writer, so that file leaves this ticket's paths
- 2026-12-30, coder-177: built by coder-177 (efb5bdb2): under a recorded yes `set` refuses title and tests, and paths only lose entries; new word `unyes ID --why` takes the yes of a proposed or approved ticket into the Log and leaves it proposed; `log` refuses that line; the `section` refusal names `unyes`. 6 new tests and 1 changed expectation; test_tickets 81 OK, test_reference and test_routing 64 OK, check 418 tickets 0 faults, reference --check, check_config, docs_check and evidence_check pass. Open: empty paths or tests cannot be filled under a yes; guide 03's recipe needs both set before `yes`.
- 2026-12-30, code-reviewer: verdict accept for commit efb5bdb2bd5704f5dfa7d4d2cf20cf608148626e: Review of TLS-180 at efb5bdb2: accept. Checks pass; the new tests fail on the old tool and catch four one-line breaks. Two small notes on `unyes` (traceback on a damaged status; a held ticket with a taken path). Guides 14 and 03, the tickets README and WORKFLOWS go to the writer.
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-177) and the reviewer's (accept at efb5bdb2, nothing in the paths to fix; 2 agents, 308,184 tokens). The builder's comparison, old tool against new over 2,992 made-up cases: nothing that was refused is accepted. One older expectation changed (Audit.test_section_is_refused_under_a_recorded_yes: the refusal now names `unyes` where it named reject and reopen); six new tests, all failing on the old tool. Decisions on the notes: (1) `unyes` on a damaged status ends in a traceback, a held ticket whose way back is taken keeps its yes, and the page of the ticket states does not show the step from approved to proposed: follow-up TLS-229 (approved, low). (2) Guides 14, 03 and 04, the tickets' guide and the commands document are the writer's, next. (3) What stays as the owner chose it (O43): under a yes the other fields may still change (owner_team, priority, size, seen, evidence, depends_on, assignee, reviewer, tokens), a second yes replaces the first, and a field that is `-` cannot be filled under a yes: paths and tests are set before the yes is recorded. No open ticket that has a yes or waits for one lacks either today (the builder's reading). (4) The builder's commit carries attribution lines of its harness: it is never pushed; the merge is the orchestrator's own commit.
- 2026-12-30, doc-keeper-134: The documents (commit 7d0da186 on the integration branch): TLS-180 documents are committed on t/docs-j10 (7d0da186), not pushed. Untrue before: a yes was taken back only by reject and reopen; `set` could still change the title; paths and tests could be set after the yes; an approved ticket had no step back; the word lists lacked `unyes`. Changed: tickets README (command block, yes paragraph, two word lists, field row); WORKFLOWS "Tickets"; guides 03 (order, refusal, Rollback), 04 (paths rule, refusal, Escalation), 14 (step 6, refusals, Rollback); ops reference README row 3 (hand-written page); learn explanation 1 (Limits) and tutorial 1 (word list). I tried the words and refusals in a made-up folder. Not written: a held ticket whose paths another ticket is now building cannot be moved back, so its yes cannot be taken back until that ticket leaves. For you: learn/diagrams/2-a-changes-way.md draws only `move` steps, not approved to proposed by `unyes`. I left it, as it says nothing about a yes being taken back. Not checked: I did not run the unit tests. Where the text differs from the builder's proposal: README: 'Every other field set takes stays free' is now 'The yes holds no other field', because `set` refuses some fields for other reasons. Guide 14 Rollback: added that a discovered or analyzed ticket moves on to proposed first, since `unyes` refuses it otherwise. Guide 14 refusals: also names `section` and an emptied path list. Guide 03: its Rollback said an approved ticket has no step back, now false; added the `set` refusal. Guide 04: Escalation said the orchestrator widens the paths, false under a yes; added the refusal. Not proposed: learn explanation 1 said `set` still changes the title; tutorial 1 and the ops reference README listed the words without `unyes`.
- 2026-12-30, code-reviewer: verdict accept for commit 7d0da1868db5691cc512db037017024a48d4221b: Review of the documents of TLS-180 at 7d0da186: accept; set and unyes tried in a made-up tickets folder behave as the pages say, test_tickets 81 OK, docs_check and ticket.py check clean; no must-fix, notes only (the moves diagram does not show unyes).
- 2026-12-30, orchestrator: The two lines above are the documents' writer's (doc-keeper-134) and the reviewer's (accept at 7d0da186, nothing to fix). Decisions on the notes: (1) the student's diagram of a change's way shows only `move` steps and not the step from approved to proposed that `unyes` takes: nothing on it is false; it goes with the page of the ticket states in TLS-229; (2) neither guide 14 nor the tickets' guide says that a ticket held from implementing cannot go back while another ticket builds its paths: TLS-229 makes the refusal say it, and its writer adds the sentence. Merged as ONE commit (code and documents).
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing. merged as 1c180c82 (code as reviewed at efb5bdb2, documents as reviewed at 7d0da186); its tests run on the merged state
- 2026-12-30, orchestrator: Tests on the merged state, in the orchestrator's own test checkout at 1c180c82: test_tickets with test_reference from 21:51:36 to 21:52:09 (Ran 123 tests in 32.198s, OK; beside four real emulators of the landing's story part); in the main checkout at the merge: `ticket.py check` 429 tickets, 0 faults; `reference.py --check` 6 reference pages checked, 0 differ; `tests/docs_check.py` 83 documents checked, 0 missing paths, 0 stale commands. Each of the five code files is byte for byte the reviewed commit's (efb5bdb2). From here on this repository's own tickets live under the new rule: paths and tests are set before a yes is recorded.
- 2026-12-30, orchestrator: testing to review. its tests passed on the merged state; QA reads it next
- 2026-12-31, code-reviewer: verdict accept for commit 3674d17555d6b513e86a224884418413754e06c1: Look at the later changes under TLS-180's paths at 3674d175: accept; only a guard hash of its own changed (TLS-217); 126 unit tests, ticket check and reference check pass; held fields, shrinking paths and unyes behave as accepted in a made-up folder. WHY: TLS-217, TLS-131 and TLS-234 only add beside it; the one altered line of its own is a guard hash, and its refusals and unyes behave as before.
- 2026-12-31, qa-release: verdict ready for commit 3674d17555d6b513e86a224884418413754e06c1: QA of TLS-180 at 1c180c82: ready; under a yes title, tests and added paths are refused with the file unchanged, unyes works as described, nothing else newly allowed in 14,400 random steps; note: a ticket in review whose path another builds cannot go back. WHY: held fields and unyes behave as claimed, and nothing else refused before is allowed now FINDINGS: [note] agents/tickets/ticket.py, unyes() (the refusal for implementing, testing, review); docs/ops/how-to/14-escalate-owner-gated-work.md, Rollback: A ticket in review whose paths another ticket is now building cannot be moved back, so its yes cannot be taken back until the other leaves. The unyes refusal names 'move ID implementing', which is then refused, and guide 14 gives that way without the exception. TLS-180's Log and TLS-229 name only a ticket held from implementing: TLS-229 should cover review too.
- 2026-12-31, orchestrator: The two lines above are a reviewer's look at what later merges changed under this ticket's paths, and QA's, each in its own words (agents that built and reviewed none of this, in checkouts of their own at 3674d175; the run from Dec 30, 23:54:31 UTC). Accept and ready. QA's note (a ticket in review whose path another ticket is building cannot be moved back, so its yes cannot be taken back until the other has left; the refusal names a move that is then refused) is logged on TLS-229, which changes `unyes` next.
- 2026-12-31, orchestrator: review to complete. QA: ready at 3674d175, no must-fix in the change; its reviewer's verdict counts for that commit; merged on the audit branch as 1c180c82; not yet on dev (it lands with the next landing)
