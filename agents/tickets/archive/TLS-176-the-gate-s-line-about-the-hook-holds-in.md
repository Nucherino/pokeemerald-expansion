---
id: TLS-176
team: tools
owner_team: engineering
title: The gate's line about the hook holds in three more cases
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews and QA of the settings ticket and the push hook's ticket
evidence: the review and QA of TLS-116 (the ticket's Log, Dec 30): without `git` on the path a run exited 2 before the change and exits 1 now, with a `FileNotFoundError` from the `finally` block; `core.hooksPath` written as an absolute path, as `.githooks/` or as `./.githooks` reads as not installed; a `--list` that is refused prints no line about the hook
depends_on: -
paths: agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py
assignee: coder-71
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_pre_push.py; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
TLS-116 made a run of the checks say in its last line when the push hook is not installed. Three cases are left:
the helper that asks git raises when git itself is missing, which changes the exit code from 2 to 1 (the
ticket's own line was that the exit code never changes because of it); a hooks path that names the same folder
in another spelling is reported as not installed; and a refused `--list` says nothing about the hook.

## Expected outcome
The line about the hook never changes an exit code, is right for every spelling of the same folder, and is
printed whenever the script ends.

## Proposed change
- `hooked()` returns "not installed" when git cannot be run, instead of raising.
- It compares the folder the setting names with the repository's `.githooks`, both resolved, not the text.
- The line is printed on every way out of `main`, a refusal included.
- The functions `needed`, `gate` and `unapproved` are not touched (`reference.py` pins them).

## Accepted when
- New tests, each failing without the change: no git on the path gives the same exit code as before TLS-116; the
  three spellings read as installed; a refused `--list` ends with the line.
- `reference.py --check` ends with 0 differ.

## Decided
2026-12-30: complete. built by a coder, accepted by a reviewer that did not build it, merged with its documents (their own review: accept), and found ready by QA in a checkout of its own at the merged commit


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-n.md.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: assignee set to 'coder-71' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-71: TLS-176 (f574f3ba): the hook line no longer changes an exit code without git, reads any spelling of this checkout's .githooks as installed, and ends every way out of main; 4 new tests (failing before), test_pre_push + test_routing 74 OK, orchestrator folder 501 OK, reference 0 differ, check_config and docs_check clean; unsure: --gate now prints it too, also in the odd case of an absolute hooksPath to another checkout.
- 2026-12-30, code-reviewer: verdict accept for commit f574f3ba3247e1a795fdcf7a5b505033515e6e0e: code-reviewer: TLS-176 at f574f3ba accept. 501 orchestrator tests OK, reference.py 0 differ, the new tests fail on the old script and on three mutations. Should-fix: --gate can print 'NOT installed ... not checked' while checking (absolute path to another checkout's .githooks), and a passing --gate exits 1 if stdout is unwritable and the hook reads as missing. At the merge: how-to 01 step 7 is out of date.
- 2026-12-30, orchestrator: The two lines above are the builder's and its reviewer's own (accept at `f574f3ba`, with two points it would fix and the question whether `--gate` keeps the line). Decided, and one more round is asked of another coder (coder-72): (1) `--gate` prints no line about the hook. It is what the hook itself runs, so whenever it runs a hook is checking that push, and 'NOT installed ... is not checked' would be untrue exactly where it could print; a person never reads that way out. The ticket's words 'every way out of main' were the orchestrator's own and too wide: every way out that a person runs is meant. `--gate`'s output and exit codes are again exactly those of the script before this ticket. (2) On the other ways out a line that cannot be written (a closed pipe, a full disk) never changes the exit code. The reviewer's note on the how-to page (01, step 7) is the writer's at the merge.
- 2026-12-30, coder-72: coder-72: TLS-176 (405d267c, d384d39b): `--gate` prints no hook line and matches the script at 4508e125 (45 comparisons per buffering mode, 0 differ); a line that cannot be written changes no exit code; 2 new tests, 2 `--gate` expectations changed; test_pre_push + test_routing 76 OK, reference 0 differ, check_config and docs_check clean; orchestrator folder 502 of 503, the one failure is TLS-127's lock test with another worktree's emulator running.
- 2026-12-30, code-reviewer: verdict accept for commit d384d39b17200463e3d32e5cc8148d9bf88a028c: Re-review of TLS-176 at d384d39b: accept. --gate matches 4508e125 in 192 comparisons, an unwritable hook line changes no exit code, both fixes are shown by tests, 503 orchestrator tests pass; one how-to sentence (01-check-branch-and-gate-status.md:122) is for the writer at the merge.
- 2026-12-30, orchestrator: The two lines above are the fix round's coder's own (coder-72) and the second look's own (a reviewer that built neither round). The round built what the orchestrator decided: `--gate`, which the hook runs, prints no line about the hook and matches the script at 4508e125 in every case the reviewer compared (192), and a line that cannot be written changes no exit code on the other ways out. Two expectations of the first builder's tests changed with that decision (the rows about the line after `--gate`); no other assertion changed. For the writer at the merge: docs/WORKFLOWS.md ('Install it once per clone': `--gate` says nothing about the hook) and docs/ops/how-to/01-check-branch-and-gate-status.md step 7 (other spellings of this checkout's `.githooks` folder read as installed). The reviewer's note on a caller that runs main() in the same process with standard output as a string is left: no such caller exists.
- 2026-12-30, code-reviewer: verdict accept for commit e8a10ce9198dc1bb400a045b6c34c385a39aae56: Review of the documents of TLS-176 at e8a10ce9198dc1bb400a045b6c34c385a39aae56: accept with one should-fix; how-to 08 line 30 still says anything but `.githooks` needs setting up.
- 2026-12-30, code-reviewer: verdict accept for commit 8601cd6a05fdc5f62b8edf8beace657d83719de5: Second look at the documents of TLS-176 at 8601cd6a: accept; how-to 08 now agrees with hooked() and how-to 01; the three checks passed.
- 2026-12-30, orchestrator: The two lines above are the documents' reviewer's own (the first with one point to put right, which doc-keeper-52 did in `8601cd6a`: how-to 08 now counts another spelling of this checkout's own `.githooks` folder as installed, as how-to 01 does). The code (`d384d39b`, accepted at its second look) and its documents (doc-keeper-51, `a77067b1`, and the fix) are merged onto the audit's branch as one commit, `f2ec9db2`. The whole batch's tree at `16933118` equals the reviewed one at `8601cd6a` outside the records. The writer's wording differs from the builder's in one place, checked by the reviewer against the script: not every way out prints the line (`--help` and a mistyped option print none). pre_push.py is a guarded file (`gate`): a second party's sentence for it is asked of QA and goes to the landing's reader. QA is next.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit f2ec9db2df360a4b45ad51589119237e814443c9: QA of TLS-176 at f2ec9db2: ready; exit codes as before with git, and without git a run ends 2 again (1 before the batch); spellings read as claimed; --gate prints no line; 5 of 6 new tests fail on the old script. Note: "not checked" can print while another checkout's hook runs.
- 2026-12-30, orchestrator: The line above is QA's own (qa-release, a checkout of its own at 8f013533). Its notes, decided: the commit message's 'no exit code changes' is untrue where git is not on PATH (a bare run, --only, --part and --without went from a traceback's 1 to a refusal's 2): this is what the ticket asked for, and the record says it here; with core.hooksPath set to another checkout's absolute .githooks the line says the hook is not installed and the push is not checked, while git still runs that hook: the old script read it the same way, the line errs toward a warning, and it stays. 'Two expectations of older tests' in the reports means this ticket's own first round; no test that existed at 0e2e32ce changed. Closing on the reviewer's accept, the documents' reviewer's accept and this ready.
- 2026-12-30, orchestrator: review to complete. built by a coder, accepted by a reviewer that did not build it, merged with its documents (their own review: accept), and found ready by QA in a checkout of its own at the merged commit
