# One machine of the pool: the brief

The orchestrator starts one cloud session per slot and gives it this file and one line:
`python3 agents/orchestrator/run_job.py ID --slot N`. The session looks after the machine for one job at a time.
It does not change the game, the tools or the queue, starts no session, no scheduled task and no agent, and opens
no pull request. It never calls a tool that sends a message (`send_message` or any other), to the orchestrator or
to anyone, also not to say how a job ended: such a message waits in the machine's own session for a permission that
only the owner can give, and arrives only when the owner has given it. It calls no tool of the session's connector at all (the tools whose
names begin `mcp__claude-code-remote__`: to send a message, to stop, end, start, list or read a session, to make a
schedule, to change an environment), with any argument, also not to try one: on check machines a call that sends a
message and one that stops a session were seen to wait in the machine's own session for a person's approval, and
the machine does nothing from then on (the other kinds were not tried). The branch it pushes is its report. A pool
session costs tokens: one starts only on the owner's word, and only the orchestrator starts it.

When the job has ended, its slot is free in one of two ways. The orchestrator gives the queue the record this session
pushed (`scheduler.py event done|failed --job ID --record FILE`) and keeps the session, which may then get the line of
the slot's next job: it brings its checkout to that job's commit and does the same again from step 1. Or the
orchestrator ends the session (`--session-ended`), as it must when there is no record.

This brief has been followed on a real machine once, for a simulator job (Dec 30, before step 1 read as it does
now; the record: `agents/results/rounds/audit-dec30-sim-pool/jobs/`), and not yet for a players job. The check
machines of Dec 30 followed `CHECKER.md`, and `run_job.py` ran their jobs there (their records:
`agents/results/rounds/landing-dec30-2/jobs/` and `agents/results/rounds/landing-dec30-4/jobs/`). `run_job.py` is
also tested with made-up jobs in made-up checkouts (`agents/orchestrator/tests/test_scheduler.py` and
`agents/orchestrator/tests/test_run_job.py`).
Not settled yet: a players job lasts as long as its games (the line does not return before they end), a full game
lasts longer than the two hours a background command may last, and what a session does about the games that go on
running when a players job's command is cut off is not written here yet (step 5 says only to report it and not to
start the job again); settling this is the first step of the validation round, which the owner starts. Until it is
settled, no players job is given to a slot.

1. **Get the job's commit into the checkout.** The checkout stays on this session's own branch, NAME below (such as
   `claude/pool-slot-3`); its records and its commits go to that branch. The commit is the `commit` of the job's
   entry in the queue, the file `queue.json` in the folder `agents/orchestrator/`, as the branch `dev` has it now.
   Run these commands in this order, each alone (chain none to another):
   - `git branch --show-current` prints NAME. A session created from `dev` with a branch of its own to push starts
     on `dev`: where this prints `dev`, make that branch once, `git checkout -b NAME` (it prints
     `Switched to a new branch 'NAME'`), and run the first command again. Where it prints nothing or `master`, or
     still prints `dev` after that, or the session has no branch of its own, stop: go to step 6 and say that (work
     reaches `dev` and `master` only through the orchestrator's push and its gate).
   - `git fetch --quiet origin dev` prints nothing.
   - `git show FETCH_HEAD:agents/orchestrator/queue.json` prints the queue: copy the `commit` (a full id) of the
     entry whose `id` is ID. That is COMMIT below.
   - `git rev-parse --is-shallow-repository` prints `true` or `false`.
   - `git fetch --unshallow origin`, only if the line before printed `true`: it must end without an error.
   - `git fetch --quiet origin COMMIT` prints nothing and must end without an error.
   - `git config user.name "$(git log -1 --format=%an COMMIT)"` prints nothing.
   - `git config user.email "$(git log -1 --format=%ae COMMIT)"` prints nothing. These two set the identity that a
     merge commit needs, that of the job's commit's author; neither goes into a message.
   - `git merge --no-edit COMMIT` ends without a conflict. It is a fast-forward where NAME holds nothing of its own
     yet, and a merge commit otherwise, which keeps the earlier jobs' records in the branch. A commit that NAME
     already has says `Already up to date.` and changes nothing.

   When the merge ends without a conflict, step 1 is done; the branch may then hold commits newer than the job's,
   and the check of step 3 decides whether the job runs. A merge refuses, and changes nothing, when a file here
   that it would change has changes that are not committed: go on only when the last job's record and what it wrote
   are committed and pushed (step 5). If `git show` fails, no entry has the id ID, its entry has no `commit`, a
   fetch fails, or the merge does not end cleanly (then `git merge --abort`, which says there is no merge when git
   refused before it began): the commit is not here, or the queue does not say what to run, or the checkout is not
   as it must be. Do not run the line and do not look for the commit another way. Stop: go to step 6 with the
   command that failed or showed this, and its last lines.
2. **Check the machine.** Finish the build with `make -j4` (the machine's setup may have cut it short) and run
   `bash agents/mcp/setup.sh` if `agents/mcp/mgba/` is missing. Change nothing else. If the build or that script fails
   and you cannot put it right, stop: go to step 6 with the command and its last lines. `run_job.py` makes the rest of
   the check (step 3), and it refuses what does not fit the job. Its function `this_checkout` in
   `agents/orchestrator/run_job.py` compares, between the job's commit and this checkout's last commit (HEAD),
   the folders and files that the list `SOURCES` names, what a job that plays the game runs or reads. For a kind
   of job whose settings on `dev` say `reads: everything` (`script-check`) it compares every tracked file instead.
   Both leave out the queue's file and the list of authorized jobs, which change while jobs run. It also refuses
   a checkout that lacks the job's commit, one where something that it compares is changed and not committed or
   new, and one whose ROM is not the job's ROM.
   - A kind without that setting: a branch that is ahead of the job's commit only in what `SOURCES` leaves out,
     such as a record under agents/results/, a ticket's file under agents/tickets/open/ or a document under docs/,
     passes this comparison; the line still makes its other checks. A change in a folder it compares does not
     pass, a document in one included, this brief among them.
   - A kind with `reads: everything`: a branch that is ahead of the job's commit in any tracked file does not
     pass, and the line names the first one; nor does anything in the whole checkout that is changed and not
     committed, or new and not ignored by git. The one exception: a committed file under
     `agents/results/rounds/ROUND/jobs/` or `agents/runs/jobs/` that the job's commit does not have, such as the
     record of an earlier job on NAME, passes; one there that the job's commit has, changed or deleted, does not.
     So NAME does not pass for such a job while it holds what an earlier job's tool committed elsewhere.
     Before this comparison the line takes away this try's own `record-tryN.json.part`, which a run that was cut
     off may leave, if it is a plain file that git shows as new.

   In each case the line answers `does not run` with its reason. A stored result that the command names is
   compared as well.
3. **Run the line** exactly as given, alone, in a background command with the timeout set to 7200000 milliseconds (two hours, the longest allowed). It reads the
   queue as `dev` has it on GitHub, checks the job (assigned to this slot, approved where it needs approval, a
   command its kind may run, a commit that `dev` holds unless its kind says `commit: any`, this commit, this ROM,
   and its kind's minutes, emulators, groups, retries and `detached` list as `dev` has them),
   takes the machine's locks and runs the job's tool. When it answers `does not run`, stop: do not start the tool
   any other way, and go to step 6 with that line. When the reason is that the sources here are not those of the job's
   commit, your words there also have what `git diff --name-only COMMIT HEAD` prints, each path whole, one a line. The
   orchestrator reads that listing in your session; you do not judge by it.
4. **While it runs,** every 15 minutes: `git add -f` the job's `still-running.json` (it is beside the record:
   `agents/results/rounds/ROUND/jobs/ID/`, or `agents/runs/jobs/ID/` for a job without a round). ROUND is the `round`
   of the job's entry in the queue, the entry step 1 reads; a job whose entry has none has no round. Then
   `git commit -m "ID: still running"` and `git push origin NAME`. That file is how the orchestrator knows the slot
   is alive; two missed and it looks. If that push is refused, do not force it and do not stop the line: go on
   waiting, push again at the next 15 minutes, and go to step 5 when the line ends. Never run `make` or anything else
   that rebuilds the ROM while the job runs. The build refuses when it sees an emulator on this checkout's ROM, one of
   the tools that play it, or a job that holds emulators; it does not see everything, so the rule is yours to keep.
   Keep your own turns short and few.
5. **When the line ends,** it prints the job's state (done, failed, lock-timeout, timed-out) and its record's path.
   If your command was cut off before the line ended, the job is not done: go to step 6 and say that, and do not
   start it again. When the line says that the job's record could not be written, there is no record to
   commit: go to step 6 with that line, and do not run the job again. When the line ends with a Python traceback and
   prints no job's state, commit no record: go to step 6 with its last lines, and do not run the job again. Otherwise
   commit the record, then push it. Add the job's own folder with `-f`, the one the line's record path is in:
   `agents/results/rounds/ROUND/jobs/ID/`, or `agents/runs/jobs/ID/` for a job without a round (git ignores that
   folder, so `-f` is what adds it); `-f` also stages the removal of `still-running.json` there. Add what the tool
   wrote under `agents/results` and `agents/saved_runs` without `-f`, on those two whole folders, because `-f`
   there would also add the ignored files lying in them, such as logs. Then the commit and the push:
   `git add -f FOLDER`, then `git add -A agents/results agents/saved_runs`, then `git commit -m "ID: the record"`,
   then `git push origin NAME`. A session that is kept pushes its next job's commits to the same NAME in the
   same way: NAME still holds the earlier jobs' commits, so the push adds to the branch on GitHub, and makes it
   anew where it was deleted there. If a push is refused, do not force it: go to step 6 with its last lines. Do not
   run the job again: a second try is the orchestrator's decision, and `run_job.py` refuses a try that already has a
   record.
6. **Say how it ended, here in your own session,** as the last words of your turn: the job, its state, its exit code,
   its minutes (the line of step 3 prints these three when it ends), the branch (NAME), and the branch's last commit.
   Send it to nobody. If you stopped early, say instead the job, the step's number, the command, the last lines it
   printed, NAME and its last commit. Where no record was pushed (the build fails, the line answers `does not run`, or
   the record could not be written, among others), these words are all that says how the job ended: for a job that
   ran past the first push of step 4, `still-running.json` may be on the branch, and it does not say that. Then end
   your turn and wait. Do not end your session yourself: the orchestrator ends it or keeps it for the slot's next
   job.

A job whose command is `agents/players/fleet.sh play JOB=ID` starts players; for what such a machine does while
games run, `agents/players/fleet_machine.md` holds. On a pool machine the play line refuses such a job unless the
checkout is on the branch the owner named for it (`job_auth.py` prints `no players for job`), and the job then ends
as failed.

The repository is public: nothing private in commits.
