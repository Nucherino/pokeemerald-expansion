---
id: TLS-237
team: tools
owner_team: engineering
title: A round without games that holds an interviewer's row ends in a traceback, and a caretaker's row may name a machine by an id-like word
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: follow-ups from QA of batch M and from the reviews of TLS-235, TLS-157 and DOC-035
evidence: the review of TLS-235 (Dec 30, its Log): `agents/orchestrator/aggregate.py`, the helper `last_end` in the part that reads `caretakers.json`: with no game in the round and a row for the interviewer's machine it reads the end of an empty list; the same review: a row's `machine` is checked for its form but a word that looks like a session's id is accepted
depends_on: -
paths: agents/orchestrator/aggregate.py, agents/orchestrator/tests/test_aggregate.py
assignee: coder-205
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_aggregate
tokens: 0
---

## What
The collector of a round reads `caretakers.json` (TLS-235). For a round in which no game ran but the file
holds a row for an interviewer's machine it stops with a traceback instead of one true line. And the file's
`machine` field takes any short word, so a session's id could be written into a stored, public file by
mistake.

## Expected outcome
The collector ends such a round with one line that says what is missing, and with the exit code its opening
text names for a faulty input. A row whose `machine` looks like a session's id (or holds anything but a
machine's name as the round's jobs carry it) is refused with a line that names the row.

## Proposed change
`aggregate.py`: the helper returns nothing for a machine without games and the caller says so in one line;
the check of a row's `machine` accepts only a name that one of the round's jobs carries (or the form the
guide gives) and names the row otherwise. Tests in `test_aggregate.py` for both, in made-up rounds.

## Accepted when
- A made-up round with no games and an interviewer's row: one line, the named exit code, no traceback.
- A row whose machine is an id-like word is refused; every stored round still collects as before
  (`aggregate.py --check` on each stored round prints what it printed).

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-ay.md.
- 2026-12-31, orchestrator: proposed to approved. a follow-up of this audit's reviews and QA that changes no rule: approved by the orchestrator under the owner's word of Dec 30, 16:25 UTC (O29); built when time and budget allow, else it stays approved for a later session
- 2026-12-31, orchestrator: assignee set to 'coder-205' (it was '-').
- 2026-12-31, orchestrator: approved to implementing. one builder (coder-205) in a worktree of its own; its two paths are no other ticket's that is being built
