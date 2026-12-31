---
id: TLS-233
team: tools
owner_team: engineering
title: Under an authorized job, a game whose own ROM is not the job's is refused
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-31: Heavily recommended: refuse it. It does not go on. It starts again on the right version or is left out of the round. [The option the owner chose, as it was put to them on Dec 31; answered at 12:21 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: a follow-up from the build of TLS-133 (filed Dec 30, 22:32 UTC)
evidence: the build of TLS-133 (Dec 30, commit `8cd58aec` of its branch): its builder records a game's second ROM (`rom_sha1_begun`, `rom_sha1_playing`, `rom_sha1` `unknown`, a line in the report) and stops there: the launcher `agents/players/playthrough.py` is not told which ROM the job named, and telling it needs a line in the play block of `agents/players/fleet.sh`, which is outside TLS-133's files and outside the owner's yes of Dec 30, 20:00 UTC (the launcher, the backup script, the keeper script, the players' machine brief)
depends_on: TLS-133
paths: agents/players/fleet.sh, agents/players/playthrough.py, tests/tools_check.py, agents/players/README.md, docs/WORKFLOWS.md
assignee: coder
reviewer: code-reviewer
tests: python3 tests/tools_check.py
tokens: 0
---

## What
A job for players names one ROM, and `job_auth.py` checks the built ROM against it before anything starts. A
game that goes on after a restore or a move may be on another ROM: its own copy, `agents/runs/NAME/game.gba`.
Since TLS-133 the launcher records that (both sha1s in the game's `status.json`, a line in the report), and it
plays on. The job's record then names a ROM that one of its games did not play.

## Expected outcome
Under an authorized job, a game whose own ROM is known and is not the job's gets no session: the launcher says
which game, which two sha1s, and how to move the game to the job's ROM (`move_run.sh`) or leave it out. A start
by hand, with no job, records and plays on as now.

## Proposed change
The play block of `agents/players/fleet.sh` hands the launcher the sha1 of the ROM that `job_auth.py` has just
checked (one exported word, taken out of the environment with the others at the block's start), and
`playthrough.py` refuses a game whose recorded ROM differs from it. Nothing else in the play block changes:
which job may start, on whose yes and with which settings stays as it is. Tests with stand-ins in the classes
Fleet and Launcher: the refusal, its line, no session started; a game on the job's ROM plays; a start by hand is
not refused. The play block is part of the rule that starts players, so this needs the owner's yes.

## Accepted when
- Tests with stand-ins for the refusal, for a game on the job's ROM and for a start by hand; no player, no
  session and no real saved game in any test.
- The second party's word for the guard that holds `agents/players/fleet.sh` at the next landing names this
  change as a tightening.

## Decided
2026-12-31: complete. the reviewer accepted it and QA said ready at this commit


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-au.md.
- 2026-12-30, orchestrator: found_by set to 'The orchestrator, the audit of Dec 30: a follow-up from the build of TLS-133 (filed Dec 30, 22:32 UTC)' (it was 'The orchestrator, the audit of Dec 30: a follow-up from the build of TLS-133 (Dec 30, 22:33 UTC)').
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Heavily recommended: refuse it. It does not go on. It starts again on the right version or is left out of the round. [The option the owner chose, as it was put to them on Dec 31; answered at 12:21 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 12:21 UTC
- 2026-12-31, orchestrator: From the reviewer of TLS-240: restore copies the built ROM to game.gba and leaves no facts file, while status.json keeps the saved game's ROM facts until the next session. A check that only hashes game.gba would pass a restored game of an older game file: judge from rom_sha1, or rom_sha1_begun and rom_sha1_playing, in status.json.
- 2026-12-31, orchestrator: assignee set to 'coder' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. TLS-291, which shares two files, is merged and in review; built today because every play round of the next phase runs under a job
- 2026-12-31, orchestrator: implementing to testing. built in a worktree; its tests ran there
- 2026-12-31, code-reviewer: verdict accept for commit 2e90fd976f4223b5fd24157e8c017c39f7b13661: First look: the refusal held and two small faults needed fixing. Second look: both are fixed (README covers any game without a facts file; a finally repeats the refusal after a crash). The new test fails without the finally; Launcher and Fleet pass. Two notes stand.
- 2026-12-31, orchestrator: The line above: the reviewer's own words. The reviewer looked twice at the builder's worktree; the five files at this commit are byte for byte those it accepted. The same commit holds two sentences of agents/players/fleet_machine.md (DOC-060). In the main checkout: Fleet, Launcher, Batch and BadgeSaves, 82 tests OK; docs_check 146 documents, 0 and 0; reference 6 pages, 0 differ; check_config 0 faults.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: testing to review. merged into the audit's branch; QA reads this commit
- 2026-12-31, qa-release: verdict ready for commit 2e90fd976f4223b5fd24157e8c017c39f7b13661: QA at 2e90fd97: the refusal holds, also through fleet.sh, job_auth.py, batch.sh and the launcher with a stand-in player. Five new tests fail without the change, no older test changed; 252 tools tests passed, 4 skipped. Nothing looser. The landing's guard word is still to be recorded.
- 2026-12-31, orchestrator: The line above: QA's own words. Its second point (a second party names the change as a tightening at the next landing) is met with the guard's record of that landing; QA's and the reviewer's words for it are given. Three of QA's notes stay: when another game's session raises, the traceback stands below the repeated line, so the last eight lines of batch.log do not show it; with a facts file a game that was last played on another ROM and moved back is played, without one it is refused; a refused game that had used up its bound stays playing.
- 2026-12-31, orchestrator: review to complete. the reviewer accepted it and QA said ready at this commit
