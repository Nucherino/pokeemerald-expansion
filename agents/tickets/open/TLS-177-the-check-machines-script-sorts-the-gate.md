---
id: TLS-177
team: tools
owner_team: engineering
title: The check machines' script sorts the gate's reasons without reading their wording
status: review
resume: -
priority: low
needs_owner: no
owner_yes: -
size: normal
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-ups from the builds and reviews of three tool fixes (TLS-145, TLS-168, TLS-169)
evidence: the build and the review of TLS-169 (its Log, Dec 30, commit 06c646f0): the third line of its "Accepted when" (a collected record whose reason has another wording is still sorted right) is not met, because `gate` of `pre_push.py` gives its reasons as texts only and `gate_parts.py` (`judged`, `cannot_count`) sorts them by their wording; the builder's test `test_collect_sorts_the_gates_reasons_by_the_wording_pre_push_has` holds the two files together and fails when one of five wordings changes. From the same review's notes: when a part's newest record cannot count, `collect` leaves it out, copies the older passing one, and ends with "the gate counts what is here" beside exit code 1; a record under the plain name that a fresh machine publishes after a `run-2` of the same part ranks below that older `run-2`
depends_on: TLS-169
paths: agents/orchestrator/pre_push.py, agents/orchestrator/gate_parts.py, agents/orchestrator/tests/test_pre_push.py, agents/orchestrator/tests/test_gate_parts.py, agents/orchestrator/reference.py, agents/orchestrator/README.md, docs/WORKFLOWS.md, docs/ops/reference/push-gate-checks.md, docs/ops/reference/commands.md
assignee: coder-130
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_pre_push.py agents/orchestrator/tests/test_gate_parts.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py
tokens: 0
---

## What
`gate_parts.py collect` asks the push gate about each record and sorts the gate's answers: which are against
the part it was asked about, which are a result (the part failed) and which mean that the record can never
count (another commit, another ROM, another share). The gate answers in sentences, so the sorting reads the
sentences. TLS-169 was to end that and could not: the gate's script was outside its paths, and it is a guarded
file. A test now fails when the sentences change, so the two cannot drift apart unseen; the sorting itself still
depends on wording.

Two smaller points of the same function, from the same review: its last line can read as a clean result while a
record was left out, and the order of a plain-named record published after a numbered one.

## Expected outcome
`collect` sorts the gate's answers by what the gate says they are, not by how the sentence is written, and its
last line never reads as a clean result when a record was left out.

## Proposed change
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

## Accepted when
- New tests, each failing without the change: a made-up problem whose sentence is reworded is still sorted
  right by `collect`; a newest record that cannot count beside an older passing one gives a last line that names
  it, and exit code 1.
- Nothing the gate refuses today is let through: the existing tests of `test_pre_push.py` pass unchanged, and a
  reviewer reads the diff of `gate` line by line against that.
- `python3 agents/orchestrator/reference.py --check`: 0 differ.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-o.md.
- 2026-12-30, orchestrator: From the fix and the second look of TLS-169 (155840fb): `collect` prints 'the orchestrator takes this file out by hand' also when an older record of the same part lies beside the failed one. Shown in a made-up repository by the second coder and by the reviewer, each on its own: with a committed pass below it, taking an uncommitted failed run-2 out makes `pre_push.py --only NAME --part K/N` answer 'not run: the branch holds its passing record', so the failure is gone without a new run. The README says so since 155840fb; the printed note and the script's first lines do not. This ticket also makes the note say it (a test quotes the note). Neither established that a real run of machines produces a failed record above a passed one.
- 2026-12-30, orchestrator: proposed to approved. a tool fix filed after the owner's answer O27 and of the kind it names; approved under CLAUDE.md (tool fixes are built without asking), and reported to the owner as outside the set that was put before them; its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: From the review of TLS-169's documents (Dec 30, at `214ec0b2`): the sentence that taking a failed record out "makes the record before it the newest again: it counts again at once, and when it is committed the command answers `not run`" holds only when the failed record was never committed, or once its removal is committed: the gate and `pre_push.py` read the commit. The reviewer tried it: with a committed pass and a committed failed second record removed only from the folder, `--only NAME --part 1/2` ran again and wrote a third record. The sentence stands in `docs/WORKFLOWS.md` and in `agents/orchestrator/README.md`; both say it here, with the note that `collect` prints.
- 2026-12-30, orchestrator: From the build of TLS-140 (Dec 30, `4d391123`), three things in `pre_push.py` that its ticket did not ask for and that stay as they are: `--only ""` runs every check instead of refusing the empty name; `--skip` does not look at the names of the changed files; a check whose command is `unittest discover` with no folder names nothing that a guard could hold. The first belongs to this ticket's file; say in this ticket's build whether it is put right here or left.
- 2026-12-30, orchestrator: From QA of TLS-140 (Dec 30, at `40f51b6a`), three notes on the gate's script: (1) a check's command with `-t .`, or a stray file at the root whose name is a word of a command (`4` from `-j4`, `units`), makes the table "not whole", so that even `--list` refuses; (2) `PYTHONPATH=a:b` in a command is not read, and a guard whose paths name nothing that exists is accepted; (3) when the base already holds a file whose name is not UTF-8, the push that gives it another name is refused too, so the way out the message names does not go through the gate.
- 2026-12-30, orchestrator: From the build of TLS-141 (Dec 30, `c8f0b1eb`; its builder's own proposal, item G): the opening text of `agents/orchestrator/pre_push.py` lists what the guards hold as "the files the gate and the build run from (the two Makefiles, resources.yaml);". After TLS-141 that is no longer whole: `gate-inputs` also names the three makefile names GNU make reads first, and a guard `approvals` holds the files that decide whether a paid job may start. This ticket has the script in its paths, so the builder puts the sentence right in the same change (words only; no line of code for it).
- 2026-12-30, orchestrator: From the review of TLS-191 (Dec 30, at `9a767277`), for this ticket's builder: no test ties the list of guards in the opening text of `agents/orchestrator/pre_push.py` to the table, so a new guard could go unnamed there again (it happened with `approvals`). One test in test_pre_push.py: every guard the table holds is named in the opening text.
- 2026-12-30, orchestrator: From QA of TLS-166 (Dec 30, at `e0f314fd`, made-up folders), for this ticket's builder, in the text of `handed_on` in `agents/orchestrator/reference.py` (text only, unless the fix is one line and has a test): the script does not see a loop over a SLICE of a list of lists that changes the rows (`for row in SIZES[:]: row.append(...)` writes the pages), nor `vars()["SIZES"]` and `locals()["SIZES"]`, the twins of the refused `globals()`, nor a helper that is decorated, assigned again or defined twice, nor a built-in name defined again. Its text says a loop over the lists a table holds is found: name these limits there, in the words of the text's other limits.
- 2026-12-30, orchestrator: Found by the orchestrator in the gate's own run for the third landing (Dec 30, 14:42 to 14:51 UTC, `pre_push.py --base` at `6cb9ff45`, a run of all 19 checks), for this ticket's builder, in `agents/orchestrator/pre_push.py`: one quick check failed (`orchestrator-tests`), nine passed, and the nine checks of the tiers after it were each printed as 'not run (a check of the tier quick failed); no record'. The run's last line then said '18 of 19 checks passed for 6cb9ff45d7; failed: orchestrator-tests.': it counts what was not run as passed. Nothing gets through by it (the hook reads the records, and those nine have none), but the line is untrue. It must count what passed, what failed and what was not run, each as it is, with a test that fails without the change.
- 2026-12-30, the orchestrator: assignee set to 'coder-130' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
- 2026-12-30, coder-130: coder-130: built at bb7f799c: the gate gives each reason's kind, check and part (Problem) and collect sorts by them; collect's last line names what it did not copy and its note warns of taking a failed record out; the run's last line counts not-run checks apart; --only "" is refused; reference.py fingerprint and limits updated. test_pre_push, test_gate_parts, test_routing, test_reference: 146 OK; reference --check 0 differ; docs_check and check_config clean. Not run: whole folder, any gate check. Needs guard words gate and test-folders.
- 2026-12-30, code-reviewer: verdict accept for commit bb7f799c088f0251e7c3a9c6d9b5920b5b9b5c74: Review of TLS-177 at bb7f799c: accept. The listed checks pass (146 tests; reference 0 differ); the new tests fail without the change; old and new `gate` gave the same texts in the same order on made-up repositories. Three notes, none must-fix. The push needs guard words for `gate` and `test-folders`.
- 2026-12-30, doc-keeper-76: Documents of TLS-177 (32c8fbd6): one passage was untrue: docs/ops/how-to/16-investigate-a-check-script-change.md, 'If it fails', quoted the refusal of an empty name without --only; the builder's sentence is used, and the quote matches what `pre_push.py --list --only ""` prints (exit 2). Left as they were, still true: how-to 10 (its sample line has nothing not run; checked against the code, not run again), how-to 11 and 12, tutorial 4, the learn diagram 3, CHECKER.md, tests/README.md. WORKFLOWS.md, the orchestrator's README and the generated pages were the builder's. In code, not changed: the Problem docstring lists the kinds without not-needed.
- 2026-12-30, code-reviewer: verdict accept for commit 32c8fbd6ee77693ce8962f2cd241037843f4ec1e: Review of the documents of TLS-177 at 32c8fbd6: accept. The changed sentence in how-to 16 matches what `--list` prints; the warnings about taking a failed record out held in made-up repositories; reference --check 0 differ, docs_check clean, ticket check 0 faults, test_pre_push 73 OK, test_gate_parts 15 OK. One note: WORKFLOWS' sentence on the run's last line does not cover `--without`.
- 2026-12-30, orchestrator: The four lines above: the builder's own (coder-130), the reviewer's own (accept at bb7f799c, three notes), a line the orchestrator put together from the document writer's report (the writer gave no line of its own; every clause is the report's), and the documents' reviewer's own (accept at 32c8fbd6). Merged as ONE commit on the audit's branch, 2fe0ab962a3ff5f67b1be58443604b94c8208253: both commits applied cleanly. Seven of the eight changed files are the same there as at 32c8fbd6 (git rev-parse of each); docs/WORKFLOWS.md is not: it holds this ticket's sentences and also the paragraph 'A move's animation' as TLS-202 changed it after this ticket's base (32f4175a). Because that file is under this ticket's paths, the reviewers' accepts do not count for the merged commit, and a reviewer that built none of it reads the ticket's files at the merged commit before the ticket moves to review. docs/ops/how-to/16-investigate-a-check-script-change.md is not among the ticket's paths as filed: its one sentence quoted the refusal this ticket changes. The orchestrator read the whole change of pre_push.py and of docs/WORKFLOWS.md. On the merged state, by the orchestrator: test_pre_push, test_gate_parts, test_routing and test_reference 'Ran 146 tests in 256.541s' 'OK'; reference 0 differ; docs_check clean; check_config three times 0 faults; evidence 0 changed or missing. NOT yet run on the merged state: the whole folder of the orchestrator's tests (once for the batch, before QA). The reviewer's one slip, said by itself: it ran `pre_push.py --only " " --base HEAD~1` once in the builder's worktree without --list; the name is refused before any check or record (the same input in a made-up repository: exit 2), and git status stayed clean. Left open, as notes: the Problem docstring omits not-needed; a Problem cannot be copied or pickled (no caller does); the same branch given twice to --from names a record twice; WORKFLOWS' sentence on the run's last line does not cover a run with --without (the count line is not the last line there). The guards gate and test-folders need a second party's word at the landing: QA of this batch gives its sentences.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, the orchestrator: implementing to testing.
- 2026-12-30, code-reviewer: verdict accept for commit 2fe0ab962a3ff5f67b1be58443604b94c8208253: Review of the merge of TLS-177 at 2fe0ab96: accept. 9 of the 10 changed or listed files match 32c8fbd6; docs/WORKFLOWS.md differs only by TLS-202's animation paragraph (32f4175a), which touches nothing TLS-177 wrote; the commit's patch equals the ticket's two commits. No tests run.
- 2026-12-30, orchestrator: The line above is a reviewer's own (an agent that built and reviewed none of this ticket before, read-only; 1 agent, 49,257 tokens): it compared each file at 32c8fbd6 with the merged commit, found docs/WORKFLOWS.md the only one that differs, and that difference to be TLS-202's paragraph and nothing else (the diff from the ticket's base to the commit before the merge equals the diff from the reviewed commit to the merge, hunk for hunk); the merge's own patch equals the ticket's two commits; `git show --stat` names the same eight files. It ran no tests: the orchestrator ran the ticket's four test modules on the merged state (146 tests, OK), and the whole folder is run once for the batch before QA.
- 2026-12-30, the orchestrator: testing to review.
