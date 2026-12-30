---
id: TLS-124
team: tools
owner_team: engineering
title: The ticket tool's check finds what its moves refuse
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, findings tix-1, tix-4, tix-5, tix-6, tix-7 and the verifier's "missed" 1 (all confirmed), tix-3 (partly)
depends_on: TLS-123
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/tickets/README.md
assignee: coder-11
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/tickets/ticket.py check
tokens: 0
---

## What
`ticket.py check` is said to report every ticket that is not as the tool would have left it. It does not notice a
reviewer who built the ticket earlier, a ticket being built whose dependency is not complete, dependencies in a
circle, or a ticket past `proposed` with an empty "Accepted when": a hand edit or `set depends_on` gets these
past it. With two files of one id, `log`, `set` and `move` write into whichever sorts first. `--by` may hold a
new line, which writes a heading into a ticket's Log. A ticket in `testing` reaches `rejected` by way of
`blocked`, which the README's table says cannot be. A write computes the standing faults once for every fault.
When the board cannot be written after the ticket was, the tool says "refused" although the ticket changed. And
no command writes a section, so a ticket made with `new` needs a hand edit before it can be proposed.

## Expected outcome
`check` reports each of these, the tool refuses to write to an id that two files share, and no argument can
write a line of its own.

## Proposed change
- `faults()`: an earlier builder as reviewer; from `implementing` on, a dependency that is not complete; a circle
  of dependencies; from `proposed` on, an empty "What" or "Accepted when" (tickets brought over from the old form
  excepted, as today).
- `find()`: two files with one id is a refusal for `log`, `set`, `move` and `yes`, naming both files.
- `--by` must be one line of the names the tool already knows as a "who".
- A held ticket is rejected only where its `resume` state could be; the README's table says the same.
- The standing faults are computed once a write.
- A failure after the ticket was written says what was written and what was not.
- `ticket.py section ID NAME TEXT` writes "What", "Expected outcome", "Proposed change" or "Accepted when" of a
  ticket that is not yet `approved`, with a Log line.

## Accepted when
- One test for each line above that fails on today's tool (the report shows that run).
- `ticket.py check` on the real tickets still reports 0 faults, or the report lists each fault it now finds: none
  is repaired by the coder.
- Every test of `agents/orchestrator/tests` passes.

## Decided
2026-12-30: complete. built by a coder, accepted by a code-reviewer that did not build it after one fix by another coder (1a2ea901), found ready by QA in its own checkout; merged as 473968b9. QA's two should-fix points go to a follow-up ticket


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix found by the audit of Dec 30 and confirmed by a verifier that did not find it; no decision about the game or about paid work
- 2026-12-30, orchestrator: assignee set to 'coder-11' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, code-reviewer: built by coder-11 (8af9bc66): the new faults of check, the refusal of an id two files share, --by as one line of a name, a held ticket's rejection, the standing faults computed once a write, 'not finished:' after a write that failed later, and the command section; 10 new tests, each failing on the old tool; one earlier assertion changed (it now expects 'not finished:' and checks more). First review: fix: section on a reopened closed ticket took blank lines out, so the evidence check would have failed (68 of 251 closed tickets, tried on a copy). Fixed by another coder (1a2ea901): add_to only inserts; new test with the evidence check's own comparison; 251 closed tickets tried on a copy, none loses a line. Second review: accept; 282 closed tickets tried, none loses a line; 42 ticket tests and 261 orchestrator tests OK. Decided by the orchestrator: an empty Accepted when is a fault from approved on (a proposal may leave it out); a dependency of a ticket that is being built cannot be reopened. Merged as 473968b9 with the two commands added to docs/WORKFLOWS.md and one sentence of agents/tickets/README.md made exact (a name may hold an underscore). After the merge: test_tickets.py 42 OK, check 313 tickets 0 faults, docs_check and evidence_check 0 faults. For a later ticket: move to implementing ends in a traceback when another ticket's header cannot be read
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of the merged commit 473968b9, read at 55f1ed44 in a checkout of its own: READY. No must-fix. 42 ticket tests OK, check 313 tickets and 0 faults, evidence 0 changed; against the scripts of 69fd24e5 the new tests fail (40 failures, 9 errors). On a scratch copy every new fault built by hand was reported, bad --by values and heading lines were refused, and 279 of 283 archived tickets were reopened, written into and closed again without losing a line (4 refused to reopen because tickets being built depend on them, as decided). Should-fix, for a follow-up ticket: a Log text that quotes the tool's own words "assignee set to" with the reviewer's name makes a fault that only a hand edit cures; 'section' can still rewrite a ticket's text after the owner's yes is recorded; the README's row for 'assignee' and one refusal leave out the underscore.
- 2026-12-30, orchestrator: review to complete. built by a coder, accepted by a code-reviewer that did not build it after one fix by another coder (1a2ea901), found ready by QA in its own checkout; merged as 473968b9. QA's two should-fix points go to a follow-up ticket
