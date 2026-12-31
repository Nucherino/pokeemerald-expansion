---
id: TLS-245
team: tools
owner_team: engineering
title: The play tools' wait for the saved game: tests for its two untested paths, and an error whose advice can be followed
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: two follow-ups from the reviews of TLS-232 (the play tools after a lost fight)
evidence: the two reviews of TLS-232 (Dec 30 and 31, its Log): `agents/mcp/play/game.py`, `wait_for_save`: with the condition for `CB2_InitBattle` taken out, the play tools' check still passed (no test holds that clause); the error after 600 frames was reached only by a probe that set the game's VBlank callback to nothing; in that state the error advises `advance`, which raises the same error, and `press` and `save` raise it too, so the caller cannot tell whether the key or the save happened
depends_on: -
paths: agents/mcp/play/game.py, tests/play/check_play.py
assignee: coder
reviewer: code-reviewer
tests: uv run tests/play/check_play.py
tokens: 0
---

## What
Since TLS-232 the play tools wait while the game moves its saved data and say plainly when it cannot be read.
Two parts of that wait are held by no test, and the error's advice names a command that fails the same way.

## Expected outcome
A part of the play tools' check holds the clause for a battle's start (it fails with the clause taken out) and
the error path (the plain error after the bound, no hang, and normal reads once the game runs again). The
error's text advises something that works in that state, or says that nothing but waiting or a restart does.

## Proposed change
`tests/play/check_play.py`: two parts, the second by setting the game's own state as the reviewers' probe did.
`game.py`: the error's text. No game file, no saved game and not the frozen harness changes.

## Accepted when
- Each new part fails with its clause taken out and passes with it; each passes 20 of 20 runs.
- The error's text names no command that raises the same error.

## Decided
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-az.md.
- 2026-12-31, orchestrator: proposed to approved. a follow-up of this audit's reviews that changes no rule: approved by the orchestrator under the owner's word of Dec 30, 16:25 UTC (O29); built when time and budget allow, else it stays approved for a later session
- 2026-12-31, orchestrator: For this ticket's builder (from the documents of TLS-232, Dec 31): the docstring of `wait_for_save` in agents/mcp/play/game.py says the game moves its saved data at 'every new map'; it moves it while it LOADS a map (walking over a map's edge into the next does not: LoadMapFromCameraTransition never calls MoveSaveBlocks_ResetHeap). Put the docstring right while changing the error's text.
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. a coder starts in a worktree of its own
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit 2f968abf44a48140657a244cde143c3aed4c3ffd: The error no longer promises a restart and names no tool; the rewrapped docstring reads correctly. My should-fix is put right, and nothing blocks the merge.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. Its first word on the two new parts: both hold their clauses (fail without, 20 of 20 with). One note stays open: a player that ends its play on this message is started again by the launcher from the last snapshot, which may hold the same stuck state; to be filed if a real game ever shows it.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was 'code-reviewer').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, qa-release: verdict ready for commit 2f968abf44a48140657a244cde143c3aed4c3ffd: QA at e34db986: both new parts pass 20 of 20 runs and in the whole check, and each fails with its clause taken out. The old error text is refused for naming screenshot and advance. The new text names no tool.
- 2026-12-31, orchestrator: The line above: QA's own words. QA looked at e34db986, where this ticket's files are as at the closing commit (`git diff` between the two: empty). Its one note: the test that the error names no tool looks for names in backticks only.
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
