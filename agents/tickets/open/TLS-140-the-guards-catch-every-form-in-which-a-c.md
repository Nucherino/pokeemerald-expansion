---
id: TLS-140
team: tools
owner_team: engineering
title: The guards catch every form in which a check's command names a script
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: normal
seen: 2
found_by: The orchestrator, the audit of Dec 30: what the reviewer and QA of TLS-107 found, and the seat probe
evidence: TLS-107's Log (the reviewer's two should-fix findings and four notes; QA's wording finding); docs/WORKFLOWS.md, "Which checks for which change", the sentence that lists what is not guarded
depends_on: TLS-112
paths: agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py, agents/config/test-routing.yaml, agents/orchestrator/reference.py, docs/ops/reference/push-gate-checks.md, docs/ops/reference/commands.md
assignee: coder-45
reviewer: -
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py
tokens: 0
---

## What
TLS-107 guards the files a check runs from. Its reviewer and QA each showed forms it does not catch, all failing
safe today but open to the next change of the table:
- a table that has `guards` counts as whole although a command names a script as `-m package.module`, as
  `--option=path/to/script.py`, or names a test folder without a slash (`-s cases`);
- a guard whose name is digits only passes as whole and can never be approved (`--approve 2024` crashes);
- `--approve ""` and `--skip ""` fall through and run every needed check;
- `--approve NAME --base REF` with a ref that does not exist writes a word for every guarded file of the commit
  and reports success (the gate refuses it later, with the real base);
- a changed file whose name is not UTF-8 gives a traceback instead of a refusal with a reason;
- the script's own first lines say every script and test folder a command names is guarded.
What a guarded file runs or reads is not guarded either: the two Makefiles behind `build` and `unit-tests`, and
`agents/config/resources.yaml`, which the gate reads for the locks of each kind.

## Expected outcome
A table with guards is whole only when every script, module and test folder a command names, in any of the forms
Python's and the shell's own tools accept, has a guard; the gate's own inputs are guarded; and each of the faults
above is a refusal with one line that says why.

## Proposed change
- `guarded_in_full`: a command's `-m` module is resolved to its file, an `--option=value` whose value is a path
  that exists is treated as a path, and a folder is recognised with or without the slash.
- A guard's name must be a string of letters, digits and hyphens that starts with a letter; the table is refused
  otherwise.
- `--approve` and `--skip` with an empty name, and `--base` with a ref git does not know, are refused before
  anything is written.
- File names are read from git as bytes and shown escaped.
- New guard `gate-inputs`: `Makefile`, `app/Makefile`, `agents/config/resources.yaml`.
- The script's first lines and its help say what is guarded and what is not.

## Accepted when
- A new test for each fault above fails on the code before the change and passes after it.
- No test of `test_pre_push.py` is taken out or loosened; every test of `agents/orchestrator/tests` passes.
- `pre_push.py --list --base origin/dev` runs and names the guards this change itself asks for.
- The builder's report gives the sentence for docs/WORKFLOWS.md that replaces "Not guarded: ...".

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-e.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix found by the reviewer and QA of TLS-107, or the script for the probe the owner approved on Dec 30; no decision about the game
- 2026-12-30, orchestrator: paths set to 'agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py, agents/config/test-routing.yaml, agents/orchestrator/reference.py, docs/ops/reference/push-gate-checks.md, docs/ops/reference/commands.md' (it was 'agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py, agents/config/test-routing.yaml').
- 2026-12-30, orchestrator: Three paths added before the build: agents/orchestrator/reference.py holds the fingerprints of three of the gate's functions (needed, gate, unapproved) and writes the two reference pages named; a change of the table's guards changes the generated page of the gate's checks. The builder touches reference.py only where one of the three functions had to change, and writes the pages with the script, never by hand. docs/WORKFLOWS.md stays outside the paths: the builder gives its sentence in the report and it is applied at the merge, where a reviewer reads it.
- 2026-12-30, orchestrator: assignee set to 'coder-45' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-45: TLS-140 built (4d391123): a pushed table is whole only when every form of naming a script, module or test folder is guarded; new guard gate-inputs; the five faults refuse with one line; 3 tests now get an unknown start by removing origin/dev. 433 orchestrator tests, check_config, docs_check and reference --check pass; the gate's heavy checks not run.
- 2026-12-30, code-reviewer: Reviewer, TLS-140 at 4d391123: accept. The new tests fail on the old code and table, 81 gate tests pass, and the whole folder has 3 failures under load outside the change. At the merge, update docs/WORKFLOWS.md "Not guarded" and the "two faults are open" bullet in docs/ops/how-to/16.
- 2026-12-30, orchestrator: The two lines above are the builder's and the reviewer's own (the review at `4d391123`, verdict accept). The reviewer's run of the whole test folder ended with 2 failures and 1 error of 433, all three in the tests of the queue and the locks while another run's four emulators played (TLS-127); the builder's own run had passed. The reviewer's notes: a module named with uv's `-n` written together with `-m` is not read as a module (no command of the table has that form), and the rule on what a command names depends on what exists in the checkout and errs on the strict side. The builder names three things it did not fix because the ticket does not ask for them: `--only ""` still runs every check, `--skip` does not look at file names, and `unittest discover` with no folder names nothing. The documents (four files) are written at the merge by a writer and read by another reviewer.
