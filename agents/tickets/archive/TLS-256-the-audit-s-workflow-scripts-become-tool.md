---
id: TLS-256
team: tools
owner_team: engineering
title: The audit's workflow scripts become tools of the repository
status: complete
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-31: Extra: all of them. All eleven are approved; I build what fits before 19:00 and park the rest. [The option the owner chose, as it was put to them on Dec 31 for this ticket and ten others; answered at 12:26 UTC.]
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 31: the last follow-ups, from the reviews of TLS-218, TLS-219 and TLS-230, the writers and reviewers of DOC-018, and the audit's own way of working
evidence: `agents/results/audit-dec30/tools/README.md` (Dec 31): the scripts the audit ran its tickets with (one ticket from builder to documents, documents in parts and in lanes, QA of a batch with reviewers' looks at later changes, the merge of a ticket as one commit, the comparison of a ticket's files with its reviewer's commit, calls of the ticket tool from a script) are stored there as records, with the session's paths taken out; nothing runs them, no test holds them, and the gate's table names none of them. The owner confirmed this way of working on Dec 30 (the ledger, section 4, rows O71 to O78) and plans rounds of every team next (row O86)
depends_on: -
paths: agents/orchestrator/workflows/, agents/orchestrator/tests/test_workflows.py, agents/config/test-routing.yaml, agents/orchestrator/README.md, agents/teams/README.md, docs/WORKFLOWS.md
assignee: coder
reviewer: code-reviewer
tests: cd agents/orchestrator/tests && python3 -m unittest test_workflows test_routing; python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py
tokens: 0
---

## What
The audit's orchestrator wrote its own scripts for the steps every ticket goes through, and kept the order
of those steps by hand. A later session that builds many tickets (the rounds the owner plans) would have to
start from the stored copies, find its own paths in them, and learn their order from a guide's paragraph.
What is kept by hand is also what went wrong in the audit: a base commit left as a stand-in, a worktree
not removed, a verdict about an older commit.

## Expected outcome
The scripts live in a folder of the orchestrator's tools, take the session's scratch folder and the
machine's state as arguments, and are held by tests where they are Python. One command runs the steps after
an accept in their fixed order (own lines, merge as one commit, compare the files, the checks on the merged
state, the moves) and stops at the first refusal. The teams' guide names them where it describes a round.

## Proposed change
A folder `agents/orchestrator/workflows/` with the workflow scripts (ticket line, documents in parts and in
lanes, QA of a batch) and the Python helpers (`merge_ticket.py`, `diff_check.py`, `tk.py`, the check of the
two sets of documents) from the stored copies, their paths as arguments; a script `after_accept.py` for the
fixed order after a reviewer's accept; tests for the Python helpers in made-up repositories; the gate's
table gives the folder its checks. No script starts a cloud session, a player or a simulation, and none
writes an approval. The stored copies stay as records.

## Accepted when
- In a made-up repository: `merge_ticket.py` makes one commit that equals the reviewed tip file by file and
  refuses on a changed checkout; `diff_check.py` names a file changed after a reviewer's verdict;
  `after_accept.py` stops at the ticket tool's first refusal and leaves no half-done move.
- The settings check and the documents check pass; the gate's table asks `orchestrator-tests` for the folder.
- The teams' guide and the commands document name the scripts; a reviewer follows the guide's steps once
  with a made-up ticket.

## Decided
2026-12-31: complete. Closed on QA's ready for the merged commit, with this ticket's own command. QA's six should-fix points are filed as TLS-302; until it is built, the guide says what the command does not see.


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bd.md.
- 2026-12-31, orchestrator: needs_owner set to 'yes' (it was 'no').
- 2026-12-31, orchestrator: needs_owner is now yes: this ticket is in point 69 of agents/results/audit-dec30/owner-questions-4.md. On Dec 31 two reviewers that had approved none of the audit's follow-ups held them against the owner's rule of Dec 30 (the ledger, O29: a follow-up that brings a new fault of a check, a new guarded file or a new refusal of a tool is asked first). They found that this one changes a check, the push gate or a refusal, or could not rule it out. It is approved only on the owner's recorded yes.
- 2026-12-31, orchestrator: From the tracing of Dec 31, for whoever builds this after the owner's yes: one more script stands beside the stored copies, agents/results/audit-dec30/tools/own_changes.py (finding G-ORC-2). It lists the commits that change code, a check or a document and names those for which no reviewer's or QA's verdict at that commit or a later one is on record: at a5f4a654, 174 commits, 172 shown, 2 not. The wish that a script writes a ledger's table of tickets and its usage row (finding G-ORC-7) belongs to a ledger of the audit's form; the next session keeps none, so it is not built.
- 2026-12-31, orchestrator: The last sentence of the line above is not right: the next session does keep an evidence ledger of its own (docs/NEXT_SESSION.md, Phase 0). Its form is not set, so there is nothing yet that a script for the audit's table could read; the wish of finding G-ORC-7 is declined for that reason. QA of DOC-051 found it.
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Extra: all of them. All eleven are approved; I build what fits before 19:00 and park the rest. [The option the owner chose, as it was put to them on Dec 31 for this ticket and ten others; answered at 12:26 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 12:26 UTC
- 2026-12-31, orchestrator: For the builder, Dec 31. Built now: the helpers in Python and after_accept.py, with their tests and guides, which is what 'Accepted when' asks for. The four scripts for the Workflow tool are split off as TLS-301, which waits for the owner: their texts describe the audit's machine, the tool needs the owner's word each time, and no line of 'Accepted when' is about them. The gate's table is changed only if it does not ask orchestrator-tests for the folder already.
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. the owner's yes of Dec 31, 12:26 UTC: built today because it fits
- 2026-12-31, code-reviewer: Fix before merging: an ignored file in the main checkout is overwritten silently; a failed check can leave the change staged and hide why; a rename on the branch puts the change outside the ticket's paths; close accepts HEAD or a branch name.
- 2026-12-31, the orchestrator: implementing to testing.
- 2026-12-31, code-reviewer: verdict accept for commit cc3e7dfb95360858301a02a4c778256b06ab06d8: All earlier faults in findings 1 to 7 and 11 are put right; the guide's recovery steps work when followed. Left: small gaps in the guide, nothing that loses work or records something false.
- 2026-12-31, orchestrator: merged as one commit, cc3e7dfb95 (9 files); checks passed before it: cd agents/orchestrator/tests && python3 -m unittest test_workflows test_routing; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, the orchestrator: testing to review.
- 2026-12-31, qa-release: verdict ready for commit cc3e7dfb95360858301a02a4c778256b06ab06d8: QA of cc3e7dfb: the checks pass (55 tests), the guide's steps run from accept to close, no must-fix. Should-fix: fenced fix/not-ready reports are recorded as accept/ready; --also leaves no trace; ignored new files are dropped silently; close takes off-branch commits; several refusals have no test.
- 2026-12-31, orchestrator: Closed on QA's ready for the merged commit, with this ticket's own command. QA's six should-fix points are filed as TLS-302; until it is built, the guide says what the command does not see.
- 2026-12-31, the orchestrator: review to complete. Closed on QA's ready for the merged commit, with this ticket's own command. QA's six should-fix points are filed as TLS-302; until it is built, the guide says what the command does not see.
