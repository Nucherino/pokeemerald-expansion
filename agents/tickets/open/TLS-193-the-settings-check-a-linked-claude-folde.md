---
id: TLS-193
team: tools
owner_team: engineering
title: The settings check: a linked `.claude` folder, hooks in a role file's head, and a key written another way
status: implementing
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-30: B (best fit): build all four now, with reviewer and QA as always. (The owner's "2) B" of Dec 30, 16:25 UTC, to the orchestrator's question of 16:21 UTC, "Four follow-ups that make a check stricter (TLS-184, 185, 193, 199 — not approved, not built)"; the audit's ledger, section 4, O30.)
size: normal
seen: 2
found_by: The orchestrator, the audit of Dec 30: found by the reviewers of TLS-183, TLS-175 and TLS-182, and by the second landing
evidence: the review of TLS-175, Dec 30, at `76b8c306`, in made-up repositories: a committed link `.claude -> cfg` with a tracked `cfg/settings.local.json` that allows Bash gives 0 faults; a linked subfolder of role files with `permissionMode: auto` gives 0 faults; the key written as `"permission\x4dode"` or folded over two lines gives 0 faults; `git check-ignore -v app/.claude/settings.local.json` ends with 1. The builder of TLS-175: `hooks` in a role file's head and `allowed-tools` in a command's or a skill's file are not read
depends_on: -
paths: agents/orchestrator/check_config.py, agents/orchestrator/tests/test_check_config.py, .gitignore
assignee: coder-162
reviewer: -
tests: python3 -m unittest agents/orchestrator/tests/test_check_config.py; python3 agents/orchestrator/check_config.py
tokens: 0
---

## What
TLS-175 made a tracked second settings file and a permission mode in a role file faults of the settings check.
Its reviewer and its builder found ways past the rule. Each needs a deliberate commit, and none is used in the
repository today:
- a `.claude` folder, or a folder of role files, that is a committed link to another folder;
- `hooks` in a role file's head, and `allowed-tools` in a command's or a skill's file (the repository has
  neither folder today);
- the key written with YAML escapes or folded over two lines;
- a `.claude/settings.local.json` below another folder, which git does not ignore.
The script's opening text names these limits truthfully. It needs the owner's yes: each new fault is a new
rule that every later push is held to, as with TLS-184.

## Expected outcome
What the repository holds cannot let an agent run something unasked without the settings check saying so, for
the four ways above.

## Proposed change
- A link in place of `.claude`, of a folder below it, or of a role file is a fault (the check reads what git
  tracks, and a link's target is another path).
- A role file's head is read as YAML where the package is there, and by the script's own reader otherwise, so
  that a key is found however it is written; `hooks` in a role file's head is a fault; a tracked file under
  `.claude/commands/` or `.claude/skills/` that names `allowed-tools` is a fault.
- `.gitignore` ignores `.claude/settings.local.json` in every folder.

## Accepted when
- A test for each of the four ways, each failing without the change.
- The repository gives 0 faults on every line, before and after.
- The existing tests of `test_check_config.py` pass unchanged.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-aa.md.
- 2026-12-30, orchestrator: QA of TLS-175 (Dec 30, at `0f5d5bf5`) saw the same in made-up repositories: `.claude -> cfg` holding a second settings file gives 0 faults, and so does a linked folder of role files with `permissionMode: bypassPermissions`; also a tracked role file deleted from disk and a role file in UTF-16 give 0 faults. Until the owner decides, the opening text of the script names these as not read (TLS-188).
- 2026-12-30, orchestrator: Measured by TLS-188's builder and its reviewer on Dec 30 (at `0e2f6078`, made-up repositories), more exact than the line above: behind a link in place of the root's `.claude` or `.claude/agents` a permission mode in a role file IS found (1 fault); behind a link at `app/.claude`, `app/.claude/agents` or a sub-folder of role files it is not (0 faults); a second settings file behind a linked `.claude` is not found. Also for this ticket's list: in a launcher, an unquoted `--model` or `--effort` inside a command string can take the place of the usage line's count with 0 faults.
- 2026-12-30, orchestrator: From the fix round of TLS-188 and its second look (Dec 30, at `d8d5e4b1`), two more for this ticket's list, both in a launcher's command string: an unquoted `-m opus` is not seen while the usage line is kept (only a quoted `-m` is counted; neither agent checked whether the `claude` program takes `-m`); and a flag whose value is joined on from a second string (`"... --model " + name`) takes the usage line's place unseen.
- 2026-12-30, orchestrator: From QA of TLS-188 (batch G, Dec 30), tried on made-up copies: `x = "claude -p hi -m opus"` and `x = ["--mo" "del", "opus"]` appended to `playthrough.py` or `interview.py` give 0 faults with the old check and the new. Both are on this ticket's list already; when it is built, the check's opening text (lines 26 to 29) and the teams guide name what is still not seen, so that neither reads as a whole list.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "B (best fit): build all four now, with reviewer and QA as always. (The owner's "2) B" of Dec 30, 16:25 UTC, to the orchestrator's question of 16:21 UTC, "Four follow-ups that make a check stricter (TLS-184, 185, 193, 199 — not approved, not built)"; the audit's ledger, section 4, O30.)"
- 2026-12-30, the orchestrator: proposed to approved. The owner's yes of Dec 30 (O30): the four follow-ups that make a check stricter are built now, with reviewer and QA.
- 2026-12-30, the orchestrator: assignee set to 'coder-162' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
- 2026-12-30, coder-162: TLS-193 built (a3c212ff): the settings check faults a tracked link in or in place of .claude, hooks in a role file's head, allowed-tools in a command or skill file, and finds keys written with escapes, quotes, `?`, anchors or a folded line (PyYAML and the script's own reader); .gitignore ignores the local settings at any depth. Two test files 98 OK, folder 687 OK, check_config 0 faults, reference and docs checks clean; guards check-scripts and test-folders. New strictness: an unreadable YAML head is a fault. Gap: the routing table does not ask for config for the link app/.claude itself.
- 2026-12-30, code-reviewer: verdict fix for commit a3c212ff1b8acf3589dd77d098a37f783f5e3f14: Review of TLS-193 at a3c212ff: fix. Checks pass (687 tests, 0 faults), but a role file's model or effort written as a quoted or escaped key still gives 0 faults while YAML reads it (disallowedTools likewise).
- 2026-12-30, coder-163: TLS-193 fix round: a role file's compared keys (name, model, effort, maxTurns, disallowedTools, tools) are now read by YAML's reader too, and one written another way is a fault with or without PyYAML (c80a2928); 102 tests of the two files and 691 of the folder OK, settings check 0 faults, documents still to be updated.
- 2026-12-30, code-reviewer: verdict accept for commit c80a2928d607b2da470491e9e0bb974c57e57022: Re-review of TLS-193 at c80a2928: accept. The three findings are fixed with PyYAML installed and RoleKeys fails when a fix is broken; 691 orchestrator tests OK, 0 faults on the repository; note: without PyYAML a YAML comment can still hide a role key.
- 2026-12-30, orchestrator: The four lines above are the builder's, the reviewer's, the fixer's and the second reviewer's own (4 agents, 491,856 tokens). For the record: the change is stricter in two ways the ticket did not spell out (a head that YAML's reader cannot load is a fault; an indented `tools:` inside a description is faulted as a key written another way: no tracked file is hit by either today); without PyYAML a YAML comment can still hide a role key from the script's own reader (the script's opening text says what stays unread); the routing table does not ask for the settings check when only the link app/.claude itself changes (a follow-up). Its documents are being written by one writer on the branch t/docs-j6 (the reviewed code there as commit 5ba7a31d, its three files byte for byte as at c80a2928).
