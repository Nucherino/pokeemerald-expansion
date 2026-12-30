---
id: TLS-120
team: tools
owner_team: engineering
title: The routing table asks for every check that reads a changed file
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, findings gate-1, gate-2, gate-4 and the verifier's "missed" 1 and 3 (all confirmed)
depends_on: TLS-112
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, agents/orchestrator/tests/test_pre_push.py, docs/WORKFLOWS.md, tests/README.md, docs/ops/reference/push-gate-checks.md
assignee: coder-34
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/pre_push.py --list
tokens: 0
---

## What
The table sends a changed path to the checks that guard it, but several checks read files whose change does not
ask for them. `tests/play/story_check.py` imports the emulator server and `agents/mcp/play/story.py`, yet a change
under `agents/mcp/` asks for neither the story check nor the double knock-out check; `check_double_ko.py` and
`check_harness.py` import `story_check.py`, yet a change to it asks for neither. The settings check and the
orchestrator's tests read `agents/players/`, `app/Makefile`, `agents/saved_runs/` and the stored round of
`agents/results/rounds/`, yet a change there asks for neither. A scene the story check plays can be broken by a
base file of the game (`app/src/new_game.c` holds New Game+), which asks for the build, the unit tests and the
smoke test only. And a README under `agents/mcp/` asks for the build and three emulator checks, about 15 minutes,
for a change no emulator reads.

## Expected outcome
A change cannot reach `dev` without a check that reads the changed file, and a document asks for no emulator.

## Proposed change
- `agents/config/test-routing.yaml`: `agents/mcp/**` (documents excepted) also asks for `story`, `double-ko` and
  `harness`; `tests/play/story_check.py` also for `double-ko` and `harness`; `agents/players/**`, `app/Makefile`,
  `agents/saved_runs/**`, `agents/results/rounds/**` and `agents/results/playthrough_runs.csv` also for `config`
  and `orchestrator-tests`; every file the ROM is built from (`app/**` but its documents) also for `story`; the
  rule for `agents/mcp/**` leaves out `agents/mcp/**/*.md`.
- A new test file reads the real table. It holds these cases by name, and one rule that keeps them from going
  stale: for every check whose command runs a script of this repository, each file of the repository that the
  script imports (followed through the imports, the repository's own files only) asks for that check.

## Accepted when
- The new tests fail on today's table (the report shows that run) and pass on the changed one.
- `needed()` for `agents/mcp/README.md` holds no check that starts an emulator or builds the ROM.
- No path asks for fewer checks than today, the documents under `agents/mcp/` excepted (a test compares the old
  and the new table over every tracked file).
- Every test of `agents/orchestrator/tests` passes.
- The builder's report gives the text for the table in docs/WORKFLOWS.md, "Which checks for which change".

## Decided
2026-12-30: complete. built by coder-33, fixed by coder-37 and (documents, the stored patch of the nine expected lists) put together by the orchestrator; two reviewers that built none of it read it, the second accepted its last commit a347416e; merged as 904d2d34 byte for byte; QA found the merged state ready in a checkout of its own (424 orchestrator tests OK, only one document asks for fewer checks than before). Not on dev yet: the first landing takes it


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix found by the audit of Dec 30 and confirmed by a verifier that did not find it; no decision about the game or about paid work
- 2026-12-30, orchestrator: from the review of TLS-112: the routing table's parts for the story check must be the types the game plays; only the test test_the_story_checks_parts_are_the_types_it_plays compares them with app/src/monotype/trials.c, so a change of that file must ask for orchestrator-tests
- 2026-12-30, orchestrator: From the reviews of TLS-144 and TLS-119 (Dec 30), for this ticket's builder: (1) the rule for .github/** has no checks, so a change to ci.yml alone runs neither config nor orchestrator-tests, although agents/orchestrator/tests/test_ci.py holds the workflow against the table: the rule asks for both. (2) The reference pages (docs/ops/reference/**) and the sources that reference.py reads but that do not ask for orchestrator-tests today (tests/docs_check.py, tests/evidence_check.py, tests/tools_check.py, agents/teams/worktree.sh, agents/results/audit-dec30/risks.md) ask for orchestrator-tests, where test_reference.py finds a page that is not what its source gives; a hand edit of a page is then found by the push that makes it.
- 2026-12-30, the orchestrator: assignee set to 'coder-34' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-34: routing rules widened and test_routing.py added (22 failures on the old table, 6 of 6 pass on the new), reference page written again; docs_check, reference --check and check_config pass; orchestrator tests 412 run, 9 fail, all expectations of the old table in test_pre_push.py (outside the ticket's paths), which must be updated before the merge.
- 2026-12-30, code-reviewer: Review of 801e312c: fix. The table and test_routing.py hold (only agents/mcp/README.md asks for fewer checks; only `rules` changed), but 9 subtests of test_pre_push.py still expect the old lists and must be updated in the same merge. Follow-ups: tools and config do not see files read by path; WORKFLOWS.md table text still to add.
- 2026-12-30, coder-37: TLS-120, review fixes: what tools_check.py loads or reads by path now asks for `tools`, named in test_routing.py (7 tests OK); reference page rewritten. Orchestrator tests 413 run, 9 fail: the old expected lists in test_pre_push.py, outside the ticket's paths, patch prepared. Not done: `config` for files check_config.py scans (follow-up ticket); WORKFLOWS.md table text given; no make or play checks run.
- 2026-12-30, code-reviewer: Re-review of TLS-120 at ae752ba3: fix. The tools rule is fixed and tested; test_pre_push.py still has 9 failing lists (the patch is ready and passes), the WORKFLOWS text must go in with the merge, and the `config` gap needs a follow-up ticket.
- 2026-12-30, orchestrator: The four lines above are the builder's, the fixer's and the reviewers' own (two reviewers, each one look: fix, for the same reason). What is open is a change to an existing test, so it is recorded here before it is made. The test: test_twelve_changes_get_the_checks_the_table_names in agents/orchestrator/tests/test_pre_push.py, which holds, for twelve sample changes, the list of checks the repository's table gives. Why it fails: this ticket changes the table on purpose, so nine of the twelve lists no longer match (Ran 413 tests, FAILED (failures=9); the builder and the fixer each stopped there, because the file was outside the ticket's paths, and reported it). Why the test is corrected and not the table: both reviewers compared the old and the new table over every tracked file and found that only agents/mcp/README.md asks for fewer checks, as the ticket's 'Accepted when' says it must; each of the nine new lists is the old list with checks added and none taken away (pokemon.c, battle_main.c, trainers.party and normal.pal gain story; Route101's script gains orchestrator-tests and tools; harness.lua gains double-ko and story; play_tools.py gains harness, double-ko and story; fleet.sh gains config and orchestrator-tests; the triple with app/Makefile gains config, orchestrator-tests, harness, double-ko and story). So the corrected test asks for more than the old one, not less. The correction is the fixer's patch, word for word; the second reviewer applied it in a scratch clone and saw the file pass. It is stored as agents/results/audit-dec30/evidence/tls-120-expected-lists.patch, which also keeps the nine old lists. The paths are widened by the files this needs. Next: the patch and the documents' text are committed in the ticket's worktree on top of the audit's branch, a reviewer reads that whole state, then the merge, then QA; the push needs a second party's word for the guarded test folder as for every change there. Follow-up filed: TLS-174 (files the settings check scans; app/*.mk).
- 2026-12-30, orchestrator: paths set to 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, agents/orchestrator/tests/test_pre_push.py, docs/WORKFLOWS.md, tests/README.md, docs/ops/reference/push-gate-checks.md' (it was 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py').
- 2026-12-30, code-reviewer: Review of 5e0c628d (TLS-120): fix; the nine lists only gain checks and 424 tests pass, but the commands table omits `tools` for files under `agents/players/` and `agents/teams/`.
- 2026-12-30, code-reviewer: Review of a347416e (TLS-120): accept; the four document edits match the routing table and nothing else changed; no `make` or play checks were run.
- 2026-12-30, orchestrator: The two lines above are the second reviewer's own (its third and fourth look; the fourth: accept, for the whole of the ticket at a347416e). What it read: the orchestrator moved the branch onto the audit's tip 9779ea44 without a change of content (the reviewer checked that), then committed 5e0c628d, which holds the fixer's patch of the nine expected lists word for word (the reviewer compared it with the stored patch and named, list by list, what each gained; none lost a check) and the two builders' text for docs/WORKFLOWS.md and tests/README.md as the orchestrator put it together, each new row checked against needed() for 32 paths; then a347416e, the orchestrator's answer to the reviewer's finding on those rows (documents only). The reviewer's whole-folder run at 5e0c628d: 424 tests, OK. All five lines of 'Accepted when' are met by its count. Merged at 904d2d34: each of the six files is byte for byte the one of a347416e (`cmp`); test_routing.py, test_pre_push.py and test_reference.py 85 tests OK; reference.py --check 0 differ; docs_check 83 documents, 0 missing paths, 0 stale commands. What this changes for every later push: a change under app/ or to the code under agents/mcp/ asks for the story check (93 minutes on this machine's four cores, or its parts on the check machines). Next: QA, in a checkout of its own.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of 904d2d34 (TLS-120): READY, A1-A6 hold at 6d72b281 (424 tests OK); follow-ups: cloud_setup.sh asks no orchestrator-tests; TLS-174 still open.
- 2026-12-30, orchestrator: The line above is QA's own, from its report on the merged state read at 6d72b281 in a checkout of its own. What its report says beside it. No must-fix. A1: only `rules` differs between the old and the new table (parsed). A2: over 33461 paths only `agents/mcp/README.md` asks for fewer checks than before (build, play-tools, server, smoke, tools). A3: the 7 new tests pass, and with the old table 32 subtests fail, all for routing. A4: the nine expected lists gained checks and lost none; the stored patch matches but for one hunk header. A5: about 50 paths agree with the changed rows of the two documents. A6: reference 0 differ, 83 documents with 0 missing and 0 stale, 424 orchestrator tests OK. Its two follow-ups: `agents/mcp/cloud_setup.sh` is read by `test_pre_push.py` (class `Setup`) but a change of it asks for no `orchestrator-tests`, so the line that installs the hook could be taken out untested (added to TLS-174's text today); and TLS-174 itself is still proposed (the settings check opened 1327 files in QA's run, 1268 of which ask for no `config`). Its two notes go to DOC-018's Log: a new `.md` under `app/data`, `app/src/monotype` or `app/dev_scripts` would no longer ask for the story check (no tracked file is affected), and the unchanged cell for `check_play`/`check_server` in `tests/README.md` is narrower than the table. The same agent also read, as the gate's second party, every guarded file of the whole change from `dev` to 6d72b281 and gave its word for the three guards the change asks for (`gate`, `check-scripts`, `test-folders`); its three sentences are in the ledger (section 10, 08:22) and are recorded with `pre_push.py --approve` at the landing commit only if the guarded files there are byte for byte those of 6d72b281.
- 2026-12-30, orchestrator: review to complete. built by coder-33, fixed by coder-37 and (documents, the stored patch of the nine expected lists) put together by the orchestrator; two reviewers that built none of it read it, the second accepted its last commit a347416e; merged as 904d2d34 byte for byte; QA found the merged state ready in a checkout of its own (424 orchestrator tests OK, only one document asks for fewer checks than before). Not on dev yet: the first landing takes it
