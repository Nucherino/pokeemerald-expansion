---
id: TLS-138
team: tools
owner_team: engineering
title: A ticket or queue change asks for seconds of checks, not a minute
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, finding gate-5 (partly: the board is compared with the tickets only in the orchestrator's tests)
depends_on: TLS-124, TLS-120
paths: agents/config/test-routing.yaml, agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/orchestrator/tests/test_routing.py
assignee: coder-94
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests
tokens: 0
---

## What
Every push of a ticket file or of the queue's file runs the orchestrator's tests, about 60 seconds, because the
only comparison of the board with the tickets lives there. The always-run checks take 3 seconds.

## Expected outcome
`ticket.py check` compares the board with the tickets itself, and a change of ticket files or of the queue's
file asks for the always-run checks only.

## Proposed change
- `ticket.py check` compares `BOARD.md` with what the tool would write and names a difference as a fault. It still only reads.
- The routing table asks, for a change of ticket files, the board, the closed list or the queue's file, for the always-run checks only. A change of `ticket.py` itself, or of any script, asks for the orchestrator's tests as today. The test that compares the board with the tickets stays.
- The table is guarded, and this change asks for less: the push that brings it carries a second party's word for `gate`, given after reading that `ticket.py check` now holds the comparison.

## Accepted when
- A board that lacks a ticket fails `ticket.py check`; `needed()` for a ticket file holds no `orchestrator-tests`.

## Decided
2026-12-30: complete. built, reviewed by an agent that did not build it, its documents written and reviewed by two others, merged as a5275e75, and found ready by QA on the merged state 0f5d5bf5


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: section 'Proposed change' written.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json). It makes the routing table ask for less on a ticket file: the push that brings it needs a second party's word for `gate`.
- 2026-12-30, orchestrator: paths set to 'agents/config/test-routing.yaml, agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/orchestrator/tests/test_routing.py' (it was 'agents/config/test-routing.yaml, agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py').
- 2026-12-30, orchestrator: Made exact before the build. (1) `agents/orchestrator/tests/test_routing.py` is added to the paths: the test of the second half of 'Accepted when' (what a ticket file asks) belongs beside the table's other tests. pre_push.py is not in the paths and is not changed: the table alone says what a path asks. (2) 'Ticket files, the board, the closed list or the queue's file' are named by exact patterns in the builder's report, each with the checks it asks before and after; `agents/tickets/ticket.py`, `agents/tickets/README.md` and every script ask what they ask today. (3) Before the queue's file asks for less, the builder names every test of the orchestrator's folder that reads the real `agents/orchestrator/queue.json`, the real tickets or the real board, and says what protects the same thing afterwards; where nothing would, that file's rule stays as it is and the report says so. (4) `ticket.py check` compares the board and the closed list with what `board` would write, by the same code and not a second one, and still only reads.
- 2026-12-30, orchestrator: assignee set to 'coder-94' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-94: TLS-138 built (dbd256c8): `ticket.py check` holds BOARD.md, CLOSED.md and archived builder lines; ticket files, board and closed list ask for the always-run checks only; queue.json unchanged (a test reads the real one); 137 tests OK, check 381/0; 2 reference pages to regenerate.
- 2026-12-30, code-reviewer: verdict accept for commit dbd256c843ddbcdaf307a0bbd9c3fd87f3eea3a1: Review of TLS-138 at dbd256c8: accept. Accepted when is met and its tests fail without the change; no change list asks for more, and only ticket files, the board and the closed list ask for less. At the merge: run reference.py (2 pages), add the two new faults to agents/tickets/README.md, and give the guard words gate, check-scripts and test-folders.
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-94, `dbd256c8`) and its reviewer's own (accept: 34 made-up change lists, old table against new: none asks for more, and only ticket files, the board and the closed list ask for less; breaking each of the three parts fails its tests). Decided: (1) the fault for a builder's line in an archived Log that would not be read goes beyond the ticket's text and is accepted: it replaces what only a test that reads the real tickets held, and without it an archived ticket could not ask for less. (2) The queue's file keeps its checks, as the Log's point 3 allows: nothing that runs for every change reads the queue. The title's 'queue' half is therefore not delivered and is not asked again. (3) A board with CRLF line ends passes `check`; `.gitattributes` holds `*.md` to LF, so it stays. The two generated pages are written again by reference.py at the merge; the push needs a second party's word for `gate`, `check-scripts` and `test-folders`.
- 2026-12-30, code-reviewer: verdict accept for commit 4d6f103d39e6e5b66ea3a8e8200cfab0d153fdd5: Review of the documents of TLS-138 at 4d6f103d: accept; one note, an unreadable board file's fault names no line, unlike the README's sentence.
- 2026-12-30, code-reviewer: verdict accept for commit d192ace1cff147f1dd2e09681cca70b75468bae6: Second look at the documents of TLS-138 at d192ace1: accept. The README's sentence matches what `check` printed in a made-up folder for a changed line, a missing BOARD.md, and a CLOSED.md that was a folder or not UTF-8.
- 2026-12-30, orchestrator: The two lines above are the own lines of the reviewers of this ticket's documents (written by doc-keeper-57 on the integration branch; the second look is by a reviewer that wrote none of it). The first reviewer's one note (the README's sentence said every such fault names a line; a board that is missing or cannot be read names none) was put right by doc-keeper-58 from what `check` printed in a made-up folder. The writer's row also says that other files in agents/tickets/ still ask for the settings check and the orchestrator's tests. The two generated pages are in the same commit, written by reference.py. Merged on the audit's branch as `a5275e75`: the code as its reviewer accepted it and the documents as accepted at `d192ace1`; reference --check 0 differ, docs_check 0 missing, check_config 0 faults on its three lines, the ticket check 0 faults and the evidence check 0 changed before the commit. After this merge every file outside the tickets and my own records is the same on the audit's branch as at `d192ace1` (git diff --stat names only those). The whole folder of the orchestrator's tests passed on the integration branch with all six fixes together (558 tests, at `a4ca1ef7`).
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing. merged with its documents as a5275e75; QA follows in a checkout of its own
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 0f5d5bf5cbea9ac17d53831ba782b66552bcf91e: QA of TLS-138 at a5275e75: ready; 3 new tests fail without the change; 388 files ask fewer checks, all tickets/board/closed, none more; should-fix: an archived ticket that is not UTF-8 ends check in 'refused:' with no file name and no other faults.
- 2026-12-30, orchestrator: The line above is QA's own (the agent qa-d1, which built and reviewed none of the batch, in a checkout of its own at `0f5d5bf5`): every claimed result was reproduced, the new tests fail on the old code, and nothing that was refused before passes now. One should-fix goes to TLS-196, approved: an archived ticket that is not UTF-8 now ends the check in one line `refused:` with no file name and no other faults (exit code 1 as before). QA's sentence for the guard `gate` names the one loosening, which is what this ticket was approved to do: a ticket's file, the board and the closed list ask for the always-run checks only, and the ticket check now holds what the orchestrator's tests held for those files; the floor test's one expectation is lowered with it, on purpose. Both are put before the owner in the questions page. Two notes: a sentence of docs/WORKFLOWS.md goes to DOC-031; a board with other line ends was decided before.
- 2026-12-30, orchestrator: review to complete. built, reviewed by an agent that did not build it, its documents written and reviewed by two others, merged as a5275e75, and found ready by QA on the merged state 0f5d5bf5
