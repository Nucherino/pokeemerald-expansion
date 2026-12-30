---
id: DOC-020
team: docs
owner_team: art
title: Animation proposals get the cheap checks before the owner's pick
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, art: ART-F5 (confirmed) and ART-O3 (partly: the suite ran once a batch)
depends_on: -
paths: agents/teams/animation.md
assignee: doc-keeper-30
reviewer: code-reviewer
tests: python3 tests/docs_check.py; python3 tests/tools_check.py
tokens: 0
---

## What
All 13 rejected art tickets were dropped on the owner's taste, and four animation proposals were built and fully
checked before the pick, then restored byte for byte.

## Expected outcome
What may still be rejected costs the cheap checks only; the full checks run once, on what the owner picked.

## Proposed change
In `agents/teams/animation.md`: before the pick, the build, the narrowed animation test and the sheet; the full
checks once, on the batch the owner approved.

## Accepted when
- The brief says so in its steps; `python3 tests/docs_check.py` and `python3 tests/tools_check.py` pass.

## Decided
2026-12-30: complete. written by doc-keeper-30 (`158cc21d`), put right by doc-keeper-32 (`d25ea66a`) and doc-keeper-34 (`d13b871e`), each read by a reviewer that wrote none of it; merged on the audit's branch as `ff024f0a` (the same bytes as `d13b871e`); QA in a checkout of its own: ready, the acceptance line holds. Not yet on `dev`. The steps were never run (no build, no narrowed test, no sheet). Follow-up DOC-025 (who builds a proposal before the pick, and where) needs the owner.


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, orchestrator: assignee set to 'doc-keeper-30' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, doc-keeper-30: DOC-020 built on t/DOC-020 (158cc21d): agents/teams/animation.md states the pre-pick cheap checks and the full checks once on the approved batch; docs_check and tools_check pass; no narrowed animation test exists, the brief names make check TESTS="test/monotype.c" as the narrowed run.
- 2026-12-30, code-reviewer: DOC-020 at 158cc21d needs a fix: the brief wrongly says no animation test exists (the 'Move Animations' tests in all_anims.c, switched on and narrowed by hand, are it) and its no-build rule omits players; docs_check and tools_check pass; only animation.md changed.
- 2026-12-30, doc-keeper-32: DOC-020 fix round on t/DOC-020 (d25ea66a): animation.md's "Before the pick" now names the narrowed Move Animations run (flag, START/END, revert), the --out for each sheet, and "or a player"; docs_check and tools_check pass.
- 2026-12-30, code-reviewer: DOC-020 at d25ea66a accepted; the three findings are fixed, docs_check and tools_check pass, only agents/teams/animation.md changed; three notes (the Gen tests run with the flag FALSE, the order of the restore values, the extra test/monotype.c run); the narrowed run itself was not executed.
- 2026-12-30, doc-keeper-34: animation.md step 3 says what each T_SHOULD_RUN_MOVE_ANIM value compiles, restores each line with its own value, and drops the monotype run before the pick (d13b871e, not pushed).
- 2026-12-30, code-reviewer: DOC-020, review of the fixes: accept; the three findings are fixed in d13b871e, docs_check and tools_check pass, only agents/teams/animation.md changed; the narrowed game test was not run.
- 2026-12-30, orchestrator: The six lines above are the three writers' and the three reviewers' own, in the order they were given (each without the date and name it began with, which the tool writes). The first reviewer asked for a fix (two must-fix points), a second writer made it and a second reviewer accepted with three notes; the orchestrator had a third writer put the three notes right (which tests the switch compiles, the order of the values put back, one run the ticket does not ask for), and a third reviewer accepted that. Merged on the audit's branch as `ff024f0a`: the brief as the third reviewer read it at `d13b871e` (the file is the same, byte for byte). QA has not looked yet. Nobody ran the narrowed test of the game or built: the brief's steps were read against the game's files, which this audit does not change.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of DOC-020 at ff024f0a: ready; the acceptance line holds and the named files, lines and tests exist, but the brief should say who builds a proposal before the pick and keep each in its own worktree; the narrowed test was not run.
- 2026-12-30, orchestrator: The line above is QA's own, from a checkout of its own at `d0e33b43` (the audit's branch; the brief there is the merged one, `ff024f0a`). QA's two points are not faults of this ticket's one acceptance line and are filed as DOC-025, which needs the owner: the brief names nobody who makes the change before the pick and no place for it, against the rule that a ticket that needs the owner is not built before the yes; and putting the shared script file back for a proposal that was not picked also throws away one that was. Its two notes are in DOC-025 too. Nobody ran the narrowed game test, built or made a sheet: the steps are written from the files.
- 2026-12-30, orchestrator: review to complete. written by doc-keeper-30 (`158cc21d`), put right by doc-keeper-32 (`d25ea66a`) and doc-keeper-34 (`d13b871e`), each read by a reviewer that wrote none of it; merged on the audit's branch as `ff024f0a` (the same bytes as `d13b871e`); QA in a checkout of its own: ready, the acceptance line holds. Not yet on `dev`. The steps were never run (no build, no narrowed test, no sheet). Follow-up DOC-025 (who builds a proposal before the pick, and where) needs the owner.
