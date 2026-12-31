# The orchestrator, the audit of Dec 31: follow-ups from QA of batch M and from the reviews of TLS-235, TLS-157 and DOC-035

## A round without games that holds an interviewer's row ends in a traceback, and a caretaker's row may name a machine by an id-like word
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: the review of TLS-235 (Dec 30, its Log): `agents/orchestrator/aggregate.py`, the helper `last_end` in the part that reads `caretakers.json`: with no game in the round and a row for the interviewer's machine it reads the end of an empty list; the same review: a row's `machine` is checked for its form but a word that looks like a session's id is accepted
paths: agents/orchestrator/aggregate.py, agents/orchestrator/tests/test_aggregate.py
tests: cd agents/orchestrator/tests && python3 -m unittest test_aggregate

### What
The collector of a round reads `caretakers.json` (TLS-235). For a round in which no game ran but the file
holds a row for an interviewer's machine it stops with a traceback instead of one true line. And the file's
`machine` field takes any short word, so a session's id could be written into a stored, public file by
mistake.

### Expected outcome
The collector ends such a round with one line that says what is missing, and with the exit code its opening
text names for a faulty input. A row whose `machine` looks like a session's id (or holds anything but a
machine's name as the round's jobs carry it) is refused with a line that names the row.

### Proposed change
`aggregate.py`: the helper returns nothing for a machine without games and the caller says so in one line;
the check of a row's `machine` accepts only a name that one of the round's jobs carries (or the form the
guide gives) and names the row otherwise. Tests in `test_aggregate.py` for both, in made-up rounds.

### Accepted when
- A made-up round with no games and an interviewer's row: one line, the named exit code, no traceback.
- A row whose machine is an id-like word is refused; every stored round still collects as before
  (`aggregate.py --check` on each stored round prints what it printed).

## The simulator's planner can plan a failed or ended share again on the owner's new yes
team: tools
owner_team: engineering
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: QA of TLS-131 and TLS-234 (Dec 31, at 3674d175, their Logs): after a simulator job failed, or its yes ended, `scheduler.py add` refuses the same id ("the queue already has a job"), and `sim_jobs.py` writes the same ids, folders and key for the same plan, so a new entry is refused as the same work unless the plan's file is edited by hand (a new folder, `repeat_on_purpose`); `docs/WORKFLOWS.md` describes the hand edit
paths: agents/orchestrator/sim_jobs.py, agents/orchestrator/tests/test_sim_jobs.py, docs/WORKFLOWS.md
tests: cd agents/orchestrator/tests && python3 -m unittest test_sim_jobs test_scheduler

### What
Since TLS-131 a failed job of a kind that needs the owner's own yes waits for the owner, with no second try.
When the owner then says yes again, the planner cannot write the new entries: it writes the plan that the
queue already holds. The orchestrator must edit the plan's file by hand, which is where mistakes are made.

### Expected outcome
With the owner's new dated yes, one command of the planner writes entries for exactly the shares that failed
or whose yes ended: new ids, result folders of their own, `repeat_on_purpose`, the new yes with its last day.
Shares that are done are never planned again. Nothing is queued by the planner, as now.

### Proposed change
`sim_jobs.py`: an option that names the round and reads the queue for its shares that failed, were stopped or
whose yes ended; for those it writes a plan as described. Without a new yes it writes nothing. Tests in
made-up queues. `docs/WORKFLOWS.md`, "Simulator jobs": the hand edit is replaced by the command. The queue
script is not changed here (its texts are TLS-216's).

### Accepted when
- Made-up queue with one failed and one done share: the plan holds one entry, with a new id and folder, and
  `scheduler.py add` takes it; the done share is not in it.
- Without a yes, or with a yes whose last day is over: nothing is written, one line says why.
- A plan for a round with nothing failed: nothing is written.

## A yes copied to another entry of the same work is held: the digest of a yes names the entry's id
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: QA of TLS-131 (Dec 31, at 3674d175, its Log): `agents/orchestrator/scheduler.py`, NAMED and `digest_of`: the digest covers kind, place, command, commit, ROM, round, what it builds on and the last day, not the entry's id; QA showed a failed `targeted-play` entry p1 and a new entry p2 with p1's yes and digest and the same play line: p2 was handed out; the same for two research entries without a command
paths: agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/lost-slot.json
depends_on: TLS-216
tests: cd agents/orchestrator/tests && python3 -m unittest test_scheduler test_sim_jobs test_run_job test_gate_parts

### What
A yes is tied to "the exact job" by a digest (TLS-131). The digest does not hold the entry's id, so the yes
of one entry stands for a second entry that names the same work. For a failed job that is the second try the
owner ruled out: "a failed paid job waits for you".

### Expected outcome
A yes stands for the one entry it was given for. An entry that carries another entry's yes and digest is
held with a reason that says so. Every yes the planners write still fits its own entry.

### Proposed change
`scheduler.py`: the id joins what `digest_of` covers; `add` writes it so; `yes_fault` names the case. The
stored example `lost-slot.json` and the made-up queues of the tests are written again with the new digest by
the script's own function, never by hand. A queue written before the change: the script says in one line
that its yes must be given again (the real queue holds no waiting job with a yes).

### Accepted when
- Two entries of the same work, the second with the first's yes: the second is held; each with its own: both
  fit.
- The planners' output (`gate_parts.py plan`, `sim_jobs.py`) is taken by `add` and planned as before.
- The replay of the stored example passes.

## After a mistaken fresh start on a replaced machine a restored saved game is never backed up again
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: yes
evidence: QA of TLS-133 (Dec 31, at 3674d175, its Log): the launcher writes a game's facts (`agents/runs/NAME.sessions/facts`, among them when the game began) at a fresh start; `restore` puts the saved game back but leaves those facts; `agents/players/backup.py` then compares the restored game with facts of the other game and refuses every backup as "another game"; nothing is written over; and a game moved back to the ROM it began on drops out of the report of `backup.py`
paths: agents/players/playthrough.py, agents/players/backup.py, tests/tools_check.py, agents/players/README.md
tests: python3 tests/tools_check.py

### What
TLS-133 keeps a replaced machine from writing over saved games. One path is left: a machine starts a game
fresh by mistake, the caretaker notices and restores the saved game. The facts of the fresh game stay, and
from then on the backup script takes the restored game for another one and never backs it up again; a second
loss of the machine would then cost everything played since.

### Expected outcome
After `restore` the facts are the restored game's. The backup script's refusal "another game" names the two
start times, so that a caretaker can see which is which. A game moved back to its first ROM is still listed.

### Proposed change
`backup.py restore` restores or removes the facts file together with the saved game (its own copy in the
backup, if there is one; otherwise the facts are removed and the launcher writes them at the next session
from the saved game). The refusal names both times. Tests with stand-in files only: no real saved game is
read or written. It changes scripts that write saved games: the owner's yes.

### Accepted when
- Stand-in checkout: fresh start by mistake, restore, one more session, backup: the backup is taken.
- The refusal for a truly different game still refuses and names both start times.
- A game back on its first ROM is listed by the report.

## The check that no script imports the simulator's file names two ways it cannot see
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: QA of TLS-213 (Dec 31, at 3674d175, its Log): `tests/tools_check.py`, the class `SimulatorImports`: a string target of `mock.patch("sim.x")` and an `exec` or `importlib` call built from pieces import `agents/sim/sim.py` and are neither faulted nor named among the check's limits; no tracked script does either
paths: tests/tools_check.py, agents/sim/README.md
tests: python3 tests/tools_check.py

### What
Importing the simulator's file starts the simulator. The check of TLS-213 reads every tracked script for an
import of it. Two forms slip through: a patch target given as a string, and an import built at run time.

### Expected outcome
A string target of `mock.patch` (and `patch.object` with the module's name as a string) that names the
simulator's module is a fault. The form that cannot be seen by reading (a name built at run time) is named
as the check's limit where the check is described.

### Proposed change
`tests/tools_check.py`: the class also reads the first argument of the patch calls. One sentence in the
simulator's guide names the limit.

### Accepted when
- A made-up script with `mock.patch("sim.main")` is faulted; the repository's scripts give no fault.
- The guide names the limit.

## The push gate's script has a word that asks for every check
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: the review of DOC-035 (Dec 31, its Log): the owner's rule "a release needs all 19 checks passed" (Dec 30, 20:01 UTC) is written in `docs/WORKFLOWS.md`, "Release"; `agents/orchestrator/pre_push.py` runs the checks the changed paths ask for, and every check only when a path no rule knows is among them or the base is older than the gate's table; no word of the script asks for all of them
paths: agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py, docs/WORKFLOWS.md
tests: cd agents/orchestrator/tests && python3 -m unittest test_pre_push test_routing

### What
The owner ruled that `master` gets a push only when all 19 checks passed at its commit. The script can be
asked for one check or for those the change needs, not for all. Whoever releases must run 19 commands or
trust that the table asks for all.

### Expected outcome
One word of the script (for example `--all`) runs or lists every check of the table for the commit, in the
table's order, with the same records as now, and the gate for a push to `master` asks for all of them
whatever the changed paths are. Nothing that is asked today is asked less.

### Proposed change
`pre_push.py`: the word, for the run and for `--list`; `--gate` with the ref of `master` asks for every
check. Tests in made-up repositories. `docs/WORKFLOWS.md`, "Release", names the word. It is a change of the
gate's script: a second party's word at the landing (the guard `gate`).

### Accepted when
- Made-up repository, a change of one document: `--list` names the few checks, `--all --list` all of them,
  and `--gate` for `master` refuses the push while one check has no passed record.
- For `dev` every case of the existing tests gives the same result.

## An authorized players' job carries a digest of its settings
team: tools
owner_team: engineering
priority: normal
size: normal
seen: 1
needs_owner: yes
evidence: the build and review of TLS-157 (Dec 31, its Log): a setting of an authorized play job (the Badge its games end at, the model, the token bound) changed in `agents/orchestrator/authorized_jobs.json` after the owner's yes is noticed by no script at run time: `job_auth.py` checks the entry's form, `scheduler.py authorize` writes no digest into it; what notices the change is the push gate's guard `approvals` on the way to `dev`; and the comment in `agents/players/fleet.sh` (the play branch, about line 52) "job_auth.py lets none of them fall to a default" no longer holds for the Badge
paths: agents/orchestrator/job_auth.py, agents/orchestrator/scheduler.py, agents/orchestrator/tests/test_scheduler.py, tests/tools_check.py, agents/players/fleet.sh, docs/WORKFLOWS.md
depends_on: TLS-216
tests: cd agents/orchestrator/tests && python3 -m unittest test_scheduler; python3 tests/tools_check.py

### What
The owner's yes for a players' job names its settings: which games, which model, the token bound for one
game, where the games end. The entry in the authorized list holds them, but nothing ties the yes to them:
the same entry with other settings is run. Today only the second party's word at the push to `dev` stands
between a changed entry and a machine.

### Expected outcome
`scheduler.py authorize` writes a digest of the entry's settings beside the owner's words; the play line
refuses an entry whose settings no longer fit its digest, with a line that says so. An entry without a
digest is refused. The list on `dev` is empty, so no entry has to be written again.

### Proposed change
`scheduler.py authorize` and `job_auth.py`: the digest (over the settings, the games, the commit, the ROM
and the last day) is written and checked; `fleet.sh`: the one comment is put right. Tests with made-up
lists. It changes what authorizes a players' job: the owner's yes.

### Accepted when
- A made-up entry whose Badge, model, bound or games are changed after `authorize`: the play line refuses.
- An entry as written by `authorize` runs the stand-in as before.
- No real list is written; no player runs.

## The player's last message fits a job that ended at a Badge
team: tools
owner_team: player-experience
priority: low
size: small
seen: 1
needs_owner: no
evidence: the review of TLS-157 (Dec 31, its Log): a game whose job ends at a Badge is `done` like one that reached the Hall of Fame, and the play tools' last message to the player (`agents/mcp/play/books.py`, the text that asks for "a review of the whole game") asks for a review of the whole game also when only a part was played
paths: agents/mcp/play/books.py, tests/play/check_play.py
tests: uv run tests/play/check_play.py

### What
Since TLS-157 a players' job may end its games at a Badge. The player is then asked to review "the whole
game", which it has not played; its answer would be read as a judgment of parts it never saw.

### Expected outcome
A game that ended at a Badge short of the Hall of Fame is asked for a review of what it played, and the
message names how far that was. A game that reached the Hall of Fame gets the message it gets now, word for
word.

### Proposed change
`books.py`: the last message is worded from where the game ended (the text that begins "RUN OVER"). A step
for both cases in the play tools' check (`tests/play/check_play.py`, which needs the built ROM).

### Accepted when
- The message for a game ended at Badge 3 names the three Badges and does not say "whole game".
- The message for a Hall of Fame game is unchanged, byte for byte.
