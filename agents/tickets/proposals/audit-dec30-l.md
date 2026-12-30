# The orchestrator, the audit of Dec 30: follow-up tickets from the four group audits, the seat probe, and the reviews of the gate's and the check machines' tickets

## The cost count takes each message once, also when an agent was asked again
team: tools
owner_team: engineering
priority: high
size: small
seen: 2
needs_owner: no
evidence: agents/results/audit-dec30/audit/groups.json (the documentation group's verifier, and the orchestrator group's findings 6 and 7: 14 agents with two transcripts); the orchestrator's count of Dec 30, 07:10 UTC: 137 of the agents' messages are in two transcript files, 3,466,765 weighted tokens counted twice of 69,857,692
paths: agents/orchestrator/agent_cost.py, agents/orchestrator/tests/test_agent_cost.py, docs/WORKFLOWS.md
tests: python3 -m unittest agents/orchestrator/tests/test_agent_cost.py; python3 tests/docs_check.py

### What
An agent that is asked again after its first report gets a second transcript file, and that file repeats the
messages of the first. `agent_cost.py` counts a message once inside one file, not across the files of one folder,
so every re-asked agent's first turns are counted twice. On Dec 30 the count was 3.47M too high of 69.86M (5%), and
the share grows with every fix round. The marks at which the owner is told (`--marks`) and each ticket's cost
(`--by-ticket`) come from this count.

### Expected outcome
A message is counted once for the whole folder, whatever number of transcript files hold it, and the total says
how many repeated messages were left out.

### Proposed change
- `agent_cost.py` keeps the ids of the messages it has counted for the whole run (all transcript files of the
  folder and the session's own file) and leaves a repeated one out; a repeated message goes to the agent whose
  file is read first, in a fixed order.
- The total's line says how many messages in how many files were left out as repeated.
- `docs/WORKFLOWS.md`: the sentence on the cost command says so.

### Accepted when
- A new test, failing without the change: a made-up folder with one agent's two transcripts that share three
  messages gives the sum of the distinct messages, with and without `--by-ticket` and `--marks`.
- A test shows that a message without an id is still counted (as today), and that two agents' different
  messages are both counted.
- The existing tests pass unchanged.

## The check machines' script reads a later record of the same name
team: tools
owner_team: engineering
priority: normal
size: normal
seen: 2
needs_owner: no
evidence: the Log of TLS-147 (the reviewer's should-fix of Dec 30: `gate_parts.py` reads the base names only); the Log of TLS-114 (the reviewer's notes of its fourth and sixth looks, and QA's gaps of Dec 30)
depends_on: TLS-114, TLS-147
paths: agents/orchestrator/gate_parts.py, agents/orchestrator/tests/test_gate_parts.py, agents/orchestrator/README.md, docs/WORKFLOWS.md
tests: python3 -m unittest agents/orchestrator/tests/test_gate_parts.py agents/orchestrator/tests/test_pre_push.py; python3 tests/docs_check.py

### What
Since TLS-147 the gate writes a later record beside a committed one (`NAME.part-K-of-N.run-2.json`,
`build.run-2.json`) and reads the highest number. `gate_parts.py` still knows the base names only: `publish` does
not take a `.run-N` part record to the machine's branch, `collect` does not copy one, and `plan` and `collect` read
only `build.json` for the ROM. Today this fails on the safe side (a record that is not copied cannot count), but a
part that was run a second time on a machine can never be collected. Three smaller points of the reviews: `collect`
sorts the gate's reasons by their wording; `collect --round` prints the events of the first try only; and the
first lines' sentence on exit code 1 does not say that a record `--parts` leaves out is not copied either.

### Expected outcome
A part record with a number is published and collected like the first, the ROM is read from the newest build
record, and what `collect` prints does not depend on the wording of another script's message.

### Proposed change
- `PART_FILE`, `publish`, `collect`, `plan` and `cannot_count` read a record's highest number, with the same
  rule as `pre_push.py` (one function shared or the same pattern, said in a comment).
- `collect` tells the gate's reasons apart by something `pre_push.py` gives it (a code or a key), or the two
  scripts share the texts; `collect --round` prints the events of the try that is collected.
- The first lines and `docs/WORKFLOWS.md` say what is true after the change.

### Accepted when
- New tests, each failing without the change: a machine's second run of a part (a committed failed record, then
  a passing `run-2`) is published, collected and counted by the gate; a commit whose newest build record is
  `build.run-2.json` is planned and collected with that ROM; a collected record whose reason has another
  wording is still sorted right.
- The existing tests of both files pass unchanged.

## The seat probe's check refuses four made-up answers that pass today
team: tools
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: the Log of TLS-142 (QA's notes of Dec 30 on the probe's script); agents/results/audit-dec30/probe/README.md (the one real probe passed 25 of 25, so none of the four happened in it)
paths: agents/orchestrator/seat_probe.py, agents/orchestrator/tests/test_seat_probe.py
tests: python3 -m unittest agents/orchestrator/tests/test_seat_probe.py; python3 agents/orchestrator/seat_probe.py check agents/results/audit-dec30/probe

### What
QA built four answers by hand that `seat_probe.py check` passes and should not: an entry that starts with another
server's `mcp__` name and holds a withheld tool's name; `SendMessage` written with a space or a prefix around it;
a seat started twice, where the second answer replaces the first without a word; and an answer the script did not
accept, whose list of tools is not stored, so nobody can read what the seat said. None of them happened in the
probe of Dec 30. They matter the next time the probe is run, after a change of the product or of a role file.

### Expected outcome
Each of the four ends as a fault with the seat's name, and the stored result of Dec 30 still passes.

### Proposed change
- Names are compared whole, after spaces are taken off; an entry that holds a withheld name inside another name
  is a fault.
- A seat with two answers, or an answer for a seat the plan does not hold, is a fault.
- An answer that is not accepted is stored with what it said.

### Accepted when
- Four new tests, each failing without the change.
- `python3 agents/orchestrator/seat_probe.py check agents/results/audit-dec30/probe` still prints 25 of 25
  planned seats pass, 0 faults; the existing tests pass unchanged.

## A page is listed when a file it names changed after it
team: docs
owner_team: engineering
priority: normal
size: normal
seen: 2
needs_owner: no
evidence: agents/results/audit-dec30/audit/groups.json (the documentation group's findings 1, 3 and 4: pages were written while their subjects still changed; nothing looks again at output a page shows; a fix round cost almost a writing round); the Logs of DOC-010 to DOC-014 (each needed sentences corrected after a ticket merged beside it)
paths: tests/docs_check.py, tests/README.md, docs/WORKFLOWS.md, agents/teams/docs.md
tests: python3 tests/docs_check.py; python3 -m unittest discover -s tests -p "test_docs*.py"

### What
`tests/docs_check.py` finds a path that is gone and a command that is stale. It does not see that a page was
written before the script it describes changed: in the audit of Dec 30, five of the engineer's guides said
something a ticket merged an hour later made false, and each was found by a person reading, at the cost of a
whole fix round. The same holds for output a page shows: nobody runs the command again.

### Expected outcome
One read-only command lists, for a range of commits, the pages that name a file the range changed, so that the
writer of the change and the docs team read those pages and no others.

### Proposed change
- An option of `tests/docs_check.py` (it only reads and writes nothing): given a base commit, it prints each
  document that names a path the commits since the base changed, with the path and the line. It ends with 0:
  it is a list for a reader, not a check that fails.
- `agents/teams/docs.md` and `docs/WORKFLOWS.md` ("Which checks for which change") say when it is run: before a
  merge that changes a script, and by the docs team after a batch.
- A page shows a command's output only where the output does not move (no counts of tickets, no commit ids, no
  line numbers); the docs team's brief says so.

### Accepted when
- New tests, each failing without the change: a made-up repository with two pages and one changed script lists
  the page that names it and not the other; a page that names a folder is listed when a file under it changed.
- Run with the base of the audit's branch, it lists the pages that the audit's fix rounds corrected (name three
  in the ticket's Log).
- The plain run of `python3 tests/docs_check.py` prints what it prints today.

## A verdict names the commit it is about, and the tool shows a closed ticket whose files changed afterwards
team: tools
owner_team: engineering
priority: normal
size: normal
seen: 3
needs_owner: no
evidence: agents/results/audit-dec30/audit/groups.json (the QA group's findings 2 and 6, the orchestrator group's finding 1); agents/results/audit-dec30/ledger.md, section 10 (06:30 UTC: the orchestrator recorded a reviewer's accept for a commit the reviewer had not seen); commit d203ebf7 (three lines of `agent_cost.py` changed after TLS-126 was closed, read by no reviewer)
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/tickets/README.md
tests: python3 -m unittest agents/orchestrator/tests/test_tickets.py; python3 agents/tickets/ticket.py check; python3 tests/docs_check.py

### What
A reviewer's or QA's verdict reaches the ticket as a Log line that the orchestrator types, with a free `--by` and
free text. Nothing says which commit the verdict is about, so a line can say accept for a commit its author never
saw: on Dec 30 this happened once, was refused by the permission system and put right by another review. And
when a file of a closed ticket is changed again, nothing shows it: the closed ticket still reads as verified.

### Expected outcome
A verdict line holds the commit it was given for in a fixed form, the tool refuses a move that rests on a verdict
for another commit than the one named, and `ticket.py check` lists closed tickets whose files have a later commit.

### Proposed change
- `ticket.py log` takes `--verdict accept|fix|reject|ready|not-ready --commit SHA`; the line is written in one
  fixed form. `move ID review` and `move ID complete` take `--commit SHA` and are refused when the newest verdict
  of the reviewer (for `complete`: of the reviewer, and of QA where the ticket has one) names another commit or
  is not an accept or a ready.
- `ticket.py check` prints, as notes and not as faults, each ticket closed since a given base whose `paths` have
  a commit later than its closing. It only reads.
- `agents/tickets/README.md` says both. Tickets closed before the change keep their free lines.

### Accepted when
- New tests, each failing without the change: a verdict for commit A and a move with commit B is refused; a
  verdict `fix` followed by a move to complete is refused; a closed ticket with a later commit on one of its
  paths is listed and one without is not.
- `python3 agents/tickets/ticket.py check` on the repository: 0 faults, and the list holds TLS-126 (its file
  changed in d203ebf7).
- The existing tests pass unchanged.

## QA before a ticket closes: asked for by the tool, or left to the orchestrator
team: tools
owner_team: engineering
priority: normal
size: small
seen: 1
needs_owner: yes
evidence: agents/results/audit-dec30/audit/groups.json (the QA group's finding 1: `ticket.py` closes a ticket with a reviewer and no QA, and the gate asks for none; TLS-103 to TLS-106 were closed before the audit with no QA line)
paths: agents/tickets/ticket.py, agents/orchestrator/tests/test_tickets.py, agents/tickets/README.md, agents/teams/README.md
tests: python3 -m unittest agents/orchestrator/tests/test_tickets.py; python3 agents/tickets/ticket.py check

### What
The owner's rule of Dec 30 is that builder, reviewer and QA are three different agents for every change. The
ticket tool holds the first two (a move to `review` needs a reviewer who is not the builder). QA is held by the
orchestrator's habit alone: the tool closes a ticket that has no QA line. QA on one ticket costs about half a
million weighted tokens, so a rule in the tool is also a rule about cost, and that is the owner's to decide.

### Expected outcome
The owner has said which tickets need QA before they close, and the tool holds exactly that.

### Proposed change
For the owner to choose between: the tool refuses to close any ticket without a QA verdict for its last commit;
the tool refuses it only for tickets whose `paths` touch the game, a check or the gate, and lets documents and
records close on the reviewer's word; or nothing changes in the tool and the rule stays the orchestrator's.
Built only after the owner's choice, as the chosen form.

### Accepted when
- The owner's choice is in the ticket (`owner_yes`), and a test for each case of the chosen form fails without
  the change.

## The pool machine's brief says how to get the commit, and the fleet's brief has the numbers the queue has
team: docs
owner_team: engineering
priority: low
size: small
seen: 1
needs_owner: no
evidence: agents/results/audit-dec30/audit/groups.json (the caretaker group's finding 3: `agents/orchestrator/WORKER.md` gives no checkout commands; `agents/teams/fleet_machine.md` says about 19 machines, the queue has 18 slots and the approval of Dec 30 allows 5)
paths: agents/orchestrator/WORKER.md, agents/teams/fleet_machine.md
tests: python3 tests/docs_check.py; python3 agents/orchestrator/scheduler.py status

### What
A pool machine's brief tells it to run `run_job.py` for the job it was given, but not how to get the job's
commit into its checkout; the check machines' brief (`CHECKER.md`, TLS-114) has those steps. The fleet's brief
gives a number of machines that neither the queue's slots nor the approval in force has.

### Expected outcome
A pool machine can follow its brief from a fresh checkout to the job's start without a guess, and no brief names
a number of machines that a file of the repository contradicts.

### Proposed change
- `WORKER.md`: the fetch and checkout of the job's commit, as `CHECKER.md` has them, and what the machine does
  when the commit is not there.
- `fleet_machine.md`: the number of machines points to `agents/config/resources.yaml` (slots, and `spending`)
  and gives none of its own.

### Accepted when
- Every command in both briefs exists with its options (`--help` of the script, or its parser), read by the
  reviewer; no step starts a job, a session or a player.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.

## The lock script's message for a damaged file says what can be checked
team: tools
owner_team: engineering
priority: low
size: small
seen: 2
needs_owner: no
evidence: the Log of DOC-014 (the writer's and the reviewer's note of Dec 30 on guide 11); agents/orchestrator/locks.py (the message for a status file it cannot read)
paths: agents/orchestrator/locks.py, agents/orchestrator/tests/test_locks.py, docs/ops/how-to/11-triage-a-failed-lock.md
tests: python3 -m unittest agents/orchestrator/tests/test_locks.py; python3 tests/docs_check.py; python3 agents/orchestrator/reference.py --check

### What
When the file that says who holds a lock cannot be read, `locks.py` tells the reader to delete it "only when
nothing that `locks.py status` could not show you is running". But `status` then shows only that message and no
holder, so the sentence asks for a check that the script itself has just made impossible.

### Expected outcome
The message names what the reader can look at instead: the processes that hold the lock file open, by the
operating system's own list.

### Proposed change
- The message names a read-only command that lists the processes holding the lock file (the one the script's
  own tests use, or `fuser`/`lsof` where the machine has it), and says to delete the status file only when that
  list is empty.
- Guide 11 quotes the new message.

### Accepted when
- A new test, failing without the change: a damaged status file under a held lock gives the new message, and
  the command it names, run in the test, lists the holder.
- The existing tests pass; `python3 agents/orchestrator/reference.py --check`: 0 differ after the pages are
  written again.
