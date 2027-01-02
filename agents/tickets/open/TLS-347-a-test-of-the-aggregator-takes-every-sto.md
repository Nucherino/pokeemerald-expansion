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
reviewer: -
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
