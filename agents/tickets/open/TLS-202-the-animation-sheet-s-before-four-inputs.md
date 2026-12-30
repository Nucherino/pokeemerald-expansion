---
id: TLS-202
team: tools
owner_team: engineering
title: The animation sheet's "before": four inputs that end badly or mislead
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: found by the reviewer of TLS-162
evidence: the review of TLS-162 (`ecf4e3f4`), four notes, each tried by the reviewer with stand-ins for the emulator: a "before" picture that is cut short passes the check that it is whole (the check only asks whether the file exists), the move is then played and the run ends in a traceback, and an older comparison sheet stays in `--out`; when both runs' last frame number is a multiple of `--step` the last column of the comparison is drawn twice (the plain sheet drops that column); a move named twice with `--before` and nothing kept yet keeps the first play and compares the run with itself; `--before ""` (an unset shell variable) is taken and keeps the "before" in the current folder, and a folder that cannot be made ends in a traceback
depends_on: -
paths: tests/play/anim_sheet.py, tests/tools_check.py
assignee: coder-140
reviewer: -
tests: python3 tests/tools_check.py; python3 tests/docs_check.py
tokens: 0
---

## What
`tests/play/anim_sheet.py --before DIR` (TLS-162) keeps a move's sheet from before a change and later draws one
comparison of before and after. Its reviewer found four inputs it does not handle well. None starts anything it
should not, and none touches the game. Two can mislead a person who looks at the sheet (a comparison of a run with
itself; a last column drawn twice), and two end in a traceback where one line would do, one of them only after
the move has been played (a "before" picture that was cut short, which is what the owner's PC with its faulty
memory can leave behind).

## Expected outcome
Each of the four ends in one line that says what is wrong, before the emulator starts where that can be known
beforehand, or draws what a reader expects. A "before" that cannot be read as a picture is refused before the move
is played.

## Proposed change
- A kept "before" is whole only when its picture, its GIF and its notes can each be read as what they are (the
  picture's size is read; nothing is drawn); otherwise one line names the file and says how to keep a new one
  (`--replace-before`), before the emulator starts.
- The comparison drops the repeated last column the way the plain sheet does.
- The same move named twice in one run with `--before` is refused with one line, or played once: the builder
  says which, and why.
- An empty `--before` is refused by the option parser; a folder that cannot be made ends in one line.
- Tests in `tests/tools_check.py`, in the class that TLS-162 added, with the same stand-ins: no emulator is
  started and no game is built.

## Accepted when
- One new test for each of the four, each failing without the change; the four tests of TLS-162 pass unchanged.
- Without `--before` the script writes what it writes today (the sheet byte for byte, as TLS-162's reviewer
  compared it).
- `python3 tests/tools_check.py` passes; no file of the game, no emulator script and no stored result changes.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-af.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix that a review found (four inputs of a picture tool's new option), of the kind the owner's answer O27 names; filed after that answer and approved under CLAUDE.md (tool fixes are built without asking), and reported to the owner as outside the set that was put before them (page 3 of the questions, the point that continues point 26); it changes no rule of the gate; its paths name no frozen surface of the audit (no game source, no ROM, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json); the script starts an emulator only when a person runs it, and the tests use stand-ins. It waits its turn behind the tickets that hold tests/tools_check.py.
- 2026-12-30, the orchestrator: assignee set to 'coder-140' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
