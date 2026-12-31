---
id: TLS-217
team: tools
owner_team: engineering
title: A ticket's builder or reviewer may not be the QA seat
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-30: Best for us: small refusal. One small refusal: a ticket's builder or reviewer may not be the QA seat. [The option the owner chose, as it was put to them on Dec 30; answered at 19:31 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from the owner's answers of 19:29 to 20:21 UTC and from one review
evidence: the ledger of the audit, section 4, row O41 (the owner, Dec 30 19:31 UTC); `agents/tickets/ticket.py`: `QA = "qa-release"` is the one name whose `ready` closes a ticket (TLS-172), `set ID assignee NAME` and `set ID reviewer NAME` take that name like any other, and the tool refuses a reviewer who is the builder but not a builder or reviewer who is the QA seat; TLS-172's Log (QA's note that the tool does not check that QA is a third agent)
depends_on: -
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/tickets/README.md, agents/orchestrator/reference.py, docs/ops/reference/ticket-states.md, docs/ops/how-to/06-assign-qa.md
assignee: coder-183
reviewer: code-reviewer
tests: cd agents/orchestrator/tests && python3 -m unittest test_tickets test_reference; python3 agents/tickets/ticket.py check; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py
tokens: 0
---

## What
Since TLS-172 the tool closes a ticket of code only on the QA seat's `ready`. It knows that seat by its name.
Nothing stops the same name from being set as the ticket's builder or its reviewer: then one name builds or
reviews a change and also gives the word that closes it, and the tool sees three steps where there were two.

## Expected outcome
The name of the QA seat cannot be a ticket's builder or reviewer, and a ticket that already has it there
cannot be closed on QA's word. The limit is said where the rule is described: the tool knows names, not
agents, so it cannot prove that QA was a third agent; the orchestrator's records do.

## Proposed change
`agents/tickets/ticket.py`: `set ID assignee NAME` and `set ID reviewer NAME` are refused when the name is the
QA seat's (with or without a number after it), with a line that says why; `move ID complete` is refused, where
QA's word is asked, when the ticket's builder, an earlier builder or its reviewer is the QA seat. `check`
names an open ticket in that state; a closed ticket is history and is not judged. The tool's guide, the
generated page of states and the guide on assigning QA say it.
It adds a refusal to the ticket tool: the owner's yes.

## Accepted when
- Tests: each of the two `set` words is refused for the QA seat's name and for the name with a number; a
  made-up ticket whose reviewer is the QA seat is not closed on a `ready`; every older test passes unchanged.
- `ticket.py check` gives 0 faults on the repository; no move that was refused before is allowed.

## Decided
2026-12-31: complete. QA: ready at 3674d175, no must-fix in the change; its reviewer's verdict counts for that commit; merged on the audit branch as 20dc63f3; not yet on dev (it lands with the next landing)


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-aq.md.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: small refusal. One small refusal: a ticket's builder or reviewer may not be the QA seat. [The option the owner chose, as it was put to them on Dec 30; answered at 19:31 UTC.]"
- 2026-12-30, orchestrator: proposed to approved. the owner's words of Dec 30 are recorded on it
- 2026-12-30, the orchestrator: assignee set to 'coder-183' (it was '-').
- 2026-12-30, orchestrator: approved to implementing. a third builder beside TLS-131 and TLS-213: its paths share no file with theirs; TLS-180, which changed the same script, is merged and in review
- 2026-12-30, coder-183: Built in ce2c704b: the QA seat's name (with or without a number) is refused by `set` as builder or reviewer, `move complete` refuses a code ticket that has it (earlier builders included), and `check` names a ticket not closed in that state; test_tickets and test_reference 126 OK, ticket check 429/0, reference, docs, evidence and config checks clean; 21,936 made-up cases allow nothing BASE refused; the tool knows names, not agents; README, guide 06 and WORKFLOWS text still to be written.
- 2026-12-30, code-reviewer: verdict accept for commit ce2c704bfc23ab55e05209fd5e959d78b301b308: code-reviewer: ACCEPT at ce2c704b; 126 tests OK, the 3 new tests fail on BASE and under one-line breakages, nothing newly allowed in 2,500 made-up cases; for the merge, agents/tickets/README.md line 180 is now untrue and it and docs/ops/how-to/06-assign-qa.md need the new refusals.
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-183) and the reviewer's (accept at ce2c704b, nothing to fix; 2 agents, 241,807 tokens). What the builder measured: over 21,936 made-up cases the changed tool accepts nothing that the tool before refuses; no ticket of this repository, open or closed, has the QA seat as builder or reviewer. The orchestrator's decisions on the notes: (1) on a ticket whose paths are all documents `set` refuses the seat all the same: that is the owner's sentence (a builder or reviewer may not be the QA seat) and it stays; (2) a seat written into a ticket's head by hand is not caught at closing where no QA's word is asked, and is forgotten after reject and reopen; a name such as 'qa-release and coder-1' or 'qa-release-v2' is taken: within the limit the tool's own text names (it knows names, not agents; the orchestrator's records show who worked), recorded here and not built; (3) the documents (the tickets' guide, where one sentence is now untrue, and guide 06) are written by the batch's writer now; the commands document's one sentence goes with DOC-037 (another writer holds that file now).
- 2026-12-30, doc-keeper-141: Documents written in 0efd28cd (agents/tickets/README.md: a new bullet in what `check` finds, one sentence in the row for assignee and reviewer, "When QA is asked" rewritten, where the untrue sentence stood; docs/ops/how-to/06-assign-qa.md: Preconditions, what the close asks, the tests' class, one new item under "If it fails"); every refusal tried in a made-up tickets folder. Differs from the builder's proposal: 'however it is written' is replaced by what the tool ignores (capitals, marks, spaces, a 'the' before it), since `qa-release-v2` and two names in one value are taken; 'the Log keeps who built it' is dropped, which is not so for a builder written by hand. Not mine and now untrue: docs/ops/how-to/09-pass-review-and-qa.md step 4 and docs/learn/tutorials/1-follow-a-ticket.md step 6 show the tool's older lines; docs/learn/explanation/2-how-a-change-earns-trust.md says one rule of a script enforces QA's place. Incomplete only: the "If it fails" lists of guides 03, 04 and 05.
- 2026-12-30, code-reviewer: verdict accept for commit 0efd28cd9b5ecbbeb05a9c7ff9c37ef6d4c4c02b: Review of the documents of TLS-217 at 0efd28cd: ACCEPT. Changed sentences match ticket.py and the refusals were tried in made-up tickets; no must-fix. For the merge: how-to 09 step 4 and tutorial 1 step 6 show old code output, and the explanation page on trust names only one rule for QA.
- 2026-12-30, orchestrator: The two lines above are the documents' writer's (doc-keeper-141) and the documents' reviewer's (accept at 0efd28cd; 2 agents, 239,262 tokens). Both name three pages outside the writer's two files that the change made untrue (guide 09 step 4, the first tutorial's step 6, the explanation page on trust) and three guides whose lists of refusals are incomplete (03, 04, 05). The orchestrator's decision: they are put right before the merge, by a second writer on the same integration branch, read by a reviewer (rule 6: a document changes in the commit of what it describes); the ticket is merged after that.
- 2026-12-30, doc-keeper-142: Documents, second part, written in de4be475: guide 09 (step 4's shown lines are the tool's own again; its command is now `grep -A9 ... | cut -c1-110`, because `-A5` stopped inside the new condition; one table row; the tests' class), the first tutorial (step 6's shown lines and one paragraph), the explanation page on trust (the second rule and its limit: names, not agents), guides 03, 04 and 05 (one item each under "If it fails", the lines as the tool printed them in a made-up tickets folder). Found outside my files and not changed: docs/learn/diagrams/2-a-changes-way.md, the row 'review to complete', lists what that move needs without the new refusal.
- 2026-12-30, code-reviewer: verdict accept for commit de4be475477a844d02615c6b995cfb8326660696: Review of the documents of TLS-217 at de4be475: ACCEPT. The changed sentences and shown outputs of the six pages match the tool; reference check 0 differ, docs check 0 missing and 0 stale, ticket check 0 faults, test_tickets 84 OK. Notes only: diagrams page 2 (row review to complete) and guide 05's list of check lines do not name the QA-seat refusal.
- 2026-12-30, orchestrator: The two lines above are the second writer's (doc-keeper-142) and the reviewer's (accept at de4be475; 2 agents, 208,476 tokens). Their two notes (the diagram's row 'review to complete' and guide 05's list of `check` lines are incomplete, not untrue) are passed on to DOC-018. The ticket is merged onto the audit branch as ONE commit: the code as reviewed at ce2c704b and both parts of its documents.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing. merged onto the audit branch as one commit (20dc63f3: the code as reviewed at ce2c704b and the documents as reviewed at 0efd28cd and de4be475; the four code files compared byte for byte with the reviewed commit, the twelve merged files as at the integration branch's tip)
- 2026-12-30, orchestrator: Tests on the merged state (the orchestrator, in a checkout of its own at 20dc63f3, Dec 30, from 22:22 UTC, beside three builders): `cd agents/orchestrator/tests && python3 -m unittest test_tickets test_reference`: 'Ran 126 tests in 23.796s', 'OK', exit 0. On the same commit: `ticket.py check`: 431 tickets, 0 faults (the main checkout's tool is the merged one from here on); `reference.py --check`: 6 pages, 0 differ; `tests/docs_check.py`: 83 documents, 0 missing paths, 0 stale commands; `check_config.py`: five lines, each 0 faults; the evidence check: 0 changed or missing. Nothing machine-dependent in these tests. QA has not read it yet.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-31, qa-release: verdict ready for commit 3674d17555d6b513e86a224884418413754e06c1: QA of TLS-217 at 20dc63f3: ready; set, complete and check treat the QA seat as the guide says, hand-written seats included, nothing refused before is allowed, its 3 new tests fail on the old tool, quoted lines match the tool. WHY: the QA seat is refused as the guide says, and nothing is newly allowed
- 2026-12-31, orchestrator: The line above is QA's, in its own words (an agent of the QA seat that built and reviewed none of this, in a checkout of its own at 3674d175; the run from Dec 30, 23:54:31 UTC). Ready, nothing to decide.
- 2026-12-31, orchestrator: review to complete. QA: ready at 3674d175, no must-fix in the change; its reviewer's verdict counts for that commit; merged on the audit branch as 20dc63f3; not yet on dev (it lands with the next landing)
