---
id: TLS-135
team: tools
owner_team: engineering
title: The settings check sees a model wherever one can be set
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, unsafe item 10 and findings cost-3 (partly), cost-2 (partly)
depends_on: TLS-115
paths: agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py
assignee: coder-61
reviewer: code-reviewer
tests: python3 agents/orchestrator/check_config.py; python3 -m unittest discover -s agents/orchestrator/tests
tokens: 0
---

## What
`check_config.py` compares three named launchers, the role files and the guide's table. A model or an effort in
`.claude/settings.json` or `settings.local.json` (also under `env`), or in a script it does not list that passes
`--model` to the `claude` program, gives 0 faults. And no role file says which tools its seat needs: each
withholds the same six, so "changes nothing" is a sentence for every seat that keeps the tools to edit, publish
and message.

## Expected outcome
The check fails for a model or an effort set anywhere it does not know.

## Proposed change
The check reads the two settings files (also under `env`) and every tracked script for a model or an effort given to the `claude` program. It reads them; it changes neither.

The second half of this ticket as it was filed, a `tools` line for the seats that only read and a second run of the seat probe, is TLS-181: the probe is a paid run and needs the owner's yes.

## Accepted when
- The four probes of the audit each give a fault, as tests with made-up files: a model or an effort in `.claude/settings.json`, in `settings.local.json`, under `env`, and in a script the check does not list that passes `--model` to the `claude` program.
- The repository as it is gives 0 faults; the existing tests pass unchanged; `.claude/settings.json` and the role files are not changed.

## Decided
2026-12-30: complete. Reviewed (accept, by a reviewer that built none of it) and checked by QA (ready for eebcf072). On the audit's branch as eebcf072; not yet on `dev`. Follow-ups: DOC-028, TLS-188.


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: section 'Expected outcome' written.
- 2026-12-30, orchestrator: section 'Proposed change' written.
- 2026-12-30, orchestrator: section 'Accepted when' written.
- 2026-12-30, orchestrator: paths set to 'agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py' (it was 'agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py, .claude/agents/').
- 2026-12-30, orchestrator: Split on Dec 30 before its approval: this ticket keeps the wider settings check; the seats' `tools` lines and the second run of the seat probe are TLS-181, which needs the owner's yes (a paid run). The paths no longer name `.claude/agents/`.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: assignee set to 'coder-61' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-61: TLS-135, coder-61: the settings check's rule `seats` now faults a model or an effort in .claude/settings.json or settings.local.json (also under env) and in any tracked script that is not a listed launcher (f4ed2787, e7cd284a). Test file 38 OK, check 0 faults, docs and reference checks clean; full folder 471 tests with 3 known load failures and 1 test_locks timing failure that passes alone. Open: the gate does not ask for `config` on every script path.
- 2026-12-30, code-reviewer: Review of TLS-135 at e7cd284a: fix. The push gate's config pass pattern no longer matches the new output line of rule seats; -m and a launcher's --fallback-model are not found.
- 2026-12-30, orchestrator: The two lines above are the builder's and the reviewer's own (the review at `e7cd284a`, verdict fix). What must be fixed: the rule `seats` now ends its line with other words, so the push gate's check `config`, whose passing line the table of checks holds as a pattern, would judge a clean run as failed. The reviewer found it by applying the table's pattern to the script's real output; no run of the gate showed it, and the builder's checks did not include one. Another coder (coder-62) puts the new words first, adds a test that holds the real output against the table's real pattern, and takes the reviewer's two other points (`-m`, and `--fallback-model` in a listed launcher) or says in the script's text that they are not found.
- 2026-12-30, coder-62: TLS-135 fix after review: the check's `seats` line ends as the push gate reads it again (it would have failed `config` on a clean repository), claude's `-m` before a model and `--fallback-model` in a launcher are faults; test_check_config.py 42 OK, check 0 faults, docs_check and reference --check clean, orchestrator folder 475 run with only the 3 known load failures.
- 2026-12-30, code-reviewer: Review of TLS-135 at b953f32a: accept; the three findings are fixed and each new test fails without its fix; the four probes fault and the repository gives 0 faults; the orchestrator's folder has only the 3 known load failures of 475; left as notes: stale quoted output in docs/ops/reference/README.md and two -m edge cases.
- 2026-12-30, orchestrator: The two lines above are the fixer's and the second reviewer's own (the review at `b953f32a`, verdict accept). The code stands on the integration branch `t/w3c` as `a1636887`, the two files byte for byte those of `b953f32a`; the documents' sentences come with it in one commit at the merge. The reviewer's notes: the three pages that quote the check's old line are named for the documents' writer; the two edges of `-m` and the builder's point about which paths ask for the `config` check are on the Logs of TLS-175 and TLS-174.
- 2026-12-30, doc-keeper-46: TLS-135: the eight passages that described or quoted the settings check; the teams guide now says what it does not see.
- 2026-12-30, code-reviewer: Review of the documents of TLS-135 at 75ad98dc: ACCEPT. Changed passages and quoted output match check_config.py; notes: the short summaries are wider than the check (limits are in the teams guide), and two pages omit the third output line (older). test_check_config 42 OK.
- 2026-12-30, orchestrator: The two lines above are the writer's (doc-keeper-46, from its report; its commit of this ticket's documents is `a00f8a70` on the integration branch `t/w3c`) and the documents' reviewer's own (verdict accept, with notes and no finding to fix). The code on that branch is `a1636887`, byte for byte the commit its reviewer accepted. Code and documents go onto the audit's branch in one commit once the second landing's candidate is cut, so that the candidate holds only what QA has read; QA then reads the merged state.
- 2026-12-30, code-reviewer: verdict accept for commit 75ad98dc19a016b3a10fd18dc62e0f97a8c9a860: Review of the documents of TLS-135 at 75ad98dc: ACCEPT. Changed passages and quoted output match check_config.py; notes: the short summaries are wider than the check (limits are in the teams guide), and two pages omit the third output line (older). test_check_config 42 OK.
- 2026-12-30, orchestrator: The verdict line above holds the documents' reviewer's own words a second time, now in the tool's fixed form (the tool has it since this batch's own merge). The commit it names, `75ad98dc`, is the tip of the integration branch the reviewer read: it holds this ticket's code, byte for byte as its code reviewer accepted it, and its documents. Merged onto the audit's branch as `eebcf072` (code, documents and the pages `reference.py` writes, in one commit); the files under this ticket's paths are the same there, which the tool checks at the move.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit eebcf07232f8395f64bd4d914ef5e420fcb3ecb6: QA of eebcf072: Accepted-when holds. The four probes fault in made-up folders, the repository gives 0 faults, 42 tests pass, settings and role files unchanged, the gate's pattern reads a pass. The new tests fail on the old script, and the fix's tests on e7cd284a. Follow-ups: model set in a command or skill file, a second --effort in a launcher, "two folders of tests".
- 2026-12-30, orchestrator: The verdict line above is QA's own: one agent that built and reviewed none of this batch read its three merged tickets in a checkout of its own at `c05b689b`, ran each ticket's tests on the old script and on the new one, and tried cases of its own in made-up folders. Its notes are filed as DOC-028 (three sentences of the documents that are not exact: which test folders the check leaves out, and two pages that show two of the three lines the command prints) and TLS-188 (a model in the head of a command or a skill file, and a second effort in a launcher, give no fault); its note on the gate's table is on TLS-174's Log already. Its answer on the guarded script: `check_config.py` only adds faults, and the changed output line keeps the ending that the gate's `config` pass line reads (`pre_push.judge`: passed); the test file only gained lines.
- 2026-12-30, orchestrator: review to complete. Reviewed (accept, by a reviewer that built none of it) and checked by QA (ready for eebcf072). On the audit's branch as eebcf072; not yet on `dev`. Follow-ups: DOC-028, TLS-188.
