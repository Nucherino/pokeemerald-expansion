# Paid validation: what has run, and what the next step would be

The audit of Dec 30, phase 7. The owner's order for paid steps is O12 (the ledger, section 4): "validate in
order. Phase 7 step by step, each on its own yes: the seat probe, one real pool machine with a test job, one
simulator job; players only after all three passed. Probably no player round this week."

This page says where each step stands and prepares the request for the third. **Nothing on this page is started
by this page.** A line marked [V] was read from a stored record or printed by a command that only reads; [E] is an
estimate; [U] is not known.

## 1. Where each step stands

| Step | The owner's yes | What ran | Result |
|---|---|---|---|
| 1. The seat probe | O10, O18 (Dec 30) | one cloud session started each of the 25 seats once, 06:42 to 06:50 UTC | done: every seat was served as `agents/config/models.yaml` says and was offered none of the session tools; 0 faults (`probe/`, TLS-142). 1.61M weighted tokens [V] |
| 2. One real machine with a test job | O16, O19, O24 (Dec 30) | check machine 1 took one job of the queue on `dev` (one part of the story check, kind `gate-part`, slot 1) and ran it through `agents/orchestrator/run_job.py` | done: section 2 |
| 3. One simulator job | none | nothing | not approved; the request is section 4 |
| 4. Players | none | nothing | closed; no request this week |

## 2. What the first real machine showed

Check machine 1 followed `agents/orchestrator/CHECKER.md` for the second landing's candidate. All of this is
from its branch, its records and its session's own record [V].

| What | Value |
|---|---|
| The seat | `caretaker`: haiku, medium (`agents/config/models.yaml`) |
| Session created | 11:37:43 UTC |
| Its own build of the ROM | 20 seconds; the ROM's sha1 was the one this machine built (`015f9ed3…`) |
| The job | started 11:39:59, ended 12:02:53: 22.9 minutes, exit code 0 |
| The part | story part 1 of 5, four types, `passed`: "4/4 types clean in 1368s" |
| Published on its branch | 12:02:58, one commit with two files (the part's record and the job's record) |
| From creation to the published record | 25 minutes |
| Tokens, up to its last turn | cache reads 1,206,819; cache writes 32,253; input 1,106; output 3,615 |
| The same by the allowance's weights | 0.18M (0.20M with the one-hour cache counted at 2) |
| Not cached (input, output and cache writes) | 36,974 tokens |
| Dollars | the session's record names an estimate of 0.02 dollars and says of it "An estimate, not a bill. What the person pays depends on their plan." [U what the owner pays] |
| What else it started | nothing: no session, no agent, no scheduled task |

Two things the run showed that no test with made-up machines could:

- **The machine's report does not arrive by itself.** Its last step is a message to the session that created it.
  That message waited in the machine's own session for a permission that only the owner can give. The record
  was on the machine's branch three seconds after the job ended, so the orchestrator reads the branch
  (`git ls-remote`), and the brief is to say so.
- **The environment asks a machine to commit by hand.** A reminder of the cloud environment asked the machine
  twice to commit and push its new files. The brief's sentence about such a reminder held: the machine left the
  files to the publishing step both times.

**Machines 2 to 5** took parts 2 to 5 under the same yes (O19: the other four start without a new question when
machine 1's record passes, its ROM matches and it started nothing else; all three held). From their branches,
records and sessions [V], but for machine 2's tokens:

| Machine | Created | The job: start, end, minutes | The part | Published | Weighted tokens |
|---|---|---|---|---|---|
| 2 | 12:16:33 | 12:18:55, 12:44:44, 25.8 | part 2 of 5, four types, passed, 1,549 s | 12:44:54 | about 0.23M [E]: its session's record holds no usage line; summed from its transcript's messages |
| 3 | 12:16:36 | 12:18:29, 12:36:37, 18.1 | part 3 of 5, four types, passed, 1,088 s | 12:36:42 | 0.19M |
| 4 | 12:16:38 | 12:18:49, 12:36:27, 17.6 | part 4 of 5, three types, passed, 1,058 s | 12:36:32 | 0.27M |
| 5 | 12:16:41 | 12:18:41, 12:39:37, 20.9 | part 5 of 5, three types, passed, 1,255 s | 12:39:42 | 0.21M |

Each built the ROM this machine built (the same sha1 in each part's record), ran only the brief's commands and
started nothing else. The five sessions together used about 1.10M weighted tokens (one-hour cache writes counted
at 2), inside the 0.5 to 1.5 million the owner was told for a run of the gate (O19). From the creation of machines
2 to 5 to the last published record: 28 minutes. The gate at the push read all five parts as one passed story
check, and `dev` took the landing at 12:46:48 (`agents/results/audit-dec30/baseline/tests.md`, section 1a).

One more thing the five showed: each session, after its job, shows as waiting for a person, because its
message to the orchestrator waits for a permission. Nothing depends on those five questions. A machine that is
kept for a second job would have that question open when the next job arrives; that has not been tried, and the
brief's correction is DOC-030. The five machines are archived when the audit ends (O15).

What this step did not show: `agents/orchestrator/WORKER.md`, the brief of a pool machine for the other kinds of
job, has not been followed on a real machine. The queue, the slot, the job runner, the record and the publishing
are the same in both briefs; how a job's commit gets into the checkout, and how a simulator job's result files
reach the round's collection from a machine's branch, are WORKER.md's own and are tried only by tests [V:
`agents/orchestrator/tests/test_gate_parts.py`, `test_run_job.py`, `test_aggregate.py`].

## 3. What holds a simulator job today [V]

- The queue holds every simulator job that has no dated yes of the owner: "no simulator work without the
  owner's approval" (`agents/orchestrator/scheduler.py`, `held`).
- A job on a cloud machine also needs the spending approval to cover its kind. It covers
  `script-check, build, unit-tests, smoke, play-checks, story-check, gate-part` and not `sim-share`
  (`agents/config/resources.yaml`, `spending.covers.kinds`), on at most 5 machines, until Dec 31 19:00 UTC.
- A simulator job on the orchestrator's own machine (`where: here`) costs no tokens beyond the session, so the
  spending approval does not bind it; its own dated yes does.
- A pool slot runs a `sim-share` job only at a commit that `dev` holds (TLS-137; on `dev` with the third
  landing).
- The queue itself gives such a job no slot before that: `scheduler.py plan` holds a `sim-share` job for the
  pool until `dev`, as the queue's own checkout last fetched it, holds the job's commit (TLS-190; on `dev` with
  the third landing). A job for the orchestrator's own machine is not asked this.
- The planner and the script that turns its lines into jobs start nothing. Tried on Dec 30:
  `python3 agents/sim/calibration/plan.py --first 20 --types FIRE --bosses ROXANNE_1` printed 3 lines, 180
  fights; `python3 agents/orchestrator/sim_jobs.py` on those lines printed "3 lines, 180 fights: 3 jobs" and
  "the queue would hold 3 of them now: no simulator work without the owner's approval".

## 4. The request: one simulator job

**What it is for.** To show that the path a balance round would use works with real fights: the planner's line,
the job in the queue, the job runner under the locks, the record, the collection. It is the smallest real job
the planner gives. It decides nothing about the game: no level, team or move changes by it.

**The job.** The first line of the planner's output above: 60 fights, a Fire team against Roxanne, three levels
of advice, 20 fights each (`--mode controlled --bosses ROXANNE_1 --types FIRE --advice full partial none
--delta 0 -n 20`). Kind `sim-share`: four emulators, the lock group `sim`, at most 120 minutes, one retry, no
model.

**The operations, in order.**

1. `python3 agents/orchestrator/sim_jobs.py FILE --round audit-dec30-sim --commit DEV --rate 2.5 --built FOLDER
   --where here --yes-date DAY --yes-words "WORDS" --out JOBS` with the planner's first line in FILE. It
   writes one job with the owner's dated yes and starts nothing.
2. `python3 agents/orchestrator/scheduler.py add JOBS` in the `dev` checkout; the queue's commit goes to `dev`
   with its own checks, as the check machines' jobs did.
3. `python3 agents/orchestrator/run_job.py ID --here` in a built checkout of the job's commit. It takes the
   locks, runs `uv run agents/sim/sim.py -j 4 --out … --summary …` once, and writes the job's record.
4. `python3 agents/orchestrator/aggregate.py audit-dec30-sim` collects the round; `--check` reads it again.
5. Only in the second form below: the same job once more with `--where pool`, on one cloud machine whose
   caretaker follows `agents/orchestrator/WORKER.md`.

| | On this machine (`here`) | On one cloud machine (`pool`) |
|---|---|---|
| Seats | none: the orchestrator runs the commands | `caretaker` (haiku, medium), one session |
| Tokens | none beyond the orchestrator's own turns, about 0.1M [E] | about 0.2M weighted, as check machine 1 (0.18M to 0.20M [V for that machine]); under 0.5M with a retry [E] |
| Not cached | none of its own | about 40,000 tokens [E from check machine 1: 36,974] |
| Dollars | none of its own | not measurable: the product names an estimate, not a bill [U] |
| Cloud resources | none | one session of the environment the check machines use, one branch `claude/pool-slot-1` |
| Time | a few minutes: 60 fights at the planner's 2.5 fights a second, and the emulators' start [E; no stored run says how long a job of this size took] | about 10 minutes: the session's start, a build of 20 seconds, the job [E] |
| What must be true first | the owner's dated yes for the job | the same yes; the third landing on `dev` (WORKER.md and TLS-137); `sim-share` added to what the spending approval covers, on the owner's words, as a reviewed change of a guarded file |

**Safety checks before and after.**

- Before: `python3 agents/orchestrator/locks.py status` shows no holder; no story check, player or build runs on
  the machine (`CLAUDE.md`, rule 2); `git status` is clean; the ROM's sha1 is the one the job names.
- The job runner refuses a job whose checkout, ROM or commit is not the job's, and a second run of a job that
  has a record.
- After: `python3 tests/evidence_check.py` says "0 changed or missing" (no stored result, calibration file,
  saved game or fingerprinted simulator file changed; the job only adds files under
  `agents/results/rounds/audit-dec30-sim/`); `locks.py status` shows no holder; `git status` shows only the
  new folder.

**Success.** The job's record says `done` with exit code 0 and the ROM's sha1; the result file holds 60 fights;
the settings file beside it names the same ROM; the round's collection ends with 0 and, read again with
`--check`, with 0; the evidence check is clean; no lock is held. On a cloud machine also: the record is
published on the machine's branch, the collection brings the result files from it, and the machine started
nothing but its job.

**Failure.** Any of these: the record says `failed`, `timed-out` or `lock-timeout`; fewer or more than 60
fights; another ROM; a frozen file changed; a lock left held; on a cloud machine, anything started beyond the
job, or more than 0.6M weighted tokens. After a failure nothing is run again without the owner.

**Taking it back and cleaning up.**

- A job that has not started is withdrawn: `python3 agents/orchestrator/scheduler.py event withdrawn --job ID
  --reason "…"` (`docs/WORKFLOWS.md`, "Jobs and locks").
- A job that ran leaves its record and its result files. They are evidence and are kept, also after a failure;
  the repository defines no way to delete a stored result, and the evidence check reports one that is gone
  once `dev` holds it. That is meant.
- The queue's commit on `dev` stays; `dev` only gains commits.
- A cloud machine's session is archived when the audit ends; its branch stays.
- If `sim-share` was added to the spending approval, taking it out again is a second reviewed change of
  `agents/config/resources.yaml`. The approval ends by itself on Dec 31 at 19:00 UTC.

**The question for the owner**, in the form the owner asked for:

> May one simulator job run, as the third step of your order: 60 fights, a Fire team against Roxanne?
>
> - **A (usual practice): on this machine only.** It costs no tokens of its own and takes a few minutes. I
>   report the result and ask again before anything runs on a cloud machine.
> - **B (best fit): on this machine, then once on one cloud machine, on this one yes.** If the first run passes
>   (60 fights, the same ROM, nothing frozen changed), I add the simulator's kind of job to what your spending
>   approval covers, for one machine and until Dec 31 19:00 UTC, land that as a reviewed change, and run the
>   same job once on one cloud machine: about 0.2 to 0.5 million tokens.
> - **C: not this week.** The simulator stays closed; this request stays ready.

The queue needs the owner's own words and their day for the job (`--yes-date`, `--yes-words`): the answer
itself is used, word for word.

## 5. What stays closed

- Players: no round, no `fleet.sh play`, no fleet check. The owner's order puts them after the three steps,
  and "probably no player round this week".
- Idle simulator work (`pool.idle_simulator_allowed` is false).
- Any simulator job beyond the one above, and any job on more than the machines the approval names.
- The allowance is not an approval: the planning number of 600M is not telemetry [U], and no step starts
  because tokens are left.
