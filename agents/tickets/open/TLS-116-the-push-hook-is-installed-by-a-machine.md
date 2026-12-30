---
id: TLS-116
team: tools
owner_team: engineering
title: The push hook is installed by a machine's setup, and the gate says when it is missing
status: implementing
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
reviewer: -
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


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-a.md.
- 2026-12-30, the orchestrator: depends_on set to 'TLS-112' (it was '-').
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: setup installs it. One line in the cloud environment's setup script (and its copy in the repository) so every new machine has the hook; you approve the environment change in a prompt. The gate also says loudly when the hook is missing."
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, the orchestrator: assignee set to 'coder-35' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
