---
id: TLS-193
team: tools
owner_team: engineering
title: The settings check: a linked `.claude` folder, hooks in a role file's head, and a key written another way
status: complete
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
reviewer: code-reviewer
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
2026-12-30: complete. QA: ready at 38e95653, no must-fix; reviewer's accept counts for the same files; closed on the audit's branch, not yet on dev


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
- 2026-12-30, doc-keeper-124: TLS-193 documents committed on t/docs-j6 (8a471628), not pushed. Untrue before: the descriptions of what the settings check faults and the quoted third output line; the teams guide still said that escaped, tagged, anchored or `?` keys are not found. Changed: WORKFLOWS (the `.claude/` row and "Players"), teams README (role keys, what the head search misses), approvals.md and teams.md (quoted line, rerun at 20:27 UTC), the learn page (new terms explained). Tried in made-up folders, with and without PyYAML. Command and skill heads are not searched for hooks or a permission mode, and a head with no closing `---` is not read by YAML's reader. For you: the check's own output line reads as if command and skill heads were searched for a permission mode and hooks too; they are not. Not checked: the builder's claim that test-routing.yaml does not ask for `config` when the changed path is the link `app/.claude` itself. Scratch removed; no process left.
- 2026-12-30, code-reviewer: verdict accept for commit 8a471628a8da4ca70d80c4239782fe198b47c360: Review of the documents of TLS-193 at 8a471628: accept, no must-fix; changed sentences tried in made-up repositories with and without PyYAML; reference, docs and ticket checks pass, 104 tests OK; one should-fix (the !!binary fault is in no document) and two notes.
- 2026-12-30, doc-keeper-125: TLS-193 (should-fix): fixed. The row in /home/user/wt/docs-j6/docs/WORKFLOWS.md now says that no head of a role, command or skill file holds a `!!binary` text. Tried in a made-up repository, with and without PyYAML: all three kinds of file fault and exit 1. `!!binary` below a closed command head gives 0 faults. approvals.md is unchanged: it points to that row. check_config.py on the worktree also ends with exit 0. Script text, not changed: the opening text of agents/orchestrator/check_config.py, in its "Since TLS-193 also" list, leaves out the `!!binary` fault too. My slip: I removed my own scratch subfolder (absolute path, now gone) without the `test -d` step first. The commit carries no attribution lines, as the task asked.
- 2026-12-30, code-reviewer: verdict accept for commit 88b22bb2983b74b43eb87c6c249879d6e2625ca6: Second look at the documents of TLS-193 at 88b22bb2: accept; the `!!binary` fault is now in the docs/WORKFLOWS.md row and holds in a made-up repository with and without PyYAML; docs_check, reference --check, ticket check and check_config pass; notes only (the script's opening text omits the fault).
- 2026-12-30, orchestrator: The four lines above are the writer's, the documents' reviewer's, the second writer's and the reviewer's second look, each its own (4 agents, 389,687 tokens). For the record, from them: the script's own opening text leaves out the `!!binary` fault, and its third output line reads as if command and skill heads were searched for a permission mode and hooks (they are not; the documents say it exactly); the second writer removed its own scratch folder without the `test -d` step first (its own report; an absolute path under its own folder, nothing else touched). Both text points go to the next ticket that changes check_config.py (TLS-212). Merged with its documents as ONE commit, d67b2c95b890c1579baadf2762f6f06377692dea: each of its 8 files as at the reviewed tip 88b22bb2, and check_config.py, test_check_config.py and .gitignore byte for byte as at the commit the code's reviewer accepted (c80a2928).
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing.
- 2026-12-30, orchestrator: Tests on the merged state, in a checkout of its own at d67b2c95 (20:33:27 to 20:34:02 UTC): `python3 -m unittest test_check_config test_routing`: 'Ran 104 tests in 35.606s', OK; `python3 agents/orchestrator/check_config.py`: 0 faults on each of its four lines; before them in the main checkout: reference.py --check 0 differ, the documents' check 83 documents 0/0, the ticket check 411 tickets 0 faults, the evidence check 0 changed or missing.
- 2026-12-30, orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 38e9565384a641d023aa56335a3c2c71c2de5402: QA of TLS-193 at d67b2c95: ready; older faults still named with and without PyYAML; new ones hold on own inputs; RoleKeys fails 23 times on the old script; 0 faults on the repository; notes only.
- 2026-12-30, orchestrator: The line above is QA's own: one of three QA agents that built and reviewed none of the batch, each in a checkout of its own at 38e95653 (the commit its line names is this ticket's merge, which that tip holds). No must-fix and no should-fix. Three notes: (1) the commands document's row says that YAML's reader can read each head, and a command's or skill's head without a closing `---` is not given to that reader: into a documents follow-up; (2) a binary tag written with a percent escape (`!!%62inary`) is not matched by the check: a contrived spelling, filed as a low follow-up; (3) a push that adds only a link named like a settings folder is not asked the settings check: TLS-220, filed at 20:46 UTC after QA's commit, waits for the owner (the questions' page, point 46). Its sentences for the guards `check-scripts` and `test-folders` are kept for the landing. Closed on QA's word on the audit's branch; not yet on dev.
- 2026-12-30, the orchestrator: review to complete. QA: ready at 38e95653, no must-fix; reviewer's accept counts for the same files; closed on the audit's branch, not yet on dev
