---
id: TLS-172
team: tools
owner_team: engineering
title: QA before a ticket closes: asked for by the tool, or left to the orchestrator
status: review
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-30: B (best fit): it refuses for tickets that touch the game, a check or the push gate; documents close on the reviewer's word. (The owner's "5) B" of Dec 30, 16:25 UTC, to the orchestrator's question of 16:21 UTC, "QA before a ticket closes"; the audit's ledger, section 4, O33.)
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-up tickets from the four group audits, the seat probe, and the reviews of the gate's and the check machines' tickets
evidence: agents/results/audit-dec30/audit/groups.json (the QA group's finding 1: `ticket.py` closes a ticket with a reviewer and no QA, and the gate asks for none; TLS-103 to TLS-106 were closed before the audit with no QA line)
depends_on: TLS-171
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/tickets/README.md, agents/teams/README.md, agents/orchestrator/reference.py, docs/ops/reference/ticket-states.md
assignee: coder-156
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_tickets.py; python3 agents/tickets/ticket.py check
tokens: 0
---

## What
The owner's rule of Dec 30 is that builder, reviewer and QA are three different agents for every change. The
ticket tool holds the first two (a move to `review` needs a reviewer who is not the builder). QA is held by the
orchestrator's habit alone: the tool closes a ticket that has no QA line. QA on one ticket costs about half a
million weighted tokens, so a rule in the tool is also a rule about cost, and that is the owner's to decide.

## Expected outcome
The owner has said which tickets need QA before they close, and the tool holds exactly that.

## Proposed change
For the owner to choose between: the tool refuses to close any ticket without a QA verdict for its last commit;
the tool refuses it only for tickets whose `paths` touch the game, a check or the gate, and lets documents and
records close on the reviewer's word; or nothing changes in the tool and the rule stays the orchestrator's.
Built only after the owner's choice, as the chosen form.

## Accepted when
- The owner's choice is in the ticket (`owner_yes`), and a test for each case of the chosen form fails without
  the change.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-l.md.
- 2026-12-30, orchestrator: depends_on set to 'TLS-171' (it was '-').
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "B (best fit): it refuses for tickets that touch the game, a check or the push gate; documents close on the reviewer's word. (The owner's "5) B" of Dec 30, 16:25 UTC, to the orchestrator's question of 16:21 UTC, "QA before a ticket closes"; the audit's ledger, section 4, O33.)"
- 2026-12-30, the orchestrator: proposed to approved. The owner chose the form on Dec 30 (O33): the tool refuses to close a ticket whose paths touch the game, a check or the push gate without QA's verdict for its last commit; documents and records close on the reviewer's word.
- 2026-12-30, orchestrator: What is built, by the owner's choice: the middle form of 'Proposed change'. The other two forms are not built. In the audit of Dec 30 every change, documents too, still gets QA before it closes (the brief of that day asks it of the audit's own work); the tool's rule asks less of a document and forbids nothing.
- 2026-12-30, the orchestrator: assignee set to 'coder-156' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
- 2026-12-30, coder-156: TLS-172 built (f803c601, READMEs 6b13f8cc): a move to complete is refused without QA's ready unless every path is a document or a record; test_tickets 74 OK, ticket check 399/0, docs, evidence and config checks pass; reference.py --check and test_reference fail until reference.py (outside paths) takes the new MOVE_SHA256 and sentence; the folder's other 3 failures are the known load ones.
- 2026-12-30, orchestrator: The line above is the builder's own (coder-156; 1 agent, 190,350 tokens). It stopped and said NOT DONE, rightly: the page of the ticket states is written by agents/orchestrator/reference.py, which keeps a fingerprint of the text of move() and a sentence about it, and that script was not among this ticket's paths (the orchestrator's miss when it set them; TLS-177 had the same script among its paths for the same reason). The orchestrator read the stop itself: `reference.py --check` in the worktree names the old and the new fingerprint, as the builder says. Decided: the script and its page join the paths, and a second coder (coder-157) goes on from the builder's two commits; the builder is not asked again, and nothing of its work is built twice. Two more decisions for the second coder. (1) The builder wrote the two READMEs, as its launch brief asked; the orchestrator's notes file said a writer would: the contradiction was the orchestrator's, and the READMEs stay. (2) A correction of the orchestrator's own reading of the owner's choice (O33), which had called every file ending .md a document: nothing under `.claude/` is a document or a record here, because the role files and the command and skill files there steer the agents and are read by the settings check; a ticket that names one asks for QA. That asks for more QA than the builder's version, never for less; it goes to the owner with the reading itself, in the questions page that follows the third landing. The builder's open points (a `ready` counts when the builder or the reviewer is qa-release; `set ID paths` to documents before closing; `check` has no fault for a ticket closed by hand) are passed to the second coder and the reviewer to be said as they are, and nothing is built for them here.
- 2026-12-30, the orchestrator: paths set to 'agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/tickets/README.md, agents/teams/README.md, agents/orchestrator/reference.py, docs/ops/reference/ticket-states.md' (it was 'agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/tickets/README.md, agents/teams/README.md').
- 2026-12-30, coder-157: TLS-172 built (f803c601, 6b13f8cc, 0e0a4407, 0adff552): complete needs QA's ready unless every path is a document or a record, and nothing under .claude/ is one; reference page updated; test_tickets 75 OK, check 399/0, reference 0 differ, docs, evidence, config and tools checks pass; folder 657 with the 3 known load failures (also alone, under load); old against new: 102 of 17336 cases differ, all the new refusal; guards check-scripts and test-folders need a second party's word.
- 2026-12-30, code-reviewer: verdict accept for commit 0adff552c96eb2fa2557797108b1a7ea491a8300: TLS-172 reviewed at 0adff552: accept; the new tests fail without the rule, test_tickets 75 OK, ticket check 399/0, reference and docs checks 0; the folder's 3 failures are the known load ones; one should-fix (no test holds that QA's newest verdict must be ready) and notes for the merge (WORKFLOWS.md sentence, documents that checks read).
- 2026-12-30, coder-168: TLS-172 fixer (9b6f8111): a test now holds that QA's newest verdict has to be `ready` (an older `ready` then an `accept` is refused; it fails on a tool that takes any earlier `ready`); test_tickets 75 OK; ticket check 399/0, reference, docs and evidence checks pass; whole folder 657 with 4 load failures (one passed alone, three failed again).
- 2026-12-30, code-reviewer: verdict accept for commit 9b6f81114e884b6a3f164ff0f9e77ee005dbd89d: TLS-172 second look: accept at 9b6f8111; the should-fix is fixed and its test fails when the fix is broken; test_tickets 75 OK, ticket check 399/0, reference, docs and evidence checks pass; folder run cut at 577/657 by the reviewer's timeout (rest run by module), with only the three known load failures.
- 2026-12-30, orchestrator: The four lines above are the agents' own: the second coder (it went on from the first coder's two commits and added the exception for `.claude/`, the READMEs' words and the generated page with its fingerprint), its reviewer (accept, one should-fix: no test held that QA's NEWEST verdict must be `ready`), a third coder that added that test, and the second look (4 agents, 412,614 tokens). Accepted at 9b6f8111. Old tool against new, by the builder: 17,336 made-up moves, 102 differ, each of them a move to `complete` that now meets the new refusal (69 were let through before; 33 were refused before for another reason and now get the new line first); none went from refused to accepted. The orchestrator's decisions on the notes: (1) the tool as it is now has three limits the builder tried and named: a `ready` counts although the ticket's builder or reviewer is `qa-release` itself; `set ID paths` to documents while a ticket is in review avoids the rule (the Log shows the change); `check` says nothing about a ticket closed by hand. All three go to the owner with the reading of the choice (the questions' page 3, point 34), since closing any of them is a new refusal of the ticket tool. (2) The generated page's fingerprint holds `move()` only: a later change of `documents_only()` or of its two lists would leave the page's sentence stale without a check noticing: a follow-up ticket (a fingerprint more; no rule). (3) A path word too long for a file name ends `documents_only()` with a traceback and not with the one-line refusal (the ticket does not close); a wide pattern such as `docs/*` counts as documents although it could reach a nested `.claude/` folder (none is tracked): both kept here as known limits, with the README's sentence 'Nothing in a .claude/ folder is either' for the batch's writer to make exact. The documents outside the paths (the commands document, three guides, the student's page) are written by the batch's one writer; then the merge as one commit. FROM THAT MERGE ON the orchestrator's own closings meet the rule: every ticket of this audit has QA's line, so nothing changes in how they close.
- 2026-12-30, doc-keeper-121: TLS-172 documents are committed (69a12c24, not pushed) in /home/user/wt/docs-j5; nothing written for TLS-195. Untrue: pages said the tool never asks for QA at closing, or that QA is only practice. Changed: WORKFLOWS "Tickets"; guides 03, 06, 09 (rule, table, test lists, refusal line); learn page 2, the change's-way diagram and table, layers diagram, ticket tutorial step 6. Not mine, wider than the code: "Nothing in a `.claude/` folder is either" (agents/tickets/README.md "When QA is asked"; also the generated ticket-states page, from reference.py). `docs/` and `agents/*.md` count as documents although they could reach a nested `.claude/` folder. The commit has no attribution lines, as the task asked; the two tool-fix commits have none either. Not checked: the Mermaid picture was not rendered.
- 2026-12-30, code-reviewer: verdict accept for commit 6cb266a81fa86c0b260622479f1fba5929843c93: Review of the documents of TLS-172 at 6cb266a8: accept. The changed sentences match ticket.py, several tried in made-up repositories; test_tickets 75 OK; docs_check, reference --check and ticket.py check clean; two notes, nothing to fix.
- 2026-12-30, orchestrator: The two lines above are the writer's and the documents' reviewer's own (the pass on the branch t/docs-j5: two writers one after the other, one reviewer; 3 agents, 438,088 tokens for both tickets). The reviewer's two notes are kept for a follow-up and change nothing now: two pages for students say 'files' where the tool judges the listed paths (the tickets' guide, which they point to, has it right), and 'Nothing in a .claude/ folder is either' is wider than the code for a path that lies above a deeper .claude/ folder. Merged with its documents as ONE commit, 9b18665641af87968b5816c3e97ac13161d3bedd: each of its 14 files as at the reviewed tip, and ticket.py, test_tickets.py and reference.py byte for byte as at the commit the code's reviewer accepted (9b6f8111).
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: Tests on the merged state, in a checkout of its own at 03882150 (20:24:50 to 20:25:11 UTC): `python3 -m unittest test_tickets test_reference`: 'Ran 117 tests in 20.951s', OK; before it in the main checkout: reference.py --check 0 differ, the documents' check 83 documents 0/0, the settings check 0 faults on its four lines, the ticket check 411 tickets 0 faults, the evidence check 0 changed or missing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, code-reviewer: verdict accept for commit 9c9934738aff38d82091b58861f2b032e63ea4c6: Merge review of TLS-172 at 9c993473: accept. TLS-193 touched only another paragraph of the teams guide; TLS-172's sentence (item 6) is unchanged and matches move(); test_tickets 75 OK, ticket check 411/0, docs, reference and settings checks clean.
- 2026-12-30, orchestrator: The line above is the merge reviewer's own (1 agent, 73,775 tokens, for this ticket and TLS-205): a reviewer that built none of it read, at the batch's tip, the one file under this ticket's paths that a later merge changed again (agents/teams/README.md: another paragraph, by the documents of TLS-193).
