---
id: TLS-175
team: tools
owner_team: engineering
title: The settings check reads a committed local settings file too
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 2
found_by: The orchestrator, the audit of Dec 30: follow-ups from the reviews and QA of the settings ticket and the push hook's ticket
evidence: QA of TLS-115 (the ticket's Log, Dec 30): `.claude/settings.local.json` is not git-ignored, and a committed one with rules in `permissions.allow` gives 0 faults; the reviewer of TLS-115 (same Log): a permissive `settings.local.json` beside an empty `settings.json` gives 0 faults, and a role file with `permissionMode: bypassPermissions` gives 0 faults (no role file has that key today)
depends_on: -
paths: agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py, .gitignore, docs/WORKFLOWS.md, agents/teams/README.md, agents/players/fleet_machine.md
assignee: coder-84
reviewer: -
tests: python3 agents/orchestrator/check_config.py; python3 -m unittest agents/orchestrator/tests/test_check_config.py; python3 tests/docs_check.py
tokens: 0
---

## What
The rule `unasked` of `check_config.py` holds that the project's settings file names no command that runs
without a question. It reads `.claude/settings.json` only. A second settings file in the same folder,
`.claude/settings.local.json`, is not ignored by git, so it can be committed, and the rule would not see what it
allows. The same holds for a role file that sets a permission mode of its own. What a session's own mode or a
user's settings allow cannot be read from the repository [UNVERIFIED: how the product combines these files is not
shown by anything the repository holds]; the rule can still refuse what the repository itself would carry.

## Expected outcome
Nothing that the repository holds can name a command that runs without a question, or a mode that does not ask,
without the settings check failing.

## Proposed change
- `unasked` fails when git tracks `.claude/settings.local.json` (or any second settings file in `.claude/`), and
  names it.
- A rule for role files: no `permissionMode` key (or only the values the rule lists as asking).
- `.gitignore` ignores `.claude/settings.local.json`, so that a local one is not committed by mistake.
- The three documents that speak of the rule's limit name all of it: local settings, a user's own settings, and a
  session's mode (today they name only the mode; the script's first lines name all three).

## Accepted when
- New tests, each failing without the change: a tracked `settings.local.json` is a fault that names the file; a
  role file with a permission mode that does not ask is a fault that names the file and the key.
- The repository as it is gives 0 faults.
- The existing tests pass unchanged.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-n.md.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: From the reviews of TLS-135 (Dec 30, at `b953f32a`), for this ticket's builder, the next on `agents/orchestrator/check_config.py`: `claude -m=opus` and `-m "$M"` in a script are not found, and in a script that names `claude` a line `git commit -m "best effort"` is a false fault (the message starts with a word the rule reads as an effort). No tracked file trips either today.
- 2026-12-30, orchestrator: assignee set to 'coder-84' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
