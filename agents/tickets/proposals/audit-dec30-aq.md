# The orchestrator, the audit of Dec 30: from the owner's answers of 19:29 to 20:21 UTC and from one review

## The spending approval says what the owner decided: checks in parts with no end day, a paid round by its own entry
team: tools
owner_team: engineering
priority: high
size: hard
seen: 1
needs_owner: yes
evidence: the ledger of the audit, section 4, rows O66, O82, O83 and O85 (the owner's words of Dec 30, 20:00 to 20:15 UTC); `agents/config/resources.yaml`, `spending.covers`: one list of kinds, one number of machines (5) and one last moment (2026-12-31T19:00:00Z) for everything; `agents/orchestrator/job_auth.py`, `covers_fault()` and `spending_fault()`: a covered kind is covered until that one moment, and a moment is required; `agents/orchestrator/scheduler.py`, `held()`: a job for a pool slot is held when as many slots are in use as `spending.covers.machines`, whatever the job's kind
paths: agents/orchestrator/job_auth.py, agents/orchestrator/scheduler.py, agents/config/resources.yaml, agents/orchestrator/reference.py, docs/ops/reference/approvals.md, agents/orchestrator/tests/test_scheduler.py, agents/orchestrator/tests/test_reference.py, tests/tools_check.py, docs/WORKFLOWS.md, docs/ops/how-to/14-escalate-owner-gated-work.md
depends_on: TLS-131
tests: cd agents/orchestrator/tests && python3 -m unittest test_scheduler test_reference test_run_job test_sim_jobs; python3 tests/tools_check.py; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py

### What
On Dec 30 the owner decided three things the approval's file cannot say. A long check is always run in parts on
up to five check machines, with no end day and without asking again. A simulator job or a player round still
starts only on the owner's own yes for that job; once that yes is given, splitting the job across machines
needs no second yes. And a very large simulator job or player round is not held to five machines: it may use
as many as are allowed. The file has one end day for everything (Dec 31, 19:00 UTC, after which no check
machine may start), one number of machines for everything, and one list in which a simulator's kind stands
beside the checks. After the end day the next session could not split the story check without a change of
the approval, and a large round could not be given more than five machines without lifting the number for
the checks as well.

### Expected outcome
The approval has two parts that the tools read. The first covers the script-only checks: their kinds, five
machines at once, and either a last moment or the words that there is none. The second is a list with one
entry for each paid round the owner said yes to: its name, its kinds, how many machines it may use at once,
its last moment, the day and the owner's words. A paid job is covered only by an entry that names its round.
Nothing that is refused today is allowed by the new form alone: every entry of the second part is written
from a dated yes of the owner and reaches `dev` as a reviewed change with a second party's word (the guard
`approvals`).

### Proposed change
`agents/orchestrator/job_auth.py`: `spending.covers.until` may be a moment, as now, or the words `no end day`;
the words are a fault unless every covered kind is a script-only check (a kind that needs no model, is no
simulator's kind and no idle work). A new optional list `spending.rounds`: each entry has `round`, `kinds`,
`machines` (1 to `pool.slots`), `until` (a moment, required), `approved_on` and `owner_words`; an entry with a
kind that `covers` also names, with an unknown kind, or without one of its fields is a fault.
`spending_fault()` takes the job's round: a kind in `covers` is judged as now; any other kind is covered only
by an entry that names the job's round and kind, until that entry's moment. `scheduler.py`, `held()`: the
slots in use are counted for the part that covers the job, the checks against `covers.machines` and a round's
jobs against that round's `machines`. An approval in today's form, with a moment and without `rounds`, reads
as today, so every test that builds one stays as it is. `agents/config/resources.yaml`: the checks' part
names the seven script-only kinds, five machines and `no end day`, with the owner's words of Dec 30;
`sim-share` leaves that list, and the one simulator job the owner approved (one cloud machine, until Dec 31
19:00 UTC) is an entry of `rounds` while it is still to run, or no entry once it has run. `reference.py` and
its generated page show both parts. No player and no simulation is started by this ticket, and none becomes
startable by it: the players' kinds are in neither part.
It changes how the owner's spending approval is written and read: the owner's yes.

### Accepted when
- Tests in made-up queues: a check job is planned after the old end day when the checks' part says `no end
  day`; `no end day` beside a simulator's or a players' kind is a fault; a simulator job is held without an
  entry for its round, with an entry for another round, after its entry's moment, and when its round's
  machines are all in use, and is planned inside all four; a sixth check machine is held as before while a
  round uses its own count; an entry asking for more machines than `pool.slots` is a fault.
- Old form against new over every made-up approval of the existing tests: the same verdicts.
- On the repository: the players' kinds and `idle-sim` are held exactly as before; `check_config.py` gives 0
  faults; the generated page follows.

## A ticket's builder or reviewer may not be the QA seat
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: yes
evidence: the ledger of the audit, section 4, row O41 (the owner, Dec 30 19:31 UTC); `agents/tickets/ticket.py`: `QA = "qa-release"` is the one name whose `ready` closes a ticket (TLS-172), `set ID assignee NAME` and `set ID reviewer NAME` take that name like any other, and the tool refuses a reviewer who is the builder but not a builder or reviewer who is the QA seat; TLS-172's Log (QA's note that the tool does not check that QA is a third agent)
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/tickets/README.md, agents/orchestrator/reference.py, docs/ops/reference/ticket-states.md, docs/ops/how-to/06-assign-qa.md
tests: cd agents/orchestrator/tests && python3 -m unittest test_tickets test_reference; python3 agents/tickets/ticket.py check; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py

### What
Since TLS-172 the tool closes a ticket of code only on the QA seat's `ready`. It knows that seat by its name.
Nothing stops the same name from being set as the ticket's builder or its reviewer: then one name builds or
reviews a change and also gives the word that closes it, and the tool sees three steps where there were two.

### Expected outcome
The name of the QA seat cannot be a ticket's builder or reviewer, and a ticket that already has it there
cannot be closed on QA's word. The limit is said where the rule is described: the tool knows names, not
agents, so it cannot prove that QA was a third agent; the orchestrator's records do.

### Proposed change
`agents/tickets/ticket.py`: `set ID assignee NAME` and `set ID reviewer NAME` are refused when the name is the
QA seat's (with or without a number after it), with a line that says why; `move ID complete` is refused, where
QA's word is asked, when the ticket's builder, an earlier builder or its reviewer is the QA seat. `check`
names an open ticket in that state; a closed ticket is history and is not judged. The tool's guide, the
generated page of states and the guide on assigning QA say it.
It adds a refusal to the ticket tool: the owner's yes.

### Accepted when
- Tests: each of the two `set` words is refused for the QA seat's name and for the name with a number; a
  made-up ticket whose reviewer is the QA seat is not closed on a `ready`; every older test passes unchanged.
- `ticket.py check` gives 0 faults on the repository; no move that was refused before is allowed.

## The guard over what may start paid work also names what the players' starters load, and the queue's file
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: yes
evidence: the ledger of the audit, section 4, rows O52 and O67 (the owner, Dec 30 19:47 and 20:01 UTC); `agents/config/test-routing.yaml`, the guard `approvals`: ten files since TLS-185, among them the three scripts that start a paid session, and neither `agents/players/backup.py` (loaded by both starters), `agents/players/keep.sh` (started by the play line of `agents/players/fleet.sh`; it commits and pushes), `agents/mcp/mcp_server.py` (the tool server that `agents/players/playthrough.py` starts inside every player's session) nor `agents/orchestrator/queue.json` (the queue: a job in it with a dated yes is what the planner gives a machine)
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md, docs/WORKFLOWS.md, docs/ops/how-to/16-investigate-a-check-script-change.md
depends_on: TLS-215
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing test_pre_push test_reference; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py

### What
A push that changes a file of the guard `approvals` needs a second party's word. The guard names the scripts
that start a paid session, not three files those scripts load or start, and not the queue's own file. A
change of one of the four could start or spend something without that word.

### Expected outcome
The guard names fourteen files: the ten of today, the three the players' starters load or start, and the
queue's file. A test holds the list, as TLS-185's does. No path asks for fewer checks or guards than before.

### Proposed change
`agents/config/test-routing.yaml`, the guard `approvals`: four more paths, `agents/players/backup.py`,
`agents/players/keep.sh`, `agents/mcp/mcp_server.py` and `agents/orchestrator/queue.json`, and the guard's
comment says what each is. One test in `test_routing.py` that fails on a dropped or widened line. The
documents say what the guard covers and two limits: what the tool server itself imports is not named, and a
landing that used check machines changes the queue's file, so each such landing needs that word (whoever
gives it reads the queue's changed lines: script-only checks and nothing paid).
It changes a rule of the push gate: the owner's yes.

### Accepted when
- Old table against new over every tracked file and made-up paths: the same checks everywhere, the guard
  `approvals` more for exactly the four files, nothing less anywhere.
- The new test fails on the table before and on a dropped or widened line; the generated page follows.

## The old brief of the simulator's first cloud pass no longer asks a machine for a message
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: yes
evidence: the ledger of the audit, section 4, rows O47 and O65 (the owner, Dec 30 19:35 to 20:00 UTC); `agents/sim/calibration/MACHINE.md`, step 4 ("Then send ONE message to session_id `@parent`") and its first line (the orchestrator starts 18 machines with this brief); each message a cloud machine sends to the orchestrator is held by the product for the owner's tap, one for each machine (on Dec 30 the owner approved the five machines' report messages one by one), so the two briefs in use, `agents/orchestrator/WORKER.md` and `agents/orchestrator/CHECKER.md`, tell a machine to send none since DOC-030 and DOC-033; `tests/evidence_check.py` holds every file of `agents/sim/calibration/` to its bytes, this brief with them
paths: agents/sim/calibration/MACHINE.md, tests/evidence_check.py, tests/tools_check.py, tests/README.md
tests: python3 tests/tools_check.py; python3 tests/evidence_check.py; python3 tests/docs_check.py

### What
The brief of the simulator's first pass on cloud machines (Dec 29) still tells each machine to send the
orchestrator a message when it is done. Whoever starts machines with it again makes the owner approve one
message for each. The brief also reads as the way to start such machines, which since the queue was built
is a job of the queue with the brief `agents/orchestrator/WORKER.md`. The file lies in the calibration
folder, which the evidence check holds to its bytes, so it cannot be corrected without the owner's yes and a
change of that check.

### Expected outcome
The brief tells a machine to send no message (its pushed branch is its report) and says in one line at its
head what it is: the record of the first pass, replaced by the queue's brief. No other file of the
calibration folder changes, and the evidence check still faults a change of any other file there.

### Proposed change
`agents/sim/calibration/MACHINE.md`: the sentence of step 4 that asks for the message says instead that no
message is sent and that the commit's message holds what the sentence asked for; one line at the head names
`agents/orchestrator/WORKER.md` and the queue. `tests/evidence_check.py`: this one file joins the list of
stored files that may change, with a comment that gives the owner's yes and its day; a test in
`tests/tools_check.py` holds the list.
It changes a file of the frozen calibration folder and a check script: the owner's yes, for that one file.

### Accepted when
- The evidence check gives 0 changed or missing on the repository with the corrected brief, and still names
  a change of another file of the calibration folder (a test in a made-up clone).
- The list of files that may change gains exactly this one; a test fails when a second is added.

## The rules the owner settled on Dec 30, written where each lives
team: docs
owner_team: engineering
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: the ledger of the audit, section 4, rows O68 (a release needs all 19 checks), O69 (the standing list of what stays closed, beside the spending approval), O71 (in an audit a ticket closes on QA's word), O73 (the orchestrator's whole test folder once after a batch's merges), O75 (one writer at a time for a batch's documents), O76 (a big documents ticket is split), O77 (the tests that depend on the machine), O79 (a first small task for a seat that has never worked); `docs/WORKFLOWS.md`, "Release", says nothing of a skipped check; `agents/tickets/README.md` and `agents/teams/README.md` do not hold the other rules
paths: docs/WORKFLOWS.md, agents/tickets/README.md, agents/teams/README.md, agents/teams/release.md
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; python3 agents/orchestrator/reference.py --check

### What
On Dec 30 the owner settled eight rules of how the work is done. They are in the audit's ledger, which is a
record and not a guide: a later session reads the guides.

### Expected outcome
Each rule stands once, in the document that holds its kind of fact, in plain words, with the day the owner
settled it. No rule is written that the owner did not settle, and none is widened.

### Proposed change
`docs/WORKFLOWS.md`: beside the spending approval, the standing list of what stays closed whatever that
approval says (players, a balance round, a simulation without its own dated yes, a change of the game from a
run's result, anything public), and in "Release" that a release is made only from a commit at which all 19
checks passed, none skipped. `agents/tickets/README.md`: in an audit a ticket closes on QA's word on the
audit's branch and the report lists what has landed on `dev`. `agents/teams/README.md`: the orchestrator's
whole test folder runs once after a batch's merges and before QA; one writer at a time writes a batch's
documents and one reviewer reads them; a big documents ticket is split into parts for writers one after
another; the tests that depend on the machine are named in each record and run alone once the machine is
quiet; a seat that has never worked gets a first small task in its team's next round. `agents/teams/release.md`
points to the release rule.

### Accepted when
- Each of the eight rules is in exactly one document, and each sentence agrees with the owner's words in the
  ledger's row; the documents check and the settings check pass.
- A reviewer who wrote none of it has compared each sentence with its row.

## CLAUDE.md after the audit: the lines the owner approved on Dec 30
team: docs
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: yes
evidence: the ledger of the audit, section 4, rows O11 (CLAUDE.md is changed at the start and at the end, each change shown first), O36, O48 (the owner, Dec 30 19:43 UTC: approved as shown; a line whose ticket is not closed by the end is left out and named in the handoff) and O69 (one more line, a pointer to the standing list of what stays closed)
paths: CLAUDE.md
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py

### What
The audit changed how the work is done: two more guides, simulations only as jobs of the queue, three
different agents for building, reviewing and QA, a rule for commands that work through a folder, cloud
machines that send no message, the owner's three-options form. CLAUDE.md is what every session and every
agent reads first, and it says none of it. The owner saw the change as a diff on Dec 30 and approved it.

### Expected outcome
CLAUDE.md holds the approved lines and nothing else new. Each line is true of the repository on the day it
is committed: a line about a rule whose ticket is not closed is left out and named in the handoff.

### Proposed change
The approved diff, as shown to the owner on Dec 30, with the one line of O69: the guides' row names the
student's and the engineer's guide; a follow-up ticket that changes no rule may be approved by the
orchestrator; every simulation is a job of the queue and starts on the owner's dated yes, and no script
imports the simulator's file; a commit message may end with the link to its session; writers of documents
work beside the coders; builder, reviewer and QA are three different agents; the rule for a command that
works through a folder; a cloud machine sends no message and check machines are started fresh for each
landing; the three-options form for a question to the owner; a pointer to the standing list of what stays
closed in `docs/WORKFLOWS.md`.
It changes the project's first instructions: the owner's yes, given on the diff.

### Accepted when
- The committed change holds only lines of the approved diff and the one line of O69; a reviewer has compared
  it with the diff as shown and each line with the repository.
- Each line left out is named in `docs/HANDOFF.md` with the ticket it waits for.

## The gate asks for the settings check when a link named like a settings folder changes
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: yes
evidence: TLS-193's Log (the second reviewer's note at c80a2928): since TLS-193 the settings check faults a tracked link in or in place of any `.claude` folder, and the routing table (`agents/config/test-routing.yaml`) asks for that check for a path below such a folder, not for a path that IS named `.claude`: a push that adds a link `app/.claude` is routed by the rule for `app/**`, which does not ask for the settings check
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md, docs/WORKFLOWS.md
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing test_pre_push test_reference; python3 agents/orchestrator/reference.py --check

### What
The settings check can find a link put in the place of a settings folder, and the gate does not ask for the
check when such a link is all a push adds. The fault would be found at the next push that touches a settings
file or a script, not at the one that brought it.

### Expected outcome
A push that adds, changes or removes a path named `.claude`, in any spelling of its letters' case and
anywhere in the tree, asks for the settings check.

### Proposed change
`agents/config/test-routing.yaml`: the rule that asks for the settings check for what lies below a `.claude`
folder also names the path itself, in the spellings the table already writes out. A test in
`test_routing.py` that fails on the table before.
It changes the push gate's table: the owner's yes.

### Accepted when
- Old table against new over every tracked file and made-up paths: nothing asks for less; exactly the paths
  named `.claude` ask for the settings check more.
- The new test fails on the table before; the generated page follows.
