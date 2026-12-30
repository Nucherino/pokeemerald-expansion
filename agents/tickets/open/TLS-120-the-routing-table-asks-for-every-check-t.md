---
id: TLS-120
team: tools
owner_team: engineering
title: The routing table asks for every check that reads a changed file
status: implementing
resume: -
priority: high
needs_owner: no
owner_yes: -
size: normal
seen: 1
found_by: The orchestrator, the audit of Dec 30: what eight auditors found and four verifiers confirmed
evidence: agents/results/audit-dec30/audit/engineering.json, findings gate-1, gate-2, gate-4 and the verifier's "missed" 1 and 3 (all confirmed)
depends_on: TLS-112
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py
assignee: coder-34
reviewer: -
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


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-c.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix found by the audit of Dec 30 and confirmed by a verifier that did not find it; no decision about the game or about paid work
- 2026-12-30, orchestrator: from the review of TLS-112: the routing table's parts for the story check must be the types the game plays; only the test test_the_story_checks_parts_are_the_types_it_plays compares them with app/src/monotype/trials.c, so a change of that file must ask for orchestrator-tests
- 2026-12-30, orchestrator: From the reviews of TLS-144 and TLS-119 (Dec 30), for this ticket's builder: (1) the rule for .github/** has no checks, so a change to ci.yml alone runs neither config nor orchestrator-tests, although agents/orchestrator/tests/test_ci.py holds the workflow against the table: the rule asks for both. (2) The reference pages (docs/ops/reference/**) and the sources that reference.py reads but that do not ask for orchestrator-tests today (tests/docs_check.py, tests/evidence_check.py, tests/tools_check.py, agents/teams/worktree.sh, agents/results/audit-dec30/risks.md) ask for orchestrator-tests, where test_reference.py finds a page that is not what its source gives; a hand edit of a page is then found by the push that makes it.
- 2026-12-30, the orchestrator: assignee set to 'coder-34' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
