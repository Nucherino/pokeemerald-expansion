---
id: TLS-202
team: tools
owner_team: engineering
title: The animation sheet's "before": four inputs that end badly or mislead
status: complete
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
reviewer: code-reviewer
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
2026-12-30: complete. QA ready at a02565ae with no must-fix; notes kept for the documents' last pass; not yet on dev


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-af.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix that a review found (four inputs of a picture tool's new option), of the kind the owner's answer O27 names; filed after that answer and approved under CLAUDE.md (tool fixes are built without asking), and reported to the owner as outside the set that was put before them (page 3 of the questions, the point that continues point 26); it changes no rule of the gate; its paths name no frozen surface of the audit (no game source, no ROM, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json); the script starts an emulator only when a person runs it, and the tests use stand-ins. It waits its turn behind the tickets that hold tests/tools_check.py.
- 2026-12-30, the orchestrator: assignee set to 'coder-140' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
- 2026-12-30, coder-140: TLS-202 (coder-140, f23a5d49): anim_sheet.py --before refuses an unreadable "before" in one line before the emulator, draws no repeated column, plays a move named twice once, refuses an empty or unmakeable DIR; 5 new tests (fail on the base), tools_check 140 OK, docs and config checks 0 faults, without --before byte-identical in five cases; no emulator run; guard check-scripts needs a second party's word.
- 2026-12-30, code-reviewer: verdict accept for commit f23a5d49ff329ebf48a40d4122ea890153f1d893: Review of TLS-202 (f23a5d49): accept. Each of the four faults has a test that fails on the base script and when the fix is broken; without --before the output is byte for byte the base's in five cases; 140 tool tests pass. Notes only: an unwritable existing folder still ends in a traceback after the play; docs/WORKFLOWS.md could name the two new behaviours.
- 2026-12-30, doc-keeper-90: Documents of TLS-202 (fd9a58cf): docs/WORKFLOWS.md, 'A move's animation': the run also stops before the emulator when one of the three kept files is missing or cannot be read; --replace-before keeps the run whatever is there; with --before a repeated move is played once; DIR cannot be empty. Differs from the builder's sentence: 'played once' is limited to --before, the only case where the code does it. Left as true: the row 'a move's animation', agents/teams/animation.md, tests/README.md. Not written up: an existing DIR without write rights still ends in a traceback after the play. The behaviour was checked by reading the code; the script and its tests were not run.
- 2026-12-30, code-reviewer: verdict accept for commit fd9a58cf37d9a047a015c21faf22613798f2c229: Review of the documents of TLS-202 at fd9a58cf: accept; the changed sentences of docs/WORKFLOWS.md hold against the code and were tried with stand-ins for the emulator, no other passage is out of date, reference, docs and ticket checks pass, and tools_check.py ran 140 tests OK.
- 2026-12-30, orchestrator: The four lines above: the builder's own (coder-140), the reviewer's own (accept at f23a5d49; notes only), a line the orchestrator put together from the document writer's report (the writer gave no line of its own; every clause is the report's), and the documents' reviewer's own (accept at fd9a58cf, the sentences tried behind stand-ins). Merged as ONE commit on the audit's branch, 32f4175aaca80f9b23a6bd98d9a381db14271fbb: both commits applied cleanly; tests/play/anim_sheet.py, tests/tools_check.py and docs/WORKFLOWS.md are the same there as at fd9a58cf (git rev-parse of each). docs/WORKFLOWS.md is not among this ticket's paths as filed: the paragraph was found incomplete by the builder and its reviewer, and the writer's change is the one paragraph. The orchestrator read the whole change. On the merged state, by the orchestrator: tools_check 'Ran 140 tests in 83.934s' 'OK'; AnimSheet 'Ran 9 tests' 'OK'; test_routing 'Ran 16 tests' 'OK'; --list-shared reads as before; docs_check clean; reference 0 differ; check_config three times 0 faults; evidence 0 changed or missing; ticket check 0 faults. No emulator was started and no comparison was drawn from a real game. NOT yet run on the merged state: the whole folder of the orchestrator's tests (once for the batch, before QA). Left open, as the reviewers' notes: an existing folder that cannot be written is accepted and the run ends in a traceback after the play; a readable but wrong picture, or notes with a wrong count of frames, pass; notes nested very deep end in a traceback before the emulator; a kept picture that lost only its last bytes is not refused (every pixel still reads). The guard check-scripts needs a second party's word at the landing (tests/tools_check.py): QA of this batch gives its sentence.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, the orchestrator: implementing to testing.
- 2026-12-30, the orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit a02565ae2143ae41ee7d6ad5e89bee63a1dde49d: QA of TLS-202 at 32f4175a: ready; damaged files refused before the stand-in emulator, no column twice, plain output byte for byte, old script fails 22+4. Note: with a folder in place of a kept file, --replace-before still ends in a traceback after the play.
- 2026-12-30, orchestrator: The line above is QA's own (the same QA agent, at a02565ae, behind stand-ins for the emulator and with the real picture library). No must-fix. Notes kept and not acted on: with a folder where a kept file should be, `--replace-before` plays the move and then ends in a traceback (contrived; the old script did the same; one sentence of docs/WORKFLOWS.md says 'whatever is there'): for the last pass of the documents; the refusal is argparse's four usage lines and one error line, as every refusal of that script. Not checked by QA and said so: no sheet was drawn from a real game, and one test of the file was skipped because QA's checkout has no build. Closed on QA's word; not yet on `dev`.
- 2026-12-30, the orchestrator: review to complete. QA ready at a02565ae with no must-fix; notes kept for the documents' last pass; not yet on dev
