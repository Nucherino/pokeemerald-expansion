# The orchestrator, Dec 31, 2026: what the last two tool tickets of the day left behind

## The playing machine's brief says what to do with a game that is on another ROM than its job's

team: docs
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: no
evidence: the reviewer of TLS-233 (Dec 31, its fifth finding); agents/players/fleet_machine.md, steps 3 and 4: since TLS-233 the launcher gives a game on another ROM no session and leaves its status as it was (usually `playing`); by step 3 a launcher that ends with games unfinished counts as dead, and the machine would report and wait instead of closing its round
paths: agents/players/fleet_machine.md
tests: python3 tests/docs_check.py

### What

Under a job, a game on another ROM than the job's gets no session (TLS-233). It stays `playing` in the table that the machine's brief tells
its session to look at. Step 3 of the brief reads a launcher that has ended with such a game unfinished as a launcher that died, so the
machine would wait for the orchestrator and never save, make its sheets and push.

### Expected outcome

The session on a playing machine closes its round, leaves the refused game alone, and names it with the launcher's line in its last report.

### Proposed change

Two sentences at the start of step 4: such a game counts as ended for steps 3 and 4; it is neither moved nor started; it is named with
its line in the last report.

### Accepted when

- The brief says so in step 4, and step 3 does not say the opposite.
- `python3 tests/docs_check.py` finds nothing.

## Two sentences of the interviewer's guide have no test: the pause under `--once`, and a changed fault said again

team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: QA of TLS-291 (Dec 31, commit 262395a2): with `--once` made to set EVERY = 0 all 38 tests of the class Interviewer and check_interview() still pass; with `UNREADABLE.get(name) != repr(error)` made to `name not in UNREADABLE` too. Both behaviours hold today, tried by hand
paths: tests/tools_check.py
tests: python3 -m unittest tests.tools_check.Interviewer

### What

The players' guide says that `agents/players/interview.py --once` keeps the pause of twenty minutes for a game, and that a game's data that
cannot be read is said again when the fault changes. Both are true, and no test would notice if they stopped being true. The first one is
about money: each call is paid.

### Expected outcome

A change that loses one of the two fails a test.

### Proposed change

One case more in two tests of the class Interviewer.

### Accepted when

- A run asked five minutes ago gets no call with `--once`, one asked twenty-one minutes ago does; the test fails when `--once` takes the pause away.
- An unreadable game whose fault changes is said a second time; the test fails when only the game's name is remembered.
