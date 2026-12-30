---
id: TLS-188
team: tools
owner_team: engineering
title: The settings check sees a model in a command or a skill file, and a second effort in a launcher
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: follow-ups from QA of TLS-167, TLS-135 and TLS-171
evidence: QA of TLS-135 at eebcf072 (its Log, Dec 30), in made-up folders: `model:` or `effort:` in the head of `.claude/commands/x.md` or `.claude/skills/x/SKILL.md` gives 0 faults; `"--effort", "max"` added to `agents/players/interview.py` or `agents/players/playthrough.py` gives 0 faults; the repository holds no such file and no such line
depends_on: TLS-175
paths: agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py, agents/teams/README.md
assignee: coder-109
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_check_config.py; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
Since TLS-135 the settings check faults a model or an effort that is set outside `agents/config/models.yaml`:
in the settings files and in a script that is no launcher. QA found two places it does not look:
- the head of a command file or a skill file under `.claude/`, where the client may read `model:` (not tried
  with the client; the repository has none);
- a launcher itself: the three launchers are compared with the table for the model and the effort they carry,
  and a second `--effort` or `--model` further down the same file is not counted.

## Expected outcome
The rule `seats` names every place in the repository where a model or an effort would be set beside the table,
or the teams guide says which places it does not see.

## Proposed change
- A `model:` or `effort:` in the head of a file under `.claude/commands/` or `.claude/skills/` is a fault of the
  rule `seats`, as it is in a settings file.
- In a launcher, a model or an effort flag beyond the one the table is compared with is a fault.
- `agents/teams/README.md` (the paragraph on what the check does not see) says what is left.
- Nothing that is a fault today passes afterwards; the repository still gives `0 faults`.

## Accepted when
- A test in a made-up folder for each of the two, failing on the script as it is.
- `python3 agents/orchestrator/check_config.py` prints three lines that end `0 faults`; the existing tests pass
  unchanged.

## Decided
2026-12-30: complete. QA of batch G: ready, no must-fix (the reviewer's accept and QA's word both count for the merged commit)


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-w.md.
- 2026-12-30, orchestrator: proposed to approved. A tool fix inside the rule TLS-135 built (a model or an effort wherever one can be set): two places QA found the rule does not look. The repository holds no such file and no such line, so nothing that passes today fails. O27.
- 2026-12-30, orchestrator: One more for this ticket, from the documents' reviewer of DOC-028 (Dec 30): the script's own opening text (`agents/orchestrator/check_config.py`, about line 18) still says 'the two folders of tests', while its list `NOT_READ` names `tests/` and `agents/orchestrator/tests/` only; a model set under `agents/sim/tests` was a fault in the reviewer's copy. The documents were put right by DOC-028; the script's text is this ticket's.
- 2026-12-30, orchestrator: From QA of DOC-028 (Dec 30, at `d2571acd`): in `agents/teams/README.md` the sentence 'It does not read ... `tests/`' is true of the search for models and efforts only; the same script's search for the retired model table does read `tests/` (a made-up `tests/a.py` that named it was a fault). When this ticket changes the sentence, say which search reads what.
- 2026-12-30, orchestrator: From QA of TLS-175 (Dec 30, at `0f5d5bf5`), for this ticket's builder, text only: the opening text of check_config.py names among what the rule does not read (1) a committed link in place of `.claude`, of `app/.claude` or of a folder of role files, which is not followed (0 faults in made-up repositories), (2) a role file that the index lists and the disk lacks, and (3) a role file that is not UTF-8. docs/WORKFLOWS.md says the script's first lines name what else it does not read, so the sentence is true again once they do. The rule for a link is TLS-193, which waits for the owner.
- 2026-12-30, orchestrator: assignee set to 'coder-109' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-109: coder-109, TLS-188 at 0e2f6078: a `model`/`effort` in the head of a file under `.claude/commands/` or `skills/`, and another count of `--model`/`--effort` in playthrough.py or interview.py, are now faults; opening text and teams README say what is not seen. test_check_config 53 OK (13 new subtests fail on the old script), check_config 3 x 0 faults, reference 0 differ, docs_check 0/0; whole test folder not run. Unsure: whether the client reads `model:` from those heads (not tried).
- 2026-12-30, code-reviewer: verdict accept for commit 0e2f6078cfc7ff9364620b47565e2de9365b111b: Accept: both rules work and their tests fail without them; check_config.py only refuses more than at 30b7026a; 53 tests OK and three lines with 0 faults. To tidy: the comment on playthrough.py's counts is true only for a quoted flag (an unquoted one in a command string can take the usage line's place).
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-109, `0e2f6078`) and its reviewer's own (accept, with one should-fix: the comment above the launchers' counts says the count keeps a flag out of a command, which holds for a quoted flag only; an unquoted flag in a command string can take the usage line's place with 0 faults, as before the change). Decided: a second coder (coder-112) corrects the comment to what the code does, before the merge; the gap itself is not closed here (it would be a new rule: it is named in the opening text and noted for TLS-193's list). Accepted as built: a head that names `model:` inside a description is faulted although it sets nothing (it errs on the side of refusing; no such file exists). The builder measured, against the Log's line from QA of TLS-175: behind a link in place of the root's `.claude` or `.claude/agents` a permission mode IS found (1 fault); behind a link at `app/.claude`, `app/.claude/agents` or a sub-folder of role files it is not; the opening text says what was measured. The handoff's sentence and two READMEs' short descriptions are for the merge.
- 2026-12-30, coder-112: Fix round (d8d5e4b1): the comment, the opening text and the teams guide now say that an unquoted flag in a command string can take playthrough.py's usage line's place unseen (not closed, no code line changed); 53 tests OK, check_config 0 faults three times, reference and docs checks clean; noted, not fixed: an unquoted `-m` in a launcher's command string is not seen either.
- 2026-12-30, code-reviewer: verdict accept for commit d8d5e4b1c94e02aee02efdb93d1841cf26b6b3f6: Second look at d8d5e4b1: accept. The comment, opening text and README now match the code on the unquoted-flag case; no code or test changed; 53 tests OK, three lines 0 faults, the new tests fail on the old script. Two notes: an unquoted -m in a launcher's command string is not seen or named, and the split-string form also passes.
- 2026-12-30, orchestrator: The two lines above are the fixer's (coder-112, `d8d5e4b1`, who built none of the first commit) and the reviewer's second look (accept: the comment, the opening text and the teams guide agree with the code; the syntax tree is the same with the opening text left out; no test changed). The two notes (an unquoted `-m` in a command string is not seen; the flag and its value in two joined strings) go to TLS-193's list.
- 2026-12-30, code-reviewer: verdict accept for commit db2c0d49d021b931f7c0b0ab406a5d0d958c4128: Review of the documents of TLS-188 at db2c0d49: accept; command and skill heads are faulted as written (test_check_config 53 OK); should-fix for the orchestrator: the HANDOFF sentence that the settings check sees a model or an effort wherever one can be set is untrue.
- 2026-12-30, code-reviewer: verdict accept for commit 1687a255a8aaa33fa637ec9ab7d966c34af0de57: Second look at the documents of TLS-188 at 1687a255: accept; the HANDOFF sentence no longer claims every place is seen; add TLS-188 to the closed list when it closes.
- 2026-12-30, orchestrator: The two lines above are the documents' reviewer's own: the first read of what a writer (doc-keeper-70) wrote on `t/w3k` (`db2c0d49`: the row of the page on approvals, the two short descriptions of the settings check, the list in docs/WORKFLOWS.md 'Which checks'): accept, with one should-fix for the orchestrator's own file (the handoff said the settings check sees a model or an effort wherever one can be set, which is untrue: an escaped key in a command's head passes); and the second look after a second writer (doc-keeper-71, `3a2600ef`) corrected that sentence: accept. The handoff's sentence is merged in the reviewed words, by hand, because the handoff was rewritten on the audit's branch in between; when this ticket closes, the handoff's list of what is closed names it.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, the orchestrator: implementing to testing.
- 2026-12-30, orchestrator: Merged as `1d3b8922` on the audit's branch: the builder's commit, the second coder's and the documents as one commit; the three files under the paths and the four documents are the same as in the reviewed `1687a255`. The handoff's sentence, which the second writer changed on the integration branch, is set by the orchestrator into the paragraph as it stands now, in the reviewed words (the paragraph had been re-wrapped since, so the writer's lines did not apply). There: test_check_config 'Ran 53 tests', 'OK'; the settings check three lines '0 faults'. The whole folder of the orchestrator's tests on the merged state, run by the orchestrator, after all five merges of this batch, in a checkout of its own (the landing's worktree at `08cf4d21`, Dec 30, 14:59:36 to 15:05:29 UTC, `python3 -m unittest discover -s agents/orchestrator/tests`): 'Ran 626 tests in 352.341s', 'OK', exit 0.
- 2026-12-30, the orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit e496477dc445aba5fa49cad9ea069f320ff6315a: QA of TLS-188 at 1d3b8922: ready; 53 tests OK, 13 failures on the old script, three lines with 0 faults; in made-up folders no fault of the old script is lost; note: an unquoted -m or a split flag in a Python launcher passes unseen and is not named.
- 2026-12-30, orchestrator: The line above is QA's own (the second QA agent of batch G, a checkout of its own at `e496477d`). No must-fix and no should-fix. Its note: two ways of writing a flag in a Python launcher still pass unseen (`-m opus` without quotes inside a command's text, a flag written as two joined strings), and the check's opening text and the teams guide read as if their list of what is not seen were whole. Both ways are on TLS-193's list (it waits for the owner's yes, as it makes new faults); the handoff's sentence now says the list is not whole; the opening text and the guide are corrected with TLS-193, or by the documents' last pass if that ticket is not built. The orchestrator's brief said the old script counted the flags 'only in batch.sh'; it already counted `--model` in interview.py: the brief was inexact, the change is as the ticket says.
- 2026-12-30, the orchestrator: review to complete. QA of batch G: ready, no must-fix (the reviewer's accept and QA's word both count for the merged commit)
