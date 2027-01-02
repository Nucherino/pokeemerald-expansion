---
id: TLS-337
team: tools
owner_team: engineering
title: Finished worktrees and scratch checkouts pile up until the disk is full, and nothing warns before a build or a landing
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: Jan 2, 2027, about 11:55 UTC: the session's disk allowance was spent (54 MB free): a landing's build failed, one builder's build stopped; six finished worktrees under /home/user/wt (qa15, qa16, qa17, batch11, batch12, variety: 28 GB) and seven scratch folders (8 GB) were the cause; removing them freed 37 GB
depends_on: -
paths: agents/orchestrator/worktrees.py, agents/orchestrator/tests/test_worktrees.py, docs/WORKFLOWS.md, docs/ops/reference/commands.md, agents/README.md
assignee: coder-76
reviewer: -
tests: python3 -m unittest discover agents/orchestrator/tests -p 'test_worktrees.py'; python3 tests/docs_check.py; python3 tests/tools_check.py
tokens: 0
---

## What
Finished worktrees (a landing's, QA's, a builder's) and scratch checkouts stay on the machine until the disk allowance is spent. Nothing warns: on Jan 2, 2027 a landing's build and a builder's build failed with 'No space left on device' and left files cut short. The docs tell nobody to remove a worktree when its work is landed.

## Expected outcome
Before a build or a landing the orchestrator sees in one line how much room is left and which worktrees can go, and removes those safely with one command. A landing does not start on a disk that cannot hold it.

## Proposed change
A new script agents/orchestrator/worktrees.py (standard library only). Without arguments it lists every worktree of the repository (git worktree list --porcelain) with its size, its branch, whether its head is already in origin/dev or in the current branch, whether it holds uncommitted or untracked-unignored work, and whether a process has its folder as working directory (read from /proc where it can be read); then the free room of the disk (shutil.disk_usage of the repository) and a line WARNING when it is under 15 GB (the number in one constant, with a comment: a full build with tests takes about 6 GB). With --remove-landed it removes, by absolute path with git worktree remove, only worktrees that are all of: not the main checkout, not the checkout the script runs in, head already in origin/dev or the current branch, no uncommitted change and no untracked-unignored file, no process inside; it prints each one it removed and each one it kept with the reason; it never uses --force and never touches a folder that is not a registered worktree. --dry-run shows what --remove-landed would do. It ends with 1 when the room is under the limit after its work, else 0. Tests in agents/orchestrator/tests/test_worktrees.py on a scratch repository. docs/WORKFLOWS.md: the landing's steps name it as the step before the build, and 'after a landing is closed' names --remove-landed; docs/ops gets its reference line where the other orchestrator scripts are listed (docs/README.md says which document holds that).

## Accepted when
On a scratch repository with four worktrees (one landed and clean, one landed with an uncommitted change, one not landed, one landed with a process inside) --dry-run and --remove-landed name the first as removed and the other three as kept with their reasons, and the main checkout is never named for removal; the list shows sizes and the free room; the WARNING line appears under the limit (the limit can be set for the test); the tests pass with python3 -m unittest discover agents/orchestrator/tests; tests/tools_check.py, tests/docs_check.py and the reference check stay clean.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'agents/orchestrator/worktrees.py, agents/orchestrator/tests/test_worktrees.py, docs/WORKFLOWS.md, docs/ops/reference/orchestrator-scripts.md, agents/README.md' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'python3 -m unittest discover agents/orchestrator/tests -p 'test_worktrees.py'; python3 tests/docs_check.py; python3 tests/tools_check.py' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, orchestrator: proposed to approved. A tool repair that changes no rule and no check (CLAUDE.md, Who decides; the owner's blanket yes of Jan 2, 2027 for tool faults found in these twelve hours).
- 2027-01-02, the orchestrator: paths set to 'agents/orchestrator/worktrees.py, agents/orchestrator/tests/test_worktrees.py, docs/WORKFLOWS.md, docs/ops/reference/commands.md, agents/README.md' (it was 'agents/orchestrator/worktrees.py, agents/orchestrator/tests/test_worktrees.py, docs/WORKFLOWS.md, docs/ops/reference/orchestrator-scripts.md, agents/README.md').
- 2027-01-02, the orchestrator: assignee set to 'coder-76' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
