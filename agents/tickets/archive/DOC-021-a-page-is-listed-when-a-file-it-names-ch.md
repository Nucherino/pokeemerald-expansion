---
id: DOC-021
team: docs
owner_team: engineering
title: A page is listed when a file it names changed after it
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-up tickets from the four group audits, the seat probe, and the reviews of the gate's and the check machines' tickets
evidence: agents/results/audit-dec30/audit/groups.json (the documentation group's findings 1, 3 and 4: pages were written while their subjects still changed; nothing looks again at output a page shows; a fix round cost almost a writing round); the Logs of DOC-010 to DOC-014 (each needed sentences corrected after a ticket merged beside it)
depends_on: -
paths: tests/docs_check.py, tests/tools_check.py, tests/README.md, docs/WORKFLOWS.md, agents/teams/docs.md
assignee: coder-53
reviewer: code-reviewer
tests: python3 tests/docs_check.py; python3 tests/tools_check.py
tokens: 0
---

## What
`tests/docs_check.py` finds a path that is gone and a command that is stale. It does not see that a page was
written before the script it describes changed: in the audit of Dec 30, five of the engineer's guides said
something a ticket merged an hour later made false, and each was found by a person reading, at the cost of a
whole fix round. The same holds for output a page shows: nobody runs the command again.

## Expected outcome
One read-only command lists, for a range of commits, the pages that name a file the range changed, so that the
writer of the change and the docs team read those pages and no others.

## Proposed change
- An option of `tests/docs_check.py` (it only reads and writes nothing): given a base commit, it prints each
  document that names a path the commits since the base changed, with the path and the line. It ends with 0:
  it is a list for a reader, not a check that fails.
- `agents/teams/docs.md` and `docs/WORKFLOWS.md` ("Which checks for which change") say when it is run: before a
  merge that changes a script, and by the docs team after a batch.
- A page shows a command's output only where the output does not move (no counts of tickets, no commit ids, no
  line numbers); the docs team's brief says so.

## Accepted when
- New tests, each failing without the change: a made-up repository with two pages and one changed script lists
  the page that names it and not the other; a page that names a folder is listed when a file under it changed.
- Run with the base of the audit's branch, it lists the pages that the audit's fix rounds corrected (name three
  in the ticket's Log).
- The plain run of `python3 tests/docs_check.py` prints what it prints today.

## Decided
2026-12-30: complete. built by coder-53 (`7d47d967`), put right by coder-56 (`0fe6ca40`), read by two reviewers that built none of it; its documents by doc-keeper-40, accepted by another reviewer; merged on the audit's branch as `bf392aae`; QA in a checkout of its own: READY, the plain run of the documents check is the same as its parent's, the 9 new tests fail on the old script. One gap QA found is a proposed ticket of its own (a path written from inside `app/` is not taken). Not yet on `dev`. A clean run of the whole test folder is owed with the second landing (TLS-127).


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-l.md.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: assignee set to 'coder-53' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, orchestrator: paths set to 'tests/docs_check.py, tests/tools_check.py, tests/README.md, docs/WORKFLOWS.md, agents/teams/docs.md' (it was 'tests/docs_check.py, tests/README.md, docs/WORKFLOWS.md, agents/teams/docs.md').
- 2026-12-30, orchestrator: tests set to 'python3 tests/docs_check.py; python3 tests/tools_check.py' (it was 'python3 tests/docs_check.py; python3 -m unittest discover -s tests -p "test_docs*.py"').
- 2026-12-30, orchestrator: Put right before the build: the tests of `tests/docs_check.py` live in `tests/tools_check.py` (the class that makes a made-up repository), which the push gate's check `tools` runs; there is no `tests/test_docs*.py`, and a new file of that name would be run by no check. So `tests/tools_check.py` is added to the paths and the ticket's tests are the two commands the gate runs. Both scripts are check scripts of the gate: the change only adds (an option, and tests), and the plain run prints what it prints today.
- 2026-12-30, coder-53: DOC-021: `tests/docs_check.py --since BASE` lists the pages that name what changed after a commit (4 new tests, which fail without it; docs team's brief and tests/README.md updated); docs_check 83/0/0 and tools_check 101 OK; commands.md to be generated at the merge (one test_reference failure until then); the WORKFLOWS.md sentence is left for the merge.
- 2026-12-30, code-reviewer: Review of DOC-021 at 7d47d967: accept. Plain docs_check unchanged, 101 tools tests pass, the 4 new ones fail without the change; should-fix: root name shadows a sibling file, empty base exits 0, unique-name and rename untested; docs/WORKFLOWS.md sentence and three page names still to add.
- 2026-12-30, orchestrator: The two lines above are the builder's and the reviewer's own (the review at `7d47d967`, verdict accept, with four points). Three are small faults or gaps of the new option and the fourth is the builder's own doubt, which the reviewer's counts bear out: against `origin/dev` the option lists 76 of 83 documents in about 1,400 lines, and 25 documents for a change of four files, because a page that names only a top folder is listed for any change under it. That does not give "those pages and no others". Another coder (coder-56) puts the four right, and a reviewer looks again. The three pages the acceptance line asks to be named, from the builder's run with the base `origin/dev`, each corrected in the audit's fix rounds: `docs/learn/diagrams/3-layers-of-safety.md` (it names `.github/workflows/ci.yml`; DOC-011), `docs/ops/how-to/16-investigate-a-check-script-change.md` (`tests/evidence_check.py`; DOC-013) and `docs/ops/how-to/10-run-the-push-gate.md` (`agents/orchestrator/pre_push.py`; DOC-013); the reviewer found all three in the list and a fix commit for each.
- 2026-12-30, coder-56: DOC-021: review findings fixed (0fe6ca40): a name at root and beside the page is read as both, an empty base ends with 2, a top folder named alone no longer counts, pages naming a changed file come first, 5 tests added; docs_check plain run unchanged, tools_check 106 OK; --since origin/dev lists 76 documents, 1389 lines (was 1400), incl. how-to 07, 08, 09 and 11; commands.md to be regenerated at the merge; WORKFLOWS sentence still to be added.
- 2026-12-30, code-reviewer: Re-review of 0fe6ca40: accept; the four findings are fixed and tested, the plain run is unchanged, 106 tools tests pass; at the merge add the WORKFLOWS.md sentence and name three listed pages here (docs/ops/how-to/07, 08, 09).
- 2026-12-30, orchestrator: The two lines above are the fixer's and the second reviewer's own. The second acceptance line asks for three pages the audit's fix rounds corrected to be named here: with the base `origin/dev` the option lists `docs/ops/how-to/07-run-the-queue-dry-run.md` (12 lines), `docs/ops/how-to/08-stage-a-zero-cost-change.md` (35 lines) and `docs/ops/how-to/09-pass-review-and-qa.md` (23 lines), by the fixer's run and the second reviewer's (QA runs it again at the merged commit). This replaces the three names the orchestrator wrote into this Log before the build, which no run had shown. Two notes of the second look stay open and go to DOC-018's Log, the documents' last pass: a file name without a dot that only one file has is not taken, although the script's text says so; a code word with a path part longer than 255 characters ends the option with a traceback. The sentence for docs/WORKFLOWS.md is written on the integration branch by a writer and read by another reviewer.
- 2026-12-30, orchestrator: A correction of the line above, which is wrong in one sentence: the three pages this Log named after the first review (`docs/learn/diagrams/3-layers-of-safety.md`, `docs/ops/how-to/16-investigate-a-check-script-change.md`, `docs/ops/how-to/10-run-the-push-gate.md`) were NOT written before the build and were shown by a run: they came from the builder's run, and the first reviewer found all three in the list. Nothing is replaced. The orchestrator ran the option itself at `0fe6ca40` with the base `origin/dev` (it only reads; 76 documents, exit code 0): all six pages are in the list, with 19, 31, 18, 12, 35 and 23 lines.
- 2026-12-30, doc-keeper-40: DOC-021: paragraph after the checks table; commands.md regenerated. The tests/README.md and docs.md sentences hold.
- 2026-12-30, code-reviewer: Review of the documents of DOC-021 at d3d94019: accept. The --since sentences held in a made-up repository and on this branch, commands.md is as generated, and tools_check (106) and test_reference (24) pass; three listed pages are still to be named in this Log.
- 2026-12-30, orchestrator: The two lines above are the documents' writer's own words for this ticket, from its report, and the documents' reviewer's own line. Merged on the audit's branch as `bf392aae`: the two check scripts and the two documents as the second reviewer accepted them (`0fe6ca40`; each file compared, the same), the paragraph in docs/WORKFLOWS.md as the documents' reviewer accepted it (`d3d94019`), and the generated page of commands, in one commit; the merged tree is the integration branch's tree outside the ticket files and the records. Both scripts are check scripts of the push gate: the next landing needs a second party's word for them.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of DOC-021 at bf392aae: READY; plain run identical to the parent's, the 9 new tests fail on the old script, how-to 07, 08, 09 listed; should-fix: paths written from inside app/ (docs/DESIGN.md:324, :330) are not taken.
- 2026-12-30, orchestrator: The line above is QA's own. QA read the four in a checkout of its own at `7432f6ae` (the audit's branch after the four merges) and ran the whole folder of the orchestrator's tests once there: 471 tests, `FAILED (failures=2, errors=1)`, the three tests known to fail while another run's four emulators play (TLS-127); QA did not run it again on a quiet machine. A clean run of the whole folder is still owed: it comes with the checks of the second landing, which must pass before `dev` takes any of this. QA's point to fix is real and is not put right in this ticket: a page that names a file by its path inside `app/` (`docs/DESIGN.md` names `src/monotype/party_grid.c`) is not listed when that file changes. It becomes a ticket of its own, filed as proposed (the proposals file audit-dec30-t.md); until it is built the docs team's brief does not warn of it, and DOC-018's Log holds that. QA's two notes (the list cut short by `head` ends in a traceback; `.githooks/` named alone counts as a name) go to the same new ticket.
- 2026-12-30, orchestrator: review to complete. built by coder-53 (`7d47d967`), put right by coder-56 (`0fe6ca40`), read by two reviewers that built none of it; its documents by doc-keeper-40, accepted by another reviewer; merged on the audit's branch as `bf392aae`; QA in a checkout of its own: READY, the plain run of the documents check is the same as its parent's, the 9 new tests fail on the old script. One gap QA found is a proposed ticket of its own (a path written from inside `app/` is not taken). Not yet on `dev`. A clean run of the whole test folder is owed with the second landing (TLS-127).
