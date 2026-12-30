---
id: TLS-102
team: tools
owner_team: engineering
title: The pool's settings, the locks, and no rebuild beside a live emulator
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: 2026-12-29: Build the centralized ticket system, resource configuration, locks, scheduler dry-run, collection system, testing routing, pre-push gate and evidence aggregation.
size: normal
seen: 1
found_by: the owner
evidence: the owner's instructions after the phase 1 report (Dec 29); agents/results/architecture-audit.md, sections 11, 13, 15
depends_on: -
paths: `agents/config/resources.yaml`, `agents/orchestrator/locks.py`, `agents/orchestrator/tests/`, `app/Makefile`, `tests/tools_check.py`, `docs/WORKFLOWS.md`, `docs/ARCHITECTURE.md`
assignee: orchestrator
reviewer: code-reviewer
tests: agents/orchestrator/tests/test_locks.py (31 tests, stand-ins for emulators); a real make -j4 with the ROM's sha1 compared; tests/docs_check.py
tokens: 739711
---

## What
The audit's step 3.2: nothing says how many emulators a machine may run, which jobs exclude each other, or how long a job may take; a rebuild beside a running emulator is only forbidden by a rule (T2, T16).

## Proposed change
`agents/config/resources.yaml`: 18 slots, cores, emulators per job kind, exclusions, time limits, retries, priorities, at most two slots for approved idle simulator work, the spending marks (empty until the owner names them), the profiles a job may not use. `agents/orchestrator/locks.py`: locks in one folder per machine outside the checkouts (a checkout's build, a run-name group, a count of emulators against the cores), each with a time limit and a named failure. A small commented guard in `app/Makefile`: the ROM is not rebuilt while an emulator of this checkout is alive.

## Accepted when
- Two jobs of one group: the second waits and fails with the named state at its limit. A fourth emulator job on a four-core machine waits. A lock whose holder died is taken over, and said so.
- `make` beside a live emulator of the checkout is refused with one line; without one it builds as before (the ROM's sha1 unchanged).
- `locks.py status` says what holds what.
- Tests without an emulator.

## Paths
`agents/config/resources.yaml`, `agents/orchestrator/locks.py`, `agents/orchestrator/tests/`, `app/Makefile`, `tests/tools_check.py`, `docs/WORKFLOWS.md`, `docs/ARCHITECTURE.md`

## Decided
2026-12-30: complete. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.

## Log
- 2026-12-29, the orchestrator: the owner's yes of 2026-12-29 recorded: "Build the centralized ticket system, resource configuration, locks, scheduler dry-run, collection system, testing routing, pre-push gate and evidence aggregation."
- 2026-12-29, the orchestrator: depends_on set to '-' (it was 'unknown').
- 2026-12-29, the orchestrator: priority set to 'normal' (it was 'unknown').
- 2026-12-29, the orchestrator: discovered to analyzed.
- 2026-12-29, the orchestrator: analyzed to proposed.
- 2026-12-29, the orchestrator: proposed to approved.
- 2026-12-29, the orchestrator: assignee set to 'orchestrator' (it was 'unknown').
- 2026-12-29, the orchestrator: approved to implementing.
- 2026-12-29, the orchestrator: tests set to 'agents/orchestrator/tests/test_locks.py (18 tests, stand-ins for emulators); a real make -j4 with the ROM's sha1 compared; tests/docs_check.py' (it was 'unknown').
- 2026-12-29, the orchestrator: implementing to testing.
- 2026-12-29, the orchestrator: reviewer set to 'code-reviewer' (it was 'unknown').
- 2026-12-29, orchestrator: built it: agents/config/resources.yaml (18 slots, two never for simulation, at most two for approved idle simulator work and none allowed yet, spending not approved and its marks empty, four emulators a machine, eleven kinds of job with emulators, groups, minutes and retries, the two retired profiles); agents/orchestrator/locks.py (status, busy, run: group locks per checkout, emulators counted for the machine with those started outside the locks, a wait limit with the state lock-timeout and exit code 75, a run limit with timed-out and 76, a dead holder taken over and said so); app/Makefile refuses a build beside a live emulator of the checkout with one line and lets check and generated through. 18 tests without an emulator. A real make -j4 with the guard: the ROM's sha1 is 015f9ed3b7 as before. Not held, and said in the documents: tools run by hand take no lock, and the guard does not stop the linker run by hand.
- 2026-12-29, the orchestrator: testing to review.
- 2026-12-29, the orchestrator: Second review, fixes: run handles TERM, HUP and INT (stops its command, frees its locks); a players job lasts until the programs it leaves behind end and is stopped at its limit; a killed run's leftover is stopped by the next job once its limit is past; a damaged holders file stops every job instead of being read as empty; the guard lock has a limit; the timeout's exit code is 74 (75 was the MCP server's); the build's guard also sees an emulator by any spelling of the path and a tool between two emulators.
- 2026-12-29, orchestrator: Second review: accept with fixes. Must-fix: run waited for, and at the limit stopped, any process that merely named one of the kind's detached files (a tail, an editor, a players line started by hand). Fixed: only an interpreter that runs the program and carries this job's mark in its environment (MONOTYPE_JOB) counts. Also: a holder with odd entries is a damaged file, not a traceback. Note kept in the guide: busy refuses a build beside any script of agents/sim, tests/play or agents/players, also one that plays no ROM.
- 2026-12-30, orchestrator: Third look: accept. The reviewer repeated its tail and hand-started-player tries: none was waited for or stopped; the job's own detached player was. Kept as said in the script: a player started with an emptied environment is not seen and outlives its job.
- 2026-12-30, the orchestrator: tests set to 'agents/orchestrator/tests/test_locks.py (31 tests, stand-ins for emulators); a real make -j4 with the ROM's sha1 compared; tests/docs_check.py' (it was 'agents/orchestrator/tests/test_locks.py (18 tests, stand-ins for emulators); a real make -j4 with the ROM's sha1 compared; tests/docs_check.py').
- 2026-12-30, orchestrator: The push gate's first real run (Dec 30, commit b1fa8967ff) failed here: test_what_the_job_did_not_start_is_neither_waited_for_nor_stopped started its by-hand processes with the environment of the gate's own job, mark included. The test now starts them without the mark; the 210 tests pass with MONOTYPE_JOB set. The lock's code is unchanged. Read by no reviewer yet.
- 2026-12-30, orchestrator: The third reviewer on the lock test's fix (commit d8f436bde8): holds, accept. The test still proves its rule; no other test names the mark.
- 2026-12-30, orchestrator: review to complete. Accepted by its reviewer at the last look and checked by QA; every finding is in the Log. Of the 19 checks, 18 passed on these files (records under commit 6eb092b031); the story check was stopped after 12 of 18 types on the owner's word of Dec 30 and has no result. Goes to dev and master on the owner's word of Dec 30.
- 2026-12-30, code-reviewer: independent review of the lock test's correction (commit 2c0fabee, five lines added and four removed in test_locks.py), by a code-reviewer that built neither the locks nor the edit: ACCEPT. At the parent commit the test passes run plainly and fails with a job's mark in the environment and through locks.py run, with the assertion the gate's failed record holds; at 2c0fabee it passes all three ways; it still fails when the mark rule of locks.py is broken in each of four ways. The old test was wrong, not the lock code
- 2026-12-30, qa-release: QA of the same edit, by qa-release, which neither wrote nor reviewed it: ACCEPT. The four runs repeated on its own (and a fifth with the test's own job id as the mark: a time-out at the parent, a pass at 2c0fabee); the reviewer's four broken variants repeated, the test failed all eight times. The whole folder was not green on the machine while a story check held the four emulators (two failures and one error in three other tests, the same with and without the edit): TLS-127
