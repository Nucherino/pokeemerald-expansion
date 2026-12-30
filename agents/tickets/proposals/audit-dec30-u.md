# The orchestrator, the audit of Dec 30: follow-ups from the reviews of TLS-165, TLS-141 and TLS-182

## The evidence check: the edges its reviewers left open
team: tools
owner_team: engineering
priority: low
size: small
seen: 2
needs_owner: no
evidence: the two reviews of TLS-165 (its Log, Dec 30, commits 53da69d6 and 6cd4320f): each case tried by a reviewer in a made-up clone, on the old script and on the new one
paths: tests/evidence_check.py, tests/tools_check.py, tests/README.md
depends_on: TLS-165
tests: python3 tests/tools_check.py; python3 tests/evidence_check.py

### What
TLS-165 made the evidence check say "not run" for a `dev` it cannot read. Its reviewers tried more damaged
clones than the ticket named and left these as they are:
- A file of `dev` that the check has to read and whose blob is missing ends in a traceback with exit code 1.
  It fails closed, but it is no line a person can act on.
- A named pipe where the ref's file should be makes the check hang, before the change as after it.
- A loose branch `origin/dev/x`, which leaves a folder in the ref's place, gets "not run" with the advice
  `Delete the ref`; the same branch in `packed-refs` passes. The advice does not fit a folder.
- The advice of the "not run" line, `git fetch origin`, creates no `origin/dev` in a clone made with one branch
  only. `git fetch origin dev:refs/remotes/origin/dev` does, in such a clone and in an ordinary one (tried by
  the orchestrator in made-up repositories, git 2.43).
- A line of `packed-refs` damaged into another valid name still reads as no `origin/dev`. No rule can tell that
  line from another branch's; the script's comment says so and its opening text and the README row do not.

### Expected outcome
Every damaged clone a reviewer made ends in one line and an exit code a person can act on, within seconds, and
the advice in that line works in the clone it is given in. What the check cannot see is said where a person reads
what the check does.

### Proposed change
- A missing blob of `dev` is "not run" (exit code 3) with a line that names the file.
- What stands in the ref's place is looked at without being opened, so a named pipe, a socket or a device is one
  more thing that "cannot be read as a commit".
- The advice names the command that creates the ref in every clone, and for a folder says what to remove.
- The opening text and the README row name the damage that is not detected.
- Nothing that fails today passes afterwards, and nothing that says "not run" today passes.

### Accepted when
- A test in a made-up clone for each of the first four points, failing without the change (the pipe's test has a
  time limit of its own); the existing tests pass unchanged.
- `python3 tests/evidence_check.py` prints on the repository what it prints today.

## A file named like a standard module cannot stand beside the gate's scripts unnoticed
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: the review of TLS-141 (its Log, Dec 30, commit c8f0b1eb): with a made-up `agents/orchestrator/json.py` in a clone, `guarded()` asked for no guard and `pre_push.py` itself ended with "module 'json' has no attribute 'loads'"; the orchestrator listed the tracked Python files on the audit's branch and found none named like a module of the standard library outside `app/`
paths: agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py
depends_on: TLS-174, TLS-175
tests: python3 -m unittest agents/orchestrator/tests/test_check_config.py; python3 agents/orchestrator/check_config.py

### What
A Python script run by its path finds the modules beside it before the standard library's. A new file
`agents/orchestrator/json.py` therefore takes the place of `json` for the push gate, the queue, the job runner
and the check of a job's approval, and no guard asks a second party to read it: the guards name files, and the
table's own comment says that a guard does not cover what a guarded script imports. The reviewer's file made the
gate end with an error, which refuses the push. A file written with more care could change what one of those
scripts reads and leave it running.

### Expected outcome
A tracked Python file whose name is that of a module of the standard library is a fault of the settings check,
wherever a script is run from, so it cannot reach `dev` unnoticed.

### Proposed change
- The settings check gains one rule: no tracked `.py` file outside `app/` is named like a module of the
  standard library (Python's own list, `sys.stdlib_module_names`), and no folder that holds scripts has a
  package of such a name. A fault is one line that names the file. The builder says what it does about `app/`
  (the game's build scripts run from there) and why.
- The rule's own script cannot be fooled by the file it looks for: the builder says how (the standard modules it
  needs are loaded before its own folder is put on the path, or the names are compared without importing
  anything from that folder), with a test in a made-up folder that holds such a file.
- TLS-174 makes a change to any scanned script ask for the settings check, so the rule runs at the push that
  adds such a file; this ticket waits for it.

### Accepted when
- Tests in made-up folders, failing without the change: `json.py` beside the scripts, a package folder
  `subprocess/`, and a file beside the rule's own script are each one fault that names the file; a file named
  like no standard module is none.
- On the repository the check ends with 0 faults, and no existing test changes.

## The guard over what approves a paid job also names the scripts that start players
team: tools
owner_team: engineering
priority: low
size: small
seen: 2
needs_owner: no
evidence: the build and the review of TLS-141 (its Log, Dec 30, commit c8f0b1eb): `guarded()` returns nothing for `agents/players/batch.sh` and `agents/players/playthrough.py`; `agents/orchestrator/job_auth.py` says in its own opening text that these still start players for whoever runs them by hand; the orchestrator searched the tracked scripts on the audit's branch: only `agents/players/playthrough.py` and `agents/players/interview.py` start the paid program, and `agents/players/batch.sh` starts the first
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py
depends_on: TLS-141
tests: python3 -m unittest agents/orchestrator/tests/test_routing.py agents/orchestrator/tests/test_pre_push.py; python3 agents/orchestrator/pre_push.py --list --base origin/dev

### What
The guard `approvals` (TLS-141) asks a second party to read a change to the seven files that decide whether a
paid job may start. The play line of `fleet.sh` asks `job_auth.py` and then starts `batch.sh`, which starts
`playthrough.py`; `interview.py` is started beside them. Those three are what in the end starts a session that
costs tokens, and a change to them (a default that is no longer the job's, a start that no longer goes through
the play line) needs no second party's word today.

### Expected outcome
A push that changes a script which starts the paid program asks for the word `approvals`, like a push that
changes what approves the job.

### Proposed change
- The guard `approvals` also names `agents/players/batch.sh`, `agents/players/playthrough.py` and
  `agents/players/interview.py`. The table names them; none of the three is changed.
- A test with the repository's own table that each asks for the guard and that a file beside them (the players'
  README, `agents/players/album.py`) does not.
- The generated page `docs/ops/reference/push-gate-checks.md` is written again by its script at the merge.

### Accepted when
- The test above fails against the table before the change and passes after it; the existing tests pass
  unchanged.
- `python3 agents/orchestrator/pre_push.py --list --base origin/dev` reads the table as whole.
