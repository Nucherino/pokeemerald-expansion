# The orchestrator, the audit of Dec 30: from an accident on the orchestrator's machine and from five reviews

## A command that works through a folder: one rule in the teams' guide and in every role file
team: tools
owner_team: engineering
priority: high
size: small
seen: 1
needs_owner: yes
evidence: the ledger of the audit, section 10, 18:38:53 to 18:39:20 UTC (Dec 30): a coder's probe script failed on a relative path and its later lines ran `chmod -R u+rwX`, as root, in the parents of its scratch folder up to the machine's root; by the entries' change times the command went through nearly all of the main checkout, 838,004 entries of the worktrees' folder, /root, /tmp and most of /usr; no tracked file changed (every worktree's `git status` was empty) and the evidence check was clean; TLS-195's Log (the builder's own report and the orchestrator's note)
paths: agents/teams/README.md, .claude/agents/coder.md, .claude/agents/senior-coder.md, .claude/agents/code-reviewer.md, .claude/agents/qa-release.md, .claude/agents/doc-keeper.md, .claude/agents/team-lead.md, .claude/agents/analyst.md, .claude/agents/artist.md, .claude/agents/inspector.md, agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py
tests: python3 agents/orchestrator/check_config.py; cd agents/orchestrator/tests && python3 -m unittest test_check_config; python3 tests/docs_check.py

### What
Every agent on the orchestrator's machine works as root, beside every other agent's worktree and the one
`.git` they all share. Nothing but its brief keeps a command of its own inside its folder. On Dec 30 a coder's
cleanup line, written with a relative path after a step that had failed, changed file modes from the machine's
root down. It did no harm that was found: root is not bound by the bits it added, git saw no change, and the
frozen files were intact. A line of the same shape with `rm -r` would have removed the repository, every
worktree and the session's records. Since then the orchestrator's launch texts carry a rule; a role file does
not, so an agent started without such a text does not have it.

### Expected outcome
Every seat that may run commands has the rule in its own role file, in the same words, and the teams' guide
says it once for people. The settings check faults a role file that lacks it, so it cannot be dropped silently.

### Proposed change
One paragraph, the same in each role file under `.claude/agents/` and in `agents/teams/README.md`: a command
that works through a folder and everything below it (`chmod -R`, `rm -r`, `find` with `-delete` or `-exec`,
`git clean`) is run only with an absolute path that begins with the agent's own scratch folder or worktree,
after `test -d` on that path; never with a relative path, a variable that could be empty, or after a `cd`
whose failure the line does not stop at; a script of several lines begins with `set -eu`; a command that
changed something outside the agent's own folders is reported first, with the command and the time.
`agents/orchestrator/check_config.py`: one rule more, a role file without that paragraph is a fault.
It changes what every seat is told and adds a rule to the settings check: the owner's yes.

### Accepted when
- Each role file and the teams' guide hold the paragraph; the settings check names a role file from which it
  is taken out (a test in a made-up repository), and gives 0 faults on the repository.
- No other line of a role file changes: not its model, its effort, its tools or its turns.

## No script imports the simulator's file: importing it starts the simulator
team: tools
owner_team: engineering
priority: high
size: small
seen: 1
needs_owner: no
evidence: `agents/sim/sim.py` ends with a bare `main()` (its last line) and has no `if __name__ == "__main__":`; the merge reviewer of Dec 30 (its report in the ledger of the audit, section 10, 19:01 UTC) imported the file in a try script and the simulator started, stopping at the missing ROM in a checkout without a build; `sim.py`'s options: without arguments it fights every boss and type and writes `agents/results/sim.csv` and `agents/results/summary.csv`; `sim.py`, `settings_of()`: a run's configuration hash holds the sha1 of `sim.py` itself, so one changed line of the file makes every later run another configuration; `tests/evidence_check.py`, `FILES`: the file must keep its bytes; `git grep` on Dec 30: no tracked Python file imports it (`agents/orchestrator/run_job.py` says of its own copy of the settings' names: "Not imported")
paths: tests/tools_check.py, agents/sim/README.md
tests: python3 tests/tools_check.py; python3 tests/docs_check.py

### What
Importing `agents/sim/sim.py` runs the simulator. A test, a try script or a tool that imports it to read one
of its tables starts a run: in a checkout with a built ROM that is a full run with six emulators that writes
into two stored result files, beside whatever else the machine does (CLAUDE.md, rule 2), with no lock, no job
and no yes of the owner. On Dec 30 it happened in a checkout without a build and stopped at once. The usual
cure, a guard in the file's last line, is not free here: the file is frozen, and its own bytes are part of
every run's configuration hash, so the guard would make every later run a new configuration that cannot
continue or be compared with the stored ones. That cure is the owner's (the audit's questions, page 3).

### Expected outcome
No tracked script imports the simulator's file, a check says so on every push that touches a script, and the
simulator's guide says why. `agents/sim/sim.py` keeps its bytes.

### Proposed change
`tests/tools_check.py`: one check more: every tracked Python file outside `app/` is read for an import of the
module `sim` (`import sim`, `from sim import`, or loading `agents/sim/sim.py` by its path), and one that has
it is a fault with the file's name and line. `agents/sim/README.md`: two sentences where the scripts are
listed: the file runs when imported, so it is started as a command and never imported; what another script
needs from it, it copies with a comment (as `run_job.py` does). Nothing under `agents/sim/` but the guide
changes.

### Accepted when
- A made-up script that imports the module (each of the three ways) is a fault with its name and line; the
  repository gives no fault.
- `git diff` shows no change of `agents/sim/sim.py` or of any other fingerprinted file; the evidence check is
  clean.

## The page of the ticket states also follows the rule that says what a document is
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: TLS-172's Log (Dec 30): the reviewer's note and the orchestrator's decision (2); `agents/orchestrator/reference.py` keeps a fingerprint of `ticket.py`'s `move()` (`MOVE_SHA256`) and of `set_field()`, not of `documents_only()` or of the lists it reads; `docs/ops/reference/ticket-states.md` says which tickets close without QA's `ready`
paths: agents/orchestrator/reference.py, agents/orchestrator/tests/test_reference.py, docs/ops/reference/ticket-states.md
tests: cd agents/orchestrator/tests && python3 -m unittest test_reference test_tickets; python3 agents/orchestrator/reference.py --check

### What
Since TLS-172 a ticket closes without QA's `ready` only when every one of its paths is a document or a record,
and `documents_only()` in `agents/tickets/ticket.py` says what those are. The generated page of the ticket
states repeats that in a sentence. The script that writes the page notices a change of `move()` by its
fingerprint; a change of `documents_only()` or of its lists would leave the page's sentence stale, and no
check would say so.

### Expected outcome
A change of what counts as a document or a record makes `reference.py --check` fail until the page's sentence
has been read again and the fingerprint renewed, as it does for `move()` today.

### Proposed change
`agents/orchestrator/reference.py`: one fingerprint more, over `documents_only()` and the names it reads, with
its row in the test that holds the fingerprints to the code (`test_reference.py`). The page itself changes only
if its sentence is found untrue when read against the function. No rule of the ticket tool changes.

### Accepted when
- A changed `documents_only()` (a made-up edit in a test) makes the check fail with a line that names it.
- On the repository: "6 reference pages checked, 0 differ".

## The players' machine brief sends no message, and the pool brief says what to do when a push is refused
team: docs
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: DOC-033's Log (Dec 30): its writer, its reviewer and the orchestrator's decisions (1) and (2); `agents/players/fleet_machine.md` tells a machine to report with `send_message` to `@parent` at the end of its games and when something is broken; `agents/orchestrator/WORKER.md`, since DOC-033: "It never calls a tool that sends a message", and its step 4 pushes `still-running.json` without saying what follows a refused push
paths: agents/players/fleet_machine.md, agents/orchestrator/WORKER.md, docs/WORKFLOWS.md
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; python3 tests/tools_check.py

### What
A pool machine given a players job is sent by `WORKER.md` to `agents/players/fleet_machine.md`, which asks for
a message to the orchestrator; `WORKER.md` forbids one, because such a message waits in the machine's own
session for a permission and does not arrive (Dec 30, the five check machines). No players job is given to a
slot today, so the two texts have not met. And `WORKER.md`'s step 4 does not say what the machine does when
the push of `still-running.json` is refused.

### Expected outcome
The two briefs agree: the branch is the report, and the machine says how its games ended as the last words of
its own session. Step 4 names what follows a refused push. Nothing about how players are started changes.

### Proposed change
`agents/players/fleet_machine.md`: its reporting steps written as DOC-033 wrote the pool brief's.
`agents/orchestrator/WORKER.md`, step 4: one sentence for a refused push (as step 5 has for the record's).
`docs/WORKFLOWS.md`: only if a sentence there says a players' machine reports by message. Sentences only.

### Accepted when
- Following `fleet_machine.md` from its first line: no path ends in a message being sent.
- No script, test or setting changes; the tools' tests that read the brief pass unchanged.

## The guard over the build's files: the data file and the scripts that the build turns into rules or runs
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: yes
evidence: TLS-199's Log (Dec 30): the builder's and the reviewer's notes and the orchestrator's decision (4); `app/audio_rules.mk` turns each line of `app/sound/songs/midi/midi.cfg` into a make rule and its options; the build runs `app/check_history.sh` and Python under `app/tools/`; `agents/config/test-routing.yaml`, the guard `gate-inputs`, names make files only
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md, docs/WORKFLOWS.md
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing test_pre_push test_reference; python3 agents/orchestrator/reference.py --check

### What
Since TLS-199 a push that changes a make file of the game's build needs a second party's word. A line of
`app/sound/songs/midi/midi.cfg` becomes a make rule with its options, and the build runs a shell script and
Python tools of the repository: a change of one of these can change what the build does as a make file can,
and needs no second party's word.

### Expected outcome
The owner decides how far the guard reaches: the list of music (`midi.cfg`) changes whenever a song is added,
so a guard on it asks a second party's word for ordinary game work.

### Proposed change
One of three, the owner's choice: the guard also names `midi.cfg` and the scripts the build runs; or only the
scripts (not the music list); or nothing changes and the limit stays written in `docs/WORKFLOWS.md`.

### Accepted when
- The chosen files are in the guard and a test finds them from the build's own files, or the limit is
  written where the guard is described.
- No path asks for fewer checks or guards than before.
