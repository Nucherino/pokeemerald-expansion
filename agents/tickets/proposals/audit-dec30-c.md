# The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed

## The routing table asks for every check that reads a changed file
team: tools
owner_team: engineering
priority: high
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/engineering.json, findings gate-1, gate-2, gate-4 and the verifier's "missed" 1 and 3 (all confirmed)
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/pre_push.py --list
depends_on: TLS-112

### What
The table sends a changed path to the checks that guard it, but several checks read files whose change does not
ask for them. `tests/play/story_check.py` imports the emulator server and `agents/mcp/play/story.py`, yet a change
under `agents/mcp/` asks for neither the story check nor the double knock-out check; `check_double_ko.py` and
`check_harness.py` import `story_check.py`, yet a change to it asks for neither. The settings check and the
orchestrator's tests read `agents/players/`, `app/Makefile`, `agents/saved_runs/` and the stored round of
`agents/results/rounds/`, yet a change there asks for neither. A scene the story check plays can be broken by a
base file of the game (`app/src/new_game.c` holds New Game+), which asks for the build, the unit tests and the
smoke test only. And a README under `agents/mcp/` asks for the build and three emulator checks, about 15 minutes,
for a change no emulator reads.

### Expected outcome
A change cannot reach `dev` without a check that reads the changed file, and a document asks for no emulator.

### Proposed change
- `agents/config/test-routing.yaml`: `agents/mcp/**` (documents excepted) also asks for `story`, `double-ko` and
  `harness`; `tests/play/story_check.py` also for `double-ko` and `harness`; `agents/players/**`, `app/Makefile`,
  `agents/saved_runs/**`, `agents/results/rounds/**` and `agents/results/playthrough_runs.csv` also for `config`
  and `orchestrator-tests`; every file the ROM is built from (`app/**` but its documents) also for `story`; the
  rule for `agents/mcp/**` leaves out `agents/mcp/**/*.md`.
- A new test file reads the real table. It holds these cases by name, and one rule that keeps them from going
  stale: for every check whose command runs a script of this repository, each file of the repository that the
  script imports (followed through the imports, the repository's own files only) asks for that check.

### Accepted when
- The new tests fail on today's table (the report shows that run) and pass on the changed one.
- `needed()` for `agents/mcp/README.md` holds no check that starts an emulator or builds the ROM.
- No path asks for fewer checks than today, the documents under `agents/mcp/` excepted (a test compares the old
  and the new table over every tracked file).
- Every test of `agents/orchestrator/tests` passes.
- The builder's report gives the text for the table in docs/WORKFLOWS.md, "Which checks for which change".

## A pool machine takes the approval and the kinds from dev, and a refused second run writes no record
team: tools
owner_team: engineering
priority: high
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/engineering.json, findings queue-1 (confirmed, medium), queue-2 (partly, low), queue-7 (confirmed)
paths: agents/orchestrator/run_job.py, agents/orchestrator/tests/test_run_job.py
tests: python3 -m unittest discover -s agents/orchestrator/tests
depends_on: TLS-108

### What
`run_job.py ID --slot N` reads the queue from `dev` on GitHub, but the spending approval, the pool's settings and
the kinds' command patterns from its own checkout, which is the job's commit. So an approval taken back on `dev`
does not stop a job on a machine, and `agents/results/implementation-status.md` (section 5, item 3) says a pool
machine reads the approval from `dev`: it does not. A second `--slot` run of a job that is running writes a
record that says `lock-timeout` and removes the first run's `still-running.json`. And with `--here`, when the
queue refuses the last event after the command ran, the message says the job "does not run".

### Expected outcome
What a pool machine may run is decided by `dev` alone: the queue, the approval and the patterns. A refused run
leaves no trace that reads as an end.

### Proposed change
- With `--slot`: the sections `spending`, `pool` and `job_kinds` come from `agents/config/resources.yaml` as the
  fetched `dev` holds it (the fetch that reads the queue); the machine's own sections (`machine`, `locks`,
  `groups`) from the checkout. `--here` is unchanged.
- A run that the locks refuse because the job already runs writes no record and leaves `still-running.json`.
- The write of the last event has its own message, which names the record file and says the command ran.

### Accepted when
- Tests with a made-up repository and a made-up `dev`: an approval that only the checkout holds does not start
  the job; an approval taken back on `dev` stops it; a kind that only the checkout defines is refused; a second
  run beside a running one leaves the first run's files as they were and writes none of its own.
- Every test of `agents/orchestrator/tests` passes; no emulator and no session is started by the tests.
- The builder's report gives the sentence that corrects item 3 for docs/WORKFLOWS.md.

## The queue can withdraw a job
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/engineering.json, finding queue-3 (partly: `started` is allowed for a waiting job that runs here)
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/scheduler.py replay agents/orchestrator/tests/lost-slot.json
depends_on: TLS-113

### What
No command takes a job out of the queue. A waiting or assigned job that is no longer wanted (a check of a commit
that has been replaced), or an assigned entry that a change of settings made invalid, stays until `queue.json` is
edited by hand, and an invalid entry blocks every start.

### Expected outcome
The orchestrator withdraws a job with one command, and the queue's history says who and why.

### Proposed change
`scheduler.py event withdrawn --job ID --reason TEXT [--session-ended]`: for a job that is waiting, assigned,
failed or invalid; refused for a running job (that is `slot-lost` or `failed`) and for a done one. An assigned
pool job's slot is freed as the queue's rule for sessions says. The entry stays in the file as `withdrawn` with
its reason and is never planned again.

### Accepted when
- Tests: each state above; the refusals; an invalid assigned entry no longer blocks the others once withdrawn;
  `status` shows withdrawn jobs apart; a replay of a file with the event gives the same queue.
- Every test of `agents/orchestrator/tests` passes.

## The board shows what is open
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/engineering.json, finding tix-2 (confirmed): BOARD.md is 55,075 bytes, all of it closed tickets, and every session is told to look at it
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/tickets/README.md
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/tickets/ticket.py check

### What
`agents/tickets/BOARD.md` lists every ticket ever closed in full. At the commit on `master` that is 274 rows and
55,075 bytes (about 14 thousand tokens) with nothing open, and `CLAUDE.md` tells every session to look at the
board. It grows with every ticket.

### Expected outcome
The board holds the open tickets in full and, for the closed ones, a count for each state and a link; the closed
tickets' rows are in a second file that nobody is told to read at the start.

### Proposed change
`ticket.py board` (and every write, which calls it) writes `BOARD.md` as today for the states that are open, then
one line for each closed state with its count, and writes the closed tickets' tables to
`agents/tickets/CLOSED.md`. The test that the board lists every ticket becomes: every open ticket is on the
board, every closed one in the second file, and the counts fit.

### Accepted when
- On a copy of today's tickets the board is under 8,000 bytes and the two files together hold every ticket once.
- The changed test fails when a ticket is in neither file, and when a count is wrong.
- Every test of `agents/orchestrator/tests` passes. The coder regenerates no file of the main checkout: the
  orchestrator runs `ticket.py board` after the merge.

## The ticket tool's check finds what its moves refuse
team: tools
owner_team: engineering
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/engineering.json, findings tix-1, tix-4, tix-5, tix-6, tix-7 and the verifier's "missed" 1 (all confirmed), tix-3 (partly)
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/tickets/README.md
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/tickets/ticket.py check
depends_on: TLS-123

### What
`ticket.py check` is said to report every ticket that is not as the tool would have left it. It does not notice a
reviewer who built the ticket earlier, a ticket being built whose dependency is not complete, dependencies in a
circle, or a ticket past `proposed` with an empty "Accepted when": a hand edit or `set depends_on` gets these
past it. With two files of one id, `log`, `set` and `move` write into whichever sorts first. `--by` may hold a
new line, which writes a heading into a ticket's Log. A ticket in `testing` reaches `rejected` by way of
`blocked`, which the README's table says cannot be. A write computes the standing faults once for every fault.
When the board cannot be written after the ticket was, the tool says "refused" although the ticket changed. And
no command writes a section, so a ticket made with `new` needs a hand edit before it can be proposed.

### Expected outcome
`check` reports each of these, the tool refuses to write to an id that two files share, and no argument can
write a line of its own.

### Proposed change
- `faults()`: an earlier builder as reviewer; from `implementing` on, a dependency that is not complete; a circle
  of dependencies; from `proposed` on, an empty "What" or "Accepted when" (tickets brought over from the old form
  excepted, as today).
- `find()`: two files with one id is a refusal for `log`, `set`, `move` and `yes`, naming both files.
- `--by` must be one line of the names the tool already knows as a "who".
- A held ticket is rejected only where its `resume` state could be; the README's table says the same.
- The standing faults are computed once a write.
- A failure after the ticket was written says what was written and what was not.
- `ticket.py section ID NAME TEXT` writes "What", "Expected outcome", "Proposed change" or "Accepted when" of a
  ticket that is not yet `approved`, with a Log line.

### Accepted when
- One test for each line above that fails on today's tool (the report shows that run).
- `ticket.py check` on the real tickets still reports 0 faults, or the report lists each fault it now finds: none
  is repaired by the coder.
- Every test of `agents/orchestrator/tests` passes.

## The evidence check also watches what dev already holds
team: tools
owner_team: engineering
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/engineering.json, findings ev-1 (confirmed), ev-5 (partly)
paths: tests/evidence_check.py, tests/tools_check.py, tests/README.md
tests: python3 tests/evidence_check.py; python3 tests/tools_check.py
depends_on: TLS-107

### What
`tests/evidence_check.py` compares the stored games, results, calibration and closed tickets with the audit's
commit of Dec 28 and one pinned record. Whatever was stored after that commit (a round's manifest, the checks'
records, the reports of Dec 29 and 30, the tickets closed since: 23 of them) can change or vanish without the
check noticing.

### Expected outcome
A stored file that `dev` already holds is as fixed as one from the audit's commit: the check fails when one is
changed or missing, unless the list of allowed changes names it.

### Proposed change
- Beside the audit's commit, the check compares with `origin/dev` as this machine last fetched it (when the ref
  exists; a first line says which commit it used, or that it found none): every file under the watched folders
  and the tickets' archive that `dev` holds must be there unchanged, closed tickets may gain lines, and `ALLOWED`
  holds for both.
- `ALLOWED` gets the files that are still being written, each with its date and reason: the documents of the
  audit of Dec 30 under `agents/results/audit-dec30/` until that audit ends.
- The first lines of the script and `tests/README.md` say what is watched and what is not.

### Accepted when
- Tests in `tests/tools_check.py` with a made-up repository: a file that only `dev` holds is changed, is deleted,
  a ticket closed after the audit's commit loses a line: each fails; a new file, a grown ticket and an allowed
  file pass; a clone without `origin/dev` says so and checks against the audit's commit as today.
- On this repository the check passes and reports how many files each of the two commits gave it.
- This ticket changes a check's own script: the push needs a second party's word (TLS-107), and the report says
  so.

## The agents' cost by model, and labels that name several tickets
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/engineering.json, findings cost-1 and cost-4 (confirmed) and the verifier's "missed" 2
paths: agents/orchestrator/agent_cost.py, agents/orchestrator/tests/test_agent_cost.py
tests: python3 -m unittest discover -s agents/orchestrator/tests
depends_on: TLS-117

### What
`agent_cost.py` adds the weighted tokens of Opus, Sonnet, Haiku and Fable agents as if they cost the same, also
within one ticket's row, while `agents/teams/README.md` says the rule for coders changes on these numbers. A
label that names several tickets in a short form ("TLS-097..106", "TLS-097, 098") books the whole cost to the
first. An agent that has waited on a command for more than two minutes is counted as finished.

### Expected outcome
The table shows the tokens of each model apart, a label that names several tickets is shared out or marked, and
an agent whose last message is a call without a result is marked as still running.

### Proposed change
- A line for each model under the sum, in the table and in `--json`; `--by-ticket` shows each model's part of a
  ticket's row. No prices are invented: the tokens are shown by model, not turned into money.
- Labels that name several tickets in the short forms above are shared out evenly, like a label that names them
  in full, or marked "not shared out" when the form is not understood.
- A transcript whose last message is a tool call with no result gets the note the tool gives a running agent.

### Accepted when
- One test for each line above that fails on today's script.
- Every test of `agents/orchestrator/tests` passes.

## The locks do not take a stranger for a job's program, and end every program of a job
team: tools
owner_team: engineering
priority: high
size: hard
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/engineering.json, findings lk-1 and lk-6 (confirmed by a probe each); the review of the lock test of Dec 30 (a launcher that puts its program in the background and returns at once)
paths: agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py
tests: python3 -m unittest discover -s agents/orchestrator/tests

### What
A holder's record names its command's session by a bare number. After a restart of the machine, or when the
number is given out again, a program that has nothing to do with the job counts as the job's: it holds the lock
and, once the job's time is over, it is stopped (a probe stopped an unrelated `sleep`). `stop()` signals one
process group, so a program of the session that made a group of its own (`timeout` does) lives on while the lock
is freed. And when a launcher puts `setsid nohup PROGRAM` in the background and returns at once, `run` can look
while the child is still the shell, `setsid` or `nohup`: it misses the program, ends the job and frees the locks
(9 of 20 tries in the reviewer's script).

### Expected outcome
A lock is held by, and a stop reaches, the programs of the job and no other; a job's detached program is seen
however fast its launcher returns.

### Proposed change
- A holder's record carries the machine's boot id and the start time of the session's first program; a record
  of another boot, or of a number that now belongs to a program started later, is a holder that is gone. A
  program is stopped for a job only when it carries the job's mark.
- `stop()` signals every program the session holds, and says how many were left.
- `run` looks for the job's detached programs until none is in the middle of being started (a program of the job
  whose command is a shell, `setsid` or `nohup` counts as not yet started), within a short limit.

### Accepted when
- One test for each line that fails on today's `locks.py`, with stand-in programs, started without the caller's
  mark as the tests do since `2c0fabee`.
- No test reads the machine's real emulators: the two that do today (the status test and one of the queue's)
  get a stand-in, so the folder passes while a story check runs on the machine.
- Every test of `agents/orchestrator/tests` passes three times in a row.

## The locks: waiting and counting
team: tools
owner_team: engineering
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/engineering.json, findings lk-2, lk-3, lk-4, lk-5 (all confirmed)
paths: agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py, agents/config/resources.yaml
tests: python3 -m unittest discover -s agents/orchestrator/tests
depends_on: TLS-127

### What
Four faults in how the locks wait and count. A players job's emulators run in sessions of their own and are
counted a second time as emulators outside the locks, so a job that would fit is refused ("6 of 4"). A `build`
job may start beside a `unit-tests` job and is then refused by the build's own guard: it fails where it should
wait. The limit of a wait is measured on the wall clock, so a clock set back stretches it. And a job that asks
for the locks from inside a job that holds them waits the whole limit for its own parent, then fails.

### Expected outcome
An emulator is counted once, a job waits where waiting helps, and fails at once where it cannot.

### Proposed change
An emulator that carries the mark of a holder is not counted as outside; `unit-tests` and `build` share a group;
waits are measured with a clock that only runs forward; a job that would wait for the job named in its own
environment is refused at once and told why.

### Accepted when
- One test for each line that fails on today's code.
- Every test of `agents/orchestrator/tests` passes.

## A players job that does not start is not recorded as done
team: tools
owner_team: engineering
priority: high
size: small
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/engineering.json, findings appr-2 and L-7 (confirmed) and the verifier's "missed" 1 of locks and queue
paths: agents/players/fleet.sh, agents/players/batch.sh, tests/tools_check.py
tests: python3 tests/tools_check.py
depends_on: TLS-110, TLS-115

### What
`fleet.sh play` ends with exit code 0 whatever `batch.sh` did: its exit status is not looked at, and the last
command is a `tail`. A batch that refuses ("already running"), or a launcher that dies at once, leaves a job
that `run_job.py` records as done, which is final: no second try and no ticket. And every tag writes the same
`batch.pid`, so the line that stops a batch stops only the last one started.

### Expected outcome
A job that started no game fails, and each batch can be stopped by its own file.

### Proposed change
`fleet.sh play` ends with the batch's failure when it fails, and with a failure of its own when the launcher is
not alive after the wait; `batch.sh` writes `batch-TAG.pid`. The rules of what may be started do not change.

### Accepted when
- Tests with stand-in scripts in `tests/tools_check.py`: a batch that refuses, a launcher that dies at once, and
  two tags each with a file of its own.
- Before the next round of players. Nothing is started by the tests.

## A players job runs no more emulators than its kind counts, and starts only itself
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: yes
evidence: agents/results/audit-dec30/audit/engineering.json, findings appr-1 (partly) and queue-6 (confirmed) and the verifier's "missed" 2 of locks and queue
paths: agents/orchestrator/job_auth.py, agents/config/resources.yaml, agents/orchestrator/scheduler.py, tests/tools_check.py, agents/orchestrator/tests/test_scheduler.py
tests: python3 tests/tools_check.py; python3 -m unittest discover -s agents/orchestrator/tests

### What
An authorized play job may ask for four games at once (`J=4`), but the queue's two kinds for players count three
emulators: beside it the queue may start a job with one more, five on a machine of four. And a queued players
job's command may name any authorized job (`JOB=other`), not only itself.

### Expected outcome
The number of games a job asks for and the emulators its kind counts are one number, and a queue entry starts
the job of its own name.

### Proposed change
`J` is held to the kind's emulators (or the two kinds count four: the owner chooses), and the queue's pattern
for a players job asks for `JOB=` and the entry's own id. This changes a rule of what a play job may ask for, so
it waits for the owner's yes.

### Accepted when
- A test for each: a job with `J` above its kind's count is refused; a queue entry that names another job is
  refused.

## A paid job is not started a second time by itself, and its yes has an end
team: tools
owner_team: engineering
priority: high
size: normal
seen: 1
needs_owner: yes
evidence: agents/results/audit-dec30/audit/engineering.json, unsafe items 8 and 14 and finding queue-4 (all confirmed)
paths: agents/orchestrator/scheduler.py, agents/orchestrator/job_auth.py, agents/config/resources.yaml, agents/orchestrator/tests/test_scheduler.py
tests: python3 -m unittest discover -s agents/orchestrator/tests

### What
The owner's yes on a queued job has no end and is not tied to the job: a probe changed a job's command and
commit under a yes a year old and the queue did not hold it. The two kinds that start players have one retry,
so a paid job that failed or ran out of time goes back to waiting and is planned again under the same yes. And
the queue would plan a players job onto a pool machine once a yes and the approval are there, though none has
ever run that way and the kinds' minutes (120, 300) are placeholders.

### Expected outcome
A yes covers the job it was given for, until a day; a paid job that failed waits for the owner; a players job
goes to a pool machine only after one has been measured.

### Proposed change
`owner_yes` carries an end day and a digest of the job's kind, command, commit and ROM, both checked by `held()`;
the players kinds get no retry; `held()` refuses a players kind on a pool slot while the settings say that no
such run has been measured. Each is a rule about paid work: the owner decides.

### Accepted when
- A test for each rule; the probe of the audit is one of them.

## One game has a bound, and a second launcher does not pay for the same games
team: tools
owner_team: engineering
priority: high
size: normal
seen: 1
needs_owner: yes
evidence: agents/results/audit-dec30/audit/engineering.json, findings L-1 (partly, medium), L-4 (partly), L-5 (confirmed)
paths: agents/players/playthrough.py, agents/players/batch.sh, agents/orchestrator/job_auth.py, agents/players/README.md, tests/tools_check.py
tests: python3 tests/tools_check.py
depends_on: TLS-110

### What
Nothing bounds what one game may cost in tokens: the launcher stops a game without progress (two fruitless
sessions, six without progress, 120 minutes of play without progress) and after 400 sessions of 40 turns, and an
authorized job need not name where the games end (`STOP_AT`). A second launcher started by hand on the same
games is refused the run folder but goes on paying for sessions, and its logs take the first one's numbers. And
the bare command the guide gives starts nine Sonnet games to the Hall of Fame, where a round plays one Haiku
game a type.

### Expected outcome
A game cannot cost more than its job says, one game has one launcher, and a command typed by hand must say
which model and which starters.

### Proposed change
A job must name `STOP_AT` and a bound for one game (sessions or tokens); `play()` takes a lock for each run and
skips a run that is held; without `--report`, `playthrough.py` asks for `--model` and `--starters`. How players
are started and bounded is the owner's.

### Accepted when
- Tests with stand-ins for each; the launcher's default in `agents/config/models.yaml` changes with it.

## A replaced machine does not overwrite saved games, and a backup that fails is seen
team: tools
owner_team: engineering
priority: high
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/engineering.json, findings L-3 (partly), L-6 and appr-4 (confirmed) and the verifier's two "missed" of approval and launchers
paths: agents/players/playthrough.py, agents/players/backup.py, agents/players/keep.sh, agents/players/fleet_machine.md, tests/tools_check.py
tests: python3 tests/tools_check.py
depends_on: TLS-132

### What
On a machine that was replaced, the start line begins the games anew, and the next backup writes over the saved
game and the session logs of the same names in `agents/saved_runs` (the old ones remain in git's history only).
The keeper commits whatever is staged, pushes whichever branch is checked out, under a model's name and a
session's link that are fixed in the script, and when its push is refused only a line in its log says so. And a
game that is resumed keeps the ROM it began with, while the job's record names the ROM of today's build.

### Expected outcome
Saved games are not written over by a new game of the same name; a backup that cannot be pushed stops the batch
or is reported where the caretaker looks; a resumed game's record names the ROM it really plays.

### Proposed change
`play()` refuses a run that has a saved game but no run folder and says how to restore it; `keep.sh` commits
only the backup's paths, refuses `dev` and `master`, carries no fixed trailer, and leaves a file the brief tells
the caretaker to look for when a push fails; a resumed run compares its ROM with the job's and refuses or
records the difference.

### Accepted when
- Tests with stand-ins for each. No saved game of the repository is touched by the tests.
- Before the next round of players.

## A round's collection does not call junk comparable
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/engineering.json, findings ev-2, ev-4, ev-6 (confirmed), ev-3 (confirmed, low)
paths: agents/orchestrator/aggregate.py, agents/orchestrator/digest.py, agents/orchestrator/tests/test_aggregate.py, agents/orchestrator/tests/test_digest.py
tests: python3 -m unittest discover -s agents/orchestrator/tests
depends_on: TLS-111

### What
`aggregate.py` takes any text as a commit or a ROM's hash, so games that agree on "x" read as comparable; it
says "comparable: yes" while planned games or jobs are missing; a second row with one run's name in the table of
games silently replaces the first. `digest.py --check` passes when its count of answers differs from the
manifest's.

### Expected outcome
Only 40 hex digits are a commit or a hash, a round with something missing is of unknown comparability, a run
named twice is a fault, and a count that differs fails the check.

### Accepted when
- A test for each that fails on today's scripts; the stored round r4 still collects to the stored manifest.

## The settings check sees a model wherever one can be set
team: tools
owner_team: engineering
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/engineering.json, unsafe item 10 and findings cost-3 (partly), cost-2 (partly)
paths: agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py, .claude/agents/
tests: python3 agents/orchestrator/check_config.py; python3 -m unittest discover -s agents/orchestrator/tests
depends_on: TLS-115

### What
`check_config.py` compares three named launchers, the role files and the guide's table. A model or an effort in
`.claude/settings.json` or `settings.local.json` (also under `env`), or in a script it does not list that passes
`--model` to the `claude` program, gives 0 faults. And no role file says which tools its seat needs: each
withholds the same six, so "changes nothing" is a sentence for every seat that keeps the tools to edit, publish
and message.

### Expected outcome
The check fails for a model or effort set anywhere it does not know, and the seats that only read (the
inspector, the reviewers, QA, the analysts) are given a list of tools, proven by starting each once.

### Proposed change
The check reads the two settings files and every tracked script for a model or an effort given to the `claude`
program; the reading seats get a `tools` line after the seat probe of phase 7 has shown what each is offered.

### Accepted when
- The four probes of the audit each give a fault; the probe of the seats is run again after the `tools` lines.

## The simulator's worker gives up after failures in a row
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: yes
evidence: agents/results/audit-dec30/audit/engineering.json, unsafe item 13 (confirmed); agents/sim/sim.py lines 244-248 and 745
paths: agents/sim/sim.py
tests: uv run tests/play/check_sim.py

### What
When an emulator cannot be started for a reason that does not pass (a full disk, a missing program), the
simulator's worker asks again every five seconds with no count. What ends it is outside it: the queue's limit of
120 minutes. `agents/sim/sim.py` is one of the files whose hash names a set of results, so it is frozen.

### Expected outcome
The worker ends after a number of failures in a row and says why.

### Proposed change
Count failures in a row in `worker()`. The file's hash changes with it, so this waits for the owner and for the
next change that moves the hash anyway.

### Accepted when
- A test with a stand-in emulator that never starts: the worker ends within the count.

## A job for players or the simulator names a commit that dev holds
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/engineering.json, unsafe item 7 (confirmed)
paths: agents/orchestrator/run_job.py, agents/orchestrator/tests/test_run_job.py
tests: python3 -m unittest discover -s agents/orchestrator/tests
depends_on: TLS-121

### What
A pool machine takes the queue from `dev` as GitHub has it at that moment and runs the code of the commit a job
names, wherever that commit is. For a check of a commit that is on its way to `dev` this is meant. For a job
that plays or simulates it means results of a commit that was never reviewed.

### Expected outcome
A job of a kind that makes results for a round runs only on a commit that `dev` holds; a check job may name any
commit.

### Proposed change
A setting for each kind in `agents/config/resources.yaml` (`commit: on dev` or `any`); `run_job.py --slot`
refuses a job whose commit is not in `dev`'s history when its kind says `on dev`.

### Accepted when
- A test for each kind of setting, with a made-up repository.

## A ticket or queue change asks for seconds of checks, not a minute
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/engineering.json, finding gate-5 (partly: the board is compared with the tickets only in the orchestrator's tests)
paths: agents/config/test-routing.yaml, agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py
tests: python3 -m unittest discover -s agents/orchestrator/tests
depends_on: TLS-124, TLS-120

### What
Every push of a ticket file or of the queue's file runs the orchestrator's tests, about 60 seconds, because the
only comparison of the board with the tickets lives there. The always-run checks take 3 seconds.

### Expected outcome
`ticket.py check` compares the board with the tickets itself, and a change of ticket files or of the queue's
file asks for the always-run checks only.

### Accepted when
- A board that lacks a ticket fails `ticket.py check`; `needed()` for a ticket file holds no `orchestrator-tests`.
