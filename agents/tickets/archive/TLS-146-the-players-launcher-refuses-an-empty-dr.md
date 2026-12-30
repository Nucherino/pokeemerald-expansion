---
id: TLS-146
team: tools
owner_team: player-experience
title: The players' launcher refuses an empty draw and names the file it could not read
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: the Log of TLS-110, QA's line of Dec 30 (one should-fix point and three notes)
depends_on: -
paths: agents/players/playthrough.py, agents/players/batch.sh, tests/tools_check.py
assignee: coder-115
reviewer: code-reviewer
tests: python3 tests/tools_check.py
tokens: 0
---

## What
`playthrough.py --draw ""` (an unset variable in a line) plays by the old rule without a word, while `batch.sh`
refuses `DRAW=`. `batch.sh` prints "started" for a draw the launcher then refuses, and the refusal is only in
`batch.log`. An empty or binary draw is refused without the file's name.

## Expected outcome
A line that names a draw either plays from that draw or starts nothing and says why, where the one who typed it
sees it.

## Proposed change
An empty `--draw` is refused before any player starts; a refused draw's line names the file; `batch.sh` reads the
draw (or asks the launcher to) before it prints "started". No player is started by any test: stand-ins only.

## Accepted when
- New tests with stand-ins: an empty draw, a binary one and one the launcher refuses each start nothing, end with
  a code that is not 0 and print one line that names the file.
- `python3 tests/tools_check.py` passes; `agents/players/fleet.sh` and `agents/orchestrator/job_auth.py` are
  unchanged.

## Decided
2026-12-30: complete. QA of batch G: ready, no must-fix (the reviewer's accept and QA's word both count for the merged commit)


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json). It changes the players' launchers and is tested with stand-in scripts only: no player is started.
- 2026-12-30, orchestrator: assignee set to 'coder-115' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-115: coder-115, commit f6b5a117: an empty --draw is refused, an empty or binary draw is refused with its file's name, and batch.sh has the launcher read the draw (--check-draw) before it starts anything or says 'started'; three new stand-in tests (they fail on the base), one older batch test given a `uv` stand-in; tools_check 127 OK, docs_check and check_config clean; tests/play and the whole orchestrator folder not run; no player started.
- 2026-12-30, code-reviewer: verdict accept for commit f6b5a11732d4c0b622121a2a3c8939fe3ce2fd04: Review of TLS-146 (f6b5a117): accept; only the three paths changed, the new tests fail without the change, it only adds refusals and a refused draw starts nothing; two notes on contrived draws (no file name, or more than one short line); check_play.py and check_server.py not run.
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-115, `f6b5a117`) and its reviewer's own (accept: only the three paths changed; with the base's scripts the 13 tests of the two classes give 14 failures; each part broken alone turns a test red; a refused draw starts nothing: no player, no launcher, no log, no id file, and 'started' is not printed; no approval line is touched, `fleet.sh` and `job_auth.py` are unchanged). One older test of the batch gained a stand-in for `uv` and kept its assertions: QA is asked about it for the guard `check-scripts`. Decided on the notes: a draw nested thousands deep, a number of thousands of digits, a file name with a line break and a very long repeated type stay as they are (each starts nothing; the line is only longer or lacks the name). Not run by either: `tests/play/check_play.py` and `check_server.py`, which the push gate runs for this file at the landing. The documents' two sentences are a writer's at the merge.
- 2026-12-30, code-reviewer: verdict accept for commit db2c0d49d021b931f7c0b0ab406a5d0d958c4128: Review of the documents of TLS-146 at db2c0d49: accept; the draw refusals and batch.sh's draw check read true (stand-ins only; tools_check BatchDraw Launcher 13 OK); note: two contrived files are not refused in one line that names them.
- 2026-12-30, code-reviewer: verdict accept for commit 1687a255a8aaa33fa637ec9ab7d966c34af0de57: Second look at the documents of TLS-146 at 1687a255: accept; the two added passages agree with batch.sh and playthrough.py by reading (one note on two contrived draw files); nothing was started.
- 2026-12-30, orchestrator: The two lines above are the documents' reviewer's own: the first read of what a writer (doc-keeper-70) wrote on `t/w3k` (`604ef3d5`: docs/WORKFLOWS.md 'Who plays what in a fleet' and the players' guide, 'A draw'): accept, a note only; and the second look at the branch's last commit: accept. The note stays as decided above: two contrived files (very deep nesting, a number of thousands of digits) are refused without one line that names them; neither starts anything.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, the orchestrator: implementing to testing.
- 2026-12-30, orchestrator: Merged as `fb43409c` on the audit's branch: the builder's commit and the writer's documents as one commit; the three files under the paths and the players' guide are the same as in the reviewed `1687a255`, and docs/WORKFLOWS.md holds the writer's lines for this ticket and no others. There: `tests/tools_check.py` 'Ran 127 tests', 'OK'; `fleet.sh` and `job_auth.py` unchanged. No player was started. The whole folder of the orchestrator's tests on the merged state, run by the orchestrator, after all five merges of this batch, in a checkout of its own (the landing's worktree at `08cf4d21`, Dec 30, 14:59:36 to 15:05:29 UTC, `python3 -m unittest discover -s agents/orchestrator/tests`): 'Ran 626 tests in 352.341s', 'OK', exit 0.
- 2026-12-30, the orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit e496477dc445aba5fa49cad9ea069f320ff6315a: QA of TLS-146 at fb43409c: ready; tools_check 127 OK (13 in its two classes), 14 failures on the old scripts; stand-ins only: no bad draw started anything, no input found where the old started nothing and the new starts something; fleet.sh and job_auth.py unchanged.
- 2026-12-30, orchestrator: The line above is QA's own (the second QA agent of batch G, a checkout of its own at `e496477d`; stand-ins only, no player and no `claude` was started). No must-fix and no should-fix. Its notes, all on made-up draws that start nothing: a draw nested very deep ends in a traceback and exit 1, and a number of more than 4300 digits ends in one line without the file's name, so 'one line that names the file' (docs/WORKFLOWS.md, 'Who plays what in a fleet') is not true for those two: the sentence goes to DOC-031, which holds that page. And `--report --check-draw` prints the report without reading the draw; no script calls it so; left as it is.
- 2026-12-30, the orchestrator: review to complete. QA of batch G: ready, no must-fix (the reviewer's accept and QA's word both count for the merged commit)
