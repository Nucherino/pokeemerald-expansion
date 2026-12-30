---
id: TLS-191
team: tools
owner_team: engineering
title: The guard over the build files names `app/makefile` too
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: found by the writer and the reviewer of batch C's documents
evidence: the writer and the reviewer of the documents of TLS-141, Dec 30, at `8601cd6a`: the guard `gate-inputs` in `agents/config/test-routing.yaml` holds `GNUmakefile`, `makefile`, `Makefile`, `app/GNUmakefile` and `app/Makefile`, and not `app/makefile`; the root `Makefile` runs `$(MAKE) -C app`, and GNU make reads `GNUmakefile`, `makefile` and `Makefile` in that order; the opening text of `agents/orchestrator/pre_push.py` still says "the two Makefiles"
depends_on: -
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, agents/orchestrator/pre_push.py
assignee: coder-108
reviewer: code-reviewer
tests: python3 -m unittest agents/orchestrator/tests/test_routing.py agents/orchestrator/tests/test_pre_push.py; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
TLS-141 added to the guard over the build files the names GNU make reads before `Makefile`. The list it was
given by the orchestrator was one short: a file `app/makefile` would be read by the build before `app/Makefile`
and is in no guard, so a push could change what `build` and `unit-tests` run without a second party's word. The
gate's own opening text still speaks of "the two Makefiles".

## Expected outcome
Every name GNU make reads in the two folders the build uses is guarded: three names in the root and three in
`app/`. The gate's opening text says what the table says.

## Proposed change
- `gate-inputs` gains `app/makefile`.
- The test of the guard's names in `test_routing.py` holds all six and fails when one is missing.
- In `pre_push.py` only the opening text changes (the sentence on the guarded build files); no line of code.

## Accepted when
- A test, failing without the change: a change list that holds `app/makefile` asks for the guard `gate-inputs`.
- `git diff` of `pre_push.py` shows lines of the opening text only, and the script's tests pass unchanged.
- After `python3 agents/orchestrator/reference.py` at the merge the page of the gate's checks names the new
  file with "(no such file today)", and `python3 tests/docs_check.py` finds 0 missing paths.
- `docs/WORKFLOWS.md`, "Which checks for which change", names the same six (the writer's, at the merge).

## Decided
2026-12-30: complete. QA found it ready on the merged state (`fd73b723`, a checkout of its own, an agent that built and reviewed none of it): no must-fix; the checks gave what was claimed and the new tests fail without the change


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-z.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix that completes TLS-141, which the owner's answer O22 covers: the list of names the orchestrator gave that ticket was one short. It adds one spelling of a build file to a guard that exists and makes no new kind of rule; it loosens nothing. Approved under CLAUDE.md (tool fixes are built without asking) and reported to the owner in the questions page, point 26, as outside the set that was put before them, with the note that it asks a second party's word of a push that adds that file. Its paths name no frozen surface of the audit (no game source: `app/makefile` is named in a table, and no such file is made). It waits for TLS-138, which holds the table now
- 2026-12-30, orchestrator: From QA of batch C (qa-release, at 8f013533), added before the build: the opening text of agents/orchestrator/pre_push.py, lines 32 and 33, lists the guards ('Guarded:') without the guard 'approvals' that TLS-141 added, and says 'the two Makefiles'. Both are this ticket's: the text names every guard the table holds (read them from agents/config/test-routing.yaml at the time of the build; do not copy a list from this line) and the build files as the table names them. Nothing but the opening text changes in pre_push.py.
- 2026-12-30, orchestrator: assignee set to 'coder-108' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-108: TLS-191: gate-inputs gains app/makefile; the test of the guard's names holds all six (failed on the old table for app/makefile only); pre_push.py's opening text names all six guards and build files, syntax tree otherwise equal. 9a767277; test_routing + test_pre_push 80 OK, docs_check 0 missing; reference page and docs/WORKFLOWS.md left for the merge; needs words for guards gate and test-folders.
- 2026-12-30, code-reviewer: verdict accept for commit 9a7672771d00c6a8f8e1f7fe6e94e9618e31f915: Review of TLS-191 at 9a767277: accept. The table gains only `app/makefile` under `gate-inputs`, pre_push.py changes in its opening text only (syntax trees equal), nothing is loosened, and the test fails on the old table; 80 tests OK. At the merge: regenerate push-gate-checks.md and change "three names" to four in docs/WORKFLOWS.md.
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-108, `9a767277`) and its reviewer's own (accept: the table gains one name under `gate-inputs`; pre_push.py's syntax tree is the same without its opening text; the test keeps its three older names, gains three and a new name; nothing is loosened). At the merge the orchestrator writes the generated page of the gate's checks and a writer changes 'three names' to four in docs/WORKFLOWS.md. The reviewer's note (no test ties the opening text's list of guards to the table) goes to TLS-177's builder, whose paths hold the script and its test.
- 2026-12-30, code-reviewer: verdict accept for commit ace6bd58b2842d76fc334e5d9dc37b7df258be17: Review of the documents of TLS-191 at ace6bd58: accept. The sentence with the four unused make file names is true of the gate-inputs guard (tried with --list in a made-up repository; make not run); no other document says three; test_routing 11 OK.
- 2026-12-30, orchestrator: The line above is the documents reviewer's own: accept. The sentence was written by doc-keeper-64 (`ace6bd58` on `t/w3j`: four names that no file has, with app/makefile). Merged on the audit's branch as `d375174d`: the three code files as reviewed at `9a767277`, the document as reviewed at `ace6bd58`, the page of the gate's checks written by its script (one name more in the row of `gate-inputs`, nothing else). After the merge: `test_routing` and `test_pre_push` 80 tests OK, reference pages 0 differ, documents check clean, evidence check 0 changed.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit fd73b723f1847a063ce8b5d9a7be32a3f183b6b3: QA of TLS-191 at d375174d: ready; only app/makefile added; over 33585 paths old against new, none asks fewer checks or guards, one asks more; pre_push.py's tree equal without its opening text; 80 tests OK; the renamed test fails on the old table.
- 2026-12-30, orchestrator: The line above is QA's own (in a checkout of its own at `fd73b723`): ready, no must-fix, no should-fix; over 33,585 paths, old table against new, none asks for fewer checks or guards and one asks for more. Its note: 'the two folders the build uses' is loose. The build also runs make in app/libagbsyscall and in the folders under app/tools/, whose Makefiles are under no guard, before and after this change (a made-up push of app/tools/gbafix/Makefile asks 7 checks and no second party's word). The documents say that what a guarded file runs is not guarded, so no sentence is untrue; a follow-up ticket is filed for those Makefiles.
- 2026-12-30, orchestrator: review to complete. QA found it ready on the merged state (`fd73b723`, a checkout of its own, an agent that built and reviewed none of it): no must-fix; the checks gave what was claimed and the new tests fail without the change
