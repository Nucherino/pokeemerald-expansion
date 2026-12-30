---
id: TLS-174
team: tools
owner_team: engineering
title: A change to a file the settings check scans asks for the settings check
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: a follow-up from the reviews of the routing table's ticket
evidence: the two reviews of TLS-120 (the ticket's Log, Dec 30): `check_config.py` scans scripts and documents at run time (session tools that may not be named, retired names), and most of them, `agents/mcp/mcp_server.py` among them, do not ask for the check `config`; `app/*.mk` asks for neither `config` nor `orchestrator-tests` although `test_locks.py` reads it through `make -n`
depends_on: TLS-120
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, agents/orchestrator/tests/test_pre_push.py, docs/WORKFLOWS.md
assignee: coder-118
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_routing.py agents/orchestrator/tests/test_pre_push.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py
tokens: 0
---

## What
TLS-120 made every check run that imports a changed file, or that loads it by path in the case of the tools
check. The settings check is left: `agents/orchestrator/check_config.py` reads role files, launchers, briefs and
scripts when it runs, and a change to most of them does not ask for it. So a change can still reach `dev` without
the one check that reads the changed file. The same holds for `app/*.mk`, which a lock test reads through
`make -n`.

## Expected outcome
Every file that `check_config.py` opens when it runs asks for `config`, and `app/*.mk` asks for the
orchestrator's tests; the test of the table names how it knows.

## Proposed change
- List what `check_config.py` opens (as TLS-120 did for `tests/tools_check.py`: by reading the code, with an
  audit hook on its own process as a second look), and add rules for those paths.
- A rule for `app/*.mk`.
- A rule that makes a change of `agents/mcp/cloud_setup.sh` ask for `orchestrator-tests`: the class `Setup` of
  `test_pre_push.py` reads that file (the line that switches the push hook on, TLS-116), and today a change of
  it asks for the play checks only (found by QA of TLS-120). The same look for every other file a test under
  `agents/orchestrator/tests/` opens outside its own folder.
- `test_routing.py` names the files in a test of its own; the expected lists of `test_pre_push.py` that change
  are corrected in the same commit, and only by additions.
- The table of `docs/WORKFLOWS.md`, "Which checks for which change", and the generated reference page follow.

## Accepted when
- The new test fails on the table as it is before the change, for each file it names.
- No path asks for fewer checks than before (TLS-120's test of that passes unchanged).
- Only `rules` differs in the table: no check's command, kind, tier, pass or fail line, parts, guard or second
  party changes.
- The number of checks a change to a document alone asks for is stated in the ticket's Log before and after: if
  it grows for every document, say so and stop for the orchestrator's word.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-m.md.
- 2026-12-30, orchestrator: QA of TLS-120 (08:22 UTC, Dec 30) found one more path of this kind: `agents/mcp/cloud_setup.sh` is read by `agents/orchestrator/tests/test_pre_push.py` (class `Setup`, the test of the line that switches the push hook on, TLS-116), but a change of it asks for no `orchestrator-tests`. The Proposed change gains a line for it. The ticket has no yes and is not approved, so its text may change.
- 2026-12-30, the orchestrator: section 'Proposed change' written.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: From the builder of TLS-135 (coder-61, Dec 30, its report on `f4ed2787`; not yet read by its reviewer): the settings check now reads every tracked script for a model or an effort (`git ls-files`; 195 files read), but the push gate asks for the check `config` only on some paths, so a new script under `agents/mcp/`, `agents/sim/` or `app/dev_scripts/` is not checked at its push. The builder's proposal for the table: paths `agents/mcp/**`, `agents/sim/**`, `app/dev_scripts/**`, `Makefile`, `*.sh`, `*.py`, checks `config`, with the reason "check_config reads every tracked script for a model or an effort". It is this ticket's subject: build the rule from what `check_config.py` reads at this ticket's base, not from this list.
- 2026-12-30, orchestrator: From QA of TLS-175 (Dec 30, at `0f5d5bf5`), for this ticket's builder: the settings check now faults a second settings file or a permission mode in a role file under ANY `.claude/` folder, but the gate's table asks for the check `config` only for some folders: `pre_push.needed()` for `docs/.claude/settings.local.json`, `app/.claude/agents/x.md` and `showcase/.claude/settings.json` gives the always-run checks only, and for `app/.claude/settings.local.json` the build's checks and no `config`. A file under a `.claude/` folder anywhere in the tree is a file the settings check scans: it asks for `config`, with a test for each of the four paths.
- 2026-12-30, orchestrator: Seen at a merge on Dec 30 (`pre_push.py --list --base 883a601c`): `agents/.gitignore` is a path no rule of the table knows, so a change of one ignore line asks for every check, the play checks included. For this ticket's builder: say in the report which checks an ignore file should ask for and why; add a rule only if it asks for no fewer checks than the files it hides could need (an ignore file can hide a stored result from the evidence check), with a test.
- 2026-12-30, orchestrator: assignee set to 'coder-118' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
