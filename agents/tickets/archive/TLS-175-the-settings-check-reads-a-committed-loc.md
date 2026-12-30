---
id: TLS-175
team: tools
owner_team: engineering
title: The settings check reads a committed local settings file too
status: complete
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
reviewer: code-reviewer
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
2026-12-30: complete. built, reviewed by an agent that did not build it, its documents written and reviewed by two others, merged as a5275e75, and found ready by QA on the merged state 0f5d5bf5


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-n.md.
- 2026-12-30, orchestrator: proposed to approved. the owner's answer O27 of Dec 30 (the proposed tool fixes and documents that need no yes); its paths name no frozen surface of the audit (no game source, no fingerprinted simulator file, no calibration data, no saved game, no stored result, not .claude/settings.json).
- 2026-12-30, orchestrator: From the reviews of TLS-135 (Dec 30, at `b953f32a`), for this ticket's builder, the next on `agents/orchestrator/check_config.py`: `claude -m=opus` and `-m "$M"` in a script are not found, and in a script that names `claude` a line `git commit -m "best effort"` is a false fault (the message starts with a word the rule reads as an effort). No tracked file trips either today.
- 2026-12-30, orchestrator: assignee set to 'coder-84' (it was '-').
- 2026-12-30, orchestrator: approved to implementing.
- 2026-12-30, coder-84: TLS-175, coder-84: 76b8c306 makes check_config's rule `unasked` fault a tracked second settings file under .claude/ and any permissionMode in a role file's header, and ignores .claude/settings.local.json; 8 new tests (6 fail on the old script or .gitignore, 2 are no-fault controls), check 3 x 0 faults, test_check_config 50 OK, orchestrator folder 517 OK, reference, docs and evidence checks clean; open: role-file hooks and command or skill allowed-tools are not read; documents' sentences are in the report.
- 2026-12-30, code-reviewer: verdict accept for commit 76b8c306181e67eeda83ec81f7c4211d37c87ba0: Review of TLS-175 at 76b8c306: accept; new tests fail without the change, 517 orchestrator tests OK; at the merge, update the three limit passages and the three pages quoting the old output line; follow-up notes: symlinked .claude folder, hooks and YAML escapes.
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-84, `76b8c306`) and its reviewer's own (accept: the new tests fail without the change; the repository gives 0 faults on three lines). Decided on the notes: the ways past the rule that both found (a `.claude` folder or a folder of role files reached through a committed link, `hooks` in a role file's head, `allowed-tools` in a command's or a skill's file, a key written with YAML escapes or folded, a `settings.local.json` below another folder) are TLS-193, proposed: each would be a new rule of a check of the gate, so it waits for the owner. None is used in the repository today, and the script's opening text names them as limits. The documents are written on the integration branch before the merge; `check_config.py` is a check script, so the push needs a second party's word for the guard `check-scripts`.
- 2026-12-30, code-reviewer: verdict fix for commit 4d6f103d39e6e5b66ea3a8e8200cfab0d153fdd5: Review of the documents of TLS-175 at 4d6f103d: accept; one should-fix, the dated output block in approvals.md now holds a line that was not printed at that observation.
- 2026-12-30, code-reviewer: verdict accept for commit d192ace1cff147f1dd2e09681cca70b75468bae6: Second look at the documents of TLS-175 at d192ace1: accept. The dated block now says its `checked` line is as the script prints it since TLS-175; HEAD prints that line word for word, and lines 3, 4 and 6 match dev at d5928b57.
- 2026-12-30, orchestrator: The two lines above are the own lines of the reviewers of this ticket's documents (written by doc-keeper-57 on the integration branch; the first reviewer accepted the six tickets' documents as a whole and asked for one passage here to be put right, which is why its line is stored with `fix`; the second look is by a reviewer that wrote none of it). The first reviewer's one should-fix (the dated output block of the approvals page held a line that was not printed at that observation) was put right by doc-keeper-58, who chose a sentence over a second run: the block's lead-in now says that the line that starts `checked` is as the script prints it since TLS-175. The writer wrote the settings limit as what the rule does not read, not as how the product decides, and did not write `.claude/settings.local.json` as one path in the documents because the documents' check faults a path that does not exist. Merged on the audit's branch as `1de9bb32`: the code as its reviewer accepted it and the documents as accepted at `d192ace1`; reference --check 0 differ, docs_check 0 missing, check_config 0 faults on its three lines, the ticket check 0 faults and the evidence check 0 changed before the commit. After this merge every file outside the tickets and my own records is the same on the audit's branch as at `d192ace1` (git diff --stat names only those). The whole folder of the orchestrator's tests passed on the integration branch with all six fixes together (558 tests, at `a4ca1ef7`).
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing. merged with its documents as 1de9bb32; QA follows in a checkout of its own
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, orchestrator: The move to `review` names `a5275e75` (TLS-138's merge, the next commit on the audit's branch) and not this ticket's own merge `1de9bb32`: this ticket's paths hold a page that TLS-138's documents also change, so only from `a5275e75` on are all its files what the second look accepted at `d192ace1`. The same was so for TLS-178.
- 2026-12-30, qa-release: verdict ready for commit 0f5d5bf5cbea9ac17d53831ba782b66552bcf91e: QA of TLS-175 at 1de9bb32: ready; 6 of 8 new tests fail on the old code (2 are controls), nothing faulted before passes; should-fix: the gate runs no config check for app/ or docs/.claude files; a linked .claude folder passes and the opening text does not say so.
- 2026-12-30, orchestrator: The line above is QA's own (the agent qa-d1, which built and reviewed none of the batch, in a checkout of its own at `0f5d5bf5`): every claimed result was reproduced, the new tests fail on the old code, and nothing that was refused before passes now. Two should-fix findings, neither in what this ticket built: the gate's table asks for the settings check only for some folders, so a `.claude/` file below `app/`, `docs/` or `showcase/` would be pushed without it (the table is unchanged by this ticket; given to TLS-174's builder in that ticket's Log); and a committed link in place of `.claude` passes while docs/WORKFLOWS.md says the script's first lines name what else is not read (the text goes to TLS-188's builder, the rule is TLS-193 and waits for the owner). Two notes (a role file deleted from disk, one in UTF-16) are on TLS-193.
- 2026-12-30, orchestrator: review to complete. built, reviewed by an agent that did not build it, its documents written and reviewed by two others, merged as a5275e75, and found ready by QA on the merged state 0f5d5bf5
