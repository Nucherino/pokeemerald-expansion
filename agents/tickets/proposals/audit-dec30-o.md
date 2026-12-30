# The orchestrator, the audit of Dec 30: follow-ups from the builds and reviews of three tool fixes (TLS-145, TLS-168, TLS-169)

## The check machines' script sorts the gate's reasons without reading their wording
team: tools
owner_team: engineering
priority: low
size: normal
seen: 2
needs_owner: no
evidence: the build and the review of TLS-169 (its Log, Dec 30, commit 06c646f0): the third line of its "Accepted when" (a collected record whose reason has another wording is still sorted right) is not met, because `gate` of `pre_push.py` gives its reasons as texts only and `gate_parts.py` (`judged`, `cannot_count`) sorts them by their wording; the builder's test `test_collect_sorts_the_gates_reasons_by_the_wording_pre_push_has` holds the two files together and fails when one of five wordings changes. From the same review's notes: when a part's newest record cannot count, `collect` leaves it out, copies the older passing one, and ends with "the gate counts what is here" beside exit code 1; a record under the plain name that a fresh machine publishes after a `run-2` of the same part ranks below that older `run-2`
paths: agents/orchestrator/pre_push.py, agents/orchestrator/gate_parts.py, agents/orchestrator/tests/test_pre_push.py, agents/orchestrator/tests/test_gate_parts.py, agents/orchestrator/reference.py, agents/orchestrator/README.md, docs/WORKFLOWS.md, docs/ops/reference/push-gate-checks.md, docs/ops/reference/commands.md
depends_on: TLS-169
tests: python3 -m unittest agents/orchestrator/tests/test_pre_push.py agents/orchestrator/tests/test_gate_parts.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py

### What
`gate_parts.py collect` asks the push gate about each record and sorts the gate's answers: which are against
the part it was asked about, which are a result (the part failed) and which mean that the record can never
count (another commit, another ROM, another share). The gate answers in sentences, so the sorting reads the
sentences. TLS-169 was to end that and could not: the gate's script was outside its paths, and it is a guarded
file. A test now fails when the sentences change, so the two cannot drift apart unseen; the sorting itself still
depends on wording.

Two smaller points of the same function, from the same review: its last line can read as a clean result while a
record was left out, and the order of a plain-named record published after a numbered one.

### Expected outcome
`collect` sorts the gate's answers by what the gate says they are, not by how the sentence is written, and its
last line never reads as a clean result when a record was left out.

### Proposed change
- `gate` of `pre_push.py` gives each problem with what it is, beside its text: the check, the part (or none) and
  a short kind (failed, another ROM, another commit, a guard, not run, and so on). Every caller that reads the
  texts today keeps working without a change (the builder of TLS-169 proposed a text that carries the three as
  attributes).
- `gate_parts.py` (`judged`, `cannot_count`) sorts by those, and the wording test becomes a test of the kinds.
- `collect`'s last line names a record that was left out because it cannot count.
- The fingerprint of `gate` in `agents/orchestrator/reference.py` and the generated pages are written again by
  the script.
- This changes the gate's script: the push that carries it needs the guard `gate` approved by a second party
  (`pre_push.py --approve gate`), after a reader has gone through the diff for anything that loosens the gate.

### Accepted when
- New tests, each failing without the change: a made-up problem whose sentence is reworded is still sorted
  right by `collect`; a newest record that cannot count beside an older passing one gives a last line that names
  it, and exit code 1.
- Nothing the gate refuses today is let through: the existing tests of `test_pre_push.py` pass unchanged, and a
  reviewer reads the diff of `gate` line by line against that.
- `python3 agents/orchestrator/reference.py --check`: 0 differ.

## The seat probe counts a message once, and the cost script's opening text says what a row is
team: tools
owner_team: engineering
priority: low
size: small
seen: 2
needs_owner: no
evidence: the review of TLS-168 (its Log, Dec 30, commit 76125cd9): `agents/orchestrator/seat_probe.py` adds `agent_cost.read_messages(path)["weighted"]` for each transcript of a seat (`entry_of`), so a seat whose agent was asked again would have the messages both transcripts hold counted twice; the first lines of `agent_cost.py` still say that every `agent-ID.jsonl` "is one agent", while an agent that is asked again has two; a row that lost its repeated messages still lists their models. A reader of the audit's records (DOC-008's Log, Dec 30): the same first lines, in the passage "Not read means", do not name three of the forms that the code leaves unread (a dash with spaces, `~`, a long dash). In the stored probe result of Dec 30 each seat was started once, so no stored number is wrong
paths: agents/orchestrator/seat_probe.py, agents/orchestrator/tests/test_seat_probe.py, agents/orchestrator/agent_cost.py, agents/orchestrator/tests/test_agent_cost.py, docs/ops/reference/commands.md
depends_on: TLS-168
tests: python3 -m unittest agents/orchestrator/tests/test_seat_probe.py agents/orchestrator/tests/test_agent_cost.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py

### What
TLS-168 made `agent_cost.py` count each message once across all transcripts. The seat probe adds a seat's cost
on its own, one transcript after the other, and still counts a shared message twice. It only shows when a seat
has two transcripts, which the probe treats as a fault of that seat anyway, so the number is wrong only in a
result that already says "not passed". Three sentences of the cost script's opening text are behind its code.

### Expected outcome
A seat's cost is counted the way the whole count is, and the cost script's opening text says what its rows are.

### Proposed change
- `seat_probe.py` counts a seat's transcripts with the function that leaves repeated messages out.
- `agent_cost.py`'s opening text: a file is one transcript, not one agent; the `agents` column of `--by-ticket`
  counts transcripts; the passage "Not read means" names every form the code leaves unread; a row's model column
  may name a model whose messages were all counted in another row.
- The generated page of commands is written again by its script if the opening text feeds it.

### Accepted when
- A new test, failing without the change: a seat with two transcripts that share messages has them counted once.
- The opening text is true of the code, read by a reviewer line by line.
- The existing tests of both files pass unchanged.

## The ticket tool refuses a yes that would leave a ticket stuck
team: tools
owner_team: engineering
priority: low
size: small
seen: 2
needs_owner: no
evidence: the review of TLS-145 (its Log, Dec 30, commit a325aff9): since that change `section` is refused under a recorded yes, so a yes recorded on a proposed ticket that has no "Accepted when" can no longer be approved (the move to approved asks for that section) and can no longer be given the section: it must be rejected, reopened and asked again. No open ticket is in that state. The builder of TLS-145 (same Log): the refusal of a builder's or a reviewer's name in `set_field` lists letters, digits, spaces, dots and dashes, and not the underscore that the name may hold since TLS-145; `set_field` is one of the functions whose fingerprint `agents/orchestrator/reference.py` holds
paths: agents/tickets/ticket.py, agents/tickets/README.md, agents/orchestrator/tests/test_tickets.py, agents/orchestrator/reference.py, docs/ops/reference/ticket-states.md, docs/ops/reference/commands.md
depends_on: TLS-145
tests: python3 -m unittest agents/orchestrator/tests/test_tickets.py; python3 agents/tickets/ticket.py check; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py

### What
Two small faults that TLS-145 left, both found by its builder or its reviewer. A yes can be recorded on a ticket
that then cannot move: the owner's words are on it, and the only way on is to reject it and ask again. And one
refusal of the tool lists the characters of a name without the underscore it accepts.

### Expected outcome
The tool never records a yes that it will not be able to act on, and its refusals say what it accepts.

### Proposed change
- `yes` is refused on a ticket that has no "Accepted when", with the words that say how to add it first.
- The refusal of a name in `set_field` names the underscore.
- The fingerprint of `set_field` in `agents/orchestrator/reference.py` and the generated pages are written again
  by the script.

### Accepted when
- New tests, each failing without the change: `yes` on a proposed ticket without "Accepted when" is refused and
  the ticket's file is byte for byte as before; the refusal of a name names the underscore.
- `python3 agents/tickets/ticket.py check`: 0 faults on the repository's tickets.
- `python3 agents/orchestrator/reference.py --check`: 0 differ.

## What a recorded yes of the owner holds still: the title, the paths and the tests, and how a yes is taken back
team: tools
owner_team: engineering
priority: normal
size: small
seen: 2
needs_owner: yes
evidence: the build and the review of TLS-145 (its Log, Dec 30, commit a325aff9): since that change the sections of a ticket cannot be written again once the owner's yes is recorded, but `set ID title`, `set ID paths` and `set ID tests` still change the ticket under the yes: the title is text the owner saw, and the paths say which files the approved work may touch. No word of the tool takes a yes back: a yes recorded in error is set aside only by rejecting the ticket and reopening it, which leaves "rejected" in its history
paths: agents/tickets/ticket.py, agents/tickets/README.md, agents/orchestrator/tests/test_tickets.py, agents/orchestrator/reference.py, docs/WORKFLOWS.md, docs/ops/how-to/14-escalate-owner-gated-work.md, docs/ops/reference/ticket-states.md, docs/ops/reference/commands.md
depends_on: TLS-145
tests: python3 -m unittest agents/orchestrator/tests/test_tickets.py; python3 agents/tickets/ticket.py check; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py

### What
The owner says yes to a ticket as it reads at that moment. TLS-145 made the tool hold the ticket's text still
after that. Three fields can still be changed afterwards: the title, the list of files the work may touch, and
the checks it names. A wider list of files under an old yes is work the owner did not see. The other side of
the same question: when a yes was recorded by mistake, the tool has no clean way to take it back.

This is the owner's own approval, so how strict the tool is with it is the owner's choice.

### Expected outcome
After the owner's yes a ticket cannot grow past what the owner saw without the owner seeing it, and a yes
recorded in error can be taken back in a way that the ticket's history shows for what it was.

### Proposed change
One of three, as the owner chooses:
- **Strict (the usual practice).** Under a recorded yes the title, the paths and the tests cannot be changed at
  all. A change needs the yes taken back and asked again. A new word `unyes ID --why TEXT` takes a yes back: it
  moves the yes into the Log, word for word, with the reason.
- **Paths may shrink, never grow (suits this project).** Under a recorded yes the title and the tests are held
  still, and the list of files can lose an entry but not gain one; a file to be added needs the yes asked again.
  The same new word `unyes`.
- **Leave the fields free, add only the word.** The three fields stay as they are; every change of one under a
  yes is written to the Log as "changed after the owner's yes" (it is written to the Log today, without those
  words), and `unyes` is added.

### Accepted when
- New tests, each failing without the change, for the choice made: a change of a held field under a recorded
  yes is refused and the ticket's file is byte for byte as before; `unyes` moves the yes into the Log and the
  ticket can be asked again without a rejection in its history.
- `python3 agents/tickets/ticket.py check`: 0 faults on the repository's tickets.
- The guide to escalation (`docs/ops/how-to/14-escalate-owner-gated-work.md`) names the way back.
