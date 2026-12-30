---
id: TLS-154
team: tools
owner_team: player-experience
title: A round's token rows are collected from every machine
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, player-experience: PLA-F5 and PLA-O5 (partly: no existing ticket covers it), ART-F6
depends_on: TLS-152
paths: agents/orchestrator/aggregate.py, agents/orchestrator/tests/test_aggregate.py
assignee: coder-96
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_aggregate.py; python3 agents/orchestrator/aggregate.py r4 --check
tokens: 0
---

## What
A round's cost is an estimate. The players' rows of `playthrough_runs.csv` reach the repository only when a
machine's branch is merged by hand, the interviewers' file was never stored, and the caretakers' tokens (41% of
round 4's Haiku players) are counted by no script. Round 5's players are "not totalled".

## Expected outcome
A round's manifest totals the tokens of its players, interviewers and caretakers from files, per machine and per
model family.

## Proposed change
The collection takes each machine's rows of the two token files from its branch; the manifest totals them and
names every machine without rows as a GAP. Where a caretaker's tokens are recorded nowhere, the manifest says so
instead of leaving them out.

## Accepted when
- A test with two made-up branches: the totals are the sums of the rows, and a machine without rows is a GAP.
- No stored row of the two tables of games changes; `python3 tests/evidence_check.py` passes.

## Decided
2026-12-30: complete. QA found it ready on the merged state (`b2cd1cca`, a checkout of its own, an agent that built and reviewed none of it): no must-fix; the checks gave what was claimed and the new tests fail without the change


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-152' (it was '-').
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, orchestrator: For this ticket's builder, from the second look at TLS-152 (Dec 30), which changes the same script before it: a job record (not a settings file) that is nested too deep would probably still end the collection in a traceback, because `command_of` and `tries_of` do not catch RecursionError; and one line of `runs_in` (the depth line) fails no test when it is taken out.
- 2026-12-30, orchestrator: From QA of TLS-152 (qa-release, at 8f013533), for the builder: (1) in aggregate.py's reading of a job's settings file (runs_in), a file with one run on another ROM and a second run with a bad config reads 'unknown': comparable yes, --check 0, only the general gap line; (2) a job whose command is spelled ./agents/sim/sim.py gets no simulator entry and needs no settings file (complete yes), while the planner writes agents/sim/sim.py. Say for each whether this ticket's change covers it; if it does not and it is small, build it with a test, else name it as left.
- 2026-12-30, the orchestrator: assignee set to 'coder-96' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-96: coder-96: aggregate.py takes each branch's player and interviewer token rows; the manifest totals them per machine and model family, with gaps for missing machines and caretakers; also the four Log edges. test_aggregate 37 OK; r4 --check unchanged; evidence 0 changed; reference and docs checks clean. No real branch collected; round.json needs a `machines` list from the orchestrator.
- 2026-12-30, code-reviewer: verdict fix for commit 9dbe55eb28964a07a91ce051502436da524da041: Review of TLS-154 at 9dbe55eb: fix. Accepted-when met and checks pass, but a token table cut mid-row is counted as a smaller number with no gap; a later round's interviewer rows are also counted silently (should-fix).
- 2026-12-30, coder-99: coder (fix after review): a token row that was cut short gives no number and is named; interviewer calls after the machine's games ended are left out and named. test_aggregate.py 40 OK (3 new, failing before), r4 --check output unchanged, evidence_check 0 changed, docs_check and reference --check clean; unsure: interview.py writes local time, games record UTC.
- 2026-12-30, code-reviewer: verdict accept for commit c3d0b9d243ad1af5791308c4d15ff10d0a04e0c4: Reviewer: accept at c3d0b9d2; both findings fixed and shown by tests that fail on 9dbe55eb, 40 tests OK, r4 --check output unchanged, evidence 0 changed; notes for the merge: interviewer times are local and game times UTC, and docs/ops/reference does not yet describe `machines` or `tokens`.
- 2026-12-30, orchestrator: The four lines above are the builder's (coder-96, `9dbe55eb`), its reviewer's (fix: a token table cut in the middle of a row was counted as a smaller number with no gap; a later round's interviewer rows were counted silently), the fixer's (coder-99, `c3d0b9d2`) and the second look's own (accept). Decided on what is left: (1) rows with more fields than the header are refused too, which is stricter than asked, and stays; (2) interview.py writes local time and the games record UTC, so on a machine that is not set to UTC both time bounds are off by the offset: the documents say so, and a ticket for interview.py to record UTC is proposed; (3) a table cut exactly after a newline cannot be told from a whole one (a missing game still shows as a game without a row; missing interviewer rows do not show): a limit the documents name; (4) two branches whose names differ only in `/` against `__` keep their rows in one file, and the second is refused with a line: a limit, and the orchestrator names the slots' branches; (5) one interviewer row written twice on one branch is counted twice: a limit the documents name; (6) round 4's stored manifest has no `tokens` and stays as it is (stored results are not written again). With both builds on the integration branch (`92307423`): test_aggregate, test_check_config, test_routing and test_pre_push 170 tests OK, `aggregate.py r4 --check` prints what it printed before (compared byte for byte, exit 1 both), reference --check 0 differ, evidence check 0 changed.
- 2026-12-30, code-reviewer: verdict accept for commit f2b81bdc5769c28eabee9e7a8065098d6bd6ea61: Review of the documents of TLS-154 at f2b81bdc5769c28eabee9e7a8065098d6bd6ea61: accept; the sentences of f8a1c02c were checked against aggregate.py and tried in a made-up repository, test_aggregate.py 40 OK; one should-fix: players' rows count as differing only when `ktokens` differ.
- 2026-12-30, code-reviewer: verdict fix for commit 09b9e0b7c4417908a5a1c6d3f1c81c43c79d2aaa: Second look at the documents of TLS-154 at 09b9e0b7: fix; the three findings are fixed, but "rows that came later stay out of the round's totals" is too wide, because a game no token file holds is still counted from this checkout's table.
- 2026-12-30, code-reviewer: verdict accept for commit 3755e89d8fe37bd908dd3f47fd4be3da417576ea: Second look at the documents of TLS-154 at 3755e89d: accept. The sentence on a kept token file (docs/WORKFLOWS.md, "A round's tokens") is now true of tokens_from_branch and agrees with the first bullet; only the document changed; docs_check, reference --check and ticket check pass.
- 2026-12-30, orchestrator: The three lines above are the documents' reviewers' own: the first read of what a writer (doc-keeper-59) wrote on the integration branch (accept, one should-fix sentence), the second look after a second writer (doc-keeper-60) corrected it and two more points by the orchestrator's decision (the file name's characters; a token file is removed only before it is committed), which found one new half-sentence too wide, and the look after a third writer (doc-keeper-63) put that right (accept). Merged as `8ed00929` on the audit's branch with every file as reviewed: `aggregate.py` and its test as at `c3d0b9d2`, the documents as at `3755e89d` (its own parts of docs/WORKFLOWS.md; the whole file is the reviewed one from the next merge on). On the merged state: test_aggregate 40 tests OK; `aggregate.py r4 --check` prints what it printed before, byte for byte; reference pages 0 differ; the evidence check 0 changed. Two texts inside the script (which rows count as differing; when a token file may be deleted) go to TLS-143's builder.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit b2cd1ccaa0686d9e9fab9ab9f85fe9b2fb080331: QA of TLS-154 at 8ed00929: ready; 40 tests OK, 10 of 11 new fail on the old script (the 11th guards a line already there), r4 --check byte for byte the same, sums checked by hand; notes on a hand-broken token file, a very long branch name and ref aliases.
- 2026-12-30, orchestrator: The line above is QA's own (an agent that built and reviewed none of it, in a checkout of its own at `b2cd1cca`): ready, no must-fix, no should-fix. Its notes go to TLS-143's builder (a hand-broken token file whose `unreadable` is not a list is counted although its gap says it is not; a branch whose token file name is longer than a file name may be ends in a traceback after the job records are copied; a ref written another way becomes a second machine; three gap wordings). For information, as QA says: the two simulator cases this ticket's Log asked for do change what `--check` says against the script before it; 'no gap changes the verdicts' is true of the token gaps.
- 2026-12-30, orchestrator: review to complete. QA found it ready on the merged state (`b2cd1cca`, a checkout of its own, an agent that built and reviewed none of it): no must-fix; the checks gave what was claimed and the new tests fail without the change
