---
id: TLS-337
team: tools
owner_team: engineering
title: Finished worktrees and scratch checkouts pile up until the disk is full, and nothing warns before a build or a landing
status: review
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
reviewer: tools.reviewer-40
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
- 2027-01-02, coder-76: Built in a worktree (8ce394b6 on tls-337-build, on origin/dev 29c8c990). The four-worktree case under --dry-run and --remove-landed, the main checkout never removed, sizes, the free room, the WARNING with a limit that can be set (--limit-gb or WORKTREES_LIMIT_GB): all tested; also kept: a locked worktree, one with a nested worktree inside, one with a lost .git, a missing folder. test_worktrees 18 OK; the orchestrator's tests 1137 OK in 1050 s; docs check clean; tools_check 275 OK; reference --check 6 pages, 0 differ; check_config 0 faults. On this repository (read only): --dry-run would remove 9 of 15 (4.5 GB), /home/user/wt/dev among them (lock it, or the script must keep the lasting branches' checkouts); free room 31.4 GB. Ignored files (sim.csv, agents/runs/) go with a removed folder. The builder's call to check: a process whose folder cannot be read (process 1) is passed over, since here even root cannot read it and nothing could ever be removed otherwise. Outside the paths: agents/orchestrator/README.md needs a row for the script.
- 2027-01-02, the orchestrator: reviewer set to 'tools.reviewer-40' (it was '-').
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, tools.reviewer-40: verdict fix for commit 8ce394b66492768df03aad34b2b47d3c9b03dfdc: Fix at 8ce394b6 (all reproduced in scratch repositories). Must fix: (1) worktrees.py:217-220: a worktree whose folder is a link is emptied, ignored files included, and deregistered, while the script prints 'kept: git refused: Not a directory': keep any entry whose path is a link; (2) l.143-185: checkouts of dev and master are removed, /home/user/wt/dev among them, which between a plan and its collection is clean and idle and holds the ignored agents/runs/gate-parts plan: keep both always; (3) ignored agents/runs/ goes silently (player saves and notes there are the only copy until backup.py runs): keep such a worktree unless an option says otherwise, and name it with its size in --dry-run. Should: l.96 assume-unchanged and skip-worktree edits are lost; a merge, rebase, cherry-pick or bisect in progress with a clean status is removed with its state; a detached commit held only by that worktree's reflog becomes unreachable; only the cwd is checked for a process (the ticket asks no more); docs/WORKFLOWS.md does not say that ignored files are deleted. Note: agents/orchestrator/README.md needs a row at the merge. Held: staged, untracked, a cwd below the folder, the main checkout when run from a linked one, no origin/dev with a detached HEAD are kept; stashes and other branches survive; a path with a space works; passing over process 1 is right here; the 18 tests pass and 6 fail with the holds-work rule dropped. Not checked: submodules, tools_check, the whole suite.
- 2027-01-02, coder-76: The fix round (61e59348 on tls-337-build): all seven of the reviewer's points, each with a test that fails on the old script: a folder that is a link (also a link higher in the path) is left alone and git is not asked there; a lasting branch's checkout stays; ignored agents/runs or agents/saved_runs keep it unless --with-runs is given; a file marked unchanged keeps it; an operation in progress keeps it (also the sequencer); a detached one whose reflog alone holds a commit, or whose reflog cannot be read, stays; an open file or a command line that names the folder keeps it. test_worktrees 27 OK; the orchestrator's suite 1146 OK in 1048 s; docs check clean; tools_check 275; the reference page written again, 6 pages 0 differ; check_config 0 faults. --dry-run on this repository keeps /home/user/wt/dev ('a lasting branch's checkout; ignored files that may be the only copy') and would remove 9 of 15 (4.0 GB), QA's checkout qa20 among them; free room 29.5 GB. Builders' trees hold 2 to 2.5 GB under agents/runs, so finished ones stay until --with-runs is passed. Not done: the row in agents/orchestrator/README.md (outside the paths).
- 2027-01-02, tools.reviewer-40: verdict accept for commit 61e59348c122b51410176ffe2f5839a72183e74f: Accept at 61e59348, no must-fix left. Kept now: the linked folder (its contents whole), dev and master, ignored runs, assume-unchanged, an open file, a command line; 27 tests pass and 10 fail on the old script; nothing became looser. /home/user/wt is no link; a link made later keeps everything behind it, which is safe. Should, not must: a commit made detached and then left by switching back to a branch is still lost with the worktree (only a detached worktree's reflog is read). A checkout in use between commands: an age rule would be cheap and not sound; the sound rule is 'git worktree lock' for a QA checkout. --dry-run on this repository: would remove 8 of 15, keeps /home/user/wt/dev and the QA checkout in use. On the session branch as 1cee3817 and 36210804.
