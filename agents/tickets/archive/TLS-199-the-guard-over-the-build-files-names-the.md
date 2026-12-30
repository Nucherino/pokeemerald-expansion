---
id: TLS-199
team: tools
owner_team: engineering
title: The guard over the build files names the make files the build includes and runs in other folders
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: found by QA of TLS-191
evidence: QA of TLS-191, Dec 30, at `fd73b723`: `app/Makefile` line 601 runs `$(MAKE) -C libagbsyscall`, and `app/make_tools.mk` runs `$(MAKE) -C` in each folder under `app/tools/`; a made-up push of `app/tools/gbafix/Makefile` asks 7 checks and no second party's word. Read by the orchestrator on the audit's branch: `app/Makefile` includes eight files `app/*.mk` (lines 63, 229, 428 to 433), and none is in the guard `gate-inputs`
depends_on: -
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md
assignee: coder-166
reviewer: code-reviewer
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing test_pre_push; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py
tokens: 0
---

## What
The guard `gate-inputs` names the six names GNU make reads first in the root and in `app/` (TLS-141, TLS-191).
The build reads more make files than those: the eight files `app/*.mk` that `app/Makefile` includes, the
Makefile of `app/libagbsyscall/`, and the Makefile of each tool's folder under `app/tools/`, which the build
runs with `make -C`. A push that changes one of them is asked the build's checks, and no second party's word,
though such a file can change what `build` and `unit-tests` do as much as `app/Makefile` can. The table's own
comment says a guard covers the files it names and not what they include; the documents say the same, so no
sentence is untrue today. This ticket closes the gap for make files; it changes no file of the game.

## Expected outcome
A push that changes a make file the build includes or runs (`app/*.mk`, `app/libagbsyscall/Makefile`, a
Makefile under `app/tools/`) needs a second party's word for exactly that file, as a change of `app/Makefile`
does. No check is asked for fewer files and no guard is narrowed.

## Proposed change
- `agents/config/test-routing.yaml`: the guard `gate-inputs` gains patterns for those make files, under any of
  the three names GNU make reads first where a folder has its own (the builder lists what the patterns match
  today and says what they leave out, and why).
- A test in `test_routing.py` that fails without the change: for each make file the build includes or runs
  today, found by reading `app/Makefile` and `app/make_tools.mk` and not from a list in the test, a push that
  changes it asks for the guard.
- `docs/WORKFLOWS.md`, where the guards are listed: the sentence on `gate-inputs` names the new files; the
  page of the gate's checks is written by its script.
- Nothing under `app/` is changed.

## Accepted when
- The new test fails on the table before the change and passes after it.
- Old table against new over every tracked path: none asks for fewer checks or guards.
- `python3 -m unittest test_routing test_pre_push` passes; the reference pages differ by 0; the documents
  check is clean.

## Decided
2026-12-30: complete. QA: ready at 38e95653, no must-fix; reviewer's accept counts for the same files; closed on the audit's branch, not yet on dev


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ac.md.
- 2026-12-30, the orchestrator: proposed to approved. The owner's answer of Dec 30, 16:25 UTC (O30, "2) B": "B (best fit): build all four now, with reviewer and QA as always.", of TLS-184, TLS-185, TLS-193 and TLS-199).
- 2026-12-30, orchestrator: For its builder, from the writing and the review of DOC-031 (Dec 30, tried in made-up repositories by a writer and by the reviewer): an added `app/makefile` or `app/GNUmakefile`, and a removed root `Makefile` or `.gitattributes`, do not ask for the orchestrator's tests, so the generated page of the gate's checks (docs/ops/reference/push-gate-checks.md) can go out of date without a check that compares it. 8 of the table's 57 names without a star do not ask for those tests today. See whether the rule this ticket adds for make files closes it for the make files, and say what is left.
- 2026-12-30, orchestrator: At the assignment: docs/WORKFLOWS.md leaves the ticket's paths. Since Dec 30, 16:50 UTC the documents of a batch's code tickets are written by one writer at a time, after the code is accepted (the teams' guide: no file of a writer's is another writer's); the builder gives the old and the new sentence in its report, and the merge's one commit still carries the document. The generated page of the gate's checks stays in the paths: its script writes it. The builder is told one rule for a test or a file outside the paths that would have to change: stop and say so.
- 2026-12-30, the orchestrator: paths set to 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md' (it was 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/WORKFLOWS.md, docs/ops/reference/push-gate-checks.md').
- 2026-12-30, the orchestrator: assignee set to 'coder-166' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
- 2026-12-30, coder-166: TLS-199 built (225800e0): gate-inputs also names app/*.mk and the make files in app/libagbsyscall/ and app/tools/ (25 tracked files gain the guard, none asks for less); new test failed 35 times on the old table; 137 tests OK, reference 0 differ, config and docs checks clean; docs/WORKFLOWS.md and pre_push.py's docstring still need their sentences; midi.cfg and build scripts stay unguarded.
- 2026-12-30, code-reviewer: verdict accept for commit 225800e090d3b83246d7811fd90f74a972c37ae1: Review of TLS-199 at 225800e0: accept. The new tests fail on the old table (35 failures) and pass now; 137 tests OK; no path asks for fewer checks or guards; 25 make files gain gate-inputs. For the merge: docs/WORKFLOWS.md and the docstring of pre_push.py still give the .mk files as unguarded. Note: the test would silently skip the tool folders if the tool lists in make_tools.mk changed form.
- 2026-12-30, orchestrator: The two lines above are the builder's own and the reviewer's own (2 agents, 189,360 tokens). Accepted at 225800e0; nothing inside the paths to put right. The guard `gate-inputs` gains `app/*.mk` and every `GNUmakefile`, `makefile` or `Makefile` in or below `app/libagbsyscall/` and `app/tools/`: 25 tracked files gain the guard and no path asks for fewer checks or guards (old table against new over all 33,619 tracked paths, by the builder and again by the reviewer). The orchestrator's decisions: (1) docs/WORKFLOWS.md's list of the guarded files and its example of what is not guarded are written by the batch's one writer (the builder's old and new sentences are kept with the result); (2) the opening text of agents/orchestrator/pre_push.py holds the same list and the same example, now untrue, and the file is outside this ticket's paths: it goes to TLS-207, whose paths hold the file and whose builder changes its first lines anyway (a Log line there says which two sentences); until then that text is behind the table, and the table is what the gate reads; (3) the new test reads the build's two make files for `include`, `-f` and `-C`: it would not see `--directory=`, `${MAKE}`, `-Cdir`, `cd dir && $(MAKE)` or tool lists built with `addprefix` (the patterns themselves would still guard every make file under app/tools/): kept as a known limit; (4) `app/sound/songs/midi/midi.cfg` (each of its lines becomes a make rule) and the scripts the build runs (`app/check_history.sh`, the Python under app/tools/) need no second party's word: a follow-up ticket for the owner's list, since it widens what the guard asks of a push that changes the game's music list.
- 2026-12-30, doc-keeper-119: TLS-199: added `app/*.mk` and the tool makefiles; the unguarded example is now `midi.cfg`.
- 2026-12-30, code-reviewer: verdict accept for commit 443a26d18d84856e9ed5fc2d27741e83e030c969: Review of the documents of TLS-199 at 443a26d1: accept. The guarded and unguarded examples match the patterns of gate-inputs as tried on paths; test_routing and test_pre_push passed; pre_push.py's docstring stays with TLS-207.
- 2026-12-30, code-reviewer: verdict accept for commit 57b0066f0d4d265f211fd264c5eb471e8187c9d8: Second look at the documents of TLS-199 at 57b0066f: accept; the list of guarded make files in docs/WORKFLOWS.md matches the gate-inputs patterns, and the docs, reference and ticket checks pass.
- 2026-12-30, orchestrator: The three lines above are the agents' own, about this ticket's DOCUMENTS (the code was accepted at 225800e0, above): the writer of the batch's documents (its sentence on this ticket; its commit 443a26d1 on the integration branch), the reviewer (accept) and its second look after another ticket's fix (accept at 57b0066f). The opening text of pre_push.py still lists the guard's files as they were: TLS-207's builder puts it right (its Log). MERGED onto the audit's branch as ONE commit, 6323d3d5 (19:15 UTC, the code, the generated page and its documents). Each of the four files is the same as on the reviewed branch at 57b0066f; `reference.py --check`: 0 differ; the quick checks on the merged state are clean.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: The tests on the merged state, run by the orchestrator in a checkout of its own at `6323d3d5` (the three merges of 19:15 UTC together; no emulator played, load 1.8): `cd agents/orchestrator/tests && python3 -m unittest test_locks test_scheduler test_sim_jobs test_run_job test_routing test_pre_push test_reference`, 19:15:45 to 19:20:43 UTC: "Ran 323 tests in 297.939s", "OK". Before it, in the main checkout: `reference.py --check` 0 differ, the documents' check clean, the settings check four lines of 0 faults, the ticket check 0 faults, the evidence check 0 changed or missing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 38e9565384a641d023aa56335a3c2c71c2de5402: QA of TLS-199 at 6323d3d5: ready; no path asks for less (33,673 tracked, 85 made-up); 25 make files gain gate-inputs; new tests fail 35 times on the old table; each new pattern's removal fails a test.
- 2026-12-30, orchestrator: The line above is QA's own: one of three QA agents that built and reviewed none of the batch, each in a checkout of its own at 38e95653 (the commit its line names is this ticket's merge, which that tip holds). No must-fix and no should-fix. No finding on this ticket. Its sentence for the guard `gate` (25 tracked make files gain the guard `gate-inputs`; nothing is loosened) is kept for the landing. Not checked by it: no build ran; the comparison of the old table with the new used today's settings file for both. Closed on QA's word on the audit's branch; not yet on dev.
- 2026-12-30, the orchestrator: review to complete. QA: ready at 38e95653, no must-fix; reviewer's accept counts for the same files; closed on the audit's branch, not yet on dev
