---
id: TLS-169
team: tools
owner_team: engineering
title: The check machines' script reads a later record of the same name
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-up tickets from the four group audits, the seat probe, and the reviews of the gate's and the check machines' tickets
evidence: the Log of TLS-147 (the reviewer's should-fix of Dec 30: `gate_parts.py` reads the base names only); the Log of TLS-114 (the reviewer's notes of its fourth and sixth looks, and QA's gaps of Dec 30)
depends_on: TLS-114, TLS-147
paths: agents/orchestrator/gate_parts.py, agents/orchestrator/tests/test_gate_parts.py, agents/orchestrator/README.md
assignee: coder-41
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_gate_parts.py agents/orchestrator/tests/test_pre_push.py; python3 tests/docs_check.py
tokens: 0
---

## What
Since TLS-147 the gate writes a later record beside a committed one (`NAME.part-K-of-N.run-2.json`,
`build.run-2.json`) and reads the highest number. `gate_parts.py` still knows the base names only: `publish` does
not take a `.run-N` part record to the machine's branch, `collect` does not copy one, and `plan` and `collect` read
only `build.json` for the ROM. Today this fails on the safe side (a record that is not copied cannot count), but a
part that was run a second time on a machine can never be collected. Three smaller points of the reviews: `collect`
sorts the gate's reasons by their wording; `collect --round` prints the events of the first try only; and the
first lines' sentence on exit code 1 does not say that a record `--parts` leaves out is not copied either.

## Expected outcome
A part record with a number is published and collected like the first, the ROM is read from the newest build
record, and what `collect` prints does not depend on the wording of another script's message.

## Proposed change
- `PART_FILE`, `publish`, `collect`, `plan` and `cannot_count` read a record's highest number, with the same
  rule as `pre_push.py` (one function shared or the same pattern, said in a comment).
- `collect` tells the gate's reasons apart by something `pre_push.py` gives it (a code or a key), or the two
  scripts share the texts; `collect --round` prints the events of the try that is collected.
- The first lines and `docs/WORKFLOWS.md` say what is true after the change.

## Accepted when
- New tests, each failing without the change: a machine's second run of a part (a committed failed record, then
  a passing `run-2`) is published, collected and counted by the gate; a commit whose newest build record is
  `build.run-2.json` is planned and collected with that ROM; a collected record whose reason has another
  wording is still sorted right.
- The existing tests of both files pass unchanged.

## Decided
2026-12-30: complete. closed with one line of "Accepted when" NOT met: lines 1, 2 and 4 hold (QA, in a checkout of its own: 68 tests pass, the new tests fail on the old script); line 3, sorting the gate's reasons without reading their wording, is not met and not waived: it is TLS-177, approved, which can be built only after this ticket is closed. Built by coder-41 (`06c646f0`) and put right by coder-44 (`155840fb`), accepted by reviewers that built none of it; documents by doc-keeper-27, accepted by another reviewer; merged as `ccffd199`. Not yet on `dev`. One wrong sentence on a committed failed record stays in two documents until TLS-177.


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-l.md.
- 2026-12-30, orchestrator: proposed to approved. a fault of a tool shown by a run of Dec 30 (its evidence line); tool fixes are built without asking (CLAUDE.md, Who decides); no decision about the game or about paid work; not started under the audit's present scope
- 2026-12-30, orchestrator: From the reviewer of TLS-114 (its third look, 1fde3394): the paragraph on a machine 1 that does not pass frees only the jobs of machines never sent a message; a machine 1 that reports without having run its job (another ROM, or the check refuses to run) wrote no job record either, and its job stays assigned. The text should say: every job without a published record gets slot-lost. To be written with this ticket.
- 2026-12-30, orchestrator: From QA of TLS-147 (d518b2c2): with a committed failed build.json and a passing build.run-2.json, gate_parts.py plan refuses and says to run --only build, which answers 'not run': a dead end until this ticket reads the newest build record. Until then: retry a failed build before its record is committed.
- 2026-12-30, orchestrator: paths set to 'agents/orchestrator/gate_parts.py, agents/orchestrator/tests/test_gate_parts.py, agents/orchestrator/README.md' (it was 'agents/orchestrator/gate_parts.py, agents/orchestrator/tests/test_gate_parts.py, agents/orchestrator/README.md, docs/WORKFLOWS.md').
- 2026-12-30, orchestrator: docs/WORKFLOWS.md is taken out of the paths (TLS-168 named it too, and both are built side by side): the builder gives the text for the commands document in its report and the orchestrator applies it at the merge, where the reviewer reads it. pre_push.py is not in the paths: the builder uses what that script already offers and changes nothing in it.
- 2026-12-30, orchestrator: assignee set to 'coder-41' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-41: coder-41 (06c646f0): gate_parts.py publishes, collects and reads the newest .run-N part and build records, and --round prints each job's last try's events; the gate's reasons are still sorted by wording (pre_push.py gives texts only), pinned by a test; 3 new tests; 427 tests of the orchestrator folder OK, docs_check 0/0, reference 0 differ, check_config 0 faults; no real machine.
- 2026-12-30, code-reviewer: Reviewer, TLS-169 at 06c646f0: accept. 68 tests and the document and config checks pass; the second-run and newest-build tests fail on the old script; the third acceptance line (wording-free sorting) is not met and needs a pre_push.py change, to waive or file; one docstring clause on --round overstates.
- 2026-12-30, orchestrator: The two lines above are the builder's and the reviewer's own (the second wave's run). The third line of 'Accepted when' (a record whose reason has another wording is still sorted right) is NOT met. It was not asked of this build: the orchestrator's brief told the builder not to change pre_push.py (a guarded file, outside this ticket's paths) and, if the gate gives texts only, to keep the sort by wording under a test that fails when the wording changes; the gate gives texts only, and the test is there. The line is not waived: it is TLS-177 (proposed), with the reviewer's two notes on collect. This ticket closes, when it does, with that said in its closing words. The reviewer's other point (one clause of the first lines on --round) and the README's passage on the file taken out by hand are with a second coder (coder-44); the reviewer's seat looks again after it.
- 2026-12-30, coder-44: TLS-169 review fixes (155840fb): the README says which failed part record is taken out (the newest, numbered or not) and that doing so lets an older pass count again; gate_parts.py's first lines no longer tie the events to the collected part record; 68 tests, docs_check, reference --check and check_config pass; open: collect's printed note has no such warning, and the third "Accepted when" line needs pre_push.py (own ticket).
- 2026-12-30, code-reviewer: Reviewer, second look at 155840fb: accept. Both should-fixes are fixed (text only); 68 tests and the three document and config checks pass. Open for the orchestrator: the docs/WORKFLOWS.md text at the merge, and the 'another wording' bullet of 'Accepted when', which is not met.
- 2026-12-30, orchestrator: The two lines above are the second coder's and the reviewer's seat's own (a reviewer that built none of it; its look is at 155840fb, the branch's last commit). Both text points are fixed; no behaviour and no test changed in the fix. Still open, and said so: the third case of 'Accepted when' is not met (TLS-177). Not merged yet: after the first landing's candidate is fixed, with the two coders' text for docs/WORKFLOWS.md ('Which checks for which change'), which a reviewer reads there. From the second coder and the reviewer, added to TLS-177: collect's printed note says to take a failed record out by hand and carries no warning that an older committed pass then counts again.
- 2026-12-30, doc-keeper-27: TLS-169: WORKFLOWS "Which checks for which change": steps 2, 5, 6, 7, the machine 1 paragraph, the failed-record bullet.
- 2026-12-30, code-reviewer: Review of the documents of TLS-169 at 214ec0b2: accept, 14 tests OK; one should-fix: the 'counts again at once ... not run' sentence about removing a failed record holds only when that record was not committed (also in the orchestrator README). No check machine was run.
- 2026-12-30, orchestrator: The two lines above are the writer's and the reviewer's own, about this ticket's documents: one writer brought the documents of three merged fixes up to date on an integration branch (one commit a ticket), and a reviewer that wrote none of it read every changed sentence against the code. Merged on the audit's branch as `ccffd199`: the builder's change as its reviewer accepted it (`155840fb`) and this ticket's documents, in one commit. `214ec0b2` is the integration branch's last commit, which the reviewer read; outside the ticket files and the audit's own records its tree is the tree of `ccffd199`, the last of the three merges (`git diff --stat` prints nothing). QA has not looked yet. The reviewer's should-fix is one sentence of the builder's own file as well as of the commands document, and both were accepted; it is not changed after the accept and goes to TLS-177, which already holds the note that `collect` prints about the same step.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of TLS-169 at ccffd199: ready to close with one line open; lines 1, 2 and 4 hold and 68 tests pass, but line 3 (sorting a reworded reason) is not met and stays with TLS-177, as does one wrong sentence on taking out a committed failed record.
- 2026-12-30, orchestrator: The line above is QA's own, from a checkout of its own at `7f283828` (the audit's branch after the three merges). QA also ran the whole folder of the orchestrator's tests once on the merged state (`7f283828`): 437 tests, 2 failures and 1 error, which QA calls "not a pass". All three are in the tests of the queue and the locks, which none of the three merged changes touches; each failed again alone, and QA traced them to the four emulators of the first landing's check run, which fill this machine's count of four (two pass with a process list of their own; the third passes when the count is raised; TLS-127 holds all three). A clean run of the whole folder is still owed: it comes with the checks of the second landing, which must pass before `dev` takes any of this. The third line of "Accepted when" is not met and is not waived: the gate's reasons are still sorted by their wording, under a test that fails when a wording changes. It is TLS-177, approved, which depends on this ticket and so can be built only once this one is closed.
- 2026-12-30, orchestrator: review to complete. closed with one line of "Accepted when" NOT met: lines 1, 2 and 4 hold (QA, in a checkout of its own: 68 tests pass, the new tests fail on the old script); line 3, sorting the gate's reasons without reading their wording, is not met and not waived: it is TLS-177, approved, which can be built only after this ticket is closed. Built by coder-41 (`06c646f0`) and put right by coder-44 (`155840fb`), accepted by reviewers that built none of it; documents by doc-keeper-27, accepted by another reviewer; merged as `ccffd199`. Not yet on `dev`. One wrong sentence on a committed failed record stays in two documents until TLS-177.
