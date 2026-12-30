# The orchestrator, the audit of Dec 30: follow-ups from the reviews, QA and the fourth landing's guard readers (Dec 30, 20:40 to 21:20 UTC)

## Two sentences of the commands document say more than the scripts do
team: docs
owner_team: documentation
priority: low
size: small
seen: 1
needs_owner: no
evidence: QA of batch K (three QA agents at `38e95653`, Dec 30), its notes on TLS-205 and TLS-193; `docs/WORKFLOWS.md`, the bullet on `builds_on` ("Of the job's own settings `run_job.py` checks only the ROM") and the row of a file in `.claude/` (YAML's reader "can read each of those heads"); `agents/orchestrator/run_job.py`, `builds_on_fault()`; `agents/orchestrator/check_config.py`, `head_of()`
paths: docs/WORKFLOWS.md
tests: python3 tests/docs_check.py; python3 agents/orchestrator/reference.py --check

### What
Two sentences of `docs/WORKFLOWS.md` read wider than the code. The bullet on a job that builds on earlier
files says that of the job's own settings `run_job.py` checks only the ROM: since TLS-203 and TLS-205 it also
refuses a top-up whose mode is not the controlled one or that names a settings file. The row of the settings
check says that YAML's reader can read each head of a role, command or skill file: a head without its closing
`---` line is never given to that reader.

### Expected outcome
Both sentences say what the scripts do, no more.

### Proposed change
Reword the two sentences from the code as it is on the day (read `builds_on_fault()` and the refusals around
it; read `head_of()` and where the YAML reader is called). No other sentence changes.

### Accepted when
- Each reworded sentence names the function that shows it, and a reviewer that did not write it finds it true.
- `tests/docs_check.py` and `reference.py --check` pass.

## The settings check: a binary tag written with a percent escape, and ways to hide the folder rule's paragraph
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: QA of batch K, its note on TLS-193 (a tag written `!!%62inary` is the binary tag to YAML's reader and is not matched by the check's own search); the code review of TLS-212 at `119afde3` (Dec 30), its notes on `paragraphs()`: an HTML block such as `<div hidden>`, a code fence with a closer Markdown does not accept, and an indent of two spaces and a tab still count as holding the paragraph; "begins with your own scratch folder" can be read as a prefix of a name
paths: agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py
depends_on: TLS-212
tests: cd agents/orchestrator/tests && python3 -m unittest test_check_config; python3 agents/orchestrator/check_config.py

### What
Two narrow gaps of `agents/orchestrator/check_config.py`. A head of a role file that carries the binary tag
with a percent escape (`!!%62inary`) is read by YAML as binary, and the check's own search for the tag does
not see it. And the rule that every role file holds the paragraph on commands that work through a folder
counts a paragraph that an agent would not be shown as such: inside an HTML block, inside a code fence that
stays open, or behind an indent of spaces and a tab.

### Expected outcome
The check faults both. Nothing it faults today passes.

### Proposed change
Normalise a tag's percent escapes before the search for the binary tag. In `paragraphs()`, do not count text
inside an HTML block or after a fence that was never closed, and treat a tab in an indent as Markdown does.
The paragraph's own words stay as the owner approved them (TLS-212).

### Accepted when
- Tests in made-up repositories: each of the four forms is a fault; the repository as it is gives five lines
  that end "0 faults".
- Old script against new over one case of each older kind of fault: the same lines and exit codes.

## The lock script's last small points: a full disk at the first write, a record without a session, a shell of another checkout
team: tools
owner_team: engineering
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: the two code reviews of TLS-127 (accepted at `4b06b6ca`, Dec 30) and the review of its documents at `d756d139`: `agents/orchestrator/locks.py`, `run()` (its `finally` with `leave()`; the first write of the holders file in `acquire()` is not caught; the line that begins "no locks:" adds "and what it left running was stopped" also when programs are alive), `starting()` (matches a shell, `setsid` or `nohup` by the job's id alone, whatever its checkout), `alive()` (a survivor in a detached program's session that is not itself in the kind's list is not counted), the opening text of the file
paths: agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py
depends_on: TLS-127
tests: cd agents/orchestrator/tests && python3 -m unittest test_locks test_scheduler test_run_job

### What
Five points that the reviews of TLS-127 read from the code and none of which that ticket had to solve. (1) A
full disk at the first write of the holders file ends `run` in a traceback, not in one true line. (2) When
`bind` failed and the command also cannot be stopped, the record that `leave()` keeps has no session, so the
holder reads as gone while the command runs: two rare faults at once. (3) `starting()` knows a starting shell
by the job's id alone and stops its whole session, whatever checkout it belongs to. (4) The line "no locks:"
says that what was left running was stopped also when something is still alive. (5) A program that survives in
a detached program's session but is not in the kind's list is not counted, so the next job takes the holder
over. The opening text of the file says the locks stay held in cases (2) and (5), where they are not.

### Expected outcome
Each of the five either holds the lock or says in one true line what it left, and the file's opening text says
what the code does.

### Proposed change
Catch the first write like the later ones. Keep the command's process id in the record when `bind` fails, so
that `alive()` can still see it. Let `starting()` also ask for this checkout's lock folder in the shell's
environment before it counts it. Word the "no locks:" line from what `stop` returned. Count every live program
of a session that a detached program of the job leads. Then correct the opening text.

### Accepted when
- A test for each point in made-up lock folders that fails on the script before.
- The tests of TLS-127 pass unchanged; old script against new: no holder that was held is free now.

## Tests that make a queue leave no lock file in the machine's real lock folder
team: tools
owner_team: engineering
priority: low
size: small
seen: 2
needs_owner: no
evidence: the builder of TLS-127 (Dec 30): about 1,159 leftover `queue-*.lock` files in `~/.cache/monotype-locks`; counted by the orchestrator on Dec 30 at 21:30 UTC: 1,192; `agents/orchestrator/scheduler.py`, the queue's lock file is `queue-` and twelve hex digits of the checkout's path, in the machine's lock folder; tests of `agents/orchestrator/tests/` that make a queue in a made-up repository do not set a lock folder of their own
paths: agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_run_job.py, agents/orchestrator/tests/test_sim_jobs.py, agents/orchestrator/tests/test_gate_parts.py
tests: python3 -m unittest discover -s agents/orchestrator/tests

### What
Every test that makes a queue in a made-up repository takes the queue's lock in the machine's real lock
folder, under a name made from the made-up path, and the file stays. A run of the folder leaves a few dozen;
the machine held 1,192 on Dec 30. They are empty and hold nothing, but they are files outside the test's own
folder, which the tests' own rule forbids, and they bury the two files a person looks for there.

### Expected outcome
A run of the orchestrator's tests leaves the machine's lock folder as it found it.

### Proposed change
The tests' helpers that build a made-up repository set `MONOTYPE_LOCKS` to a folder inside it for everything
they start. One test counts the real folder's files before and after a queue is made. The files that are there
are left alone by the tests: removing them is a line in the commands document for a person to run when no job
holds a lock.

### Accepted when
- The new test fails before the change and passes after it.
- `ls ~/.cache/monotype-locks | wc -l` is the same before and after a run of the whole folder.

## A result file that was swapped or deleted is named in the round's faults, and a branch given twice is read once
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: the code reviews of TLS-143 (accepted at `c3786953`, Dec 30): `agents/orchestrator/aggregate.py`, `results_of()` and `own_file()` (a result file swapped for a link to other bytes, or deleted, fails the job but is not listed in `faults`), `main()` and `from_branches()` (the same branch given twice writes its fault twice), `results_from_branch()` (a differing file is no fault when the record here has the branch's name but other content), the opening text ("what --check says" where the exit code is meant); `agents/orchestrator/run_job.py`, `record_can_be_kept()` (a run killed between making and removing its `.part` file leaves an untracked file)
paths: agents/orchestrator/aggregate.py, agents/orchestrator/run_job.py, agents/orchestrator/tests/test_aggregate.py, agents/orchestrator/tests/test_run_job.py
depends_on: TLS-143
tests: cd agents/orchestrator/tests && python3 -m unittest test_aggregate test_run_job test_scheduler test_sim_jobs

### What
Five small points left by the reviews of TLS-143. None lets a round read complete that is not. A swapped or
deleted result file fails its job without a line in `faults`. The same branch named twice doubles its fault. A
differing file passes when the record here was edited by hand under the branch's name. The collector's opening
text says "what --check says" where it means the exit code. A killed run can leave a `.part` file that makes
the next run of a kind that reads everything refuse.

### Expected outcome
Each fault is named once, where a reader looks for it, and a leftover `.part` file of the job's own is removed
before the whole-checkout test.

### Proposed change
List the swapped or missing file in `faults` with its job. Read each branch once. Compare the record's content
with the branch's, not only its name. Reword the opening text. Remove the job's own stale `.part` file first.

### Accepted when
- A test for each point in made-up rounds that fails before.
- The stored round `audit-dec30-sim` still reads with `--check` as it does today.

## At `add`, the files a simulator job builds on are looked at
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: the fourth landing's guard reader (a QA agent, Dec 30, over `27f8bf6a..c21b6ed7`): in a made-up queue a simulator job with a made-up sha1 in `builds_on` and another key is accepted beside an identical job and reads "may start"; `agents/orchestrator/scheduler.py`, `builds_on_fault()` and `same_work()`; `agents/orchestrator/run_job.py` refuses it only on the machine, after a pool session would have been started; the job still needs its dated yes and the approval that covers its kind
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py
depends_on: TLS-131
tests: cd agents/orchestrator/tests && python3 -m unittest test_scheduler test_run_job test_sim_jobs

### What
Since TLS-151 two simulator jobs with the same command, commit and ROM are not the same work when the files
they build on differ. `add` does not look at those files, so a sha1 that names no file gets a second identical
job past the refusal; the job's machine refuses it later, after a session was paid for.

### Expected outcome
`add` refuses a job whose `builds_on` names a file that the job's commit does not hold with that content.

### Proposed change
In `builds_on_fault()`, read each named file from the job's commit and compare its sha1 with the one the job
gives; a missing file or another content is a fault at `add`.

### Accepted when
- Tests in a made-up queue: a made-up sha1 is refused at `add`; a true one is accepted as today.
- Old script against new: nothing that was refused is accepted.

## A game's carried total survives a cut-short state file and a restore without a save, and a held game keeps its row
team: tools
owner_team: player-experience
priority: normal
size: normal
seen: 1
needs_owner: yes
evidence: the code review of TLS-132 at `cc4f3af6` (Dec 30), its notes: `agents/players/playthrough.py`, `used_before()` (a cut-short `status.json` leaves only this machine's logs to count), `report()` (a launcher that skips a held game and plays another rewrites `agents/results/playthrough_runs.csv` without the held game's row), `WRITTEN_DOWN` (the launcher needs Linux's `/proc` and no line of the file's head says so); `agents/players/backup.py`, `restore()` (a game without `game.sav` is not restored and then counts from 0 although its saved `status.json` holds the total)
paths: agents/players/playthrough.py, agents/players/backup.py, tests/tools_check.py
depends_on: TLS-133
tests: python3 tests/tools_check.py; cd agents/orchestrator/tests && python3 -m unittest test_scheduler

### What
The bound for one game (TLS-132) rests on a total that is kept in the game's `status.json`. Three ways are
left in which a game can begin its bound again or lose its line in the table: a state file cut short, a game
that is restored on another machine without a saved game, and a second launcher that rewrites the table while
another holds the game. The file's head does not say that the launcher needs Linux.

### Expected outcome
A game's total is never lower after a restart, a restore or a cut-short file than what its sessions used, and
the table keeps a row for every game that has one.

### Proposed change
Write the total through a temporary file and a rename, and keep the last good value beside it. Let `restore()`
bring back the saved `status.json` total also for a game it starts anew. Let `report()` keep the rows of games
it did not play. Say in the file's head what the launcher needs.
It changes the players' launcher and the script that saves and restores games: the owner's yes for those two
scripts, as for TLS-133. Tests use stand-in files; no real saved game is read or written.

### Accepted when
- Tests with stand-ins for each of the three ways that fail before.
- No test reads or writes a file under `agents/saved_runs/` or `agents/mcp/saves/`.

## Which files under the stored results count as records when a ticket closes
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: yes
evidence: the fourth landing's guard reader (a QA agent, Dec 30): `agents/tickets/ticket.py`, `documents_only()` and `RECORDS`: everything under `docs/`, `agents/results/` and `agents/tickets/proposals/` counts as a record whatever its ending, and `agents/results/` holds scripts (`agents/results/calibration_ctl/topup1/*.sh`); the owner's page, point 34 (which tickets close on the reviewer's word), still open
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py
depends_on: TLS-180
tests: cd agents/orchestrator/tests && python3 -m unittest test_tickets; python3 agents/tickets/ticket.py check

### What
Since TLS-172 a ticket closes only on QA's "ready", except where every path is a document or a record. The
tool counts every file under the stored results as a record, scripts among them. Those scripts are held still
by the evidence check today, so no such ticket can land; the rule itself is wider than it reads.

### Expected outcome
The owner decides, with point 34, whether a script under the stored results counts as a record for closing.

### Proposed change
Three options. A, best practice and heavily recommended: under `agents/results/` only files with a data or
text ending count as records (`.md`, `.json`, `.csv`, `.gz`, `.txt`, `.png`); anything else needs QA. B: the
rule stays and the tickets' guide says that the evidence check is what holds such scripts. C: nothing under
`agents/results/` counts as a record for closing: every such ticket needs QA.
It changes which tickets may close without QA: the owner's.

### Accepted when
- The owner's dated yes names the option.
- A or C: tests in made-up ticket folders show the new refusal; `ticket.py check` on the repository: 0 faults.

## The script that writes the reference pages is under a guard of the push gate
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: yes
evidence: QA of batch K (Dec 30), its note on TLS-214: `agents/orchestrator/reference.py` is under no guard of `agents/config/test-routing.yaml`; only its test file is, through the guard `test-folders`; the script writes six pages under `docs/ops/reference/` that people read as the tools' own words, among them the table of the gate's checks and the ticket tool's states
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md
depends_on: TLS-218
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing test_reference test_pre_push; python3 agents/orchestrator/reference.py --check

### What
A change of `reference.py` can make a generated page say something other than the tool it describes while
`--check` still reports "0 differ", because the check compares the pages with what the script writes, not with
the tools. Such a change needs no second party's word today.

### Expected outcome
The owner decides whether a change of the script asks a second party's word at a landing.

### Proposed change
Three options. A, best practice and heavily recommended: `reference.py` joins the guard `check-scripts`. B: it
stays outside, and its tests gain one case a page that pins a sentence of each page to the tool's own text.
C: nothing.
A adds a file to a guard of the gate's table: the owner's.

### Accepted when
- The owner's dated yes names the option.
- A: `pre_push.py --list` names the guard for a change of the script; old table against new: no path asks for
  fewer checks or guards.
