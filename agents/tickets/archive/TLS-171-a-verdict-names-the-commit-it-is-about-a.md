---
id: TLS-171
team: tools
owner_team: engineering
title: A verdict names the commit it is about, and the tool shows a closed ticket whose files changed afterwards
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 3
found_by: The orchestrator, the audit of Dec 30: follow-up tickets from the four group audits, the seat probe, and the reviews of the gate's and the check machines' tickets
evidence: agents/results/audit-dec30/audit/groups.json (the QA group's findings 2 and 6, the orchestrator group's finding 1); agents/results/audit-dec30/ledger.md, section 10 (06:30 UTC: the orchestrator recorded a reviewer's accept for a commit the reviewer had not seen); commit d203ebf7 (three lines of `agent_cost.py` changed after TLS-126 was closed, read by no reviewer)
depends_on: -
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/tickets/README.md, agents/orchestrator/reference.py, docs/ops/reference/ticket-states.md, docs/ops/reference/commands.md
assignee: coder-63
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_tickets.py; python3 agents/tickets/ticket.py check; python3 tests/docs_check.py
tokens: 0
---

## What
A reviewer's or QA's verdict reaches the ticket as a Log line that the orchestrator types, with a free `--by` and
free text. Nothing says which commit the verdict is about, so a line can say accept for a commit its author never
saw: on Dec 30 this happened once, was refused by the permission system and put right by another review. And
when a file of a closed ticket is changed again, nothing shows it: the closed ticket still reads as verified.

## Expected outcome
A verdict line holds the commit it was given for in a fixed form, the tool refuses a move that rests on a verdict
for another commit than the one named, and `ticket.py check` lists closed tickets whose files have a later commit.

## Proposed change
- `ticket.py log` takes `--verdict accept|fix|reject|ready|not-ready --commit SHA`; the line is written in one
  fixed form. `move ID review` and `move ID complete` take `--commit SHA` and are refused when the newest verdict
  of the reviewer (for `complete`: of the reviewer, and of QA where the ticket has one) names another commit or
  is not an accept or a ready.
- `ticket.py check` prints, as notes and not as faults, each ticket closed since a given base whose `paths` have
  a commit later than its closing. It only reads.
- `agents/tickets/README.md` says both. Tickets closed before the change keep their free lines.

## Accepted when
- New tests, each failing without the change: a verdict for commit A and a move with commit B is refused; a
  verdict `fix` followed by a move to complete is refused; a closed ticket with a later commit on one of its
  paths is listed and one without is not.
- `python3 agents/tickets/ticket.py check` on the repository: 0 faults, and the list holds TLS-126 (its file
  changed in d203ebf7).
- The existing tests pass unchanged.

## Decided
2026-12-30: complete. Reviewed (accept, by a reviewer that built none of it) and checked by QA (ready for 7a8f0f60). On the audit's branch as 7a8f0f60; not yet on `dev`. Follow-up: DOC-027.


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-l.md.
- 2026-12-30, orchestrator: paths set to 'agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/tickets/README.md, agents/orchestrator/reference.py, docs/ops/reference/ticket-states.md, docs/ops/reference/commands.md' (it was 'agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/tickets/README.md').
- 2026-12-30, orchestrator: The change reaches `move`, whose text `agents/orchestrator/reference.py` holds a fingerprint of, and two pages that script writes: all three added to the paths before the approval (the pages are written by the script, never by hand).
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: Made exact before the build, in three points the Proposed change leaves open. (1) When does a verdict count for the commit a move names? When it names that commit, or when every file of the ticket's `paths` is the same, byte for byte, in both commits (git compares them). The audit's own way of working needs this: a reviewer reads the builder's commit in a worktree, the merge on the branch is another commit with the same files, and QA reads the merged state. A verdict for a commit whose files differ in the ticket's paths does not count. (2) `--commit` on `move ID review` and `move ID complete` is asked for as soon as the ticket's Log holds a verdict line in the fixed form; a ticket whose Log holds none moves as it does today, so the existing tests pass unchanged and tickets with free lines keep them. (3) The list of closed tickets whose files changed afterwards is printed by `check` after its usual lines, as notes: it changes neither the last line's form nor the exit code, and where the base cannot be read it says so in one line or prints nothing (the builder chooses and says which, so that the existing tests pass unchanged).
- 2026-12-30, orchestrator: assignee set to 'coder-63' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-63: built by coder-63 (cd1f2ac9): log takes --verdict with --commit and writes one fixed line; once a Log has one, move to review or complete needs --commit and the newest accept or ready of the reviewer (for complete also qa-release's) for that commit or one with the same files under paths; check notes, on stderr, tickets closed since origin/dev with later commits on their paths (TLS-126 listed, 0.8 s). 9 new tests, test_tickets 55 OK, check 369 tickets 0 faults, docs_check and tools_check OK; reference pages ticket-states.md and commands.md to be written at the merge; full folder 480 tests with 1 expected and 4 load failures
- 2026-12-30, code-reviewer: code-reviewer read cd1f2ac9: accept, nothing must be fixed; 55 ticket tests pass, check gives 369 tickets and 0 faults with TLS-126 listed; only the expected test_reference failure until the two pages are generated; notes: paths can be changed after a verdict, and QA's word counts only under the name qa-release.
- 2026-12-30, orchestrator: The line above is the reviewer's own, for `cd1f2ac9`: accepted, nothing to fix. Not merged yet: the documents' sentences and the two generated pages come with it in one commit. The reviewer's notes go to TLS-179, the next ticket on this script: the ticket's paths can be changed after a verdict and the verdict then counts for other files; a QA verdict under another name than `qa-release` is not asked; `check` now prints its notes after the count line, on the error stream, so a reader that joins both streams sees a note last (the gate still reads the pass). A fourth test of the locks that fails under load is noted on TLS-127.
- 2026-12-30, doc-keeper-46: TLS-171: verdict lines, `--commit` and the `note:` lines in WORKFLOWS, the teams guide, the how-to and learn pages; shown outputs re-copied. One false phrase in the tickets README: notes go to stderr, so only standard output keeps its last line.
- 2026-12-30, code-reviewer: Review of the documents of TLS-171 at 75ad98dc: ACCEPT. Verdict, --commit and note: sentences match ticket.py as tried in a made-up repository; note: code-reviewer.md still says 'accept with fixes'. test_tickets 55 OK, ticket.py check 0 faults.
- 2026-12-30, orchestrator: The two lines above are the writer's (doc-keeper-46, from its report; its commit of this ticket's documents is `75ad98dc` on the integration branch `t/w3c`) and the documents' reviewer's own (verdict accept, with notes and no finding to fix). The code on that branch is `af1bc5d1`, byte for byte the commit its reviewer accepted. Code and documents go onto the audit's branch in one commit once the second landing's candidate is cut, so that the candidate holds only what QA has read; QA then reads the merged state.
- 2026-12-30, code-reviewer: verdict accept for commit 75ad98dc19a016b3a10fd18dc62e0f97a8c9a860: Review of the documents of TLS-171 at 75ad98dc: ACCEPT. Verdict, --commit and note: sentences match ticket.py as tried in a made-up repository; note: code-reviewer.md still says 'accept with fixes'. test_tickets 55 OK, ticket.py check 0 faults.
- 2026-12-30, orchestrator: The verdict line above holds the documents' reviewer's own words a second time, now in the tool's fixed form (the tool has it since this batch's own merge). The commit it names, `75ad98dc`, is the tip of the integration branch the reviewer read: it holds this ticket's code, byte for byte as its code reviewer accepted it, and its documents. Merged onto the audit's branch as `7a8f0f60` (code, documents and the pages `reference.py` writes, in one commit); the files under this ticket's paths are the same there, which the tool checks at the move.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 7a8f0f604d22e34507528d636544e16de0471ed1: QA of 7a8f0f60: Accepted-when holds. 55 tests pass, the 9 new ones fail on the old script, check gives 373 tickets and 0 faults and lists TLS-126. In a made-up repository every refusal tried held: fix, not-ready, other files, HEAD, a branch, an unknown commit, imitated lines. The verdict lines of the four tickets in review have the README's form and count for c05b689b.
- 2026-12-30, orchestrator: The verdict line above is QA's own: one agent that built and reviewed none of this batch read its three merged tickets in a checkout of its own at `c05b689b`, ran each ticket's tests on the old script and on the new one, and tried cases of its own in made-up folders. Its note on the reviewer's role file ('accept with fixes', a verdict the tool has no word for) is DOC-027. Its answer on the guarded script: `move` only gains refusals, the count line and the exit code of `check` are unchanged and its notes go to stderr (`pre_push.judge` on `tickets`: passed); the tests only gained lines; `reference.py`'s pin of `move` was set again because `move` changed.
- 2026-12-30, orchestrator: review to complete. Reviewed (accept, by a reviewer that built none of it) and checked by QA (ready for 7a8f0f60). On the audit's branch as 7a8f0f60; not yet on `dev`. Follow-up: DOC-027.
