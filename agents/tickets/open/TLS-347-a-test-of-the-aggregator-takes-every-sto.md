---
id: TLS-347
team: tools
owner_team: engineering
title: A test of the aggregator takes every stored game for a game of round four
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: The push gate for the play test's evidence (commit 9988cb4b, Jan 2): orchestrator-tests failed, 1 of 1119: test_aggregate.RoundFour.test_every_stored_game_and_nothing_guessed compares round four's manifest with every folder under agents/saved_runs; the twenty games of play20 are 20 additional elements (agents/results/checks/9988cb4b.../orchestrator-tests.json)
depends_on: -
paths: agents/orchestrator/tests/test_aggregate.py
assignee: coder-82
reviewer: tools.reviewer-43
tests: -
tokens: 0
---

## What
agents/orchestrator/tests/test_aggregate.py:52 asserts that round four's manifest names exactly the folders under agents/saved_runs. That held while round four's games were the only stored ones. The play test play20 adds twenty stored games (names ending -p20 and -p20b), so the test fails on any tree that holds them, and the evidence cannot pass the push gate. The test's intent is in its name: every stored game of round four is in the manifest and none is guessed.

## Expected outcome
The test stays as strict for round four and no longer depends on no other round's games being stored; the play test's evidence passes the gate without any check being made looser.

## Proposed change
The test compares the manifest's games with the stored folders of round four's own tags, taken from the round's round.json (its games' tags r4e, r4f, r4s), not with every folder; and it also asserts that the count is what it was (126), so that a lost folder of round four still fails it. The change is recorded here as a repair of a stale assumption, not as a way past a failing run: on the tree without play20's games the test passes before and after, and it still fails when a folder of round four is missing or an extra one with a round-four tag appears (both shown with a temporary copy).

## Accepted when
On the play test's evidence tree (branch evidence-play20) test_aggregate passes whole; on origin/dev's tree it passes as before; with one round-four folder hidden in a temporary copy of the tree, and with one made-up folder named like a round-four game added, the test fails (both shown); no other test of the file changes; the orchestrator's whole suite passes on the evidence tree.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'agents/orchestrator/tests/test_aggregate.py' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, orchestrator: proposed to approved. A repair of a test whose assumption the new evidence made false; it keeps the test as strict for round four and lets nothing pass that should fail. The orchestrator's to approve (CLAUDE.md, 'Who decides': tool tickets that repair a check; the owner's blanket yes of Jan 2 for tool faults).
- 2027-01-02, the orchestrator: assignee set to 'coder-82' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
- 2027-01-02, the orchestrator: reviewer set to 'tools.reviewer-43' (it was '-').
- 2027-01-02, coder-82: Built in a worktree (0ef066fc on tls-347-build, over the evidence branch's 1003c645): the one comparison takes the stored folders of round four's own tags from the round's record. Before: the one failure ('Second list contains 20 additional elements'); after: the file's 73 tests OK; on origin/dev's tree 73 OK; a hidden round-four folder and a made-up zzz-average-0-r4e both still fail (at line 49, before the changed line).
- 2027-01-02, tools.reviewer-43: verdict fix for commit 0ef066fc6cab365318f3510ba7cd54da61015d30: Fix at 0ef066fc (one should-fix, taken as must by the orchestrator: a test does not become looser). The diff is only the one file (+2/-1) and the 73 tests pass; but strays the old line caught now pass: 'tmp', 'fire-average-0', 'zzz-average-0-zz', 'bug-average-0-r4e-copy', 'bug-average-0-r4E', a file 'notes.txt'; no other check catches them (the evidence check does not watch new files; the digest test globs only *-r4?). The smallest addition: every entry under agents/saved_runs carries the tag of a round that has a round.json (holds on the evidence tree: p20, p20b, r4e, r4f, r4s). A stray with a known tag of another round (x-p20) would still pass.
- 2027-01-02, coder-82: The fix round (735446f4): the reviewer's assertion added (every stored entry carries the tag of a round that has a record); every stored round.json has a dict 'games'; the file's 73 tests pass on the evidence tree, in a clean copy and on origin/dev's tree; each of the six strays fails at the new line. A gap that stays: a stray ending in another round's tag (junk-p20) passes.
- 2027-01-02, tools.reviewer-43: verdict accept for commit 735446f436a701133a99c6ec2ad27ee10d6c964f: Accept at 735446f4: exactly the two lines; 73 tests pass; a stray 'bug-average-0-r4e.bak' fails at line 55. A follow-up, low priority, not blocking: a test that every round with a record gets no 'stored, and not in the plan' fault from aggregate.games_of, which would catch junk-p20 (not tried).
