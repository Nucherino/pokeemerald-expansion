---
id: TLS-235
team: tools
owner_team: engineering
title: A round's manifest counts its caretakers' tokens from a file the orchestrator writes when it ends each machine's session
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-ups from the simulator job's run on a cloud machine
evidence: the simulator job's run on one cloud machine (Dec 30, round `audit-dec30-sim-pool`): the collector prints "GAP: the caretakers' tokens are recorded in no file: they are unknown, and in no total", and the manifest holds `caretakers: unknown`, although the orchestrator read the session's own usage (input, output, cache read, cache write, an estimate in dollars) when it ended the session, and wrote it only into the audit's ledger. The same at the fourth landing: four check machines' usage is in the ledger and in no file a script reads. `agents/orchestrator/aggregate.py` says in its opening text "No file records a caretaker's tokens: they are `unknown`" (TLS-154, closed, decided the gap line)
depends_on: -
paths: agents/orchestrator/aggregate.py, agents/orchestrator/tests/test_aggregate.py
assignee: coder-195
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_aggregate; python3 agents/orchestrator/aggregate.py audit-dec30-sim --check; python3 agents/orchestrator/aggregate.py r4 --check
tokens: 0
---

## What
A round on cloud machines pays for each machine's caretaker session as well as for its players. Only the
orchestrator can read what a caretaker used (the session's own usage, when it ends the session), and today it
has nowhere to put the numbers but its notes. So a round's manifest says `unknown` for the caretakers and
leaves them out of every total. With one small machine that is a line in a ledger; with a round on many
machines for many hours it is a part of the round's cost that no stored file holds.

## Expected outcome
A round's folder can hold one file with a row for each machine's caretaker session: the slot, the model's
family, the four token counts and the session's own estimate, as the orchestrator read them, with the day it
read them. The collector reads it, counts the caretakers into the round's tokens with the same weights as the
players, and prints the gap line only for a machine of the round that has no row. No session's id is in the
file. A round without the file reads exactly as today.

## Proposed change
`aggregate.py`: read `caretakers.json` in the round's folder (a list of rows; a row that is no object, or lacks
a count, is a gap line that names it, never a traceback); weigh each row as the players' rows are weighed; the
manifest's `caretakers` is the sum where every machine named in `round.json` has a row, and `unknown` with a
gap line that names the machines without one otherwise. The file is written by the orchestrator by hand from
the session's usage; the documents say which fields, and that the numbers are the session's own estimate, not
a bill. The two stored rounds have no such file and must read as before.

## Accepted when
- A made-up round with the file for every machine shows the caretakers' tokens in the manifest and in the
  total, and no gap line for them; with one machine's row missing it shows `unknown` and names that machine.
- A file that is not a list, a row that is no object, and a count that is no number each give a gap line and
  no traceback.
- `aggregate.py audit-dec30-sim --check` ends with 0 and `aggregate.py r4 --check` with 1, as before.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-aw.md.
- 2026-12-30, orchestrator: proposed to approved. a follow-up that changes no rule (the owner's choice O29 of Dec 30): the collector gains one file to read, and a round without it reads as before; listed for the owner in the audit's report. Built in this audit only if the budget allows; it matters before a round on many machines
- 2026-12-30, the orchestrator: assignee set to 'coder-195' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing. coder-195 in a worktree of its own; a reviewer that did not build it; coder-196 for what the review finds
- 2026-12-30, coder-195: coder-195: aggregate.py reads a round's caretakers.json (weights from agent_cost.py) and adds total_with_caretakers; unknown with a gap wherever a machine or a row would be left out; 10 new tests (67 OK, all 10 fail on BASE), five stored rounds' --check byte-identical; commit cb7e4042; full orchestrator tests and tools_check not run; guard test-folders needs a second party's word; documents still to write.
- 2026-12-30, code-reviewer: verdict accept for commit cb7e40423ab486fb53b436c3fae6042421292065: accept cb7e4042; 67 tests OK, the 10 new ones fail on BASE, the five stored rounds read byte for byte as before; notes only, plus the documents to be written at the merge (evidence-manifest.md, WORKFLOWS.md, the session-ending steps); guard test-folders needs a second party's word.
- 2026-12-30, orchestrator: The two lines above are the agents' own (builder and reviewer; branch t/TLS-235, base bac54e23; the reviewer broke the code three times to see the tests fail and restored it each time; no fixer was needed). Decided on the notes: (1) a caretakers' row's `machine` is any word and is echoed into the manifest and a gap line: a session's id written there by mistake would reach the public repository; the orchestrator writes the row as round.json names the machine (a branch, or the pool slot), and a check that refuses an id-like word is proposed as a follow-up. (2) `slot-3` in round.json and a branch ending in -slot-3 in a row are read as two machines, and the sum is `unknown` then: the documents say to write the machine as round.json does. (3) `total_with_caretakers` is a number where only some players' rows are missing, as `total_without_caretakers` is, and the gap lines name what is missing: accepted, as the builder flagged it. (4) The builder was stricter than its notes in four places (`unknown` for a missing job, a try with no slot, games with no `machines`, a token file that cannot be read): accepted. Not run by either: the whole orchestrator test folder and the whole tools' check (both at the merge). No stored round has a caretakers' file, and none is given one.
