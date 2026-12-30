---
id: TLS-199
team: tools
owner_team: engineering
title: The guard over the build files names the make files the build includes and runs in other folders
status: implementing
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
reviewer: -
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


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ac.md.
- 2026-12-30, the orchestrator: proposed to approved. The owner's answer of Dec 30, 16:25 UTC (O30, "2) B": "B (best fit): build all four now, with reviewer and QA as always.", of TLS-184, TLS-185, TLS-193 and TLS-199).
- 2026-12-30, orchestrator: For its builder, from the writing and the review of DOC-031 (Dec 30, tried in made-up repositories by a writer and by the reviewer): an added `app/makefile` or `app/GNUmakefile`, and a removed root `Makefile` or `.gitattributes`, do not ask for the orchestrator's tests, so the generated page of the gate's checks (docs/ops/reference/push-gate-checks.md) can go out of date without a check that compares it. 8 of the table's 57 names without a star do not ask for those tests today. See whether the rule this ticket adds for make files closes it for the make files, and say what is left.
- 2026-12-30, orchestrator: At the assignment: docs/WORKFLOWS.md leaves the ticket's paths. Since Dec 30, 16:50 UTC the documents of a batch's code tickets are written by one writer at a time, after the code is accepted (the teams' guide: no file of a writer's is another writer's); the builder gives the old and the new sentence in its report, and the merge's one commit still carries the document. The generated page of the gate's checks stays in the paths: its script writes it. The builder is told one rule for a test or a file outside the paths that would have to change: stop and say so.
- 2026-12-30, the orchestrator: paths set to 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md' (it was 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/WORKFLOWS.md, docs/ops/reference/push-gate-checks.md').
- 2026-12-30, the orchestrator: assignee set to 'coder-166' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
