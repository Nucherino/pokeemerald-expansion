---
id: DOC-035
team: docs
owner_team: engineering
title: The rules the owner settled on Dec 30, written where each lives
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: from the owner's answers of 19:29 to 20:21 UTC and from one review
evidence: the ledger of the audit, section 4, rows O68 (a release needs all 19 checks), O69 (the standing list of what stays closed, beside the spending approval), O71 (in an audit a ticket closes on QA's word), O73 (the orchestrator's whole test folder once after a batch's merges), O75 (one writer at a time for a batch's documents), O76 (a big documents ticket is split), O77 (the tests that depend on the machine), O79 (a first small task for a seat that has never worked); `docs/WORKFLOWS.md`, "Release", says nothing of a skipped check; `agents/tickets/README.md` and `agents/teams/README.md` do not hold the other rules
depends_on: -
paths: docs/WORKFLOWS.md, agents/tickets/README.md, agents/teams/README.md, agents/teams/release.md
assignee: doc-keeper-147
reviewer: -
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
On Dec 30 the owner settled eight rules of how the work is done. They are in the audit's ledger, which is a
record and not a guide: a later session reads the guides.

## Expected outcome
Each rule stands once, in the document that holds its kind of fact, in plain words, with the day the owner
settled it. No rule is written that the owner did not settle, and none is widened.

## Proposed change
`docs/WORKFLOWS.md`: beside the spending approval, the standing list of what stays closed whatever that
approval says (players, a balance round, a simulation without its own dated yes, a change of the game from a
run's result, anything public), and in "Release" that a release is made only from a commit at which all 19
checks passed, none skipped. `agents/tickets/README.md`: in an audit a ticket closes on QA's word on the
audit's branch and the report lists what has landed on `dev`. `agents/teams/README.md`: the orchestrator's
whole test folder runs once after a batch's merges and before QA; one writer at a time writes a batch's
documents and one reviewer reads them; a big documents ticket is split into parts for writers one after
another; the tests that depend on the machine are named in each record and run alone once the machine is
quiet; a seat that has never worked gets a first small task in its team's next round. `agents/teams/release.md`
points to the release rule.

## Accepted when
- Each of the eight rules is in exactly one document, and each sentence agrees with the owner's words in the
  ledger's row; the documents check and the settings check pass.
- A reviewer who wrote none of it has compared each sentence with its row.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-aq.md.
- 2026-12-30, orchestrator: proposed to approved. documents only: it writes down, where each lives, eight rules the owner settled on Dec 30 (the ledger's rows O68 to O79); it changes no rule
- 2026-12-30, orchestrator: For this ticket's writer, from QA of TLS-212 (Dec 30): agents/teams/README.md (near lines 97-100 at 56ca01e6): the heading 'What every seat is told ...' and the older sentence 'Every agent has a shell' say more than is so: the player, the interviewer, the caretaker and the orchestrator have no role file and are not told the paragraph, and the same guide says players start with no tools but the game's; the paragraph's last sentence says what holds for a seat without a role file. Make the heading and the sentence say that. The paragraph itself is held byte for byte by the settings check: do not change it.
- 2026-12-30, the orchestrator: assignee set to 'doc-keeper-147' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing. two writers one after another (doc-keeper-147: the teams guide; doc-keeper-148: the commands document, the tickets guide, the release page), then a reviewer that wrote none of it; a second writer for what it finds (doc-keeper-149)
