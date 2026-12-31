---
id: TLS-214
team: tools
owner_team: engineering
title: The page of the ticket states also follows the rule that says what a document is
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from an accident on the orchestrator's machine and from five reviews
evidence: TLS-172's Log (Dec 30): the reviewer's note and the orchestrator's decision (2); `agents/orchestrator/reference.py` keeps a fingerprint of `ticket.py`'s `move()` (`MOVE_SHA256`) and of `set_field()`, not of `documents_only()` or of the lists it reads; `docs/ops/reference/ticket-states.md` says which tickets close without QA's `ready`
depends_on: -
paths: agents/orchestrator/reference.py, agents/orchestrator/tests/test_reference.py, docs/ops/reference/ticket-states.md, docs/WORKFLOWS.md
assignee: coder-209
reviewer: code-reviewer
tests: cd agents/orchestrator/tests && python3 -m unittest test_reference test_tickets; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
Since TLS-172 a ticket closes without QA's `ready` only when every one of its paths is a document or a record,
and `documents_only()` in `agents/tickets/ticket.py` says what those are. The generated page of the ticket
states repeats that in a sentence. The script that writes the page notices a change of `move()` by its
fingerprint; a change of `documents_only()` or of its lists would leave the page's sentence stale, and no
check would say so.

## Expected outcome
A change of what counts as a document or a record makes `reference.py --check` fail until the page's sentence
has been read again and the fingerprint renewed, as it does for `move()` today.

## Proposed change
`agents/orchestrator/reference.py`: one fingerprint more, over `documents_only()` and the names it reads, with
its row in the test that holds the fingerprints to the code (`test_reference.py`). The page itself changes only
if its sentence is found untrue when read against the function. No rule of the ticket tool changes.

## Accepted when
- A changed `documents_only()` (a made-up edit in a test) makes the check fail with a line that names it.
- On the repository: "6 reference pages checked, 0 differ".

## Decided
2026-12-31: complete. QA ready at f59783a3 (QA N, Dec 31); closed on QA's word on the audit's branch (O71), not yet on dev


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ap.md.
- 2026-12-30, orchestrator: Filed from TLS-172's reviewer (its note, Dec 30). Approved by the orchestrator under the owner's answer of Dec 30, 16:25 UTC (the ledger, O29: a follow-up is self-approved only when it changes no rule): it gives the script that writes the reference pages one fingerprint more, of the kind it holds for `move()` today; no rule of the ticket tool, of the gate or of a check changes. `reference.py` and its test are under the guards `check-scripts` and `test-folders`: the push that carries it needs a second party's word. Built after TLS-172 is merged (it reads that ticket's function).
- 2026-12-30, orchestrator: proposed to approved. one fingerprint more for a generated page, as the script holds for move() today; no rule changes (O27, O29)
- 2026-12-30, orchestrator: A correction of the orchestrator's line above that begins 'Filed from TLS-172's reviewer': `reference.py` is under no guard of the push gate; only its test file is (the guard `test-folders`). Found by QA of TLS-172 on Dec 30. So the push that carries this ticket needs a second party's word for the test file alone.
- 2026-12-31, orchestrator: assignee set to 'coder-209' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. one builder (coder-209) in a worktree of its own; its three paths are no other ticket's that is being built (TLS-216, which changed two of them, is in review)
- 2026-12-31, coder-209: TLS-214 built (70e21b0c, 9a749bc3): reference.py holds documents_only() and the 13 names it reads to fingerprints; ticket-states.md now says a pattern's folders are read only before its first mark (docs/*/.claude/a.py counts as a record); test_reference + test_tickets 132 OK, --check 0 differ, tools_check 184 OK (4 skipped); no rule changed.
- 2026-12-31, code-reviewer: verdict accept for commit 9a749bc3afb4dd0528eba1582ebb7154abe29f08: TLS-214 review: accept at 9a749bc3; documents_only() and its 13 names are pinned, each edit fails --check and is named, new tests fail on BASE, checks pass; three notes (silent exotic rebindings, a WORKFLOWS sentence, nested .claude patterns).
- 2026-12-31, orchestrator: The two lines above are the agents' own (two agents, 229,246 tokens by the workflow's own count; no fix round). What I do with the reviewer's three notes: (1) the script's own text names one way a change can pass unseen and there are more (a rebinding through globals(), setattr on the module, a star import and the like; the ticket tool uses none of them): kept as a note for whoever next changes that script, no ticket; (2) the commands document's part on the reference pages must say that the script can also name a changed, new or dropped name that documents_only() reads: one sentence, written by a writer on the branch with this code and merged in the same commit, as soon as the commands document is free (another ticket that is being built holds it now, so this ticket's paths gain that file then); (3) a pattern whose wildcard comes before a `.claude/` folder counts as a record: the page says so since this change; whether the tool should refuse such a pattern changes a rule, so it becomes a proposed ticket for the owner's list, and the sentence for the ticket tool's guide goes to DOC-037, which holds that file.
- 2026-12-31, orchestrator: paths set to 'agents/orchestrator/reference.py, agents/orchestrator/tests/test_reference.py, docs/ops/reference/ticket-states.md, docs/WORKFLOWS.md' (it was 'agents/orchestrator/reference.py, agents/orchestrator/tests/test_reference.py, docs/ops/reference/ticket-states.md').
- 2026-12-31, orchestrator: Its paths gain docs/WORKFLOWS.md (the ticket is under no recorded yes): the part 'Reference pages' of the commands document tells whoever changes the ticket tool what to do when the script names a changed function; since this code the script also follows every name that `documents_only()` reads, and the code's reviewer asked for that sentence to be widened at the merge. TLS-218, which held the document, is in review. One writer writes the sentence on a branch that holds this ticket's reviewed code as one commit (t/docs-j25, BASE d3c88b7b: the three files are the blobs accepted at 9a749bc3), a reviewer that wrote none of it reads it, and code and sentence are merged as one commit.
- 2026-12-31, doc-keeper-205: TLS-214: commands document sentence written (360ab50d): what to do when reference.py names a name documents_only() reads; three cases tried in a made-up tree, --check clean; docs_check, reference --check, check_config, test_reference (48 OK) pass.
- 2026-12-31, code-reviewer: verdict accept for commit 360ab50d8f19da3c2728b260d58422801fde804c: Review of TLS-214 at 360ab50d: accept. The new sentence in "Reference pages" matches reference.py: six made-up cases (changed, newly read, dropped, renamed) each ended with --check clean after following the lines; checks pass; no findings.
- 2026-12-31, orchestrator: The two lines above are the agents' own (two agents, 148,631 tokens by the workflow's own count; no fix round). The writer changed the builder's words in three places where the script does otherwise (the names are top-level names of the ticket tool; the page's sentences stand in the script, not on the generated page; for a name no longer read there is nothing of it to read), and the reviewer made six cases happen in a made-up tree and followed the printed lines to a clean `--check` each time. The builder's other proposal, one sentence for agents/tickets/README.md on patterns, goes to DOC-037, which holds that guide; the question whether the ticket tool should refuse a pattern that can reach a nested `.claude/` folder changes a rule: a proposed ticket for the owner's list. Next: merged as one commit, code and sentence.
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: implementing to testing. merged as one commit 51d34df8 (code as reviewed at 9a749bc3, the sentence as accepted at 360ab50d); its tests run on the merged state
- 2026-12-31, orchestrator: Merged as ONE commit 51d34df8d216ed959bcb077bf97585e3562feb60 (Dec 31, 02:43 UTC): four files; the script, its tests and the generated page are the blobs the code's reviewer accepted at 9a749bc3, the commands document the blob accepted at 360ab50d. Tests on the merged state, run by the orchestrator in the main checkout (02:43:40 to 02:44:21 UTC): `cd agents/orchestrator/tests && python3 -m unittest test_reference test_tickets`: Ran 132 tests in 40.961s, OK; `python3 agents/orchestrator/reference.py --check`: 6 reference pages checked, 0 differ; `python3 tests/docs_check.py`: 83 documents checked, 0 missing paths, 0 stale commands; the settings check: five lines, 0 faults each; `ticket.py check`: 449 tickets, 0 faults; the evidence check: 0 changed or missing.
- 2026-12-31, orchestrator: testing to review. its tests passed on the merged state; the files are the blobs the reviewers accepted; QA follows in the next batch
- 2026-12-31, qa-release: verdict ready for commit f59783a36cb4391777c0878019cecd6c127fae93: QA of TLS-214 at 51d34df8: ready; a change of each of the 14 names, a new read and a dropped one fail --check by name; 6 new or changed tests fail on the old script; the page holds against the function; 6 pages, 0 differ. Notes: exotic rebindings pass; a top-level name like a local is flagged.
- 2026-12-31, orchestrator: The line above is QA's own. QA N ran at f59783a3 in checkouts of its own: five QA agents for fourteen tickets and two reviewers' looks at nine of them, 1,435,122 tokens by the workflow's own count. QA's four notes: (1) more rebindings pass unseen than the script's text names (an attribute replaced inside a function, 'except ... as NAME', a match capture, sys.modules[__name__].NAME); the ticket tool uses none; (2) a top-level variable of ticket.py with the name of a local of documents_only() makes --check say the function now reads it, which errs on the strict side; (3) a constant rebound by a def with 'global' is reported with '()' as if it were a function: all three kept as notes for whoever next changes that script, no ticket; (4) the proposed ticket this Log announced (whether the tool should refuse a pattern whose wildcard can reach a nested .claude/ folder) was not filed at QA's commit: filed now, for the owner's list.
- 2026-12-31, orchestrator: review to complete. QA ready at f59783a3 (QA N, Dec 31); closed on QA's word on the audit's branch (O71), not yet on dev
