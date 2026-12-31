---
id: DOC-038
team: docs
owner_team: documentation
title: Three document points beside the animation brief: the artist's role file, the test-name form of `TESTS=`, how long the tools' check takes
status: approved
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 31: one follow-up from the reviews of DOC-025 (the animation brief's trial builds)
evidence: the two reviews of DOC-025 (Dec 31, its Log) and its writer's report: `.claude/agents/artist.md` ends "Engineering builds", while by the owner's decision of Dec 30 (the ledger, O46) an agent of the animation artist's seat makes each proposal's trial build where the orchestrator asks; `docs/WORKFLOWS.md`, "Build", shows `TESTS=` with a file's name only, and the animation brief has to point to a comment in `app/include/test/battle.h` for the form with a test's name (`app/test/test_runner.c` reads a name ending in `.c` as a file, a leading `*` as "the name holds", anything else as "the name starts with"); `tests/README.md` gives `tests/tools_check.py` "a few seconds", and its 183 tests took 60 to 68 seconds in five runs on Dec 31
depends_on: -
paths: .claude/agents/artist.md, docs/WORKFLOWS.md, tests/README.md
assignee: -
reviewer: -
tests: python3 tests/docs_check.py; python3 agents/orchestrator/check_config.py; cd agents/orchestrator/tests && python3 -m unittest test_check_config
tokens: 0
---

## What
Three sentences beside the animation brief are out of step with it or with the scripts. An artist that reads
its role file is told that engineering builds, and may refuse the trial build the orchestrator asks of it. The
commands document does not show the form of `TESTS=` that the brief's step uses. The tests' guide gives the
tools' check a time it has not had for a while.

## Expected outcome
The artist's role file says that a trial build for the owner's pick is the artist's where the orchestrator asks
(with a pointer to the animation brief) and that engineering builds the picked change. The "Build" table of the
commands document has a row for `TESTS=` with a test's name. The tests' guide gives the tools' check its real
time.

## Proposed change
One sentence in each of the three files. The role file's other sentences, its tools and its limits stay as they
are; the settings check and its tests pass unchanged.

## Accepted when
- The role file's new sentence gives the artist no right it did not get from the owner's decision of Dec 30:
  no merge, no push, no authorizing of art; `python3 agents/orchestrator/check_config.py` prints 0 faults.
- The new row's command is shown to select tests by reading the test runner (no build is needed for it).
- Before the first round of the animation team this ticket is built.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from audit-dec30-bb.md.
- 2026-12-31, orchestrator: proposed to approved. a follow-up that changes no rule: three sentences that follow the owner's decision of Dec 30 on trial builds (O46) and the scripts as they are; approved under the owner's O29; to be built before the first round of the animation team
