# The orchestrator, the audit of Dec 30: follow-ups from the reviews and QA of the settings ticket and the push hook's ticket

## The settings check reads a committed local settings file too
team: tools
owner_team: engineering
priority: normal
size: small
seen: 2
needs_owner: no
evidence: QA of TLS-115 (the ticket's Log, Dec 30): `.claude/settings.local.json` is not git-ignored, and a committed one with rules in `permissions.allow` gives 0 faults; the reviewer of TLS-115 (same Log): a permissive `settings.local.json` beside an empty `settings.json` gives 0 faults, and a role file with `permissionMode: bypassPermissions` gives 0 faults (no role file has that key today)
paths: agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py, .gitignore, docs/WORKFLOWS.md, agents/teams/README.md, agents/players/fleet_machine.md
tests: python3 agents/orchestrator/check_config.py; python3 -m unittest agents/orchestrator/tests/test_check_config.py; python3 tests/docs_check.py

### What
The rule `unasked` of `check_config.py` holds that the project's settings file names no command that runs
without a question. It reads `.claude/settings.json` only. A second settings file in the same folder,
`.claude/settings.local.json`, is not ignored by git, so it can be committed, and the rule would not see what it
allows. The same holds for a role file that sets a permission mode of its own. What a session's own mode or a
user's settings allow cannot be read from the repository [UNVERIFIED: how the product combines these files is not
shown by anything the repository holds]; the rule can still refuse what the repository itself would carry.

### Expected outcome
Nothing that the repository holds can name a command that runs without a question, or a mode that does not ask,
without the settings check failing.

### Proposed change
- `unasked` fails when git tracks `.claude/settings.local.json` (or any second settings file in `.claude/`), and
  names it.
- A rule for role files: no `permissionMode` key (or only the values the rule lists as asking).
- `.gitignore` ignores `.claude/settings.local.json`, so that a local one is not committed by mistake.
- The three documents that speak of the rule's limit name all of it: local settings, a user's own settings, and a
  session's mode (today they name only the mode; the script's first lines name all three).

### Accepted when
- New tests, each failing without the change: a tracked `settings.local.json` is a fault that names the file; a
  role file with a permission mode that does not ask is a fault that names the file and the key.
- The repository as it is gives 0 faults.
- The existing tests pass unchanged.

## The gate's line about the hook holds in three more cases
team: tools
owner_team: engineering
priority: low
size: small
seen: 2
needs_owner: no
evidence: the review and QA of TLS-116 (the ticket's Log, Dec 30): without `git` on the path a run exited 2 before the change and exits 1 now, with a `FileNotFoundError` from the `finally` block; `core.hooksPath` written as an absolute path, as `.githooks/` or as `./.githooks` reads as not installed; a `--list` that is refused prints no line about the hook
paths: agents/orchestrator/pre_push.py, agents/orchestrator/tests/test_pre_push.py
tests: python3 -m unittest agents/orchestrator/tests/test_pre_push.py; python3 agents/orchestrator/reference.py --check

### What
TLS-116 made a run of the checks say in its last line when the push hook is not installed. Three cases are left:
the helper that asks git raises when git itself is missing, which changes the exit code from 2 to 1 (the
ticket's own line was that the exit code never changes because of it); a hooks path that names the same folder
in another spelling is reported as not installed; and a refused `--list` says nothing about the hook.

### Expected outcome
The line about the hook never changes an exit code, is right for every spelling of the same folder, and is
printed whenever the script ends.

### Proposed change
- `hooked()` returns "not installed" when git cannot be run, instead of raising.
- It compares the folder the setting names with the repository's `.githooks`, both resolved, not the text.
- The line is printed on every way out of `main`, a refusal included.
- The functions `needed`, `gate` and `unapproved` are not touched (`reference.py` pins them).

### Accepted when
- New tests, each failing without the change: no git on the path gives the same exit code as before TLS-116; the
  three spellings read as installed; a refused `--list` ends with the line.
- `reference.py --check` ends with 0 differ.
