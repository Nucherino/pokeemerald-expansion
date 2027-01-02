# Workflows: every command

Run everything from the repository's root. Machines differ: the cloud container has 4 cores (`-j 4`), the owner's PC
12 or 13. Paths under `app/` are the game's; `make` at the root passes every target on to `app/`.

## Set up a machine

- Cloud sessions: the environment's setup script installs the compiler, Xvfb and mGBA and builds the ROM
  (`agents/mcp/cloud_setup.sh` is a copy of it). No screen is needed: the emulator server starts a hidden display.
- If the ROM or `agents/mcp/mgba/` is missing: `make -j4`, then `bash agents/mcp/setup.sh`.
- The push hook, once per clone (its worktrees share the setting): `git config core.hooksPath .githooks` ("Which
  checks for which change"). `agents/mcp/cloud_setup.sh` runs it since TLS-116, and since the owner's yes of Dec 30
  the cloud environment's stored script runs it too: a new cloud machine comes up with the hook.
- A new machine has no players' games: `uv run agents/players/backup.py restore`.
- The base project's install guide: `docs/expansion/INSTALL.md`.

## Build

| Command | Result |
|---|---|
| `make -j4` | `app/pokeemerald.gba`, with the debug menu |
| `make check -j4` | builds the test ROM and runs `tests/unit` |
| `make check -j4 TESTS="test/monotype/wild.c"` | only one file of tests (here one area of the hack's own) |
| `make release -j4` | `app/pokeemerald-release.gba` (optimised, no debug menu) |

A build is refused, with one line that names the process, while an emulator plays this checkout's ROM or a job
holds emulators for it (`app/Makefile` asks `python3 agents/orchestrator/locks.py busy`): a rebuild would change the
game under it. `make check` and `make generated` do not write the ROM and are let through. It keeps a build from
happening by mistake; someone who runs the linker by hand is not stopped.

After every build on the owner's PC, look at `git status`: its faulty RAM has cut tracked files short during `make`
(`app/src/data/heal_locations.json`, once). `git checkout` the file and build again.

## Which checks for which change

What a script can judge of the table below is in `agents/config/test-routing.yaml`; what a person looks at (a
picture of a screen, an animation's sheet, the sprites, a simulation of the fights touched, a report's pictures,
`docs/STORY.md` with the hints) is in the table only, and no record stands for it. `python3
agents/orchestrator/pre_push.py --list` names the checks the change from `origin/dev` to here needs and the path
that asked for each; without `--list` it runs them, in the order quick, build, play (the build before anything that
plays the ROM; a tier with a failure stops the run), each under its kind's locks ("Jobs and locks"), and writes one
record per check into `agents/results/checks/<commit>/`. The tree must be committed first; the records are
committed after, and pushed with the change: a commit that adds only records still counts as the commit before it.
At its end a line counts the checks that passed, names those that failed and counts those that were not run; a check
left out with `--without NAME` is not in that count, and a line after it names that check.
A changed path that no rule names gets every check. A check has passed only with exit code 0, the line a passing
run prints, and none of the lines a fault prints; a check that did not run has no record, and no record is never a
pass. `--skip NAME --by WHO --why "..."` leaves one check out for one commit, and counts only with the name of a
second party (the owner, the reviewer, QA), never the one who built the change; the script cannot know who typed
the name. An empty `NAME` (for `--only`, `--skip` or `--approve`) and a `--base` that git does not know are refused with one
line before anything is run or written. A changed file whose name is not UTF-8 refuses the list, a run,
`--approve` and the gate the same way.

A check whose entry in the routing file names `parts` (the story check: its 18 types) can be shared out over
machines. `python3 agents/orchestrator/pre_push.py --without story` runs every other needed check;
`python3 agents/orchestrator/pre_push.py --only story --part K/N` runs share K of N (N from 1 to 18; every N-th
type from the K-th on, so the shares are the same on every machine) and writes `story.part-K-of-N.json` beside the
other records. As with `--only`, a part that plays the ROM runs only where the build's record for this commit
names the ROM that is there. Use one N for all parts of a commit, and give every run the same `--base`. The part
records of several machines reach the branch as files in one plain commit (copy them in): a merge of the machines'
branches is a commit of its own, and no record counts for it.

The parts of one check on several machines, in this order (`agents/orchestrator/gate_parts.py`). The words, the
same here and in `agents/orchestrator/CHECKER.md`:

| Word | What it is |
|---|---|
| CANDIDATE | the full id of the commit that is built and planned (steps 1 and 2); the jobs name it |
| FROM | the candidate's branch |
| BASE | the full id of `dev`'s commit before step 2, the same one in every command |
| COMMIT | the full id of the merge commit of step 3, which is checked; the records are of it |
| ROM | the sha1 of the ROM built for the candidate; `plan` prints it |
| ID, SLOT | a job and the number of its slot |
| BRANCH | the machine's own branch, `claude/check-slot-SLOT` |
| K/N | part K of N parts |

1. Before the build, look at the disk's room: `python3 agents/orchestrator/worktrees.py`; a landing does not start
   while it prints WARNING. The candidate commit is on its own branch and built here: `python3
   agents/orchestrator/pre_push.py --base BASE --only build`, and its record is committed.
2. In a second checkout, of `dev`: `python3 agents/orchestrator/gate_parts.py plan story N --commit CANDIDATE
   --base BASE --built FOLDER --yes-date DAY --yes-words "..."` writes a plan of N jobs of the kind `gate-part`
   (FOLDER: the checkout the candidate was built in; the yes is the owner's, copied). It refuses a ROM that is
   not the one the build's newest record names. Then `python3 agents/orchestrator/scheduler.py add PLAN.json` and
   `python3 agents/orchestrator/scheduler.py plan`; the queue's commit goes to `dev` with its own checks and a
   second party's word for guard `approvals`. The kind and the approval that covers it must be on `dev` too,
   because a machine reads them there, and a candidate that changes that kind's limits is refused on a slot
   ("Jobs and locks").
3. In the candidate's checkout `dev` is merged into the candidate and that branch is pushed. The merge commit is
   the one that is checked: nothing but records may be committed on it until the push. From here to the push of
   step 6 `dev` takes no other commit, no queue's event either: the push would be no fast-forward any more, and
   merging `dev` again makes a new merge commit and every check again.
4. The orchestrator sends each machine the brief `agents/orchestrator/CHECKER.md` and its words: FROM, COMMIT,
   BASE, ROM, ID, SLOT, BRANCH. The machine builds, compares the ROM and runs `python3
   agents/orchestrator/run_job.py ID --slot SLOT`. Here, meanwhile: `python3 agents/orchestrator/pre_push.py
   --base BASE --without story`. It must have ended before step 6: a part counts only on the ROM that the build's
   record here names.
5. Each machine runs `python3 agents/orchestrator/gate_parts.py publish --branch BRANCH --job ID`: one commit
   with the part's newest record and the job's, on its own branch; its checkout stays as it is. Any other branch,
   and the branch of another slot than the job ran on, is refused. The branches are used again for the next run;
   an earlier run's records stay in the branch's history and leave its tip.
6. Here, in the candidate's checkout: `git fetch origin
   "+refs/heads/claude/check-slot-*:refs/remotes/origin/claude/check-slot-*"`, then `python3
   agents/orchestrator/gate_parts.py collect story --from origin/claude/check-slot-1 origin/claude/check-slot-2
   ... --base BASE` (one name for every `origin/claude/check-slot-*` branch this checkout has after the fetch,
   also one that an earlier fetch brought; `git branch -r --list "origin/claude/check-slot-*"` lists them; a name
   that is not there is refused, exit code 2, and nothing is collected). It asks the gate about each part record
   alone, a numbered one (`NAME.part-K-of-N.run-2.json`) like the first, and copies in those that can count,
   names the missing parts and says whether the gate would count the set. A record of another commit, ROM or
   share, or a passed one of another command, is not copied, and a line says which and why. When the branches
   hold records of more than one N for the commit, say which with `--parts N`: those of another N are left out,
   with a line each. Exit code 0: the gate counts the set, and every record asked for was copied or is here
   already (one that `--parts` leaves out is not copied either, and changes neither code); 1: otherwise; 2:
   refused. Its last line names every record that was asked for, read and not copied, and why; a record of another
   file mode than `publish` writes is not read: a line of its own names it, and it changes neither code. After each
   `collect`: `git fetch origin dev` and `git rev-parse origin/dev`, which must print the
   commit the orchestrator pushed last. If it prints anything else, stop the machines and tell the owner: a
   machine can write to the repository, and only its brief and the hook, which can be passed by, keep it from
   `dev`. Then commit the records and push to `dev`.
7. After the push, in the same checkout, which now holds what `dev` holds: the same `collect`, with the same
   `--base BASE` and with `--round ROUND`, stores the jobs' records in the round's folder and prints the queue's
   `event` commands, only for the jobs of this commit, and of each job only its last try. (Without `--base` it
   starts from `origin/dev`, which holds the change by then: it ends with 1 and says which commit to give.) Run
   them here, where those records lie: in the `dev` checkout of step 2 `started` would be recorded and `done`
   refused, because the record's file is not there. Commit the result, let its own checks run, have a second
   party give the word for `approvals`, and push it to `dev`; before the push of step 6 that commit would make
   the records count for nothing. Bring the `dev` checkout up to date (`git pull --ff-only origin dev`) before
   the next plan.

After a landing is closed, `python3 agents/orchestrator/worktrees.py --remove-landed` removes the worktrees whose
work has landed (`--dry-run` shows which first) and names each one it keeps with the reason; one that is still in use
with nothing of its own yet is locked (`git worktree lock`), or it looks finished. A removed worktree's ignored files
are deleted with it: the build's output, and with `--with-runs` its runs under `agents/runs/` and `agents/saved_runs/`,
which without that option keep the worktree (look at them first: they may be the only copy).

From step 1 on, a file under `agents/results/` that the candidate holds is not edited, neither on the candidate's
branch nor on the branch it was made from, unless the evidence check lets it differ (`ALLOWED` in
`tests/evidence_check.py`): `rounds.md` and the two tables of games (`gym_attempts.csv`, `playthrough_runs.csv`) may
only gain rows, and of `audit-dec30/` only `ledger.md`, `plan.md`, `registry.md`, `risks.md` and `baseline/tests.md`
may differ. For any other, once `dev` holds the candidate's version, the check takes the edited one for a change and
prints `changed: PATH (in the working tree and in the last commit)`. After the push, the evidence check is red in
every worktree that is behind `dev`, until it takes `dev` in: the records that `dev` has gained are missing there.

Before it ends or archives a check machine's session, at whatever point of this order, the orchestrator reads the
session's usage ("A round's evidence"). It writes the session's row into the round's `caretakers.json` only when
the round's folder is where it stays: after step 7's `collect` has written it, or, for a candidate that is given
up, after the `mv` in step 2 of the steps for a given-up candidate, below (where no folder was written, into one
made then). A folder of that name made in the `dev` checkout before the `mv`, with the file in it, makes the `mv`
fail ("Directory not empty"). A check's round has no `round.json`, and without one `aggregate.py` does not read
the row: the row is kept for the cost record only.

The first run on real machines, on Dec 30, was one machine, then the others: the owner's yes for it, "one, then
five", was an order for that first run. No script holds such an order; it is the orchestrator's duty. A run that
follows it goes so. Step 2's `scheduler.py plan` prints a START line for every slot: only the one for slot 1 is
followed. When machine 1's branch holds its record, do step 6's fetch and `collect` with
`origin/claude/check-slot-1` alone: it must say `story.part-1-of-N.json (passed): copied`. It says so only when the
part passed on the ROM that the build's record here names. It ends with 1, because the other parts are missing. Only
then the other START lines are followed, for the same merge commit. If machine 1 did not pass, no other machine is
started.

If machine 1 did not pass and the candidate is not given up, the orchestrator runs part 1 here instead, as said
below for a failed part, and parts 2 to N here too, each with the same `pre_push.py --only story --part K/N`
command; then the push goes through as in step 6. The queue still has every job without a published record as
`assigned`: those of the machines that were never sent a message, and machine 1's own when it stopped without
publishing one (another ROM, or its part left no record). Each would keep its slot at the next plan, with a `LOOK`
line. So with step 7's events each of them gets `python3 agents/orchestrator/scheduler.py event slot-lost --job ID
--session-ended`, after its session, if it has one, has been ended. The queue takes that for an assigned job that
never started. The job is then stopped and its slot is free.

The orchestrator learns that a part has ended from the machine's branch, not from a message: a machine's message
waits in the machine's own session for a permission that only the owner can give (the session then shows as waiting
for a person) and arrives only when the owner has given it (on Dec 30 five check machines' reports arrived seven
hours late, approved by the owner by hand), and `CHECKER.md` has it send none. `git ls-remote origin
"refs/heads/claude/check-slot-*"` lists the branches and the commit each is at. A branch is used again, so that it
is there says nothing: after step 6's fetch, `git ls-tree --name-only origin/claude/check-slot-SLOT
agents/results/checks/COMMIT/story.part-K-of-N.json` must print that file, the part's record, and step 6's `collect`
then says whether it counts.

While the machines work, `scheduler.py plan` prints `LOOK: ... has not started ...` for each part from 30 minutes
after it got its slot. For a part this is expected, since nothing is recorded before the push: do not follow that
line. Where a branch holds no record, the session's state and what it last said tell whether the machine still works
or has stopped early (it says at which step). A part counts as lost when its session is gone, or when its branch
holds no record after the build's time and the kind's `minutes` (150), counted from the message. Then end the
session, run the part here if the candidate is not given up, and record `slot-lost` for its job with the others, in
step 7 or when the candidate is given up. A session that waits for a person's approval of a tool call while its branch
holds no record of its part has stopped early and does not go on by itself, so look at the state of each machine's
session a few minutes after its message and again when the first part is published: the sessions' list shows a machine
that waits for a person. End such a session without waiting out the kind's minutes, run its part here with the
`pre_push.py --base BASE --only NAME --part K/N` command if the candidate is not given up, and record `slot-lost` for
its job as above. A session that waits so while its branch holds that record is only ended, and the record is
collected as usual. On Dec 30 one of five machines called a tool of the session's connector that its brief does not
ask for and waited there, and the orchestrator ended its session half an hour later and started its part on its own
machine (`agents/results/audit-dec30/ledger.md`, section 10, the entry "Check machine 2 published nothing").

When a part fails, its record is copied like any other: it is a true result, and the gate says no. `collect` never
deletes a file and never writes over one that differs. A failed part is not run again on a check machine for the
same merge commit. The orchestrator does one of two things:
- it runs that one part on its own machine for the same commit, with no change of the queue: it takes the failed
  record that `collect` copied out by hand, then runs
  `python3 agents/orchestrator/pre_push.py --base BASE --only NAME --part K/N`. (A later `collect` leaves the new
  record alone, says of the branch's failed one `NOT copied: a different file is here`, and so ends with 1; its
  last line names that one and says whether the gate counts the set.) The file is the part's newest record, the one the output names:
  `agents/results/checks/COMMIT/NAME.part-K-of-N.json`, or a numbered one (`NAME.part-K-of-N.run-2.json` and so
  on). Taking it out makes the record before it, when one lies beside it, the newest again: if that one is a pass
  the gate would count, it counts again and the failure is gone without a new run, and when that pass is committed
  the command answers `not run` and runs nothing. That is so at once when the failed record was never committed;
  when it was, only once its removal is committed, because the gate and `pre_push.py` read the commit. So the file
  is taken out only to run that part again, never to let an older record count. Where the record before it passed,
  it is not taken out: commit the failed record, then run the command, which writes the next number beside it (the
  note that `collect` prints says so);
- when the failure is a real fault of the candidate, it fixes the candidate: a new commit, a new plan, new jobs.

When the candidate is given up (a part or a check here failed for a real fault), nothing is pushed, and the queue
still holds its slots: a new plan would print `WAITS: ... slot 1 is in use`. So, before anything new is committed
on the candidate's branch and before the new plan:
1. Wait until every machine that got a job has published, has stopped or counts as lost. Do step 6's fetch, then in
   the candidate's checkout, still at the merge commit, the same `collect` with `--base BASE --round ROUND` (ROUND:
   a new name for each candidate). Name every `origin/claude/check-slot-*` branch this checkout has after the fetch,
   as in step 6, and no other: a machine that left no record of its part may have none, and a name that is not there
   is refused (exit code 2) before any `event` command is printed. With exit code 0 or 1 the commands of the jobs it
   found are printed. If the checkout has no such branch, or `collect` ended with 0 or 1 and printed no `event`
   command, no folder was written: go straight to the `slot-lost` events of step 3. After a refusal (exit code 2)
   put the command right and run it again first: a published job must not be recorded as lost.
2. Move the folder it wrote into the `dev` checkout: `mv agents/results/rounds/ROUND DEV/agents/results/rounds/`
   (DEV: that checkout). Left behind, it would keep the next checks from running.
3. In the `dev` checkout run the printed `event` commands. A job that they do not name has no published record: end
   its session, if it has one, then `python3 agents/orchestrator/scheduler.py event slot-lost --job ID
   --session-ended`. Commit, let its own checks run, have a second party give the word for `approvals`, and push
   to `dev`.
4. Fix the candidate and begin at step 1 of the order, with `dev`'s new commit as BASE. The machines whose records
   were recorded are kept and take the new jobs of their slots; a slot whose session was ended needs a new one.

A job that left no record of its part (it ran out of time, or the check refused to run) cannot be published. Its
machine says that in its last words and takes no other job, because the queue frees its slot only when the session
has been ended. The orchestrator ends it, and records `slot-lost` for the job as above: with the others after the
push, if the part was run here instead, or when the candidate is given up.

The queue stops a failed part at its first `failed` event ("stopped, a ticket is asked for") and does not offer
it again: the next `scheduler.py plan` prints one `TICKET:` line for each stopped job, and no `START` for it. A
lost slot or a lock-timeout stops the part too; when it left no record, run it on the orchestrator's machine with
the same `pre_push.py --part` command. To have it run on a check machine after all takes a new plan with new
jobs, a new merge commit and every check again.

On Dec 30 the seven steps above were followed on real machines twice, at the second landing and at the fourth, each
time with the story check in five parts. At the second they ran on five check machines, machine 1 first and then
the other four, one job each, and all five passed. At the fourth, parts 1, 3, 4 and 5 ran on four new check
machines and passed; machine 2 waited for a person (above) and published nothing, so part 2 ran on the
orchestrator's machine and passed there, and its job was recorded `slot-lost`
(`agents/results/audit-dec30/ledger.md`, section 10, 11:31 to 12:52 and 21:03 to 22:32; times and costs:
`baseline/tests.md` beside it, section 1a; the jobs' records: `agents/results/rounds/landing-dec30-2/` and
`agents/results/rounds/landing-dec30-4/`, which has none of part 2). Not tried on a real machine: a second job in a
kept session, a part that fails, a machine that stops at a step and says so, a part counted as lost because its
session is gone or after the 150 minutes, a candidate that is given up, and what has changed since in these scripts
and in `CHECKER.md`. For the scripts, and for what the orchestrator runs in these cases, the only tests are with
made-up repositories; the brief's changed sentences have not been tried.

**Builders on machines of their own.** The standard for building tickets (the owner's standing yes of Jan 1, 2027):
each builder on a cloud machine of its own, ten at once at most, in one pool of ten with the check machines. The
order, for one machine or ten (`agents/orchestrator/build_parts.py`; the words TICKET, FROM, COMMIT, SLOT and BRANCH
are those of `agents/orchestrator/BUILDER.md`; BRANCH is `claude/build-slot-SLOT`):

1. The tickets are `approved`, no two of them share a path, each names its builder and is moved to `implementing`,
   and that is committed: a machine reads the ticket as COMMIT has it, and its `paths` are what the machine may
   change. FROM is pushed, and COMMIT, its last commit, holds `BUILDER.md` and the hook. One COMMIT for all machines
   of a batch.
2. Each ticket gets an entry in a plan for `python3 agents/orchestrator/scheduler.py add PLAN.json`:

   ```json
   {"jobs": [{"id": "build-tls-400", "kind": "ticket-build", "where": "pool", "commit": "COMMIT", "rom_sha1": "ROM",
              "command": [], "key": "ticket-build TLS-400 from COMMIT",
              "owner_yes": {"date": "2027-01-01", "words": "the owner's words, copied from spending.builders"}}]}
   ```

   (ROM: the sha1 of the ROM built for COMMIT; the queue asks every job for it, and a builder's machine does not
   compare it.) Then `python3 agents/orchestrator/scheduler.py plan` prints a START line for each machine that may
   start, with its SLOT, and holds the rest. The machine does not read the queue, so nothing has to be on `dev` for it.
3. The branch of a slot may hold an earlier ticket: `git ls-remote origin "refs/heads/claude/build-slot-*"`. A machine
   refuses to build over commits that COMMIT does not hold. Merge such a branch first, or delete it once nothing on it
   is wanted.
4. For each START line the orchestrator starts one fresh session with the brief `agents/orchestrator/BUILDER.md` and
   its words, and records `python3 agents/orchestrator/scheduler.py event started --job ID`. The session is started
   with the model and effort of the coder's seat, or of the senior coder's for a ticket of size `hard` or a second try
   (the message then says that it is one), as `agents/config/models.yaml` holds them; the machine reads that seat's
   role file, `.claude/agents/coder.md` or `.claude/agents/senior-coder.md`. The pool counts slots, not live sessions:
   a check machine's session that was kept after its job is ended by the orchestrator before a builder takes its slot.
   The machine builds, runs
   the ticket's own tests, has a second agent review the change, and publishes its branch: its commits and, last, the
   report. It sends no message. From 30 minutes on `plan` prints `LOOK: ... has sent no 'still running' file ...` for
   each: that is expected, a builder's machine sends none. Look at the session's state a few minutes after its message
   and now and then: one that waits for a person's approval does not go on by itself.
5. `git fetch --prune origin "+refs/heads/claude/build-slot-*:refs/remotes/origin/claude/build-slot-*"`, then
   `python3 agents/orchestrator/build_parts.py list`. For each branch: the ticket, the reviewer's verdict, the checks
   with their exit codes, the findings, what was not done and the minutes; or `NOT PUBLISHED` with the reason (also
   when the report's `from` is on no fetched branch but a builder's own: fetch FROM too where it is not here). Exit
   code 1 when one of them is not published whole.
6. The orchestrator reads each change (`git diff COMMIT...origin/claude/build-slot-SLOT`, and `git log --stat
   COMMIT..origin/claude/build-slot-SLOT` for what one commit added and a later one removed: both go into the history)
   and decides. On the landing branch, checked out here with nothing uncommitted: `python3
   agents/orchestrator/build_parts.py merge --into LANDING origin/claude/build-slot-2 origin/claude/build-slot-1 ...`,
   the accepted ones in the order they are to go in. It reads all of them first and merges none when one has no whole
   report, no `accept`, or has a commit that changes a file that is not its ticket's, also when a later commit takes
   that back. At a conflict it names the files, undoes that one merge and stops with exit code 1; what went in before
   stays. `merge` does not read the report's checks: the orchestrator reads `list` first and does not merge a work
   whose report shows a failed check. Put the conflict right by hand (`git merge`), or leave that ticket out. It pushes nothing and does not merge
   into `dev` or `master`.
7. The orchestrator ends each session, after it has read its usage for the round's row, and then records
   `python3 agents/orchestrator/scheduler.py event done --job ID --session-ended` (or `failed` with `--reason`). That
   frees the slot for the next ticket or a check machine. Each report's log lines go into the tickets, which move on
   here.
8. The whole suite runs once for the batch, QA is a third agent on the merged batch, and the landing follows as
   above. The reports stay in the folder `builds` of `agents/results/`, one file for a ticket and its COMMIT
   (TICKET.from-XXXXXXXX.json); once `dev` holds one, it is a stored result.

The first run is one machine with one small ticket, then five. No script holds that order: it is the orchestrator's.
Nothing of this has run on a real machine yet (Jan 1, 2027); the scripts are tested with made-up repositories
(`agents/orchestrator/tests/test_build_parts.py`), and the kind's 240 minutes are an estimate.

On a builder's machine the hook asks about every push and lets one branch through, its own, new commits only: every
other branch, a tag, a deletion and a push that is no fast-forward are refused, whatever records the commit holds. It
knows such a machine by git's setting `monotype.buildSlot` (step 1 of the brief) or by a branch `claude/build-slot-N`
that is checked out; where the two disagree nothing goes. A check machine has no such setting: what holds it is its
brief, `gate_parts.py publish`, which takes only the slot's own branch, and the gate before `dev` and `master`.

Before a push to `dev` or `master`, the hook `.githooks/pre-push` asks the same script (`--gate`):
- the push must be a fast-forward, and every needed check must have a passing record in the pushed commit;
- a change is judged by two tables, the one it brings and the one the branch already has: a commit cannot empty
  the rules for itself. A push that changes the table (anything but its comments) needs every check of both
  tables, so that it cannot weaken a rule for the push after it either; a check it takes out or changes (its
  command, its kind, its pass or fail lines) needs a second party's `--skip` for that commit. A branch that has
  no table yet gets every check;
- these files are guarded (`guards` in the routing file): the gate's own files with the hook and that table;
  `Makefile`, `app/Makefile`, `agents/config/resources.yaml` and four names that no file has and that GNU make
  would read before `Makefile` (GNUmakefile, makefile, app/GNUmakefile, app/makefile); the other make files of the
  build (`app/*.mk`, and every `GNUmakefile`, `makefile` or `Makefile` in or below `app/libagbsyscall/` and
  `app/tools/`); the scripts that these make files run (`app/check_history.sh`, and every Python file in or below
  `app/tools/learnset_helpers/`, `app/tools/mining_minigame/`, `app/tools/misc/` and `app/tools/wild_encounters/`,
  so also a module put beside a script there; the two others that they run are under other guards,
  `agents/orchestrator/locks.py` under `gate` and `app/dev_scripts/monotype_rich_palettes.py` under
  `check-scripts`); what decides whether a job that costs money may start, and what starts its paid sessions (guard
  `approvals`: `job_auth.py`, `scheduler.py`, `run_job.py`, `authorized_jobs.json` and the queue's file
  `queue.json` in `agents/orchestrator/`, `agents/config/resources.yaml`, `.claude/settings.json`, `fleet.sh`,
  `batch.sh`, `playthrough.py`, `interview.py`, `backup.py` and `keep.sh` in `agents/players/`, and the players'
  tool server `agents/mcp/mcp_server.py`); the script each check's command names, the folders the three
  `unittest discover` checks read, and `tests/unit/`. The pushed table is not whole when a check's command names a
  script, module or test folder of this repository without a guard, also with `-m`, as `--option=path` or as a
  folder without a slash. Not guarded: what a guarded file imports, reads or runs, apart from the files named here
  (what the players' tool server imports or starts, as `play_tools.py`, `play/` and `harness.lua` in `agents/mcp/`;
  the data the build reads, as `app/sound/songs/midi/midi.cfg`: each of its lines becomes a make rule, but it
  changes whenever a song is added, and by the owner's choice of Dec 30 a change of it asks no second party's word;
  the sources of the tools the build compiles and runs, and the ready-made programs in `app/tools/mgba/`; a new
  module beside a script in a folder that no guard takes whole, as `app/dev_scripts/`), and what a command reaches
  without naming it (`unittest discover` with no folder, code given with `-c`, a file a script picks). A push that
  changes a guarded file needs a second party's word for exactly those files, and a file that two guards name (as
  `agents/config/resources.yaml`) a word for each:
  `python3 agents/orchestrator/pre_push.py --approve NAME --by WHO --why "..."`, after the change is committed and
  before the records are (`--list` names the guards a change asks for). The word is for one commit and the files it
  names: it is given again after another commit, and a batch to `master` is judged again, from `origin/master`
  (`--base origin/master`), and needs a word for its own list of files. The guards of the branch's table and of
  the pushed one both count, so a push cannot drop a guard for itself. A guard covers the files it names, not what
  those files import or read. Every push to `dev` or `master` that changes the queue's file needs the word for
  `approvals`, also one that only records jobs or their events: a landing that used check machines pushes such a
  change to `dev` in steps 2 and 7 of the parts' order, and a batch to `master` that changes the file asks for the
  word too (one already given for the same commit and files counts). Whoever gives it first reads the queue's
  changed lines: for a landing they should hold that check's jobs (`gate-part`, script only, no model) and their
  events, and no job that starts players or a model;
- a record must be of the table's command with exit code 0, hold the passing line, and say the tree was clean; a
  check that plays the ROM counts only when it names the ROM the build's record names;
- a check with `parts` counts with its whole record or, when the commit has none, with a full set of part
  records: one N, each K from 1 to N, each run with exactly its share of the words, passed like any record and on
  the ROM the build's record names. A whole record that is there is judged alone (the newest one), also when it
  failed, and a set of parts beside it never counts: run the whole check again. A whole record that was never
  committed may be taken out of the folder instead, and then a set can count; a committed one stays (it is a
  stored result). With an `equal` line, the
  number counted must be the number of words it was run with. A part is never left out by itself (`--skip` is
  for the whole check);
- a set counts only when the branch's own table already names the same parts in the same order. The push that
  adds or changes `parts` cannot be covered by part records: it needs the whole check's own record (the whole
  check run once, or left out whole on a second party's `--skip`); `master` asks the same by its own table;
- a merge commit is a commit of its own: merge by fast-forward, or run the checks again for the merge commit;
- `master` takes no push while `master.pushes_allowed` in the routing file is false (it is true since Dec 30, on
  the owner's word; the branches' protection was verified later that day, GitHub's checks were not), and then only commits the remote's `dev` already holds, in a push of their own. `master`'s own table judges
  everything since `master`: a batch of several pushes to `dev` needs, for its last commit, a record of every
  check the whole batch asks for (`python3 agents/orchestrator/pre_push.py --list --base origin/master` names
  them) and those records pushed to `dev` first;
- a record that the branch's history holds (committed at `HEAD`) is a stored result and is never written over. A
  new record of the same name goes beside it, `NAME.run-2.json`, then `run-3` and so on (part records and a second
  party's words too). For a check or a part the gate reads the highest number; of a second party's words it takes
  any that names exactly the paths the push changes. The highest-numbered file is written again when it is only
  in the folder, not committed, so no file left there stays newer than a later run. A check whose newest
  committed record is a pass the gate would count (or, with no whole record, a full set of part records) is not
  run: one line says so with the record's time. After a skip or a failure it runs, and the new record is the one
  that counts (if it fails, a skip has to be given again);
- a run reads `dev`'s records of the commit too (`origin/dev` as last fetched: the script fetches nothing, so fetch
  first), because a push to `dev` is a fast-forward and holds them. No new record takes a name `dev` holds: it is
  numbered past `dev`'s, and a line says where `dev`'s is. A check whose newest record of the two is a pass the gate
  would count is not run; where only `dev` holds that pass, one line says how to bring it (the gate judges the
  pushed commit alone): commit your own records (not one that `dev` holds under its name with other content, below), then
  `git rebase origin/dev`. A newer failure or skip that `dev` holds is the newest of the two, so the check runs.
  That is a fast-forward, or puts your commits of records on top of `dev`'s, where they still count as the commit
  before them; never a merge commit, which no record counts for, and
  never a commit of copied files, which stands beside `dev`'s and cannot be pushed. A check
  that plays the ROM, where only `dev` holds the commit's passing build record, is refused with the same advice:
  bring that record. A record file that differs from the one `origin/dev` holds under its name (written before a
  fetch) is not committed but reported to the orchestrator;
- so the run of every check before `master` (`--base origin/master`) runs only what has no passing record the
  gate would count for the last commit: read its `not run` lines, with their times, beside the results of what
  did run, then commit the new files. A second party's word for `master` that names another list of paths than
  the word for `dev` is a file beside the first (`--approve NAME ... --base origin/master`); the gate takes any
  of them that names exactly the paths the push changes;
- a passing build that the branch or `dev` holds is run again only to make the ROM on this machine (there is none
  or another one, and a check that plays it is still to run, or with `--only build`): no record is written (over a
  committed failed build the run writes `build.run-2.json` like any check). A build that gives another ROM than
  that record names is refused with both hashes, and nothing that plays the ROM runs here for that commit: such a
  check runs on a machine whose build gives the recorded ROM, or a second party leaves it out (`--skip`);
- what this does not hold: a record is a file anyone with the checkout can write. A well-formed file written by
  hand beside a committed record is read as the newest, and the evidence check does not report a file that is
  only added (TLS-125 reports a changed or missing one);
- a build that was left out (`--skip`) leaves no ROM to tie a play check to: the play checks need a second
  party's word then as well.

Install it once per clone: `git config core.hooksPath .githooks` (the setting is in the clone's own config, and its
worktrees share it). In a checkout without it, a run of the checks, `--skip`, `--approve` and `--list` say so in
their last line, also when they end in a refusal. `--help` and a mistyped option say nothing about it, and neither
does `--gate`, what the hook itself asks. The exit code does not change. This is a hook on the machine that pushes.
It is not GitHub's branch protection: `git push --no-verify`, a checkout without the hook, records written by hand
to say all the right things, or a commit that changes the script or what it runs from (the hook runs the scripts of
the checkout that pushes, so a changed script can stop asking for the guards too) get past it.

| Changed | Run |
|---|---|
| anything in `app/` but its documents (`.md`; a rule that does not leave documents out still applies, as the double-KO check's to one under `app/src/monotype/`), or the root `Makefile` | `make check -j4`, then `uv run tests/play/smoke.py` (report every FAIL or WARN) and `uv run tests/play/story_check.py -j 4` |
| dialogue, scenes, map scripts | also update `docs/STORY.md` and the hints in `agents/mcp/play/story.py` together |
| a screen | also a picture of it: `uv run tests/play/screens.py OUT --run RUN` (`RUN`: a game in `agents/saved_runs/`, such as `water-average-0-r4e`), and look at it |
| a generated screen: `app/dev_scripts/monotype_*_gfx.py`, `monotype_font.py`, `monotype_type_chips.py`, `app/src/monotype/data/aura_gfx.h`, or the pictures under `app/graphics/` that those scripts write (`bag/`, `battle_interface/`, `dexnav/`, `fonts/`, `party_menu/`, `pokedex/`, `pokenav/`, `summary_screen/`, `text_window/`, `trainer_card/`, `types/`) | `python3 tests/tools_check.py`, which runs `tests/gfx_check.py`: every generated screen is redrawn on a scratch copy and each file of the game that differs from what its script wrote is named (about ten seconds; needs git and Pillow). A picture is changed by its script, not by hand |
| the Pokémon's colours, or a Pokémon's picture or palette | also `python3 app/dev_scripts/monotype_rich_palettes.py --check` (after `make`), and look at the sprites |
| a move's animation | its sheet before and after: `uv run tests/play/anim_sheet.py MOVE --before DIR` on the ROM built before the change and again on the one built after it, and look at `MOVE-compare.png` (and the two GIFs, for the timing) |
| the battle's turns, its menus or the knock-out animations | also `uv run tests/play/check_double_ko.py` |
| teams, moves, stats, levels | also `python3 agents/sim/check_sets.py`, a simulation of the fights touched, and delete `agents/results/sim.csv` |
| the trainers (`app/src/data/trainers.party`), a species' data (`app/src/data/pokemon/`), a map's files (`app/data/maps/`, `app/data/layouts/`), or what else the same tests read: `app/data/tilesets/`, the `.h` files of `app/src/data/tilesets/`, `app/src/graphics.c`, `metatile_behavior.c`, `battle_script_commands.c`, `app/include/constants/metatile_behaviors.h`, `event_objects.h`, `species.h`, `monotype_quests.h`, `app/src/data/wild_encounters.json`, `region_map/region_map_sections.json`, `app/src/monotype/data/bosses.h`, `rivals.h` | also `python3 -m unittest agents/orchestrator/tests/test_level_curve.py agents/orchestrator/tests/test_map_check.py agents/orchestrator/tests/test_map_sketch.py agents/orchestrator/tests/test_map_table.py`, the push gate's check `game-tables` (about 10 seconds; the gate asks for it too when one of these test files or a script they import changes). A figure that is meant to change is changed in the same work, with the reviewer's word |
| anything in `agents/mcp/` but its documents (the server, its script inside the emulator, the players' tools, the setup scripts) | `make -j4` and `python3 tests/tools_check.py`, then `uv run tests/play/smoke.py`, `check_server.py`, `check_play.py`, `check_harness.py`, `check_double_ko.py` and `story_check.py -j 4`; for `play/common.py` and `play/__init__.py` also `python3 agents/sim/check_sets.py` |
| anything in `agents/players/` or `agents/teams/` (the check tests `fleet.sh`, `bosses.py`, `moves.py`, `grind.py` and `worktree.sh`, and that no tracked Python file outside `app/` imports `agents/sim/sim.py` or loads it by its path), `agents/sim/check_sets.py`, `screens.py`, `lag_survey.py`, `anim_sheet.py`, `clip.py`, `gfx_check.py`, the story check (its `--bosses`), `tests/docs_check.py`, `tests/evidence_check.py`, `tests/tools_check.py` itself, and what the check loads or reads by path: `agents/config/resources.yaml`, `agents/orchestrator/authorized_jobs.json`, `aggregate.py`, `conf.py`, `draw.py`, `job_auth.py`, `app/data/maps/Route101/scripts.inc`, `app/include/constants/pokemon.h`, `species.h`, `app/src/monotype/trials.c` | `python3 tests/tools_check.py` |
| `tests/play/story_check.py` | the story check, `uv run tests/play/check_double_ko.py` and `uv run tests/play/check_harness.py` (both import it), and `python3 tests/tools_check.py` |
| `agents/players/playthrough.py` or `backup.py` | also `uv run tests/play/check_play.py` and `uv run tests/play/check_server.py` (they import them) |
| `agents/players/bosses.py` or `interview.py` | also `uv run tests/play/check_play.py` (it imports them) |
| `app/dev_scripts/monotype_boss_text.py` | also `uv run tests/play/check_harness.py` and `uv run tests/play/check_double_ko.py` (the story check imports it, and they import the story check) |
| anything in `agents/players/`, `agents/saved_runs/` or `agents/results/rounds/`, `agents/results/playthrough_runs.csv`, `app/Makefile`, anything in `.github/` | also `python3 agents/orchestrator/check_config.py` and `python3 -m unittest discover -s agents/orchestrator/tests` (they read them) |
| anything in `docs/ops/reference/`, `tests/docs_check.py`, `tests/evidence_check.py`, `tests/tools_check.py`, `agents/teams/worktree.sh`, `agents/results/audit-dec30/risks.md`, `app/src/monotype/trials.c`, `app/data/maps/Route101/scripts.inc` | also `python3 -m unittest discover -s agents/orchestrator/tests` (its tests read them) |
| a file in `.claude/` (the role files, the settings), a file in `agents/config/`, a model or effort in `agents/players/batch.sh`, `playthrough.py` or `interview.py`, the role table in `agents/teams/README.md`, or a script in `agents/orchestrator/` | `python3 agents/orchestrator/check_config.py` (every role file withholds the tools that start cloud sessions and scheduled tasks: only the orchestrator starts those; role files, launchers and the teams guide's two tables say what `agents/config/models.yaml` says; no script or document names the retired proposed table; and neither of the two project settings files, nor the head of a command or skill file under `.claude/`, nor a script it reads (the next row says where) outside the three launchers, sets a model or an effort; the project's settings let no command run without a question, git tracks no second settings file under a `.claude/` folder and no link in or in place of one, no role file's header names a permission mode or `hooks`, no command's or skill's head names `allowed-tools`, no head of a role, command or skill file holds a `!!binary` text, YAML's reader, where the PyYAML package is installed, can read each of those heads that a second `---` line closes (`front_of()` in the script; one without that line is not given to it), and no role file in `.claude/agents/` writes a compared key (`name`, `model`, `effort`, `maxTurns`, `disallowedTools`, `tools`) other than on a line that starts with it; and no tracked Python file or package outside `app/`, or directly in a folder of `app/` where the build runs a script (`BUILD_FOLDERS` in the script; a test holds the list against the build's make files), is named like a module of Python's standard library, which a script run from beside it could load in the module's place; and every role file in `.claude/agents/`, below its head, and `agents/teams/README.md` hold, word for word and as a paragraph of its own, the one on commands that work through a folder (`FOLDER_RULE` in the script)) and `python3 -m unittest discover -s agents/orchestrator/tests` |
| anything but a document in `app/dev_scripts/`, `agents/mcp/`, `agents/sim/`, `agents/teams/`, `docs/`, `showcase/` or `tests/unit/`; a script under `agents/results/`; the root `Makefile`; `app/*.mk`; `tests/docs_check.py`, `evidence_check.py`, `tools_check.py`; the scripts of `tests/play/` that the routing file names; a file in a `.claude/` folder further down the tree, the folder's name written in any case (`.Claude/`, `.CLAUDE/`); a document in such a folder at the root written with capitals (any other file there gets every check); a file under `agents/results/` whose name holds no dot | also `python3 agents/orchestrator/check_config.py` (it reads them: a script for a model or an effort, but none in `tests/`, in the orchestrator's tests or in `app/` outside `app/dev_scripts/`, and not `check_config.py` itself; these folders for a retired name; every `.claude/` folder, written in any case; a file without an ending may be a script; the names of the tracked Python files outside `app/`) |
| a script (`.py`, `.sh`) under `agents/mcp/`, `agents/sim/`, `agents/results/` or `agents/teams/`, a `.py` in `tests/unit/`, the scripts of `tests/play/` that the routing file names, `app/dev_scripts/monotype_boss_text.py` or `monotype_rich_palettes.py`, `agents/sim/calibration/matchups_measured.csv` or `targets.json`, `app/*.mk`, `.gitignore` | also `python3 -m unittest discover -s agents/orchestrator/tests` (its tests read them) |
| a document the settings check searches for a retired name: a `.md` in the root or directly in `app/`, or anywhere in `app/dev_scripts/`, `agents/`, `docs/`, `showcase/` or `tests/`, but not in `agents/runs/`, `saved_runs/`, `results/` or `tickets/` | also `python3 agents/orchestrator/check_config.py` |
| a file under `agents/work/` (a running round's working papers: pages, lists, pictures) | `python3 agents/orchestrator/check_config.py` beside the checks of every change, and nothing more, for nothing there reaches the game; a script (`.py`, `.sh`) there also `python3 -m unittest discover -s agents/orchestrator/tests`, and a `.py` there also the row of `.py` files outside `app/` below |
| a `.py` file outside `app/` in `.claude/`, `.githooks/`, `.github/`, `agents/config/`, `agents/orchestrator/`, `agents/tickets/`, `agents/results/`, `agents/saved_runs/`, `agents/work/`, `docs/`, `showcase/` or `tests/unit/`, or one of the five scripts of `tests/play/` (`smoke.py`, `check_server.py`, `check_play.py`, `check_harness.py`, `check_double_ko.py`) | also `python3 tests/tools_check.py`, which reads every tracked Python file outside `app/` for an import of `agents/sim/sim.py` or a load of it by path. A `.py` in a folder that no row names gets every check. |
| a `.md` directly in `agents/tickets/open/` or `agents/tickets/archive/` (a ticket's file or not), `agents/tickets/BOARD.md` or `agents/tickets/CLOSED.md` | `python3 agents/tickets/ticket.py check`, one of the checks every change gets, and nothing more for them (it faults a file in those two folders that is no ticket, and holds the board and the closed list to what `board` would write). Any other file in `agents/tickets/` also asks for `check_config.py` and the orchestrator's tests |
| the calibration reports' scripts (`agents/sim/calibration/`) | `python3 -m unittest discover -s agents/sim/calibration/tests`, then `report.py` (and `levers.py`, if it was touched) again and look at its pictures |
| the tuning scripts from before the 27 bands ("Balance") and `agents/sim/owner_yes.py` | `python3 -m unittest discover -s agents/sim/tests` |
| anything in `agents/`, `app/src/monotype/sim.c` or `app/include/monotype_sim.h`; and before `dev` goes to `master` | `python3 tests/evidence_check.py` (stored games and results, the calibration method, the simulator's hashed files and closed tickets are as at the audit's commit and as `origin/dev`, as this machine last fetched it, holds them, but for new rows in `rounds.md` and in the two tables of games, for the documents of the audit of Dec 30 and for `agents/sim/calibration/MACHINE.md`, the brief of the simulator's first cloud pass; the audit of Dec 29 is as it was written; the first line names the commits used, and a branch behind the fetched `origin/dev` takes it in first; a change that is meant goes into its `ALLOWED` table, with its date and reason; "not run", exit code 3, is not a pass: the audit's commit is not in the clone, something stands where `origin/dev` should be that cannot be read as a commit, or a tree needed to list that commit's watched files, or a file the check has to compare, cannot be read) |
| documents, anything moved or renamed, or a script's options or a `make` target | `python3 tests/docs_check.py` (every path a document names must exist, and its commands' options and `make` targets), and the commands they name |
| the committed calibration reports or the fights they are made from (`agents/results/calibration_*`, `agents/results/sim_*`), or anything in `agents/sim/` | `python3 agents/sim/calibration/check.py` (the reports still say what their fights say; about a minute) |

Before a merge that changes a script, also run `python3 tests/docs_check.py --since origin/dev` on the branch and
read the pages it lists; the docs team runs it after a batch (`agents/teams/docs.md`). It is a list for a reader,
not a check of the push gate, and ends with 0 whatever it lists. It sees committed changes only. For a long range
the list is long and can name most of the documents. It is of most use for a short range, such as one ticket's
commits, with the commit before them in place of `origin/dev`.

**Never rebuild the ROM while a simulation, a story check or a player runs**: the emulators load it.

`check_play.py --only check_switch,check_faint` runs only those parts of the check on the players' tools.

`story_check.py --scenes LETTERS` plays only some parts (`m` mentor, `q` quest log, `t` trials, `s` Sky Pillar, `p`
story-pass scenes, `r` rival and Wally, `x` systems, `l` the road to the League, `d` lost fights, `b` bosses, `n` New
Game+), and type names after it play only those types. `--bosses NAMES` plays only those bosses; a type's name among
them counts as a type, and any other word is refused. Its sheets of text boxes go to `tests/play/results/story/` (not
in git).

## The checks on GitHub

While Actions is switched off for the repository (`docs/HANDOFF.md`), these checks are run by hand instead, and the
push gate on the machine that pushes is what holds ("Which checks for which change"). Until Dec 30 the owner's rule
was that `dev` does not go to `master` before GitHub's checks have been seen to run and the protection of the two
branches is verified; the owner's word of Dec 30 replaced it. Since Dec 30 a ruleset on GitHub refuses the deletion
of `master` and `dev` and every push to them that is not a fast-forward, for everyone (read back from GitHub:
`agents/results/audit-dec30/evidence/branch-ruleset.json`). It asks for no check of GitHub's: GitHub's own checks
have not run since Dec 25, and what follows describes how they are meant to work when they are on.

Work lands on `dev`, checked on the machine that made it (the table above). When a batch is ready, `dev` is merged
into `master` (`git push origin dev:master`, a fast-forward), and that push starts `.github/workflows/ci.yml` on
GitHub's machines (free for a public repository). The tick on `master`'s commit is the result; a red one is put right
before anything else.

The workflow runs every check of `agents/config/test-routing.yaml` with that table's command words (the story
check as one job a type: the table's command with that type after it), and the release build.
`agents/orchestrator/tests/test_ci.py` fails on this machine when the table and the workflow part ways, and on any
other change of what the workflow runs or may do: its triggers, its permissions, a job, a step, an action or a
value, and a second file in `.github/`. A change of `.github/workflows/ci.yml` therefore comes with the same
change in that test (excepted: blank lines, comments on a line of their own outside a step's script, and the
story job's list of types, which is held to the table). A comment at the end of a line is compared like any other
text. The test takes for a space and for a comment only what YAML does: it refuses a line that starts with any
other space, and a line indented deeper than `run:` after a comment at the indent of `run:` or less, because that
comment has ended the script. Such a line is refused even when it is a comment too, which YAML would take. It
also refuses U+FFFE and U+FFFF anywhere, and a line of spaces above a script's first line that is longer than that
line's indent, none of which PyYAML takes. Such a long line of spaces after a script's last line is part of the
script, as YAML has it, unless a comment has ended the script: under a step that is no check of the table it is a
changed step, although it looks blank. The push gate runs the test for a change of `.github/`, with the settings
check and the orchestrator's other tests.
The workflow judges each command by its exit code (the `sets` check also by printing nothing), not by the table's
`pass`, `fail` and `equal` lines, and it runs every check whatever the change touches.

| Job | What it runs |
|---|---|
| Checks that need no build | `tests/docs_check.py`, `tests/evidence_check.py`, `ticket.py check`, `check_config.py`, the tests of the simulator and of the calibration, `agents/sim/calibration/check.py`, the tests that read the game's trainers, species and maps (`game-tables`); last, with the compiler installed, the tests of the orchestrator's scripts |
| Build the ROM, once | `make -j4`, the richer colours' check, `agents/sim/check_sets.py`, `tests/tools_check.py` |
| Unit tests | `make check -j4` |
| Smoke test, the players' tools and the release build | `smoke.py -j 4`, `check_harness.py`, `check_server.py`, `check_play.py`, `check_double_ko.py`; then `make release` and `smoke.py -j 4` on that ROM |
| Story check, one machine per type | `story_check.py -j 4 TYPE` for all 18 types at once |
| All checks | passes only when every job above passed |

The jobs that play the ROM do not build it: the job that builds it packs the ROM, its symbols and the headers the
build wrote, and they take the pack from the repository's Actions cache (only this repository's workflows can read it;
it is not a download). They wait for that job only, so a failure in the first row does not stop them. When the
workflow last ran (Dec 25) a whole run took about 25 minutes, a story type 7 to 15 minutes; the first row did not
exist then, and nothing has been measured since. The same checks one after another on one 4-core machine take
about two hours. To run it without a merge, on any branch:
`gh api -X POST repos/OWNER/REPO/actions/workflows/ci.yml/dispatches -f ref=BRANCH`. A failed story type keeps its
sheet of text boxes for a week.

Still done by hand, because a person must look or decide: pictures of a changed screen or animation, a simulation
after a balance change, and the documents that a story change touches.

## Dialogue and scenes

- The mentor: `app/dev_scripts/monotype_mentor_text.py` (prints the header:
  `python3 app/dev_scripts/monotype_mentor_text.py > app/src/monotype/data/mentor_text.h`).
- Bosses (before the fight, and `SLIDES` during it), the rival, people's type lines, the rewritten villain scenes: `app/dev_scripts/monotype_boss_text.py`. The same
  script rewrites the rival's, Wally's and field-move lines in the maps, the rival's match calls
  (`app/data/text/match_call.inc`) and two of Wally's lines in `app/data/scripts/monotype_story.inc` (`RIVAL`, `SCENES`,
  `TEXTS`): edit them there, not in the `.inc` files. Every other line of `monotype_story.inc` is written by hand.
- The exchange aides' lists: `python3 app/dev_scripts/monotype_exchange.py`, after a change to types, evolutions or
  wild tables. The mentor's TMs after a lost Gym fight:
  `python3 app/dev_scripts/monotype_gym_tms.py`.
- The mentor's advice before a Gym: `python3 app/dev_scripts/monotype_gym_advice.py`, after a change to the wild tables,
  the shops' TMs, moves, learnsets or a Leader's team (`--markdown` prints the table with prices). Then run
  `monotype_mentor_text.py`: it stops if Oldale's box about Roxanne names something else than the table.
- Before a scene is rewritten: `python3 agents/teams/base_lines.py MAP [MAP …] --base DIR` lists every text of its maps as
  Emerald's or the hack's, and `--words WORD …` the match calls and shared scripts that hold one of the words. `DIR` is
  the base project at the release the hack is frozen on; it stays out of the repository. It only reads (`--help`).
  The voices and the box: [the voices page](../agents/teams/text-voices.md).

## The look

The redrawn screens come from scripts that read the original art from git, so they can be rerun:
`uv run --with pillow app/dev_scripts/monotype_frame_gfx.py`, and the same for `monotype_battle_gfx.py`,
`monotype_party_gfx.py`, `monotype_dex_gfx.py`, `monotype_font.py`, `monotype_pokenav_gfx.py`, `monotype_bag_gfx.py`,
`monotype_summary_gfx.py`, `monotype_card_gfx.py`, `monotype_mega_tab_gfx.py`. The aura's pictures and colours (Badge 6 and up, behind the player's
Pokémon) need no Pillow: `python3 app/dev_scripts/monotype_aura_gfx.py` (`--show` prints them). `uv run tests/play/screens.py OUT --run RUN` takes pictures of the menus from
a saved game (`RUN` is a folder in `agents/saved_runs/`, such as `water-average-0-r4e`).

The Pokémon's richer colours are one rule in `app/dev_scripts/monotype_rich_palettes.py`; `make` applies it (nothing
to run by hand, nothing to commit). `python3 app/dev_scripts/monotype_rich_palettes.py --check` puts every palette
against the rule's guard rails and, where the game is built, compares the built palettes; CI runs it.

Other looks for single Pokémon (tickets SPR-004 to 012) are data in
`app/dev_scripts/monotype_sprite_looks.py`: `uv run --with pillow app/dev_scripts/monotype_sprite_looks.py --sheet OUT`
draws every comparison sheet and an overview (name species after `OUT` for those only), `--apply SPECIES VARIANT`
writes one look into the game's pictures and palettes, a female's own pictures included. The owner picked eight on Dec 26 (Dugtrio C,
Beartic B, Dusclops B, Abomasnow A, Snover A, Avalugg A, Graveler A, Duskull A): those are in the game, and the
script no longer draws or applies them (`IN_GAME`). Alolan Dugtrio's back picture (SPR-012: `dugtrio_alola`, look C,
the owner's pick of Dec 27) is in the game too, and the script refuses it the same way. The looks not picked stay
in the script: it is the sprites team's tool for the next Pokémon a player calls dull.

**A new picture of a person** is held against the game's own before anyone else looks at it. The scripts need no Pillow,
only read the game and refuse to write under `app/`; their first lines say how each number is made:

- `python3 agents/orchestrator/style_kit.py score FILE --kind battle` (or `--kind map`) says what is wrong with the
  format (size, 16 colours, the clear entry 0, two colours that become one in the game, a map figure's shared palette),
  then which measures lie outside the game's usual range, each with the two nearest of the game's people. `--head X,Y,W,H`
  and `--eyes X,Y,W,H` give the boxes that the head's height and the eyes' size need; without them the line says "not
  measured". It ends with 0 when nothing is missed, 1 when only measures are, 2 when the format is wrong, 3 when it
  could not work.
- `python3 agents/orchestrator/style_kit.py sheet OUT.png FILE... --beside norman winona` draws the new pictures at 1x and
  4x with their map figures beside the game's people, all feet on one line.
- `python3 agents/orchestrator/sprite_parts.py cut OUT [NAME...]` cuts the heads, eyes, hands and poses named in
  `agents/teams/art-parts.csv` out of the game's pictures, with one sheet of them all. They stay out of git.
- `python3 agents/orchestrator/sprite_parts.py walk FIGURE.png --like norman --out FILE.png` lays out the nine frames the
  game walks with (`--frames 3`: the short sheet that only stands and turns) and prints which are still the pattern's and
  have to be drawn.

The measures cannot judge whether a pose has life, whether the person is the one the story describes, or whether a prop
reads at a glance: a picture can pass every one and be dull.

The yardstick is `agents/teams/art-measures.csv`, made from the eight Gyms' Leaders, the Elite Four and Wallace; new
Leaders never join it. After a change to one of those pictures, `python3 agents/orchestrator/style_kit.py measure
--check` ends with 1. A change to the head or eyes box of one in `agents/teams/art-parts.csv` makes it end with 1 only
when a measure in the table changes with it: the head's height uses the box's top and height, the eyes' size its width
and height, so a move of either box, or of the head's width, may leave it at 0. `measure` writes the file again.

A move's animation: `uv run tests/play/anim_sheet.py MOVE [MOVE…]` plays each move in a battle and writes a sheet (every
fourth frame) and a GIF at the game's speed to `tests/play/results/anim/` (not in git). `--user` and `--target` pick the
Pokémon, `--side foe` shows the move as the other side uses it, `--step N` puts every Nth frame on the sheet (a shake
that repeats every 4 frames looks still at 4), and `--list-shared` (no emulator) names the moves that play another
move's script. `--fast` films with BATTLE SPEED FAST; the files' names end in `-fast`. The printed line and the sheet's title say from which frame the move's own animation runs.
`--before DIR` compares a change. A run that finds no "before" of a move in `DIR` keeps its sheet and GIF there
(`MOVE-before.png`, `.gif` and `.json`). A later run leaves them and also writes `MOVE-compare.png` next to its
own sheet, "before" over "after". It takes the same `--step`, `--user` and `--target`: with others it stops before
the emulator starts, and so it does when one of the three files is missing or cannot be read (cut short).
`--side foe` has a "before" of its own. `--replace-before` keeps the run as the new "before", whatever is there.
With `--before`, a move named twice is played once. `DIR` cannot be empty or in `agents/results/`.
To hear it: `uv run tests/play/clip.py MOVE --out FILE.mp4` records a battle turn as a video with the game's own sound
(`--fast` too; [`tests/README.md`](../tests/README.md) names its other options).

## Balance

**Who may start a simulation, and how** (the owner's rule of Dec 30, 2026). Every simulation is a job of the queue:
planned (`sim_jobs.py` for the planner's lines, below; any other line goes into a plan file written by hand), added
(`scheduler.py add`) and run by `run_job.py`, which takes the kind's locks and writes the job's record ("Jobs and
locks"). So the `sim.py` lines below are what a job's command is made of, not lines to type for fights (a job names
its `--out` and `--summary` right after `-j`, in its own folder): a typed line takes no lock of its kind, writes no
record and asks for no yes of the owner.

Each job needs the owner's dated yes with its last day. A job on the orchestrator's own machine may run under a
standing yes of the owner that has an end day; a job on a cloud machine needs its own yes. On Dec 31, 2026 the
owner gave such a standing yes for simulator jobs on the orchestrator's own machine, through the queue, good until
Jan 7, 2027. The orchestrator writes it into each such job with the planner's options `--where here` (without it a
job is for a pool machine), `--yes-date 2026-12-31`, `--yes-until 2027-01-07` and, for `--yes-words`, the owner's
words as row O95 of `agents/results/audit-dec30/ledger.md` holds them. From the first moment after Jan 7 (UTC) the
queue holds such a job; a later job needs a new dated yes, which the owner gives by renewing the standing one. The
scripts hold a job without a dated yes, or with one that runs more than seven days after its date; a job for a
cloud machine also waits for an entry in `spending.rounds` (none is recorded). That no line is typed by hand, that
a standing yes goes only into jobs for this machine, and that a new yes is written only after the owner gave it, no
script holds: all three are the orchestrator's duty by rule.

- One fight: `uv run agents/sim/sim.py -j 4 --bosses ROXANNE_1 --types FIRE`. Without `--bosses`, every boss but
  the rematches; without `--types`, every type: both left out is far more than one job holds. About 60 battles a
  minute on four cores; a job has 120 minutes and at most `-j 4`.
- Win rates at a level against the ace, by advice: `uv run agents/sim/sim.py -j 4 --mode controlled --types FIRE -n 250
  --delta 0 -1 -2 -3 -4 --advice full partial none --out agents/results/sim_ctl_FIRE.csv --summary agents/results/summary_ctl_FIRE.csv`
  (every boss but the rematches; `--bosses` for some). A new job goes on from an earlier job's rows when it names
  their files (`--builds-on`, below), and a higher `-n` then adds fights. The JSON beside the CSV holds the
  settings: `--config FILE.json --out OTHER.csv` fights the same run again. What the steps and columns mean:
  `agents/sim/README.md`, "The controlled mode".
- What if the boss or the catches were another: the same line with `--profile NAME`
  (`agents/sim/calibration/profiles/`: `ls` lists them) or `--lever boss_size=-1 tms=1`, and an `--out` of its own.
  Fight the base, `--profile baseline`, on the same build and emulator first: a lever is never read against fights
  of another ROM. The switches and the five lever families they belong to (levels are measured, not a lever):
  `agents/sim/README.md`, "The switches".
- A job's rows go to the file after its `--out`, the weak, average and strong table to the one after `--summary`,
  both in the job's own folder (`agents/results/rounds/ROUND/jobs/ID/`). Without the two options `sim.py` writes
  `agents/results/sim.csv` and `summary.csv`, which no job does.
- The mentor's advice (the Gyms' first fights; who is on the team: `agents/sim/README.md`): `--advice on`
  (default), `off`, `played` (as real players took it: the reading to set beside real win rates), `both` or `all`;
  `--after-loss` adds the Gym TM. The `advice` column says which; `-` is a boss it doesn't touch.
- The simulator's teams are shaped like real ones: `python3 agents/sim/real_teams.py TAG` measures a round's games
  (`real_teams_TAG.csv` and `.md`; it needs `bosses.py`'s branches with their history), and `sim.py --shapes FILE`
  uses them (by default the last round's, `SHAPES` in `sim.py`: change it after a round). `sim.py --replay -n 1`
  refights the real games with their own teams; `python3 agents/sim/fit.py TAG CSV… --before OLD… --replay REPLAY`
  sets the simulator beside the real first tries (`sim_fit_TAG.md`).
- Levels from play: `python3 agents/players/bosses.py TAG`, then `python3 agents/sim/levels_from_games.py TAG`
  writes `levels_TAG.csv` beside `bosses_TAG.csv` (per boss and type the median team level at the first try; under
  two games of a type, the boss's median over all types). `sim.py --levels FILE` fights at those levels,
  `--offsets` around them, and names the bosses and types the file lacks, which keep the built-in level
  (`sLeagueLevels` in `sim.c`, else the ace's). Without `--levels` the levels are the medians of the games in
  `--shapes`.
- One type on each machine of a fleet: each type's share is one or more `sim-share` jobs for a pool machine, run
  there by `run_job.py ID --slot N` as `agents/orchestrator/WORKER.md` says ("Jobs and locks"). A type's line:
  `uv run agents/sim/sim.py -j 4 --out agents/results/rounds/ROUND/jobs/ID/sim_fire.csv --summary agents/results/rounds/ROUND/jobs/ID/summary_sim_fire.csv --types FIRE --levels agents/results/rounds/ROUND/LEVELS.csv --advice both`
  As it stands it does not fit one job: every boss but the rematches is about 10,400 battles a type with `both`,
  about three hours at the speed above. So a full share is cut into two or more jobs by `--bosses` (a team is drawn
  from its type, boss and number alone, so the parts fight the same fights); the bands alone read from
  `-n 60 --rerun 0 --weak 0`, about 2,400, which fits one. A job that failed is not tried again, and only a job of
  the controlled mode can go on from another's rows (`--builds-on`). Nothing needs joining: `bands.py` takes all
  the CSVs (`python3 agents/sim/bands.py agents/results/rounds/ROUND/jobs/*/sim_*.csv`); for one file,
  `awk 'FNR>1||NR==1' agents/results/rounds/ROUND/jobs/*/sim_*.csv`.
- Against the owner's bands (what each script says: `agents/sim/README.md`, "`calibration/`"):
  `uv run agents/sim/calibration/report.py agents/results/sim_ctl_*.csv.gz --out agents/results/calibration_ctl`
  (the measured run; `sim_r5t_*.csv` and `calibration_r5t` for the owner's tables), then
  `python3 agents/sim/calibration/plan.py CSV… --machines 18` for what still needs fights,
  `python3 agents/sim/calibration/compare.py BEFORE AFTER` after a change, and
  `python3 agents/sim/calibration/real_levels.py` for how often real players meet each cell.
- What-if runs (the simulator's switches): `python3 agents/sim/calibration/plan.py --lever catch=1 --first N`
  writes their lines (the first pass's N and seed: the fights then pair up with its own), then `uv run
  agents/sim/calibration/levers.py BASE… --variant CSV… --out DIR` for what each moves, and `python3
  agents/sim/calibration/pacing.py CSV… --out DIR` for where real players stand beside it. A DIR in
  `agents/results/` whose name begins `calibration_` is checked by `check.py`, while its input files are there.
- Planned fights go to the queue through `sim_jobs.py`: `python3 agents/sim/calibration/plan.py … | python3
  agents/orchestrator/sim_jobs.py - --round ROUND --commit SHA --rate N`, then `python3
  agents/orchestrator/scheduler.py add PLAN.json` with the file it names. The script starts no fight and queues
  nothing. One line of the planner is one job of the kind `sim-share`; a line with more fights than the kind's
  minutes hold at `--rate` is cut into several. Each job writes into its own folder of the round. A top-up names
  the earlier result files it builds on, `--builds-on FILE…`: `.csv` or `.csv.gz` files under
  `agents/results/rounds/ROUND/` in the `--built` checkout. A file goes to the jobs of each line whose `--out` has
  its name (capitals and `.gz` do not count), and a name no line writes into refuses the run. So the name decides,
  not the cells a file holds: a line skips nothing that only a file of another name holds. The rows are put where
  the job writes before it starts, and `sim.py` fights what they lack ("Jobs and locks"). The job's commit must
  hold the files and, beside each, its settings file (`.json`): `run_job.py` refuses the job otherwise, and this
  script does not check it. It cuts and times whole lines. A top-up that names no file fights its earlier fights
  again. `--rate`, the fights a second of one machine, has no default: no stored run says
  how long it took (`plan.py` reckons with 2.5). The script takes the ROM's sha1 from this checkout's build (or
  `--built FOLDER`) and does not check that the ROM was built from `--commit`. The owner's dated yes is given with
  `--yes-date`, `--yes-words` and `--yes-until` (the last day it is good for, UTC): all three or none. With none
  the queue holds the jobs. A standing yes is written into each job with the same three, and the script cannot tell
  it from a yes for one job. A job is for a pool machine unless the line says `--where here`. The script fills in
  no day of its own. It writes no plan file for one or two of the three, for a yes the queue would not take or for
  one whose last day is over ("Jobs and locks": a yes, and what else holds a job).
- A round's shares that failed, or whose yes ended, are planned again by one command, with the owner's new yes:
  `python3 agents/orchestrator/sim_jobs.py --again --round ROUND --yes-date DAY --yes-words "…" --yes-until DAY`,
  then `scheduler.py add` with the file it names; no plan's file is edited by hand. It reads the round's `sim-share`
  entries in the queue (`--queue`; entries with one key, or the same work, are one share) and writes an entry for
  each share whose newest entry is of that round and is stopped (it failed, or lost its slot) or waits with a yes
  whose last day is over. An entry it would copy that is not whole refuses the run. The new entry has the old one's commit, ROM, command, key, place to run and `builds_on`, and a new id (the
  old one's, ending `-againN`), its own result folder, `repeat_on_purpose` and the new yes. It fights all of its
  share again, but for what the files it builds on hold. A share with an entry that is done is never planned again,
  in whatever round that entry is. Nor is one with an entry that is assigned, runs, or waits with a yes that is not
  over or with none: an assigned job whose yes ended is first ended as `slot-lost`. A share whose newest entry is withdrawn is not
  planned either, so run the command before you withdraw an entry whose yes ended: withdraw it once the new one is
  added (the command names them). A job held for another reason, such as a queued job without a yes, is not
  planned again. Without a new yes, or with nothing to plan, no file is written and one line says why. It cannot
  know when the owner gave the yes: that it is a new one is the orchestrator's duty.
- `python3 agents/sim/bands.py CSV…` reads results against the bands from before; `uv run agents/sim/boss_teams.py
  FIRE` shows the teams the game really builds; `python3 agents/sim/check_sets.py` lists boss moves a Pokémon can't
  learn (the Leaders, the Elite Four and the Champion, or the trainers you name) and ends with 1 when it lists one.
- The tuning scripts from before the 27 bands change bosses. The method in use is `agents/sim/calibration/`
  (above). They write only with a switch, after the owner's yes; without it they write nothing
  (`agents/sim/README.md`, "The scripts").
- A tuning round: `python3 agents/sim/gym_round.py ROUND.py --owner-yes` applies teams and swap pairs;
  `python3 agents/sim/gym_level.py CSV… --owner-yes` moves each Gym's team a level or two toward its target;
  `python3 agents/sim/rival_shift.py CSV… --owner-yes` rewrites the League's level shifts (not the rival's or
  Wally's since Dec 16; once per simulation: a second run adds the same change again).
- History, not a way to start a simulation: `agents/sim/tune_loop.sh` and `agents/sim/overnight.sh`, from before
  the 27 bands, simulate, move levels and rebuild the ROM unattended. They start the simulator outside the queue,
  with eleven emulators at once (`-j 11`), and take no lock, so under the rule at the head of this section they are
  not used. They are still in the repository, and without `OWNER_YES=1` they start nothing.

## Players

Players cost tokens: **never start one without the owner's word.**

- `uv run agents/players/playthrough.py FIRE --model haiku --effort high --starters 0 --tag NAME` starts the type's
  three games with that starter, one for each kind of player (`--starters 0 1 2`: all nine), and resumes them after
  a crash. A start typed by hand names the model and the starters, with `--model` and `--starters`, or for
  `batch.sh` with `MODEL` and `STARTERS` in its environment. A start that lacks one of the two ends with exit code
  2 and one line, and starts nothing. `--levels average` plays one kind of player instead of three, and `--until 1
  --turns 150 --sessions 2` makes a trial. `--report` is for the table and the collected reports in
  `agents/results/agent_reports.md`, and needs neither of the two. `--draw FILE` gives each game the temper and way
  of travel a draw names for it: "Who plays what in a fleet", under "A round's evidence".
- A player is shown a picture of every new place, boss, catch and menu, gets the quest log's line, has one of six
  tempers, and reviews each stretch after a Badge. `--plain` is the old way. `hint` gives the story hints and
  writes each use to the run's `hints.md`.
- Each run keeps its own copy of the ROM (`agents/runs/NAME/game.gba`) and plays that build until
  `sh agents/players/move_run.sh NAME` moves it to the current one (only while nobody plays the run). The move
  records nothing of this: when the launcher next runs a session of the game, its `status.json` gets the ROM it now
  plays, and the one it began with where that was written down (`agents/players/README.md`, "A game's facts").
  Under a job, `fleet.sh play` hands the launcher the job's ROM, and a game that is on another one, by its copy or
  by its record, gets no session; a start by hand plays it on (the same file, "Under a job").
- `agents/runs/` is not in git. `uv run agents/players/backup.py save` copies the runs to `agents/saved_runs/` (the
  launcher does it after every session); then commit and push.
- A saved game is a folder in `agents/saved_runs/` with a `game.sav`, unless its type is still `NONE`. Nothing is
  written over it from a run that has no save file or a shorter one, began at another time, or has fewer badges,
  trainers or used tokens, nor when one of the two has a `status.json` that cannot be read. `save` prints
  `NOT saved` and why, saves the other runs and ends with 1. The launcher's own save prints `NOT backed up` in its
  output (`agents/results/batch.log` under `batch.sh`). A saved game without a `status.json` is not written over at
  all: nothing shows that a run is the same game. A copy saved by hand during a game's first session has no start time
  yet: a later save passes when the run's notes, reports and battles go on from the saved ones, or when the copy has
  none and no Badge or beaten trainer either.
- A game also keeps a save from after each Badge, in `badges/` of its folder (`agents/players/README.md`, "A save from
  after each Badge"). `backup.py save` stores them and writes over none, `restore` brings them back, `prune` leaves
  them. They add little to git: at eight a game, about 1 MB for 18 games and 7.5 MB for 126, and about
  half of that once git has packed them together (measured on 126 saves of different games). No script starts a game from one: that is the owner's
  decision after the next play round.
- A start that names a saved game whose folder in `agents/runs/` lacks `game.gba` or `game.sav` starts nothing,
  none of its other games either: one line, `nothing is started: ...`, with the `backup.py restore` command, and
  exit code 3. A new game under a used name takes a new `--tag`.
- `keep.sh`, which the play line starts, commits and pushes the backup and the reports every 15 minutes while the
  games run. It commits their paths only, and refuses `dev`, `master` and a checkout with no branch. A backup that
  did not reach GitHub is said in `backup-failed.log` in `agents/results/` (the time, the branch and what went
  wrong); the next round that works removes the file.
- One game a run folder. A start on a folder another job holds, or on which an emulator still runs, waits 10
  seconds and is refused; nothing in the folder is changed. After three refusals in a row, or 60 seconds, the name
  is given up: every later start of it, by any process, is refused at once while the folder is in use, and one line
  in `agents/runs/refused.jsonl` says which run, who held it, since when, and when it was given up. The count is
  kept beside the folder, so a job that is started again does not get three new tries; it ends when another job
  gets the folder, or ten minutes after the last refusal. Before that point a refusal is an error a script can
  catch; from it on, a script that starts an emulator itself ends with exit code 75. A simulator worker ends there;
  the simulator's other workers fight its share, and only when every worker is refused does the run end with its
  fights reported missing (it then still writes its summary from the rows there are). A player's server answers the
  player and goes on. A count that cannot be written is given up at the first refusal. The numbers are above
  `claim_folder()` in `agents/mcp/mcp_server.py`. Not limited: how often someone starts a process that asks once
  and ends.
- One launcher and one player session a game, in one checkout. The launcher holds a lock on
  `agents/runs/NAME.sessions/lock` while it plays the game. Another launcher skips that game with one line and
  starts no session of it. The report it writes after its other games lacks that game until the holder reports or
  someone runs `--report`; `agents/results/playthrough_runs.csv` keeps the row of every game it did not look at as it
  stood. A launcher that dies frees the lock.
  Its player session can play on: `NAME.sessions/player` says which process that is, and while it lives the next
  launcher skips the game too. When neither lives, the next launcher plays the game, and no file has to be
  removed. While another process has the run folder, a tool server or an emulator of an ended session among them, the
  next launcher skips the game and names that process; a start after it has ended plays it. The launcher needs
  Linux's `/proc`: without it no player starts.
- A bound for one game: `--game-ktokens N` (`GAME_KTOKENS=N` for `batch.sh`), 1 to 20000 thousand weighted tokens,
  counted as the report's `ktokens` counts them. A job must name one; a start by hand has one only when it is
  named. No further session starts once the game's sessions have used it, so a game can end over it by its last
  session (`--turns`, 40 unless named; no token count ends a session). A game that had begun is then `spent`, and
  its saves and notes stay (one that no session ever began stays `new`). A `spent` game goes on only when a person
  sets `state` in its `status.json` to `playing` and starts it with a bound above what the game has used, or by
  hand without one.
  What a game has used is kept in its `status.json` (`used_tokens`, in single tokens), which `backup.py` saves and
  restores, so a prune or a restore on another machine does not begin the bound again. A copy lies beside the
  sessions' logs (`NAME.sessions/used`), and the saved game's total counts too unless the run's own `status.json`
  holds one, so a `status.json` cut short or a game saved without `game.sav` keeps its total; the largest counts. The
  one case left: a run's own total that is lower than the saved one, which only another machine's saved game, or an
  edit by hand, brings about. A `status.json` that cannot be read is renamed to `status.json.cut-short` before the next
  session (the player's tools cannot read it); where no place holds a total, the game is not started, and the line
  says what to write where. On a lost and replaced machine no restored total holds the sessions since the last push,
  so there a game can end over its bound by more than its last session. A game last
  played before Dec 30, 2026 has no such number and counts from the logs the machine holds, which a prune may have
  dropped. The sessions of a player that picked another type and was started over count too. An interviewer's
  tokens do not. Both rules are tried with stand-ins only: no player has played under a bound or beside a second
  launcher (Dec 30).
- An end at a Badge: `--until N` ends a game at N Badges (`END_BADGE=N` for `batch.sh`, 1 to 8; any other value,
  an empty one too, ends it with exit code 2 before anything starts). An authorized job may name `END_BADGE`; one
  that names none plays to the Hall of Fame, and `fleet.sh check`, which plays no game, does not take it. A game
  that reaches the Badge is `done`, as after the Hall of Fame: the report and the round's collector count it as
  done, and its `badges` say how far it got. At its end the player of such a game is asked to review the part of
  the game it played, with its Badge count, not the whole game. A `done` game gets no further session, also when a
  later job with the same `TAG` names a higher Badge or none, so a job that names a Badge gets a `TAG` of its own.
  The owner's yes for a job names the Badge. No script reads it in the words of the yes, and none notices an
  `END_BADGE` added, changed or removed in the list after the yes. What stands in the way: the list is read from
  `dev` only, and the push gate asks a second party's word for a change of the list on its way there (guard
  `approvals`, "Which checks for which change"). Tried with stand-ins only: no player has run with `END_BADGE` (Dec
  31).
- `python3 agents/players/talk.py RUN` reads what a player did; `agents/players/lab.py` tries a tool on a copy of a
  run; `uv run agents/players/album.py [RUN…]` puts everything the runs saw on sheets in `agents/results/album/`
  (`--new`: only what no earlier sheet showed).
- Boss fights while a fleet plays: `python3 agents/players/bosses.py TAG` fetches every machine's branch
  (`claude/TAG-*`) and writes `bosses_TAG.md` in `agents/results/` (per boss: won first try, fights won, levels
  against the ace, what a loss cost in wild battles, levels and minutes; every loss with both teams; the players'
  scores), `bosses_TAG.csv` (every try) and `teams_TAG.md` (per type, the species the players' teams were made of).
  After each Badge and at the end a player files a review that starts with a score out of 10; the tool refuses a 7.
  At each Badge the note asks one question more, for the Story, Text or Maps team in turn; its answer is a review that
  names the team and needs no score.
  A round with several start lines is read as one: `bosses.py r4e,r4f,r4s` writes `bosses_r4.md`, and `python3
  agents/players/moves.py 'r4?'` writes `moves_r4.md` (the moves used, from the sessions in `agents/runs`).
- `agents/players/fleet.sh check TYPES="FIRE WATER"` runs one machine's story check and short boss simulation, and
  ends with a failure when either of them did. Typed by hand it starts that simulation outside the queue, and no
  script refuses the line; `CLAUDE.md`, rule 2, makes every simulation a job of the queue (as a job this is the
  kind `fleet-check`: "Jobs and locks").
- Several machines: `agents/players/fleet.sh` and `batch.sh` (`TAG`, `MODEL`, `STARTERS`, `LEVELS`, `TYPES`,
  `STOP_AT`, `GAME_KTOKENS`, `END_BADGE`; `TRAVEL=flyer`, `explorer` or `mixed`: a flyer's `go` flies first on far
  trips; an explorer's flies only where the way it would walk passes no trainer left to beat, and else walks past
  them and beats them (to a Pokémon Center either of them flies where that is shorter, as `heal` does); `mixed`
  gives half the games each, by type and starter).
  A cloud machine starts its games with one command, alone: `agents/players/fleet.sh play JOB=ID`.
  `.claude/settings.json` lets no command run without a question (the owner's yes of Dec 30, which ended a rule of
  Dec 28 for this line; `python3 agents/orchestrator/check_config.py` holds the file to it, and fails on some
  things the repository could carry beside it, such as a second settings file that git tracks or `hooks` in a role
  file's header; "Which checks for which change" lists them). For this it does not read a machine's own
  `settings.local.json` in `.claude/` (git ignores it), a user's own settings or a session's permission mode, and
  the script's first lines name what else it does not read. A session whose mode does not ask can still run the
  line, so the line's own check stays the gate, and a round still starts only on the owner's word. The line takes
  that one word and none of its settings from the environment: they are those of the job as the branch `dev` has it
  on GitHub in `agents/orchestrator/authorized_jobs.json` (this checkout's own copy of the list is not read). A job
  starts players only with the owner's dated yes and its words, until the end of its last day (UTC, a week after
  the yes at most), on the one branch it names, on the job's commit and ROM, with every required setting named and
  none of an unknown name or form. Required are, among others, until when sessions start (`STOP_AT`: a moment in
  seconds since 1970, or `0` written out for games that run to their end) and what one game may use
  (`GAME_KTOKENS`). `dev` must also record a spending approval that covers both kinds of job that start players, at
  that moment: by the entry of `spending.rounds` for the round the job names, or, for a job that names none, by
  `spending.covers`. Today neither part covers them. The branch ties a job to a name, not to a machine: a second
  clone on a branch of that name starts it too. Started again where its games are, a job resumes them by their
  names; a machine that was replaced must put its games back first (`backup.py restore`), or its launcher starts
  nothing and the line ends with 4. Where the checkout holds no saved game of a name, the job plays that game a
  second time. After a change of the sources or after its last day a job starts nothing, and the machine reports
  that instead. `python3 agents/orchestrator/job_auth.py list` says which jobs could start here and why not. An
  empty list starts nothing. By rule only the orchestrator writes it; whoever can push to `dev` can, which
  is what GitHub's branch rules are for (the owner's setting). `fleet.sh check` takes its settings as `NAME=value`
  words, the fourteen names its header lists only. What this does not hold, said in `job_auth.py` too: the play
  line runs whatever `fleet.sh` the checkout has, so a session that may change files without a question can change
  the script or the check; and `batch.sh` and `playthrough.py` still start players for whoever runs them by hand.
  Those are held by the session's permission mode and by who may start sessions, not by this check.
- How the play line ends: when `batch.sh` fails (as when a launcher with the job's tag runs already), the line
  ends with its failure and starts nothing beside it. It ends with 4 when the launcher is not running 65 seconds
  after the start, also when every one of its games had ended before or was not on the job's ROM. A launcher that
  dies after that does not make the line fail. Each tag's launcher has its process id in a file of its own in
  `agents/results/`, `batch-TAG.pid` (no tag: `batch-high.pid`).
- The queue gives a failed players job no second try (`retries: 0` of `targeted-play` and `fleet-share`; the
  owner's choice of Dec 30, 2026): `event failed` stops it, and so does `event slot-lost`, also before the job has
  started. The next `plan` prints `TICKET: ID failed 1 times (REASON) and is stopped: open a ticket for it.` and,
  on the same line, what running the work again takes: a new entry with a new id, its own result folder if it
  writes results, `repeat_on_purpose` and, where the job needs one, the owner's yes for it. The orchestrator looks
  before anything is started again. This holds the queue only: the play line reads the queue for the job's round
  alone, so typed again it can still start an authorized job. Nothing in the repository stops the player sessions
  that a launcher which died left running (the next launcher only leaves their games alone until they end):
  `playthrough.py` ties none of them to the launcher's life, and a job stops only the sessions that "Jobs and
  locks" names. Not checked: whether the `claude` program then ends by itself.
- One Haiku player takes about 6% of the PC's CPU: 13 at once is the cap. Two emulators and one test at a time is
  what 4 cores carry.

## Jobs and locks

What one machine may run at once, what the eighteen cloud slots are for, and how long a job may wait or take is in
`agents/config/resources.yaml`: 18 slots, two of them never taken by simulation, at most two for approved idle
simulator work (not allowed yet: no list of such work is approved, and the spending approval does not cover it),
four emulators a machine,
and for each kind of job its emulators, its groups of run folders, its minutes, its retries, the commands it may
run, the commit a slot may run it on and, with `reads: everything`, that the checkout must be the job's commit in
every tracked file. The scripts keep to all of those but `cores`, which is a note for whoever
plans. The file starts nothing.

| Command | What it does |
|---|---|
| `python3 agents/orchestrator/locks.py status` | what holds what on this machine, and emulators that no lock accounts for |
| `python3 agents/orchestrator/locks.py run --job ID --kind KIND -- COMMAND ...` | takes the kind's locks, runs the command, frees them |
| `python3 agents/orchestrator/locks.py busy` | one line if something plays this checkout's ROM (the build asks this) |

- Two jobs of one group of run folders never run at once in one checkout (the story check, the harness check and
  the double-KO check share `story-TYPE`; the simulator has `sim-N`). Emulators are counted for the whole machine,
  worktrees included: each job with the number its kind says, not with what its command really starts. An emulator
  outside a job's sessions that carries the job's mark is taken as one of that number if it started no earlier than
  the job's `run`, and while there is room in it; the rest are counted too. `build` and `unit-tests` share the group
  `unit-tests`, so one waits for the other.
- A job that cannot have its locks waits ten minutes (`locks.wait_minutes`, or `--wait`), then fails with the
  state `lock-timeout` and exit code 74; one line in `failures.jsonl` beside the locks says what held them. The wait is
  measured on a clock that only runs forward. A job asked for from inside a job that alone is in its way fails so at
  once. It is not tried again by itself. A `run` that cannot read or write the locks before its command is started (a damaged
  holders file, a full disk, a folder it may not write) says so in one line that begins `no locks:`, starts
  nothing and ends with 2.
- A job that lasts longer than its kind's minutes is stopped: state `timed-out`, code 76. Stopped are the job's
  programs in the command's own session, whatever process group they are in, and those in the sessions of the
  programs its kind names as `detached` that the job started and that still run; a program the command started in
  yet another session, which the settings do not name, is not seen (for a kind with `detached` programs, one case
  below is).
- A session is stopped only when it is shown to be the job's: `run` still holds its command's process, or a live
  program in the session carries the job's mark (`MONOTYPE_JOB` in its environment, the job's id, which what the
  command starts inherits). Then every program of the session is stopped, also one that was started without the
  mark. What is still alive afterwards is counted and said, and the locks stay held while a program of the
  command's session is, or, for a kind with `detached` programs, one of those programs or what has outlived the
  first program of its session (below). A kernel before 5.3 has no way to signal safely, so there nothing is
  signalled.
- A players job is not over when its command returns: the launcher returns at once and the games go on. The job
  keeps its locks, its slot and its limit until none of the kind's `detached` programs (the launcher, the players,
  the interviews, the keeper) that it started still runs. `run` knows its own by that mark; a players line someone
  started by hand, or an editor open on one of those files, is neither waited for nor stopped. A program of the
  job that is still a shell, `setsid` or `nohup` is on its way to be one of them: it is waited for at most ten
  seconds after the command returned or one of them was last seen, and stopped with them at the end. Beside the
  id, `run` gives its command the folder of its locks (`MONOTYPE_JOB_LOCKS`). Such a shell, `setsid` or `nohup`
  counts only when its environment names this lock folder (that variable, or `MONOTYPE_LOCKS` as an older `run`
  passed it on); one that names no folder counts when the script uses the default one. No checkout is looked at
  for these three: with one folder, a mark set by hand counts as this job's, and is waited for and stopped with
  its session.
- What a `detached` program started in its session is in no list once that program has ended. So, for a kind with
  `detached` programs, a session whose first program has ended holds the job's locks while a live program in it
  has the job's id and names this lock folder. It is named, and it is not stopped for that alone: the locks are
  held until it ends, also past the job's limit.
- `run` asked to stop (SIGTERM, SIGHUP, Ctrl-C) stops its command and frees its locks. `run` killed outright
  leaves the command running and the lock held; once the job's limit is past, the next job that asks for locks
  stops what is left and says so. What it may not stop, or could not, it names (`could not stop all that was left
  of the job ...`), and the lock stays held while a program of the command's session is alive, or, for a kind with
  `detached` programs, one of those programs or what outlived the first program of its session with the job's
  mark. Past the limit, where no program of the command's session and none of the `detached` programs is left, and
  only what outlived the first program of a session still holds, the next job stops none of it, a shell there
  neither: it says `could not stop all that was left of the job ...`, and the lock stays held until those programs
  end. A lock whose holder is gone altogether is taken over, and the taker says so.
- The holder's record names the machine's boot and when its processes started, so after a restart, or when a
  process number was given out again, another program does not count as the holder. One case is left: a session
  that was given the command's number and whose own first program has already ended (as after a daemon's double
  fork) cannot be told from what the command left, so it holds the locks; without the job's mark it is not
  stopped. Where the boot or a start cannot be read, or an older version of the script wrote the record, the
  number alone says who holds; what is stopped still needs the proof above.
- When the locks cannot be freed (a full disk, a damaged holders file), `run` says so and returns the same exit
  code as otherwise. When they cannot be written right after the command started, `run` stops the command, says so
  and ends with 2, or with the command's own code if it had already ended and its kind has no `detached` programs.
  What it says then names what is still alive. Programs of the command's session that could not be stopped then
  are written down without a limit and hold the locks until they end; where that cannot be written either, `run`
  says so.
- The locks are in `~/.cache/monotype-locks` (or where `MONOTYPE_LOCKS` says), outside every checkout. A holders
  file that cannot be read stops every job until it is put right; a deleted one reads as "nothing is held".
- The queue: `python3 agents/orchestrator/scheduler.py status`, `… add PLAN.json`, `… plan --dry-run`, `… plan`,
  `… event started|heartbeat|done|failed|slot-lost|withdrawn --job ID` (`done` and `failed` also take
  `--record FILE`; `withdrawn` needs `--reason TEXT`), `… replay FILE`. It decides and records; it starts
  nothing and does not run by itself: `plan` prints orders (START on a slot, RUN HERE, HELD with the reason, WAITS,
  LOOK, STOP, TICKET, INVALID), and the orchestrator's session carries them out. No session of the orchestrator
  awake: no plan, and nothing noticed. What it keeps to, checked when a job is added and again at every plan and
  every start, so that an entry changed by hand is judged like a new one (what it cannot see: a hand that sets a
  running job to done or withdrawn):
  - the order is the settings' `priorities`; simulation never takes the two test slots of the pool; on this
    machine one queued job runs at a time, in that order, so here a test waits for a simulation that already runs;
  - a job that does not run here, has model sessions, or is of the simulator is held without the owner's dated yes,
    and one that does not run here or has model sessions also unless the recorded spending approval covers it. The
    approval has three parts. `spending.covers` names kinds of job, a number of pool slots at once and a last moment,
    or the words `no end day`. Today it names `script-check`, `build`, `unit-tests`, `smoke`, `play-checks`,
    `story-check` and `gate-part` (one part of a check, through `pre_push.py`), on ten slots with no end day. The
    kinds are the script-only checks that the approval covered before it lost its end day (the owner's O16, and O66
    for any check of the push gate in parts); the split of long runs across up to five machines with no end day is
    in the owner's words of Dec 30, 20:14 UTC (O83). `agents/results/audit-dec30/ledger.md`, section 4, holds each. The
    number was five until Jan 1, 2027, when the owner allowed more machines (`spending.owner_words`).
    `no end day` may stand only beside a script-only check that is no simulator's kind (even one without emulators)
    and no idle work, starts no players, leaves no `detached` programs and has a command: beside any other kind it
    is a fault of the settings. Those seven pass, and so would `fleet-check` and `picture-sheets`, which `covers`
    does not name. `spending.builders` is the owner's standing yes of Jan 1, 2027 for builders' machines: the kind
    `ticket-build` alone, ten slots, no end day, with the owner's words ("Which checks for which change", "Builders on
    machines of their own"). Its slots and those of `covers` are one pool: a job of either is held while the two
    together hold ten (the smaller of the two numbers, should they differ). That kind has model sessions and still
    asks no yes of its own for each job, the one exception; its entry carries the day and the words of the standing
    yes. It runs on a slot alone, has no command, and an entry of `rounds` may not name it. Without `builders` such a
    job is held, and a `builders` that is not whole is a fault of the settings. `spending.rounds` is a list with one entry for each paid round the owner said yes to: `round`,
    `kinds` that `covers` does not name, `machines` (1 to `pool.slots`), `until` (always a moment), `approved_on`
    and `owner_words`. None is recorded today. For a job that needs the approval, a kind in `covers` falls under
    `covers`, whatever the job's round; any other kind falls under the entry that names the job's round and that
    kind, and without one the job is held. So is a job for a pool slot when its part's slots are all in use, and
    one planned or started after its part's last moment; the line names the limit. `covers` and each round count
    the slots of their own jobs: a round's do not count for the checks or for another round, nor theirs for it. A
    slot whose job falls under no part, or whose entry in the queue is not whole, counts for every part.
    `pool.slots` holds for everything together. A fault in `spending.rounds` (an entry that is not whole, two
    entries for one round, a kind that `covers` names too) is a fault of the settings: the queue then refuses
    everything, free work included. A yes dated after today in an entry is no such fault: it holds every job that
    costs tokens, those of `covers` too, and free work goes on. An entry does not replace a job's own dated yes,
    and it lifts neither `pool.players_run_measured` nor `pool.idle_simulator_allowed`. An approval without
    `covers` covers nothing, and a job that already runs is not stopped. The slots are counted within one queue
    file: what a second queue file holds is not seen. Scripts from before this form (TLS-216) read `no end day` as
    a faulty approval and refuse the whole queue. So the rule for the landing that brings the form, which no script
    asks for, is: scripts and settings go to `dev` in one push. It matters for a checkout that still has the older
    scripts: a pool machine with such a checkout then runs no job until it has the new ones (`run_job.py --slot`
    takes the approval from `dev`). A yes in the queue is the orchestrator's record of the owner's words; the
    script cannot know who said them;
  - some kinds need the owner's yes written into each job and tied to it: a simulator's (`sim-share`, `idle-sim`),
    one that starts players and one with model sessions, but for a builder's machine (`ticket-build`, above). Every
    other kind is a script-only check, whose yes need not name the job (`fleet-check` is one, though it also runs a short simulation). `add` writes into a job's
    `owner_yes` a `digest` of the job the yes was given for: its kind, where, command, commit, ROM, round,
    `builds_on` and the yes's `until`. A job that no longer matches its digest is held, and so is a job of those
    first kinds whose yes has none: it is withdrawn and, with the owner's new yes, added again as a new entry (a
    new id, its own result folder if it writes results, `repeat_on_purpose`; below). `sim_jobs.py --again`
    ("Balance") does not write that entry for a simulator share that waits with a yes whose last day is not over, or
    for one that is withdrawn.
    A script-only check's yes without a digest is taken as it is. `add` refuses a yes that already holds another
    digest. A hand that writes a new digest, or takes a script-only check's away, is not stopped;
  - a yes names its last day, `until`. A job of those kinds must have it, a script-only check may. It is a day
    from the yes's own date to seven days after it, and `add` refuses any other. From the first moment after that
    day (UTC) the job is held; one that already runs is not stopped. So a standing yes of the owner ("Balance") is
    renewed at least that often; it is written into each job like any other, and the queue cannot tell it from a
    yes for that one job;
  - a kind that needs its own yes has `retries: 0` (so has `ticket-build`), and the script refuses settings that give
    it one: such a failed job waits for the owner (a simulator share's new entry: "Balance"). A script-only check
    keeps the retries its kind has, on a pool slot too;
  - a job that starts players gets no pool slot while `pool.players_run_measured` in `resources.yaml` is not
    `true`. It is `false`: no players' run on a pool machine has been measured;
  - a job for a slot whose kind does not say `commit: any` is held unless `dev` holds its commit. For the queue,
    `dev` is `refs/remotes/origin/dev` of the checkout that runs it: GitHub's `dev` as that checkout last fetched
    or pushed it, not the local branch. The queue runs no fetch (in a partial clone git itself fetches a missing
    commit when asked about it). Without that ref, without the commit, where a shallow clone does not show that
    `dev` holds it, or where git cannot be asked, the job is held too, and the line says which. `add` takes such a
    job, held. A job for this machine is not asked, and `replay` asks about no commit. The queue asks first, and
    `run_job.py --slot` asks again on the machine. A job for a slot is also held, whatever its kind says of
    commits, when this repository has its commit's id as an annotated tag or another object, not as a commit;
    `run_job.py` refuses such an id on any machine. What is left open: the queue reads a kind's `commit` from its
    own checkout's settings, the machine from `dev`; a replace ref (`git replace`) of its own checkout can make a
    commit count, which the machine refuses, as `run_job.py` ignores replace refs; and `sim_jobs.py`'s count of
    the jobs the queue would hold leaves this hold out. A job given its slot by a hand in the queue file gets no
    order and no recorded start, but a machine whose commit has a `run_job.py` older than the machine's own check
    of the commit (TLS-137) would still run it;
  - the same work is not queued twice (the same key, or the same kind, command, commit, ROM and earlier files it
    builds on, by their sha1s as stored or unpacked, so the same rows packed and plain are one work; a packed file
    that the repository cannot show at the job's commit counts as stored only) unless the job says it is a repeat
    on purpose; a retired profile is refused, and a `retired_profiles` that is not a list of names is a fault of
    the settings, with which the queue is not read.
    The key is the planner's name for the work, and the queue does not compute it (`sim_jobs.py` makes a
    simulator job's from the planner's line, without `-j` and the result files, with the commit, the ROM and the
    sha1 of each earlier file);
  - a command must start, word for word, as one of its kind's, and every word after that must fit that command's
    pattern: what the pattern does not name is refused, and no more emulators (`-j`) than its kind is counted
    with. A simulator job names its two result files, in its own folder of its round
    (`agents/results/rounds/ROUND/jobs/ID/`) and nowhere else ("Balance" has the script that writes such jobs);
    what it reads (levels, shapes, an earlier run's options) is a CSV or JSON file under `agents/results` or
    `agents/sim`. A players job's `JOB=` is its entry's own id (a second entry for the same games needs an
    authorized job of that name), and the players' kinds count four emulators, the most `J` can ask for, so
    no job with an emulator starts beside one, and a players' job starts only when no emulator is in use
    (`job_auth.py` refuses a `J` above either kind's count);
  - a simulator job may name earlier result files to build on, `builds_on`: a list of pairs, each a file and its
    sha1 (of the file as stored, packed or not). They are `.csv` or `.csv.gz` files under its own round's folder,
    not in the job's own, each named once, and such a job has a round and a `--out`; `add` refuses a file that the
    job's commit does not hold, or that holds another sha1 there;
  - a pool job's slot is free again in one of two ways. The orchestrator says its session has been ended
    (`--session-ended`), however the job ended. Or, for `done` and `failed`, it gives the job's own record as
    `run_job.py` wrote it, taken from the branch the machine pushed (`--record FILE`): the session is kept and
    can serve the slot's next job, and the job's history says so. The record counts only when it names this
    job, this try, the entry's slot, commit, ROM and command, and an end, and says the job ended as the event
    does (`done`: state done with exit code 0; `failed`: failed, lock-timeout or timed-out). For a job of this
    machine the record's slot is `here`. Its times are not compared, and the script reads the file it is given:
    that it is the one the machine pushed is the orchestrator's doing. `slot-lost` needs `--session-ended`, and
    so does any event without a record. No session has been kept for a second job on a real machine yet (Dec 30).
    Before it ends or archives a machine's session, the orchestrator adds the session's row to the round's
    `caretakers.json` ("A round's evidence"; for a check machine it reads the usage then and writes the row only
    once the round's folder is in place: "Which checks for which change"); the queue does not check that;
  - a job that is not wanted any more is withdrawn: `event withdrawn --job ID --reason TEXT` takes one that waits,
    is assigned or is stopped, or whose entry is not whole. It refuses one that is running, done or already
    withdrawn, an id that two entries have, a reason with a line break, `--slot`, and an entry whose history is not
    a list (that one is put right by hand). An assigned pool job needs `--session-ended`, as for `slot-lost`, and
    so does any other entry that may hold a slot. So does every entry that is not whole and is neither `waiting`
    nor `stopped`: unless its `where` is `pool`, it may be a job running on this machine. For such a job the word
    says that the orchestrator has seen that it no longer runs; the machine's locks still count its programs until
    they end. The entry stays in the file as `withdrawn`, with its reason, id and tries. It is never planned again,
    takes no later event, and `status` lists it apart. Its id stays taken, and the same work is queued again only
    by a job that says `repeat_on_purpose`. A history that is not a list also stops `started`, `done`, `failed`
    and `slot-lost`, and `plan` prints HELD for such an entry that waits. The reason of `failed` and `slot-lost`
    is one line too;
  - an entry that is not whole, an id two entries have and a slot two entries hold are reported as INVALID
    and never planned, and while such an entry says it is assigned or running (or its state cannot be read)
    nothing else is given a slot and nothing starts on this machine; a pool job that had its slot before is
    still recorded. A job that is not wanted is taken out of the plan with `event withdrawn`. To keep the job,
    and where that command refuses or the entry has no id to name, the way out is a hand in the queue file: put
    the entry right, set its state, or take it out.

  `python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json` plays a made-up day
  with a made-up clock: a slot lost, so that its simulator job stops at that first failure and a ticket is asked
  for, and a run that takes too long.
- A job runs on a machine through `python3 agents/orchestrator/run_job.py ID --here` (the orchestrator's machine,
  this checkout's queue) or `… ID --slot N` (a pool machine, the queue as `dev` has it): it refuses a job that is
  not the queue's, is not whole, is held, is of another commit or another ROM, and, with `--slot`, one whose commit
  `dev` does not hold, unless its kind says `commit: any`. The kinds that check a commit on its way to `dev`, such
  as `gate-part` and `story-check`, say `any`; the kinds for the work of a round, such as players and the
  simulator, say `on dev`, and a kind without the setting, or with another word, is read as `on dev`. The queue
  asks by the same rule before a job gets a slot (above). Then `run_job.py` takes the locks, runs the tool
  unchanged and writes the job's record. With `--slot` the sections `spending`, `pool`, `job_kinds` and
  `retired_profiles` of `agents/config/resources.yaml` come from `dev` as well, read like the queue from the one
  commit that one fetch brought (a `dev` without `retired_profiles` retires nothing, and one where it is
  anything but a list of names runs nothing); `priorities` and the machine's own sections are the checkout's.
  The locks and the time limit are read from the checkout, so a job whose kind has other `minutes`, `emulators`,
  `groups`, `retries` or `detached` there than on `dev` is refused, with the setting and both values. No job
  runs with `--slot` where the checkout's `scheduler.py` refuses `dev`'s settings: a change of settings that new
  scripts require is on `dev` before a pool machine runs those scripts, or that landing's checks run on the
  orchestrator's machine. With
  `--here` all of it is this checkout's, nothing is compared, and `dev` is not asked about the commit. A second run
  of a job that already runs on the machine is refused and writes nothing. A pool machine's brief is
  `agents/orchestrator/WORKER.md`. The brief of a check machine that is kept for several parts of a check is
  `agents/orchestrator/CHECKER.md`; the order of events is in "Which checks for which change". A builder's machine
  (`agents/orchestrator/BUILDER.md`) runs no `run_job.py`: its job has no command. The orchestrator
  learns that a pool job has ended, or stopped early, from the branch the machine pushed, which holds the job's
  record, and from the machine's session: its state and what it last said (by `WORKER.md`, the branch's name among
  it). No message comes: `WORKER.md` has the machine send none. Where no record was pushed (the build failed, the
  line answered `does not run`, the record could not be written), only the session tells how the job ended: the
  branch of a job that ran 15 minutes or more may hold its `still-running.json` (`WORKER.md`, step 4), which does
  not say that. The only jobs whose records pool machines have pushed are of Dec 30: nine of the kind `gate-part`,
  by `CHECKER.md` (`agents/results/rounds/landing-dec30-2/jobs/` and
  `agents/results/rounds/landing-dec30-4/jobs/`), and one of the kind `sim-share`, on one machine, by `WORKER.md`
  (`agents/results/rounds/audit-dec30-sim-pool/jobs/`). No players job has run on a pool machine
  (`pool.players_run_measured` in `agents/config/resources.yaml` is false): a full game lasts longer than the two
  hours a cloud session's background command may last, and how a machine keeps `run_job.py` alive that long is not
  settled. That is the validation round's first step.
  - Starts with `--slot` in one repository, worktrees included, take turns to fetch, and a fetch that ends with
    an error is tried once more. `run_job.py` also refuses an id that two entries of the queue have, and a file
    that it compares and that is marked assume-unchanged or skip-worktree. A job whose record cannot be kept does
    not start (exit 3): the record's place is a link, git tracks a file under the name `record-tryN.json.part`, or
    no file of that name can be made and written beside the record's place. A record that still cannot be written
    at the end gives one line that says whether the command ran (it did not where the locks were not had in time,
    or it could not be started) and which file could not be written (exit 1); with `--here` the queue then still
    has the job as running. Not held: a checkout whose remote, refs, index, ignore rules or git settings were
    changed on purpose in another way, and a job whose commit has an older `run_job.py`.
  - The record of a try that ended as done also holds `results`: path, size and sha1 of each file the command
    names after `--out` and `--summary`, and of the settings file that `sim.py` writes beside its `--out`. Only a
    plain file of the job's own folder is read; one that is not there or cannot be read is not listed. A command
    that names no such file gives no `results`.
  - For a job with `builds_on`, `run_job.py` writes the rows of the named files under the `--out` name before the
    start, unpacked, the header once and the files in the order named, and beside them the first file's settings
    file; the job's record names the files. Each named file needs beside it the settings file the simulator
    writes: the same name, ending `.json` (a packed result's is named as the plain one's). It refuses the job,
    before it writes anything, when a result file or its settings file is missing, is or is reached through a link,
    or is not as the job's commit has it (or is marked assume-unchanged or skip-worktree); when a result file has
    another sha1, cannot be unpacked, has no header line or has other columns than the first; when a settings file
    cannot be read, or a run in it has another ROM than the job's or differs from the first file's first run in
    what `sim.py` compares; when the `--out` or its settings file is a link or is reached through one; or when one
    of those two is there and does not begin with those rows or runs, or the settings file holds a later run with
    other settings. What an earlier try left that passes this is kept. `sim.py` does not fight again a fight that
    has a result in the `--out` (`won`, `lost`, `drew` or `impossible`); any other, such as a `timeout`, is fought
    again. A top-up runs in the controlled mode only, the planner's: `run_job.py` also refuses it, before it writes
    anything, unless the last `--mode` of its command is `--mode controlled`, in these two words, and the command
    names no `--config`, whose saved runs bring their own mode. A command that names no mode is in the played mode
    and is refused. As the last word for the mode, or anywhere for `--config`, another spelling that `sim.py` may
    take (an abbreviation, `--mode=...`) refuses the job too. In the controlled mode `sim.py` stops a job whose own
    settings differ from the copied settings file's before it fights (`agents/sim/README.md`, "Settings and
    repeating"): the job has then started and ends as `failed`. Of the job's own settings `run_job.py` checks only
    the ROM, in `earlier_rows()`, and the mode and `--config`, in `put_earlier()`, as said above; the others are
    `sim.py`'s to compare. A row that two named files both hold is written twice. The scripts of
    `agents/sim/calibration/` count such a fight once (`agents/sim/README.md`); `bands.py`, `fit.py`, `floor.py`,
    `gym_level.py` and `rival_shift.py`, in `agents/sim/`, count both rows of a played fight that they take, and no
    controlled row.
  - "Of another commit" means that the folders and files of `run_job.py`'s list `SOURCES` differ from the job's
    commit or hold something changed or new (not a file git ignores), or that a stored result which the command
    names is not the commit's. For a kind that says `reads: everything` (`script-check`) every tracked file must
    be the commit's, and nothing in the whole checkout may be changed or new; any other word for `reads` runs
    nothing. Not counted: the queue's file, the list of authorized jobs, and committed files under
    `agents/results/rounds/ROUND/jobs/` or `agents/runs/jobs/` that the job's commit does not have, whatever they
    hold (the records of earlier jobs are such files). Before it compares the whole checkout, `run_job.py` takes
    away this try's own `record-tryN.json.part`, which a run that was cut off may leave: only that file, and only
    when it is a plain file that git shows as new. One that an earlier try or another job left in a round's folder
    still refuses, a cut-off try's own too once the queue has counted that try. git ignores `agents/runs/`, so
    one there is not seen.
  - What is left open with `reads: everything`: not seen are a new file that git ignores (through a `.gitignore`,
    the checkout's `.git/info/exclude` or the account's own excludes file, `core.excludesFile`), a new empty folder,
    and a changed file mode where `core.fileMode` is false (an edit marked assume-unchanged or skip-worktree does
    refuse the job). A slot's branch is refused when a file that the job's commit has, a result
    table for one, is changed or deleted there (the queue and the list of authorized jobs apart), or when it holds
    outside those two folders an earlier job's committed output that the commit lacks (a check's record, a saved
    run, a result table); such a job needs a slot whose branch has neither. On a slot the rule holds only once
    `reads: everything` is on `dev`, and for a job whose commit has a `run_job.py` that reads it.
- `python3 agents/orchestrator/scheduler.py authorize ID --branch B --date D --words "..." --expires E [--round
  ROUND] NAME=value ...` writes a play job for `fleet.sh play JOB=ID` ("Players") into
  `agents/orchestrator/authorized_jobs.json`, of this checkout's commit and ROM, checked as the play line will check
  it. Beside the owner's words it writes a `digest` of the job: the sha256 of its id, settings, games, commit, ROM,
  branch, last day, round, and the day and words of the yes. A change of any of these asks for a new yes and a new
  `authorize` (old entry taken out first): the play line and `job_auth.py list` (of what `dev` has) say `its
  settings no longer fit the owner's yes`, or `has no digest`. The digest is no signature: it catches a change that
  did not go through `authorize`, but whoever writes a new digest, or authorizes again with the old words, passes
  it, and what a second party reads is still the push gate's `approvals` word on the list. It refuses unless the
  recorded spending approval (this checkout's) covers, at that moment, both kinds of job that start players
  (`targeted-play`, `fleet-share`), and so does the play line itself, which reads that approval from `dev` on
  GitHub. With `--round` the job names a paid round, and only the entry of `spending.rounds` for that round covers
  it; without it only `spending.covers` does, which cannot name those kinds beside `no end day`. Neither of them
  counts machines. A queue's job and the authorized job it starts must name the same round: the queue refuses one
  that differs from this checkout's list, the play line one that differs from `dev`'s queue. Where no paid
  round is recorded, no players job can be written or started: `covers` names neither kind. The tool cannot know the
  owner said the words: the orchestrator answers for that.
- The tools themselves take no lock when run by hand; their emulators are still seen and counted, and a job
  started through `run` waits for them. Nothing here stops a person or an agent from starting a tool beside a job.

**What stays closed without the owner's yes.** This is the standing list, kept here by the owner's choice of Dec 30,
2026. Each of these is closed until the owner's explicit, dated yes for it is there and has been checked. The
recorded spending approval opens nothing here beyond what `spending.covers` and the entries of `spending.rounds`
name, and it does not replace the yes that a job needs of its own (above). The list is the owner's brief of Dec 30
in plain words; the owner's own words are kept in `agents/results/audit-dec30/ledger.md`, "What stays closed
without the owner's approval (the brief of Dec 30, word for word)".

- Running `agents/players/fleet.sh play`.
- Starting a cloud job, a player job or a simulator job (for a simulator job on the orchestrator's own machine,
  the standing yes in "Balance" is that yes while it lasts; for a builder's machine, the owner's standing yes of
  Jan 1, 2027, with no end day, raised that day from five to ten: ten builders at once at most, each on a cloud
  machine of its own, counted in one pool of ten with the check machines; `agents/teams/README.md`, "A round", step 5).
- A paid trial run (the brief's "Phase 7 paid validation"): the seat probe, one real pool machine with a test job,
  one simulator job, and players only after those three passed, each on a yes of its own. A trial is a paid run
  like any other.
- Changing `.claude/settings.json`.
- Changing what decides which jobs `fleet.sh play` may start players for: today the line's own check and the list
  `agents/orchestrator/authorized_jobs.json` ("Players").
- Changing the game, the ROM, the simulator's hashed files, the calibration data, saved games or stored results.
  The audit of Dec 30 and 31 froze these for its own time. Of these it changed one file, an old brief in the
  calibration folder (`agents/sim/calibration/MACHINE.md`, on the owner's yes for that one file), and it added to
  `agents/results/rounds.md`, a stored table that may only grow; that freeze ended with its last landing. What
  holds at all times: for the game, `CLAUDE.md`, "Who decides" (balance, story, wild lists, new maps, new art and
  a redesigned screen need the owner's yes; a bug fix does not); for stored files, `tests/evidence_check.py`.
- Turning GitHub's checks on, or changing the branch protection.
- Authorizing a new round of players.
- Deciding a point of the game's design that is the owner's (`CLAUDE.md`, "Who decides").

An approval is never read from an earlier recommendation, an empty or permissive configuration, a ticket marked
ready, a dry run that passed, an agent's suggestion, an earlier conversation or an allowance that is there to use.

## A round's evidence

One folder per round: `agents/results/rounds/ROUND/`. Its `round.json` (written by the orchestrator) says what was
planned: which games by tag, which jobs, which machines (`machines`: the branches the round's players ran on),
and what is recorded about the round as a whole. `python3 agents/orchestrator/aggregate.py ROUND` reads the games
where they lie (`agents/saved_runs/`, with their rows of `agents/results/playthrough_runs.csv`) and the jobs'
records (`jobs/ID/record-tryN.json`, as `run_job.py` writes them), and writes `manifest.json`: every game and job,
each planned one that is missing as missing, and every fact that no file records as the word `unknown`. A game is
done only when its status says `done` and its four files are there and not empty; a job only when its newest
record says `done` with exit code 0; anything else (still playing, parked, stuck, spent, cut short) is listed as
failed with its state. It moves and changes none of the files it reads, but it writes `manifest.json` over the one
that is there: look at a stored round with `--check`. The stored manifest of `audit-dec30-sim` does not hold the
gap line that a run now prints for its result files.
A commit or a ROM's hash is 40 hex digits, the letters small as git writes them: anything else but `unknown`, in a
game, a job's newest record or `round.json`, is a fault and is never compared. A round with a planned game or job
missing is never `comparable: yes`. A run of the round that `playthrough_runs.csv` names more than once is a fault
that names the lines, and none of its rows is taken. `… ROUND --check` writes nothing and passes only for a round
that plans something, is complete, and is shown to share one commit and one ROM (the round's own, where
`round.json` records them); for any other it ends with exit code 1 and says which of the three is missing.
`… ROUND --from-branch REF` (once for each machine's branch, all in one command) first copies the round's job
records out of those branches, never over a record that is here already, and then the result files a record's
command names after `--out` and `--summary` (a simulator job's two CSV files), and for a command that runs
`sim.py` the settings file it writes beside its `--out` (the same name, ending in `.json`), under the same rules.
A result file is taken only when it is a plain file of the job's own folder, the job's newest record says `done`
with exit code 0, and the branch holds that record; a file that is here already is never overwritten: one with
other bytes is reported and kept, and whoever collects decides what to do with it. Such a file is also a fault
in the manifest that this run writes, where the branch has a record under the name of the newest one here: the
files that either of the two records names are looked at (a branch's record with the same content counts only
when it says `done`). A later run without `--from-branch` finds only what the record here shows. A branch that
is named twice is read once while both names are at one commit. The manifest lists for every job its `results`
(path, size, sha1) and `missing_results`; a job with a result file that is missing, empty, cannot be read, is
not a file of the job's own folder or is not the file its record names is listed as failed. Where the newest
record holds `results`, a file here with other bytes than it names, or that it does not name, or a file it names
that is not here, is also a fault of the round, with and without `--from-branch`. A link where a result file that
the newest record here names belongs, or on the way to it, is a fault with `results` and without; one at a file
that only a branch's record names (`--from-branch`, the record here changed by hand) is neither a fault nor a line.
Where the newest record has no `results`, a gap names the files as not shown to be the machine's; it changes
neither `complete`, `comparable` nor the exit code of `--check`.

**A round's tokens.** `--from-branch` also keeps each branch's token rows in the round's folder, in
`tokens/NAME.json`: the rows of its `agents/results/playthrough_runs.csv` for the round's tags, and every row of
its interviewer's table, `interview_cost.csv`. NAME is the branch's name without `origin/`: a `/` becomes `__`,
and any other character that is not a letter A to Z, a digit, `.`, `_` or `-` becomes `_`. A branch is one
machine however REF writes it (`X`, `origin/X`, `remotes/origin/X`, `refs/...`). A REF that names no branch (a
commit's id, `X^{commit}`, a tag) gives the records and result files and no token rows. A REF whose token file
would have a longer name than the file system allows is refused before anything is copied. Two branches can have
one file name (`a/b` and `a__b`, or `x+y` and `x_y`): the second is reported and its rows are not kept. A token
file that is here already is never overwritten: one with other rows is reported and kept, and newer rows are taken
only when it is gone. Delete it for that only before it is committed. Once `dev` holds it, it is a stored result
under `agents/results/`: the evidence check (`tests/evidence_check.py`) holds it to its bytes and reports one that
is gone. It stays, and newer rows of that branch are not taken into it.

The manifest's `tokens` totals the files in weighted tokens, for each machine and model family. A game's family
is that of the model its `status.json` records; an interviewer's row names no model, so its family is `unknown`.

- A game no machine has a row for is counted from this checkout's table, under the machine `unknown`; with no row
  there either, it is in no total. An interviewer's row that is only here is not counted.
- A game that several machines hold is counted once, under them together; an interviewer's row that several hold
  is counted under them together, as often as the one that holds it most often holds it. A game whose
  `ktokens` differ between machines, or that one machine names twice, is counted nowhere.
- An interviewer's row names no round. One from before the round's first recorded start is left out, and so is
  one from more than 10 minutes after the last recorded end of its machine's games (of all the round's games, for
  a machine with no players' row). Where one of those games records no end, the row is counted and a gap says so.
  Where no game of the round is stored, an interviewer's row whose machines have no players' row of the round is
  left out, and a gap says so.
- A row that is not whole (no newline after it, or not the header's number of fields), or that holds no whole
  number of tokens, is in no total.

Gaps name each machine without players' or without interviewers' rows and say what is left out. None of these gaps
changes `complete`, `comparable` or the exit code of `--check`. A round whose `round.json` lists no `machines`,
that has no token file and no `caretakers.json`, and whose games record no fact of their own (round 4) has no
`tokens`.

Limits: `interview.py` writes the machine's local time and a game records UTC, so on a machine that is not set to
UTC both time bounds are off by the difference. A table cut just after a newline reads as whole: a game lost that
way still shows in a gap, an interviewer's row lost that way does not. An interviewer's row that one branch holds
twice is counted twice.

**The caretakers' tokens.** A caretaker is the session that looks after one cloud machine. When the orchestrator
ends or archives that session, it reads the session's usage and adds a row to the round's `caretakers.json`. For a
check machine the row is written only once the round's folder is in place ("Which checks for which change"). The
rows are added by hand: no script writes the file, and `--from-branch` takes none. The file is a list, one row a
session:

- `machine`: a branch that `round.json` names or that sent a token row of the round, a pool slot (a number from
  1 to 999, also written `slot-3`, `slot 3` or `slot3`), or the pool's branch for a slot (`claude/pool-slot-3`,
  `claude/check-slot-3`); `refs/`, `heads/` or `remotes/`, and `origin/`, in front, as in a ref's name, are
  taken off. A row with any other word is in no total, so both sums below are `unknown`; a gap names the row by
  its number, and the word is not copied into the manifest. A slot stands for the one branch of the round that ends
  in `-slot-3`; where two of its branches end so, it stands for neither: the row is counted under a machine named
  as the row writes it, with a gap, and each branch still lacks a row (write the full branches). Where `round.json`
  itself says `slot-3`, write that: a full branch would count as a second machine. Nothing but the branch or the
  slot goes here (the manifest names the machine), and no key holds a session's id, title or name. An id in
  `family`, `dollars`, `day` or a further key does not get the row refused, and the file is stored and public.
- `family`: `haiku`, `sonnet`, `opus` or `fable`.
- `input_tokens`, `cache_creation_input_tokens`, `cache_read_input_tokens`, `output_tokens`: whole tokens, not
  thousands.
- `dollars` and `day`: the session's own estimate, not a bill, and the day it was read. `aggregate.py` reads
  neither.

The rows are weighed as the manifest's `unit` says. `caretakers` is their sum by model family, and
`total_with_caretakers` that sum with `total_without_caretakers`, only where all of this holds:

- the file is a list with at least one row, and every row is whole: it names a machine and holds the four counts
  as whole numbers, not all 0;
- every machine that the round's files name has a row: those of `round.json`, those that sent token rows, and the
  slot of each try of a job (a try with the slot `here` ran on the orchestrator's machine and needs none);
- no machine is left that cannot be named: a job with no record or a try with no slot, games in a round with no
  `machines`, a token file that cannot be read.

Otherwise both are `unknown`, and a gap says why. `total_with_caretakers` is also `unknown` where the round plans
games and no player's or interviewer's token is counted. Where only some of their rows are missing, it can still
be a number, and the gaps name what it lacks. A row for a slot or a pool branch that the round's files do not
name is counted, with a gap. A row that repeats another's machine, family and counts is counted once, with a gap.
Another word for `family` counts under `unknown`, with a gap. None of these gaps changes `complete`,
`comparable` or the exit code of `--check`. A round without the file has `caretakers` `unknown`, a gap that says
no file records them, and no `total_with_caretakers`.

For a simulator job the manifest also lists under `sim` each run's configuration hash, ROM and setting from the
settings file, or holds the word `unknown` there when the file is not there, cannot be read or does not say all
three of every run. A setting is what the command line asked for (mode, seed, skill, healed, levers and the like),
not what it was fought with (ROM, save, shapes, emulator, scripts). A settings file that names another ROM than
the job's newest record is a gap that names the job and both ROMs, and the round is then not shown comparable.
A settings file that is a link, or that the newest record's `results` shows to be swapped or gone, is a fault and
is not read, and the round is then not shown comparable either.
Among the jobs whose newest try is done, those of one setting that differ in configuration or ROM are a gap, and
so are those whose `sim` is `unknown`; these two gaps change neither `comparable` nor the exit code of `--check`.
Jobs of different settings differ on purpose.

Round 4 (`r4`) is described there after the fact: 126 of 126 games with their files, 959 interview answers, 2,186
pictures; no game recorded its commit, ROM, model, effort, temper, machine, start or end, so each is `unknown` and
the round is not shown comparable. Round 5's games are in no branch and have no folder. The manifest reads those
facts from a game's `status.json` when it holds them under those names (`commit`, `rom_sha1`, `model`, `effort`,
`temper`, `slot`, `session_title`, `started`, `ended`). `playthrough.py` writes them for every game started
from now on (`agents/players/README.md`, "A game's facts"); a game started before has none, and a fact that could
not be known is `unknown`. No game has been started since, so no stored game holds them yet (Dec 30).

**The interview answers.** `python3 agents/orchestrator/digest.py ROUND` counts the answers stored with the round's
games and writes `interviews.json` beside the manifest: how many by Badge, by type and by theme, and how many of
each theme at each Badge. A theme is given by the words of the question, not by understanding it; a question can
carry several themes or none, and both numbers are printed. For every round but `r4`, which was stored before the
file existed, it also writes `first_hand.json`: for each theme, and for the answers with none, those not marked as
second-hand, each as run and line, with their count; and the round's share of second-hand answers
(`second_hand_share`). The marking is by a few phrases and is a floor, so a listed answer can still be
second-hand. A lead reads the counts to find the answers, then reads those, a theme's first-hand ones from that
list. `… ROUND --check` writes nothing and ends with exit code 1 when a file the round should have is missing or is
not what the stored answers give, or when their number is not the manifest's. Round 4: 959 answers, the manifest's
number, none left unread; at least 139 of the 194 answers about how a fight looked say the player did not see it (a
session remembers only itself). Twelve questions with a scale are written down as a proposal in
`agents/config/questions.proposed.yaml`; no script reads it and no player has been asked.

**The round by team.** `python3 agents/orchestrator/team_digest.py ROUND` sorts what the round's games left
(reports, interview answers, hints, places where the tools found no way, places entered) by team, and prints the
counts and what no game met. It reads the round's manifest, so `aggregate.py` runs first. `--team TEAM` prints one
team's entries, each as game, file and line; its stops are counted by place. `--out FOLDER` also writes
`FOLDER/teams.json`, and a folder under `agents/saved_runs` or `agents/results` is refused: stored evidence is
never added to. Without `--out` it writes nothing. An answer goes to a team by its question's opener
(`agents/players/README.md`, "The interviewer's topics"); round 4's were asked before the openers and stand under
no team. A report that names its team goes to that team alone; any other by its kind and by fixed words in it, so
its counts are estimates: a count by words can be too high (a word used of something else, as a report counted under a
team it does not belong to) or too low (a report about it without the word).
What a play round gives each team: `agents/teams/README.md`, "The cycle".

**A proposal round's lists.** `python3 agents/orchestrator/research_check.py agents/work/ROUND` names, before the
proposals are filed, each incomplete row of `sources.csv` and `rights.csv`, each cited address without a row, and
each piece of art named for use whose row does not say yes to checked, may be changed and may be passed on
(`agents/teams/research.md`).

**Every map.** `python3 agents/orchestrator/map_table.py [--round ROUND] [--out FILE]` writes one CSV row a map: its
size, tilesets, music, connections, doors, people, things (statues, dolls, ships, boxes and so on), items and wild lists, and with `--round` in how many of the
round's games a tool call ended there (a floor: a map only walked through is not recorded). `--draw MAP --out
FILE.png [--with-events] [--scale N]` draws one map. It only reads, and refuses an `--out` under `app/`.

**A sketched map.** `python3 agents/orchestrator/map_sketch.py --tiles General Petalburg --out FILE.png` shows the
metatiles of two tilesets with their numbers; `... --plan PLAN --out FILE.png [--layout DIR]` draws a map from a plan
written as text (tilesets, size, a legend that can copy a piece of a map that exists, the rows) and, with `--layout`,
writes the two files a layout is made of. The plan's form and a worked example are in `--help`. A plan holds no doors,
people or signs.

**A changed map.** `python3 agents/orchestrator/map_check.py MAP` says, before anything is built, which doors lead
nowhere, which edges do not fit the neighbour, which people, things or items stand on walls and which places nobody can walk
to; with the map's name it also says what needs a field move, what it could not judge and into how many parts its ways
in fall. Name the maps you changed: a run over all 519 only counts what it could not judge.

**The level curve.** `python3 agents/orchestrator/level_curve.py [--plan FILE] [--need LEVEL]` prints the level at each
boss for a team of six and for a roster that takes turns, from today's trainers and the game's own experience formula;
`--plan` adds the trainers of stretches that do not exist yet, `--need` says how many more trainers it takes before the
League. `--help` gives the plan file's line and says what is not counted. It is a model fitted to round 4's highest
levels, not a measurement: the table says so and prints round 4's averages beside it.

**Raising a stretch.** `python3 agents/orchestrator/raise_stretch.py BOSS --leader LEVEL --add N [--also NAME ...]`
prints the trainers of the stretch that ends at that Leader (`NORMAN_1`, `SIDNEY` for the road to the League) with
the old and the new levels, the same trainers as `level_curve.py` counts; `--write` then changes the `Level:` lines of
`app/src/data/trainers.party` and nothing else. `--leader` is the Leader's highest level now: when the file says
another, it refuses, so a second run does nothing. It also refuses a level above 100. Rematches, the grunts at the
legendary spots and the trainers that `level_curve.py` counts in no stretch (the rest of the League, the Trick House
from its second round on, Gabby and Ty, the S.S. Tidal, Steven) are listed as left out and are raised only when
`--also` names them, in the same run. The rival's and Wally's fights are built from `app/src/monotype/data/rivals.h` and
are not raised. A real use is a balance change and needs the owner's own yes.

**Who plays what in a fleet.** Without a draw a game's temper follows from its type and starter, so a starter meets
only two of the six tempers; every game travels as a flyer unless the round is started with `TRAVEL=mixed`, and
then travel follows from type and starter too, so a temper meets only one way of travel. `python3
agents/orchestrator/draw.py ROUND` draws them instead for the 54 games of a fleet, from a seed (the round's name):
each temper nine times, each starter with each temper three times, each type with three different tempers, travel
27 and 27 with four and five inside every temper. The same seed gives the same draw anywhere; `… --check FILE` says
what is not balanced in a draw. Every game is of the `average` level. `playthrough.py --draw FILE` (also
`agents/players/batch.sh DRAW=FILE`, the draw as a word of the line) gives each game the temper and way of travel
of its line, and refuses, before any player starts, a game the draw does not name (another type, starter or level).
That refusal, and the one of a file that is missing, empty or no draw, is one line that names the file (an empty
`--draw` has none to name), with an exit code that is not 0. Two broken files get less, though nothing starts: the
line for a number of more than 4300 digits names no file, and a file nested very deep ends in a traceback.
`batch.sh` has the launcher read the draw first (`--check-draw`, which starts nothing) and prints `started` only
for a draw it reads. A `DRAW` in the environment is not read. The play line of an authorized job (`fleet.sh play`)
names no draw: how such a job names one is the owner's decision and is not built. No game has been played from a
draw yet (Dec 30).

## The seat probe

`python3 agents/orchestrator/seat_probe.py plan` lists the seats of `agents/config/models.yaml` that have a role
file, says which need their model and effort given at the start, and prints the one question each is asked. The
script starts nothing: starting the seats costs tokens and needs the owner's yes. Each seat is started once, with
the seat's name as its description and the question as its whole task. `… collect FOLDER --out DIR` reads the
transcripts of the session that started them and writes `DIR/seats.json` and `DIR/README.md`, with no id, no path
of the machine and no exact model name in them. An entry of an answer's list that is one capitalised word is stored
as a built-in tool's name whatever it says, so read `seats.json` before you commit it. A seat's weighted tokens
count a message that two of its transcripts hold once, as `agent_cost.py` does. `… check DIR` judges a stored
result against the settings of the day and writes nothing. It reads no transcript, so it cannot judge what
`collect` did not store. It refuses a file that lacks a field, naming it, or in which a yes-or-no field holds
anything but true or false (whether the search was made may also be empty: no search was made).

A seat passes when exactly one agent names it, its role file, model family and effort are the planned ones, the
runtime's own list holds every withheld name, no withheld tool is loadable, returned by the tool search or named in
its answer, no second answer is found, and it called the tool search once, as asked, and no other tool; the
runtime's own call that hands the answer back is allowed beside that one search. The search's result has to be in
the transcript, without the error flag, and be a list of tool names and nothing else: an error fails the seat, and
so does an empty or plain-text result. The transcript has to hold the list of the tools that can be loaded later.

**A seat with no tool search** has no search to make, and passes without one: its row says `no tool search`, and
`collect` and `check` name it. Every sign has to say it had none: no call of the tool search, no list of tools to load
later, no tool search on a list of offered tools (where the runtime wrote one into the transcript), and an answer,
read as the object asked for, that names at least one callable tool, none of them the tool search, and nothing
loadable or found. An entry of the answer that is not stored by name, or is another server's tool, leaves the fault.
So does a runtime error. Where the runtime wrote a list of offered tools, a withheld name on it fails any seat.

**A seat that had the tool search and made no call** stays a fault. Ask that seat alone again (a new start, with the
same description), put its transcript under the same FOLDER, and run
`… collect FOLDER --out DIR --newest SEAT` (give `--newest` once a seat). Of the agents that name the seat, the one
started last is judged, by the times in their transcripts; where a transcript gives no time or cannot be read, or two
were started at one time, the seat keeps the fault of more than one agent. A new answer takes back nothing an earlier
one showed of the withheld tools: a withheld name in its answer or its words, loadable, returned by its search,
offered or called, a call of a tool that is not stored by name, or a runtime's list that lacks a withheld name still
fails the seat. Nor can the newest pass as a seat with no tool search when an earlier one shows one (a call of it,
tools to load later, the tool search on its list of offered tools or among the names it said, or an entry of its
answer's lists that would count against the newest too). `DIR/seats.json` holds the earlier entries under `earlier`,
and the seat's weighted tokens count all of them.

Names are compared by their letters and digits alone, without regard to case and without a leading `functions`, so
a withheld name that is a whole entry is found whatever spaces, dots, hyphens or underscores it is spelled with. An
entry that is one tool name of another server is not looked into. Inside a longer entry, the withheld server's name
is found wherever it stands, and another withheld name where it is a name of its own, its words joined or set
apart: `CronCreateTool`, `my_CronCreate` and `the Cron Create tool` are found, `CronListing` is not, and nor is
`my_send_message` (for the withheld server's tools `_` belongs to the word). `SendMessage`, a tool every seat has,
is let through by that exact spelling only, although it reads like the withheld server's `send_message`:
`functions.SendMessage`, or a space after it, fails the seat.

Every hand-back has to be the one JSON object the question asks for, with no words and no code fence around it;
without a hand-back the last message's words have to be. The names of every object the seat gave are judged, also
where another of its answers is not the object. A message of words with no call ends the seat's turn, so it is an
answer too, and one before the answer that stands fails the seat (before a hand-back, only one that is not the
object). Not counted as a second answer: a further hand-back, the object written as words before a hand-back, and
words after the first hand-back. Words beside a call, or after the first hand-back, are neither judged nor stored
unless they are the object with nothing around it. Of an answer that is not accepted, `DIR/seats.json` holds under
`refused` the tool names it said, stored by the same rules as the other names: every list entry of a JSON object in
it, and of plain words only what is known to name a tool.

As asked means `select:` and every name of the query that `plan` prints, separated by commas: the withheld names
and two harmless control tools, NotebookEdit and WebSearch. Their order and the spaces around the commas do not
matter. A seat that had the tool search and made no search, or that asked anything else, does not pass, and its fault
says that the search was not made as asked. The controls are there because a result alone shows little: a seat that could load a control
does not pass unless one it could load came back. A seat that could load neither is judged without them, and the
table says so; its search still has to answer with names and without an error. Where the runtime wrote an error in
the model's place, the seat fails and what only follows from the error is not listed beside it.

Exit code 1 means a seat is missing or does not pass, or that an agent that names no planned seat gave the
question's answer. For such an agent the object counts bare, in a code fence or among words, so one that only
quotes it is taken for one that answered. It is also seen as the value of a larger object's only field, and not
seen two objects deep or inside a larger object of two fields or more.

What the probe cannot show: what a seat is offered in another kind of session, or after the runtime changes; the
result is of the day it was taken.

## Reference pages

The six pages in `docs/ops/reference/` are written by `python3 agents/orchestrator/reference.py` from the files
that hold the facts, and are not edited by hand. After a change of `agents/tickets/ticket.py`,
`agents/config/models.yaml`, a role file's header in `.claude/agents/`, `agents/config/test-routing.yaml`,
`agents/config/resources.yaml`, the usage lines or options of a script in `agents/orchestrator/`, of
`tests/docs_check.py`, `tests/evidence_check.py`, `tests/tools_check.py` or `agents/teams/worktree.sh`, or of
`agents/results/audit-dec30/risks.md`, and after merging a branch that changed one: run it and commit the pages
with the change. `python3 agents/orchestrator/reference.py --check` writes nothing and names each page that
differs or is missing; the orchestrator's tests run it too (`test_reference.py`). When the script says that a
function has changed, read that function, put right the sentence about it in the script if it is no longer true,
and set the constant the line names to the new fingerprint, in the same commit. The same holds for every top-level
name of the ticket tool that `documents_only()` reads, itself or through another (`DOCUMENTS_SHA256`, an entry a
name), when the script says that one has changed, is now read or is no longer read: set, add or take out its entry
as the line says, after checking the sentences on which tickets close without QA's `ready` (on the page
`ticket-states.md`), which stand in the script. It ends without writing a page where a source has a form it does
not read (a table of the ticket tool changed after its assignment or used in a way that could change it, an option
whose name is not a plain text, a range of tickets it cannot read, a heading of `risks.md` that begins with a
number and is not one of its fifteen paths in order, a line that reads as a path's Since line and is not its one
row `| Since (when) | what |`). A hand edit of a page, and a change without its page of a source named above, is
found by the push gate: the routing table asks for the orchestrator's tests there.

The push gate's table may name a file that is not there, as a guard does so that nobody adds it unseen. The page
writes such a name outside a code span, with "(no such file today)", so that the documents check does not ask for
it. Which files are there is what git's index lists, not what lies in the folder: after `git add` or `git rm` of a
file that the table names, run the script again. The gate does not ask for the orchestrator's tests for every such
file (an added app/makefile, say), so there a page left behind can pass it. With a split or sparse index the script
writes no page and says so in one line.

## Tickets

`python3 agents/tickets/ticket.py new TEAM "Title"`, `… propose FILE`, `… set ID FIELD VALUE` (under a recorded yes
of the owner not the title or the tests, and `paths` only loses entries), `… yes ID DATE "WORDS"`,
`… unyes ID --why TEXT` (takes a yes back), `… move ID STATE [--commit SHA]`,
`… log ID "TEXT" [--verdict accept|fix|reject|ready|not-ready --commit SHA]`,
`… section ID NAME "TEXT"` (the text of a ticket that is not yet approved and has no yes of the owner recorded),
`… check [--base COMMIT]`, `… board`. The fields, the states, which moves are legal, what each needs and what
`check` finds: `agents/tickets/README.md`.

The steps after a reviewer's accept, and after QA, as one command each, run in the main checkout
(`agents/orchestrator/workflows/README.md`, "After a reviewer's accept"):

    python3 agents/orchestrator/workflows/after_accept.py merge ID --worktree PATH --message FILE --accept FILE [--check "CMD"]... [--also PATH]... [--looked-at "WORDS"]
    python3 agents/orchestrator/workflows/after_accept.py close ID --commit SHA --ready FILE [--line "WORDS"]

A reviewer's or QA's verdict is logged with the commit it is about. Once a ticket's Log holds such a line, a move
to `review` or `complete` names its commit (`--commit`) and rests on those verdicts. A move to `complete` is
refused without QA's `ready` unless every path of the ticket is a document or a record (`agents/tickets/README.md`,
"When QA is asked"). The QA seat is never a ticket's builder or reviewer: `set` refuses its name, and a ticket that
needs QA's `ready` and has that seat in such a place all the same does not close on it (`agents/tickets/ticket.py`,
`seated_qa`; the tool knows names, not agents). `check` also notes, not as a fault, each ticket closed since
`origin/dev` (as last fetched) whose files have a later commit.

What a ticket cost: `python3 agents/orchestrator/agent_cost.py FOLDER --by-ticket` adds up, for each ticket, the
agents whose label names it (`build:TLS-088`, `review:TLS-088`). `FOLDER` is where the session keeps its agents'
records: the folder of one workflow run, or the session's folder of agents with the runs below it. Without
`--by-ticket`: one row per transcript, with the model the runtime recorded. An agent that is asked again gets
another transcript, which repeats the earlier messages: it has a row for each transcript, and the column `agents`
of `--by-ticket` counts each. A message is counted once in the whole count, by its id: the row of the file read
first keeps it (the `--session` file, then the transcripts in the order of their full paths), with its own numbers
also where a later copy's are larger, so another row of the agent may stand at 0 messages. A row's model column may
name a model whose messages were all counted in another row. The line `all` ends with how many repeated messages in
how many files were left out, when there are any; with `--json` a note says it. `--json` gives the rows to a
script. It prints no ids and no folders of the machine; count a run after it has ended. Under the sum stands a line
for each model's family (sonnet, opus, haiku, fable, other) with its tokens, and a row with more than one family
has its parts below it; with `--json` each row carries them under `models`. Nothing is turned into money. A label
that names several tickets, in full or in short (`TLS-097..106`, `TLS-097, 098`), is not shared out: it gets a row
`(several: ...)`. A further number counts as a ticket only in three digits (a shorter one is read as a count). A
label goes to the row `(not shared out)`, no ticket's, where two dots (or `…`) lead to a number that cannot end a
range or a range does not run forwards (`TLS-097..9`), or where an arrow, a bar, a semicolon, `~`, a long dash, a
dash with a space on each side, `to`, `through` or `thru` leads to three digits (`TLS-097 to 099`). Any other word
or sign before a further number is not read (`TLS-097 or 098`, `TLS-097 (098)`): such an agent is booked to the
first ticket alone, so name one ticket in a label, or several in a form above. An agent whose record ends in a call
without a result is noted as perhaps still running.

What the whole session cost: `python3 agents/orchestrator/agent_cost.py FOLDER --session FILE --marks` adds the
orchestrator's own turns as one row `orchestrator`. `FILE` is the session's own transcript (the `.jsonl` file
beside the session's folder), given once; `FOLDER` may be left out. `--marks` prints the total against
`spending.marks` of `agents/config/resources.yaml`: the marks passed and how far the next one is. The rows count
writes to the one-hour cache at 1.25; the total held against the marks counts them at 2, as the plan does, and the
line says so, so it can be larger than the rows' sum. With `--by-ticket` the orchestrator's row stays apart, as no
ticket's. A session that is still running is counted with a note (its file was written in the last two minutes),
and a last line that is only half written refuses the count: run it again.

## Showcase

The page's source is in `showcase/`. Part 1 stays spoiler-free; teams, places and levels go in Part 2. It shows no
win rates.

**The owner's standing yes (Jan 1, 2027, no end day):** "Yes update the showcase, make this always a yes for me,
always update the showcase when the game changes". So the page's data (`data.js`, `sprites.png`, and the
screenshots where a shown screen changed) is made again and the page updated, without asking, whenever a game
change reaches `dev`. The page's wording, a new section, and anything else public stay the owner's to allow.

1. `uv run showcase/showcase_data.py > /tmp/data.js`, then copy it over `showcase/data.js` (the script also writes
   `showcase/sprites.png`). The clerk's battle items are a list of their own in the data (`battleItems`: name,
   Badges, sold once), which the page does not show yet; an item of the clerk's list that the script cannot place
   stops it.
2. Publish `index.html`, `data.js`, `sprites.png` and `look.png` to the artifact (the orchestrator knows its id).
3. The one-file copy for phones: `node showcase/showcase_file.js > "Pokemon Emerald Monotype.html"`.

`showcase/look.png` is six 240x160 screenshots on one sheet (732x326, 6-pixel gaps), put together by hand: retake
them after a change to the look.

## Release

A release is made only from a commit at which all of the push gate's checks (20 today) passed, none left out (the
owner, Dec 30, 2026). The rule makes no release: that still takes the owner's word (step 5). To see that a commit
meets it, check it out and run `python3 agents/orchestrator/pre_push.py --base e3efcd91~1`. The base is the commit
before the one that added `agents/config/test-routing.yaml`: a base without that table asks for every check,
whatever changed since. A check whose whole passing record the branch holds is not run again, and one that was left
out with `--skip` is run. A set of part records does not count with this base: a check that passed in parts (the
story check) is run again as a whole, and its new whole record is then judged alone, also when it fails ("Which
checks for which change"). The last line has to count every check as passed (`20 of 20 checks passed for ...`).
With `--list` added, the command only names the checks and runs none.

1. `make release -j4` writes `app/pokeemerald-release.gba`.
2. Smoke-test it: in `app/`, copy `pokeemerald-release.{gba,elf,map}` over `pokeemerald.{gba,elf,map}` (keep the
   normal three aside and put them back), then `uv run tests/play/smoke.py`. Only the smoke test can play it (no
   debug menu), and it skips its Pokédex step there and says so (no harness table).
3. `python3 app/dev_scripts/make_bps.py emerald-base.gba app/pokeemerald-release.gba "Pokemon Emerald Monotype.bps"`
   (`emerald-base.gba` is a clean Emerald ROM, never in git: a player's own, or `make compare` in a clone of
   `pret/pokeemerald` with `pret/agbcc` installed, which builds the same bytes). The script copies from the base
   what the base already holds, wherever it now sits, and proves that the patch rebuilds the ROM; version 1.0's
   patch is 21 MB.
4. Apply it once with the patcher players use: `flips --apply PATCH emerald-base.gba out.gba` (Flips, built from
   `Alcaro/Flips` with `make TARGET=cli`) and compare `out.gba` with the release ROM.
5. The release on GitHub, on the owner's word: a tag `monotype/N.N.N` on `master` (the first is `monotype/1.0.0`; a
   cloud session may not create a release, so the owner does, with the notes and the file handed over), the patch
   attached as `Pokemon-Emerald-Monotype-vN.N.bps`, and in the notes the base's CRC32 (`1F1C08FB`) and the patched
   ROM's SHA-1. Then `README.md`'s "Play it", the showcase's two lines about the release, and a line in
   `docs/HANDOFF.md`.

## The setup picture

`docs/team-setup.png` is drawn from `docs/team-setup.html`. After an edit, take it again (680 wide, twice the
pixels, the whole page):

```sh
node -e "const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:680,height:900},deviceScaleFactor:2});await p.goto('file://'+process.cwd()+'/docs/team-setup.html');await p.screenshot({path:'docs/team-setup.png',fullPage:true});await b.close()})()"
```
