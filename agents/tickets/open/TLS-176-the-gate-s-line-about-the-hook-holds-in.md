---
id: TLS-176
team: tools
owner_team: engineering
title: The gate's line about the hook holds in three more cases
status: implementing
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews and QA of the settings ticket and the push hook's ticket
evidence: the review and QA of TLS-116 (the ticket's Log, Dec 30): without `git` on the path a run exited 2 before the change and exits 1 now, with a `FileNotFoundError` from the `finally` block; `core.hooksPath` written as an absolute path, as `.githooks/` or as `./.githooks` reads as not installed; a `--list` that is refused prints no line about the hook
depends_on: -
paths: agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py
assignee: coder-71
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_pre_push.py; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
TLS-116 made a run of the checks say in its last line when the push hook is not installed. Three cases are left:
the helper that asks git raises when git itself is missing, which changes the exit code from 2 to 1 (the
ticket's own line was that the exit code never changes because of it); a hooks path that names the same folder
in another spelling is reported as not installed; and a refused `--list` says nothing about the hook.

## Expected outcome
The line about the hook never changes an exit code, is right for every spelling of the same folder, and is
printed whenever the script ends.

## Proposed change
- `hooked()` returns "not installed" when git cannot be run, instead of raising.
- It compares the folder the setting names with the repository's `.githooks`, both resolved, not the text.
- The line is printed on every way out of `main`, a refusal included.
- The functions `needed`, `gate` and `unapproved` are not touched (`reference.py` pins them).

## Accepted when
- New tests, each failing without the change: no git on the path gives the same exit code as before TLS-116; the
  three spellings read as installed; a refused `--list` ends with the line.
- `reference.py --check` ends with 0 differ.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-n.md.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: assignee set to 'coder-71' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
