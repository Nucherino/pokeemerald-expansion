# One machine of the pool: the brief

The orchestrator starts one cloud session per slot and gives it this file and one line:
`python3 agents/orchestrator/run_job.py ID --slot N`. The session looks after the machine for one job at a time. It
does not change the game, the tools or the queue, starts no session, no scheduled task and no agent, and opens no pull
request. A pool session costs tokens: one starts only on the owner's word, and only the orchestrator starts it.

When the job has ended, its slot is free in one of two ways. The orchestrator gives the queue the record this session
pushed (`scheduler.py event done|failed --job ID --record FILE`) and keeps the session, which may then get the line of
the slot's next job: it brings its checkout to that job's commit and does the same again from step 1. Or the
orchestrator ends the session (`--session-ended`), as it must when there is no record.

This brief has not been followed on a real machine yet: `run_job.py` is tested with made-up jobs in a made-up
checkout (`agents/orchestrator/tests/test_scheduler.py`). The first real slot belongs to the validation round, which
the owner starts. Not settled until then: a players job lasts as long as its games (the line does not return
before they end), a full game lasts longer than the two hours a background command may last, and what a session
does when its command is cut off there is not written here yet. Until it is, no players job is given to a slot.

1. **Check the machine.** Finish the build with `make -j4` (the machine's setup may have cut it short) and run
   `bash agents/mcp/setup.sh` if `agents/mcp/mgba/` is missing. Change nothing else: `run_job.py` refuses a checkout
   whose sources are not exactly the job's commit, or whose ROM is not the job's ROM.
2. **Run the line** exactly as given, alone, in a background command with the longest timeout allowed. It reads the
   queue as `dev` has it on GitHub, checks the job (assigned to this slot, approved where it needs approval, a
   command its kind may run, this commit, this ROM), takes the machine's locks and runs the job's tool. When it
   answers `does not run`, report that line and stop: do not start the tool any other way.
3. **While it runs,** every 15 minutes: commit and push the job's `still-running.json` to this session's branch
   (it is beside the record: `agents/results/rounds/ROUND/jobs/ID/`, or `agents/runs/jobs/ID/` for a job without a
   round, added with `git add -f`). That file is how the orchestrator knows the slot is alive; two missed and it
   looks. Never run `make` or anything else that rebuilds the ROM while the job runs. The build refuses when it
   sees an emulator on this checkout's ROM, one of the tools that play it, or a job that holds emulators; it does
   not see everything, so the rule is yours to keep. Keep your own turns short and few.
4. **When the line ends,** it prints the job's state (done, failed, lock-timeout, timed-out) and its record's path.
   If your command was cut off before the line ended, the job is not done: report that, and do not start it again.
   Commit the record and what the tool wrote under `agents/results` and `agents/saved_runs` (author: the author of
   `origin/master`'s last commit) and push it to this session's branch. Do not run the job again: a second try is
   the orchestrator's decision, and `run_job.py` refuses a try that already has a record.
5. **Report once** to the session that created you (`send_message`, session_id `@parent`): the job, its state, its
   exit code, its minutes, and the branch's last commit. Send an earlier message only if something is broken that
   you cannot put right: the build fails, or the line answers `does not run`. Do not end your session yourself:
   the orchestrator ends it or keeps it for the slot's next job.

A job whose command is `agents/players/fleet.sh play JOB=ID` starts players; for what such a machine does while
games run, `agents/players/fleet_machine.md` holds. The repository is public: nothing private in commits.
