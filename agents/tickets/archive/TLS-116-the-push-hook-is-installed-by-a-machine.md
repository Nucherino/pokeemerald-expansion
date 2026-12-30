---
id: TLS-116
team: tools
owner_team: engineering
title: The push hook is installed by a machine's setup, and the gate says when it is missing
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-30: Best for us: setup installs it. One line in the cloud environment's setup script (and its copy in the repository) so every new machine has the hook; you approve the environment change in a prompt. The gate also says loudly when the hook is missing.
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what is built first
evidence: agents/results/audit-dec30/ledger.md, section 1 (the hook was not installed on the new machine) and section 4, O13
depends_on: TLS-112
paths: agents/mcp/cloud_setup.sh, agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py
assignee: coder-35
reviewer: code-reviewer
tests: python3 -m unittest discover -s agents/orchestrator/tests; python3 tests/tools_check.py; sh -n agents/mcp/cloud_setup.sh
tokens: 0
---

## What
A new cloud machine comes up without the push hook: `git config core.hooksPath` is empty until someone sets it,
and until then a push to `dev` or `master` is not checked at all. On Dec 30 the audit's machine started like that.

## Expected outcome
Every new machine has the hook from its setup, and a gate run on a machine without it says so in a line nobody
can miss.

## Proposed change
- `agents/mcp/cloud_setup.sh` (the copy of the environment's setup script): `git config core.hooksPath .githooks`
  in the checkout, before the build. The orchestrator then proposes the same line for the stored environment, which
  the owner approves in a prompt.
- `pre_push.py`: a run and `--list` print, as their last line, that the hook is NOT installed and the one command
  that installs it, when it is not. The exit code does not change.

## Accepted when
- New tests: the line is printed without the hook and not with it; `sh -n` accepts the setup script; the setup
  script's line is the one `pre_push.py` names.
- Every test of `agents/orchestrator/tests` passes.

## Decided
2026-12-30: complete. merged at f824cb6d; the reviewer accepted 94ff0ffc and QA found the merge ready; the line for the setup script kept with the cloud environment waits for the owner's approval there (ledger, section 9); follow-up TLS-176


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-a.md.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-112' (it was '-').
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: setup installs it. One line in the cloud environment's setup script (and its copy in the repository) so every new machine has the hook; you approve the environment change in a prompt. The gate also says loudly when the hook is missing."
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, the orchestrator: assignee set to 'coder-35' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-35: TLS-116 (94ff0ffc): the repository's copy of the cloud setup script installs the push hook before the build, and a gate run without the hook says so in its last line (--list already did); exit codes unchanged. 408 orchestrator tests, tools_check, docs_check, reference --check and sh -n pass. Not checked: the setup script on a real new machine; the stored environment is not yet changed.
- 2026-12-30, code-reviewer: Review of 94ff0ffc: accept, nothing must be fixed; six deliberate breaks each failed a new test, 408 orchestrator tests OK; three notes (other spellings of the hooks path read as not installed; without git a run exits 1, not 2; a refused --list omits the line). Open: the stored environment's line, and checking the setting on a new machine.
- 2026-12-30, orchestrator: The two lines above are the builder's and the reviewer's own (one look: accept at 94ff0ffc). Merged as f824cb6d: the builder's commit unchanged, with three sentences for docs/WORKFLOWS.md and guide 01 (two from the builder's report; one of the orchestrator's own in 'Set up a machine': the repository's script has the line, the stored environment's script gets it only when the owner approves that change, and until then the two differ by it). On the merged state: 54 tests of test_pre_push OK, reference 0 differ (the pinned functions are unchanged), docs_check 0/0, sh -n on the setup script. Not done by this ticket: the stored environment. Changing it shows the owner an approval prompt; it is asked at the audit's end with the other decisions. QA of the merged change is to come.
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: QA of f824cb6d: ready; the setup line and the gate's last line behave as claimed, the pinned functions are unchanged, 54 tests OK and a broken `hooked` fails them; should-fix: docs/learn/explanation/3-machines-that-fail.md still says TLS-116 is not built; not checked: a real new machine and the stored environment (still without the line).
- 2026-12-30, orchestrator: The line above is QA's own (it read the merge f824cb6d in a checkout of its own at c138c026). Its should-fix is answered at c6d08474: the student's page says what this ticket built, and the risk register's row for path 4 too. Notes of the reviewer and QA that are not built here: TLS-176 (without git on the path a run now ends with 1 where it ended with 2; other spellings of the hooks path read as not installed; a refused --list prints no line). Open after this ticket, and not closed by it: the expected outcome 'every new machine has the hook from its setup' holds for a machine set up with the repository's script; a cloud machine runs the script kept with its environment, which does not have the line. The orchestrator proposes that line to the owner in the environment's own approval prompt (the ledger's section 9 holds it as open), and until then docs/WORKFLOWS.md, 'Set up a machine', says that the two differ by it.
- 2026-12-30, orchestrator: review to complete. merged at f824cb6d; the reviewer accepted 94ff0ffc and QA found the merge ready; the line for the setup script kept with the cloud environment waits for the owner's approval there (ledger, section 9); follow-up TLS-176
