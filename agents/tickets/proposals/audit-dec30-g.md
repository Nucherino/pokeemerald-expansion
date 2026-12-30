# The orchestrator, the audit of Dec 30: two sets of documents for two readers

## A student's four lessons: a ticket's life, the queue's dry run, a round's evidence, a check's record
team: docs
owner_team: documentation
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/plan.md, section 7; docs/README.md lists no document that teaches by doing
paths: docs/learn/README.md, docs/learn/tutorials/
tests: python3 tests/docs_check.py

### What
`docs/WORKFLOWS.md` says what every command is and `docs/ARCHITECTURE.md` how the parts fit. No document takes a
reader who has never met a ticket tool, a job queue or a push gate through them step by step. The owner asked for a
set of documents for a computer science student in the first years: basic programming and data structures; little
or nothing of distributed systems, continuous integration, Git hooks, locks or agents.

### Expected outcome
A student with a fresh clone and Python follows four lessons from the first line to the last, sees on the screen
what the lesson shows, and can say afterwards what happened and why. No lesson changes anything in the repository
or starts anything that costs tokens.

### Proposed change
New files, written for this reader only:
- `docs/learn/README.md`: who the set is for, what is needed (a clone, Python; no build, no emulator), the order
  of reading, and where the explanations and the pictures of the same set are.
- `docs/learn/tutorials/1-follow-a-ticket.md`: one closed ticket read from its file and its Log; the states, the
  moves the tool allows and what each needs; `ticket.py check`.
- `docs/learn/tutorials/2-read-the-queue-dry-run.md`: `scheduler.py status`, `scheduler.py plan --dry-run` and
  the made-up day `scheduler.py replay agents/orchestrator/tests/lost-slot.json`: what a job, a slot, a lock and
  a held job are, line by line of the real output.
- `docs/learn/tutorials/3-inspect-round-4-evidence.md`: `agents/results/rounds/r4/round.json` and
  `manifest.json`, and `aggregate.py r4 --check`: what was planned, what is recorded, what is missing, and why the
  manifest says so instead of hiding it.
- `docs/learn/tutorials/4-read-a-push-gate-record.md`: `pre_push.py --list` and one stored record under
  `agents/results/checks/`: which checks a change asks for, what `passed` and `skipped` mean, what the gate would
  refuse.

Each lesson has: what you need before you start; each step with its exact command, the output it prints here
(copied from a run, shortened only where marked) and one or two sentences on what the step showed; what success
looks like; what failure looks like and what to do then; how to look at the result without changing it. A word of
the trade (lock, hook, queue, manifest, dry run, state machine, fast-forward) is explained where it first appears.
Only commands that read are steps. Not used as a step: any command that writes a ticket, the board, a record,
the queue or a result; any that builds, plays the ROM or starts a player, a simulator or a session
(`ticket.py board` writes; `pre_push.py` without `--list` runs checks).

### Accepted when
- The builder ran every command of the lessons in the worktree, and each shown output is what it printed; the
  reviewer runs each again.
- `git status --short` is empty after all commands of the four lessons were run in order.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.
- No step writes, builds, plays or starts an agent.
- Each word of the trade is explained at first use; nothing assumes knowledge the reader is said not to have.
- A fact another document holds is pointed to, not told again at length (`docs/README.md`: a fact lives in one
  document).

## Why the work is arranged this way: ten rules and the reason for each
team: docs
owner_team: documentation
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/plan.md, section 7; the rules are stated in CLAUDE.md, agents/teams/README.md and agents/tickets/README.md without their reasons
paths: docs/learn/explanation/
tests: python3 tests/docs_check.py

### What
The rules of this project are written down as rules. Why each exists, what goes wrong without it and how far it
is really enforced is in no document a newcomer could read.

### Expected outcome
A student understands ten rules well enough to say what each protects against, which script enforces it, and
where it is held only by a brief or by a person.

### Proposed change
Three new pages for the student:
- `docs/learn/explanation/1-who-may-start-and-decide.md`: why there is one orchestrator; why agents cannot start
  agents; why the owner's yes is a different thing from a change being ready to build.
- `docs/learn/explanation/2-how-a-change-earns-trust.md`: why a ticket moves only along allowed steps; why a
  builder cannot review their own change; why QA is a third party; why a check cannot approve a change to its own
  script.
- `docs/learn/explanation/3-machines-that-fail.md`: why a lock needs a time limit; why a running emulator stops a
  build; why a hook on your own machine is not the same as protection on the server.

For each of the ten: the rule as the repository states it, with the file that states or enforces it; what goes
wrong without it, with a failure the repository has on record where there is one (a ticket or a finding of an
audit); how it is enforced today, and where it is only a rule in a brief; its limits. A comparison from everyday
life is allowed, at most one a rule, after the technical account, marked as a comparison, with one sentence on
where it stops fitting. Every technical word is explained at first use.

### Accepted when
- Each of the ten rules has a heading of its own and can be found from `docs/learn/README.md`.
- Every statement about what a script enforces names the script and was checked by reading it or by a command
  that only reads.
- No control is claimed that is not there: where a rule is held only by a brief or a person, the page says so.
- What GitHub itself does is taken from `docs/WORKFLOWS.md`, "The checks on GitHub"; what cannot be read from the
  repository is marked `[UNVERIFIED]`.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Four pictures for the student: the parts, a change's way, the layers of safety, locks and what fails
team: docs
owner_team: documentation
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/plan.md, section 7; docs/team-setup.png shows round 4's fleet, not the parts and their rules
paths: docs/learn/diagrams/
tests: python3 tests/docs_check.py

### What
The one picture in the documents (`docs/team-setup.png`) shows the fleet of round 4. Nothing shows how the
repository, its two branches, the game, the simulator, the evidence, the tickets, the queue and the push gate
hang together, which steps a change takes, where the safety is thin, or what a lock does when a job hangs.

### Expected outcome
Four diagrams a student can read on a phone, each true line by line.

### Proposed change
Four new pages, each with one Mermaid diagram (GitHub draws it), a paragraph on how to read it, and a table
"where each line comes from" that gives, for every arrow, the file and place that shows the relation:
1. `docs/learn/diagrams/1-the-parts.md`: the repository, `dev`, `master`, the game and its ROM, the simulator,
   the store of a round's evidence, the ticket tool, the queue, the push gate. Only relations the repository
   shows.
2. `docs/learn/diagrams/2-a-changes-way.md`: ticket, builder, independent reviewer, QA, push gate, `dev`: the
   ticket tool's real states and allowed moves, and the ways back (a review finds a fault, a check fails, a ticket
   is blocked, deferred or rejected).
3. `docs/learn/diagrams/3-layers-of-safety.md`: the hook on the pushing machine, GitHub's own checks, the
   branches' protection, and the places where one failure is enough. What is built, what is switched off and what
   waits for the owner are told apart by shape and words, not by colour alone.
4. `docs/learn/diagrams/4-locks-and-failures.md`: a live emulator, the build that asks `locks.py busy`, waiting,
   running, the time limits, the failure states, and `agents/teams/worktree.sh` noticing a source file that a
   later commit took away. With one comparison from everyday life, tied to the real states by their names.

### Accepted when
- Each diagram is drawn without an error by mermaid-cli, and the builder and the reviewer each looked at the
  picture.
- Every arrow has a row in its table, and the reviewer read the place each row names.
- The names of states are those of `agents/tickets/ticket.py` and `agents/orchestrator/locks.py`.
- A diagram has at most about 25 boxes, so that it can be read on a phone.
- Nothing is drawn as built that is switched off, missing or waiting for the owner.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## How to work with tickets: file one, move it, give it a builder, a reviewer and QA
team: docs
owner_team: documentation
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/plan.md, section 7; agents/tickets/README.md is the tool's reference and has no step-by-step recipe
paths: docs/ops/how-to/02-create-a-ticket.md, docs/ops/how-to/03-move-a-ticket.md, docs/ops/how-to/04-assign-a-builder.md, docs/ops/how-to/05-assign-a-reviewer.md, docs/ops/how-to/06-assign-qa.md
tests: python3 tests/docs_check.py

### What
`agents/tickets/README.md` says what the ticket tool is. An engineer in the first two years, new to this
repository, needs recipes for the five things done with it every day, with what to do when the tool refuses.

### Expected outcome
Five guides that someone comfortable with Git and a command line can follow on the first day without breaking a
rule of the tool or of the teams.

### Proposed change
Five new guides in `docs/ops/how-to/` (the numbers are those of the owner's list of sixteen):
`02-create-a-ticket.md` (`new`, `propose FILE`), `03-move-a-ticket.md` (each move and what it needs),
`04-assign-a-builder.md` (assignee, paths, the worktree, one ticket a coder, three at once, no shared paths),
`05-assign-a-reviewer.md` (a reviewer that did not build it, however the name is spelled),
`06-assign-qa.md` (how QA's verdict is recorded and what closes a ticket).
Each guide has these eight headings, in this order: Preconditions; Command or action; Expected result; Evidence to
inspect; If it fails; Blast radius; Rollback; Escalation. Each says who may do the step (the orchestrator, the
owner). Rollback names only what the repository defines; where no way back is defined, the guide says "no
rollback is defined" and what that means. Basic Git and programming are not explained.

### Accepted when
- Every command and option exists in `agents/tickets/ticket.py` and behaves as the guide says: a command that
  writes was tried on a scratch copy of the tickets folder, never on the real tickets, and the guide's evidence
  names the test in `agents/orchestrator/tests/test_tickets.py` that shows the behaviour.
- Every refusal a guide quotes is a line the tool prints.
- No guide tells the reader to start an agent as a routine step: starting agents is the orchestrator's.
- The eight headings are in every guide; no rollback command is made up.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## How to work with the push gate: its status, running it, a refusal, a changed check script
team: docs
owner_team: documentation
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/plan.md, section 7; docs/WORKFLOWS.md, "Which checks for which change", is the gate's reference and has no recipe for a refusal
paths: docs/ops/how-to/01-check-branch-and-gate-status.md, docs/ops/how-to/10-run-the-push-gate.md, docs/ops/how-to/12-triage-a-failed-push-gate.md, docs/ops/how-to/16-investigate-a-check-script-change.md
tests: python3 tests/docs_check.py

### What
The push gate is described in one long section of `docs/WORKFLOWS.md`. What to do when it refuses, and how to
look into a change to a check's own script, is spread over that section, the routing table and the gate's source.

### Expected outcome
Four guides for an engineer new to the repository: read the state of a branch and its records, run the checks a
change needs, find out why the gate refused, and look into a changed check script without ever making a check
pass by changing it.

### Proposed change
Four new guides in `docs/ops/how-to/`: `01-check-branch-and-gate-status.md`, `10-run-the-push-gate.md`,
`12-triage-a-failed-push-gate.md`, `16-investigate-a-check-script-change.md`, each with the eight headings
(Preconditions; Command or action; Expected result; Evidence to inspect; If it fails; Blast radius; Rollback;
Escalation). Guide 10 says which checks cost minutes and which play the ROM, that the ROM is never rebuilt while
a simulation, a story check or a player runs, and how a check may be run in parts. Guide 12 goes through the
gate's refusal lines one by one. Guide 16 says what the guards are, who a second party is, and that a test or a
check is never changed only to turn it green.

### Accepted when
- Every command, option and refusal line quoted exists in `agents/orchestrator/pre_push.py` or
  `agents/config/test-routing.yaml`; a command that writes a record or an approval was tried only in a scratch
  repository, and the guide's evidence names the test in `agents/orchestrator/tests/test_pre_push.py` that shows it.
- No guide presents `--skip`, `--approve`, `git push --no-verify` or a hand-written record as a way to get past
  the gate; each says who may give a second party's word.
- The eight headings are in every guide; no rollback command is made up.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## How to work with the queue and a change: the dry run, a change that costs nothing, review and QA, a lock that failed
team: docs
owner_team: documentation
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/plan.md, section 7; docs/WORKFLOWS.md, "Jobs and locks"
paths: docs/ops/how-to/07-run-the-queue-dry-run.md, docs/ops/how-to/08-stage-a-zero-cost-change.md, docs/ops/how-to/09-pass-review-and-qa.md, docs/ops/how-to/11-triage-a-failed-lock.md
tests: python3 tests/docs_check.py

### What
How a change that needs no tokens beyond the session and no decision of the owner goes from a ticket to `dev`,
and what to do when a job could not have its locks, is told in pieces across `CLAUDE.md`, the teams' guide and
`docs/WORKFLOWS.md`.

### Expected outcome
Four guides: see what the queue would do without starting anything; prepare a change that costs nothing on a
short branch; take it through a reviewer that did not build it and QA; find out why a lock failed and what is
safe to do about it.

### Proposed change
Four new guides in `docs/ops/how-to/`: `07-run-the-queue-dry-run.md`, `08-stage-a-zero-cost-change.md`,
`09-pass-review-and-qa.md`, `11-triage-a-failed-lock.md`, each with the eight headings (Preconditions; Command or
action; Expected result; Evidence to inspect; If it fails; Blast radius; Rollback; Escalation). Guide 07 uses only
`scheduler.py status`, `plan --dry-run` and `replay`. Guide 11 starts from `locks.py status` and the exit codes
74 and 76, and says plainly which recovery the repository defines and which it does not.

### Accepted when
- Every command and option exists in the scripts named, and each output quoted was printed by a run that only
  reads, or is shown by a test the guide names.
- No guide starts a job, a player, a simulator or a session as a step, and none deletes a lock or a record by
  hand unless the repository's own documents say that this is the way.
- The eight headings are in every guide; no rollback command is made up.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## How to check evidence and limits: a round's manifest, work that needs the owner, a frozen surface
team: docs
owner_team: documentation
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/plan.md, section 7; docs/WORKFLOWS.md, "A round's evidence"; CLAUDE.md, "Who decides"
paths: docs/ops/README.md, docs/ops/how-to/13-verify-a-rounds-evidence.md, docs/ops/how-to/14-escalate-owner-gated-work.md, docs/ops/how-to/15-verify-a-frozen-surface.md
tests: python3 tests/docs_check.py

### What
Three things an engineer must get right on the first day have no recipe: checking that a round's stored evidence
is whole, bringing work to the owner that only the owner may decide, and showing that a surface nobody may change
was not changed.

### Expected outcome
The start page of the engineer's set and three guides that keep a newcomer from taking an empty list, a ready
ticket or a successful dry run for a yes.

### Proposed change
- `docs/ops/README.md`: who the set is for, the sixteen guides and the reference in one list, and first of all
  what is never run without the owner's dated yes.
- `docs/ops/how-to/13-verify-a-rounds-evidence.md` (`aggregate.py ROUND --check`, `tests/evidence_check.py`),
  `14-escalate-owner-gated-work.md` (what needs the owner by `CLAUDE.md`, `needs_owner` and `ticket.py yes`, the
  spending approval, how to ask: plain words, what it changes, one decision a question),
  `15-verify-a-frozen-surface.md` (the game's source, the ROM, the simulator's files, calibration data, saved
  games, stored results, `.claude/settings.json`: the command that shows each is unchanged).
Each guide has the eight headings (Preconditions; Command or action; Expected result; Evidence to inspect; If it
fails; Blast radius; Rollback; Escalation).

### Accepted when
- Every command exists and was run by the builder (all of them only read); each output quoted is what it printed.
- Guide 14 says that none of these is a yes: an earlier recommendation, an empty or permissive setting, a ticket
  marked ready, a successful dry run, an agent's suggestion, an earlier conversation, an allowance that is there.
- Guide 15 names no way of changing a frozen file, and says that a change through a generator, a fixture or a
  build step counts as a change of the file.
- The eight headings are in every guide; no rollback command is made up.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## The engineer's reference: where each fact is held, and the pages no document held yet
team: docs
owner_team: documentation
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/plan.md, section 7; agents/results/audit-dec30/risks.md and registry.md hold facts that no document for readers points to
paths: docs/ops/reference/README.md, docs/ops/reference/approvals.md, docs/ops/reference/frozen-surfaces.md, docs/ops/reference/lock-states.md, docs/ops/reference/evidence-manifest.md, docs/ops/reference/teams.md
tests: python3 tests/docs_check.py

### What
An engineer who needs a fact (which states a ticket has, what a lock's exit code means, who must say yes to
what) has to know which of a dozen files holds it. Some facts are in no document at all, only in a script's first
lines or in the audit's results.

### Expected outcome
One page that answers "where is it" for fifteen subjects, and five short pages for what had no page: each a table
to look things up in, each row with the file that proves it.

### Proposed change
- `docs/ops/reference/README.md`: for each of these subjects, the one place that holds it and the command that
  prints its state today: the fifteen unsafe paths and their status; ticket states and moves; the ticket tool;
  seats and models (the table in force, and that no proposal is open: the table proposed on Dec 29 came into
  force on Dec 30); frozen files and their fingerprints; the scripts and their options; the push gate's checks;
  who approves what; the queue; lock states; the evidence manifest; the teams and what each depends on. Pages
  that a script writes are named as such (a ticket filed with this one).
- `approvals.md`: one table: the action, who must say yes, where the yes is recorded, which script checks it.
- `frozen-surfaces.md`: each frozen surface, its paths, its fingerprint as the audit of Dec 30 recorded it, and
  the command that shows it unchanged.
- `lock-states.md`: the states of a job under `locks.py` and of a pool job in the queue, with exit codes, what
  ends each state, and what is written where.
- `evidence-manifest.md`: the keys of a round's `round.json` and `manifest.json`, read from
  `agents/orchestrator/aggregate.py` and round 4's files.
- `teams.md`: the groups, seats, lens teams and subsystems in short, and what each depends on, pointing to
  `agents/teams/README.md` and the audit's registry.

### Accepted when
- Every row names the file (and the place in it) that shows it, and the reviewer read each.
- No page tells at length what another document holds: it points there.
- Nothing is given as a fact that could not be read from the repository; what GitHub or the product does and the
  repository cannot show is marked `[UNVERIFIED]`.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## Four pictures for the engineer: the push gate, locks in time, who may start what, what to do when something fails
team: docs
owner_team: documentation
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/plan.md, section 7; agents/results/audit-dec30/risks.md
paths: docs/ops/diagrams/
tests: python3 tests/docs_check.py

### What
The gate's flow, the order in which locks are taken and given up, the line between what runs unasked and what
needs the owner, and the way from a failure to the right person are each described in words in several places.

### Expected outcome
Four diagrams an engineer can act on, each true line by line, each saying what is built today and what is only
proposed.

### Proposed change
Four new pages, each with one Mermaid diagram, a paragraph on how to read it and a table "where each line comes
from":
1. `docs/ops/diagrams/1-push-gate.md`, a flowchart: the changed files, the choice of checks by the routing
   table, the nineteen checks by tier, a check's run under its locks, the stored record, pass and fail, and every
   condition that stops a push.
2. `docs/ops/diagrams/2-locks-in-time.md`, a sequence: `agents/teams/worktree.sh` and the source file a commit
   took away, the build asking `locks.py busy`, a job taking its locks, another waiting, the time limits, the
   failure states and what the next job does about what was left behind.
3. `docs/ops/diagrams/3-who-may-start-what.md`: `fleet.sh play`, the empty list of authorized jobs, what
   `.claude/settings.json` lets run without a question, the queue's one command, the owner's approval, and the
   line between asking and running. What is in force today and what is proposed are labelled as such.
4. `docs/ops/diagrams/4-when-something-fails.md`, a decision tree: a broken test, a real fault in the change, a
   lock that failed, an approval that is missing, a check script changed without a second party's word, a push
   the gate refused: for each, what to look at and whom it goes to.

### Accepted when
- Each diagram is drawn without an error by mermaid-cli, and the builder and the reviewer each looked at the
  picture.
- Every arrow has a row in its table, and the reviewer read the place each row names.
- Diagram 3 shows nothing as in force that is only proposed, and nothing as proposed that is built.
- No path of diagram 4 ends in "change the test" or "skip the check" without the second party the gate asks for.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## The engineer's reference tables are written from the files that hold the facts
team: tools
owner_team: engineering
priority: normal
size: normal
seen: 1
needs_owner: no
evidence: docs/README.md ("A fact lives in one document"); CLAUDE.md, rule 3 (generated files are changed in their script); agents/results/audit-dec30/plan.md, section 7
paths: agents/orchestrator/reference.py, agents/orchestrator/tests/test_reference.py, docs/ops/reference/ticket-states.md, docs/ops/reference/seats-and-models.md, docs/ops/reference/push-gate-checks.md, docs/ops/reference/queue-and-locks.md, docs/ops/reference/commands.md, docs/ops/reference/unsafe-paths.md
tests: python3 -m unittest agents/orchestrator/tests/test_reference.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py

### What
A reference page that repeats a settings file by hand is wrong the day after the file changes, and the documents'
rule is that a fact lives in one place. The states of a ticket, the seats and their models, the push gate's
checks, the queue's kinds and locks and the scripts' options each have one machine-readable home already.

### Expected outcome
Six reference pages that cannot go stale unnoticed: a script writes them from the files that hold the facts, and
a test fails when a page is not what the script would write today.

### Proposed change
- `agents/orchestrator/reference.py`: without options it writes the six pages; `--check` writes nothing and ends
  with 1 when a page differs from what it would write, naming the page. It only reads files: it runs and imports
  none of the scripts it describes (it reads their text), starts nothing and uses no network.
  - `ticket-states.md` from `agents/tickets/ticket.py` (the states in order, the moves each allows, the moves
    that need a reason, the fields, the sizes and priorities).
  - `seats-and-models.md` from `agents/config/models.yaml` (each seat with its model family and effort, the role
    file it starts from and that file's own header, the seats without a role file and who starts each, whether
    the table is in force and since when).
  - `push-gate-checks.md` from `agents/config/test-routing.yaml` (each check with tier, kind, command, whether it
    needs the ROM and its parts; the checks run for every change; each rule's paths and checks; each guard's
    paths; the second parties; whether `master` takes pushes).
  - `queue-and-locks.md` from `agents/config/resources.yaml` (each job kind with what it takes and its limits,
    the groups, the machine's emulators, the waiting time, the pool, and the spending approval: approved or not,
    since when, what it covers, until when, the marks; the owner's words are not copied).
  - `commands.md`: for each script of `agents/orchestrator/` (not `conf.py`), `agents/tickets/ticket.py`,
    `tests/docs_check.py`, `tests/evidence_check.py`, `tests/tools_check.py` and `agents/teams/worktree.sh`: the
    usage lines at the top of the file as they stand, and every `--option` its text defines, read without running
    the script.
  - `unsafe-paths.md` from `agents/results/audit-dec30/risks.md` and the tickets: for each of the fifteen paths
    its number and title, its status and disposition as the audit recorded them, and each ticket it names with
    that ticket's state today.
  Every page begins by saying which script wrote it from which files, and that it is not edited by hand.
- `agents/orchestrator/tests/test_reference.py`: tests with made-up settings in a temporary folder, and one test
  that the six pages in the repository are what the script writes today.

### Accepted when
- New tests: a changed seat, check, kind, ticket state or option changes the page; `--check` fails on a page
  edited by hand and on a page that is missing, and names it; the script opens no file for writing with
  `--check`; a script whose text cannot be read is listed as such instead of ending the run.
- `python3 agents/orchestrator/reference.py --check` passes on the repository, and `python3 tests/docs_check.py`
  finds no missing path and no stale command in the six pages.
- A change of one of the source files asks for the check that runs the new test: the report shows
  `pre_push.py --list` naming `orchestrator-tests` for a change of each source file, and says which page, if any,
  can be edited by hand without a check noticing (a follow-up for the routing table, not built here).
- Every test of `agents/orchestrator/tests` passes.
