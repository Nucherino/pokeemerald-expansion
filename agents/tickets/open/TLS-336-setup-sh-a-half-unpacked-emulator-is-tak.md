---
id: TLS-336
team: tools
owner_team: engineering
title: setup.sh: a half-unpacked emulator is taken for ready, and an older build is kept without a word
status: review
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: tools.reviewer-37
evidence: TLS-335's review at 236032b3: agents/mcp/setup.sh lines 10-11, 15 and 40-41; with unsquashfs failing after it unpacked, the first run ended with 1 and the second printed Ready on the broken folder
depends_on: -
paths: agents/mcp/setup.sh, agents/mcp/README.md, .gitignore, agents/mcp/.gitignore
assignee: coder-77
reviewer: tools.reviewer-39
tests: bash agents/mcp/setup.sh on scratch copies; uv run tests/play/check_harness.py; uv run tests/play/check_server.py; uv run tests/play/smoke.py
tokens: 0
---

## What
agents/mcp/setup.sh takes any folder agents/mcp/mgba with an executable mgba-qt for a finished install. A run whose unpacking failed half-way leaves such a folder, and the next run prints Ready on the broken tree. An older build already there (a cached setup, the session's own checkout) is kept without a word, so machines play on different emulators although the script's comment says every machine plays on the same one.

## Expected outcome
After setup.sh ends with 0 the emulator in agents/mcp/mgba is the pinned build, whole; any other state is put right or ends with a message.

## Proposed change
setup.sh unpacks into mgba.new beside the target and moves it to mgba only when unsquashfs ended with 0 (a leftover mgba.new of a killed run is removed first). After a good install it writes the pinned sha256 into mgba/.build. At its start: when mgba exists and mgba/.build holds the pinned sha256, nothing is downloaded; when mgba exists without that line or with another sum, the script says which build it found (the version string from the binary where it can read one) and installs the pinned build in its place, the old folder being removed only after the new one is unpacked whole. A process that still runs the old binary keeps its open file, so the swap is safe for running emulators; the script says so in a comment. mgba.appimage and mgba.new are git-ignored. The comment that promises the same emulator on every machine becomes true. agents/mcp/README.md says how to see which build is installed.

## Accepted when
On scratch copies: a fresh run installs and a second downloads nothing; with an unsquashfs that fails after unpacking part of the tree the run ends non-zero, leaves no mgba folder, and the next run installs whole; a folder mgba without .build (the old kind) is replaced by the pinned build with a line naming what was found; a wrong sum in .build the same; git status stays clean after each; the harness check, the server check and the smoke test pass on the result.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'agents/mcp/setup.sh, agents/mcp/README.md, .gitignore, agents/mcp/.gitignore' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'bash agents/mcp/setup.sh on scratch copies; uv run tests/play/check_harness.py; uv run tests/play/check_server.py; uv run tests/play/smoke.py' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, orchestrator: proposed to approved. A tool repair that changes no rule and no check (CLAUDE.md, Who decides; the owner's blanket yes of Jan 2, 2027 for tool faults found in these twelve hours).
- 2027-01-02, the orchestrator: assignee set to 'coder-77' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
- 2027-01-02, coder-77: Built in a worktree (5ed00734 on tls-336-build). Scratch cases with exit code and last line: a fresh run, a second run (curl stubbed to fail) and a run after a failed unpack end 0 with Ready; a failing unsquashfs ends 1 ('unpacking the emulator failed, so it was not installed') and leaves no mgba folder; a folder without .build, one with another sum, one without the binary and the newer nightly 0.12-9263 are each named and replaced, 0; a failed download over an old folder ends 1 and keeps the old one; a wrong sum ends 1 and leaves nothing; two runs at once end 0 and 0 with one download (a lock file); a linked mgba is replaced as a link, its target untouched. A kill during the download, during the unpack, between the two moves or after the second: the next run clears the leftovers and installs (or, after the second move, downloads nothing). A swap under a running emulator is safe (no plugins; nothing opened under mgba/ after the first 3 s of a 71 s run; a real swap in mid-run passed), so the script does not refuse. check_harness ok; check_server all passed; smoke 55 of 55; docs check clean; tools_check 275. The ignore lines are in the root .gitignore. Follow-up: CHECKER.md, WORKER.md, fleet_machine.md and MACHINE.md run the setup only when agents/mcp/mgba is missing, so an old build stays there. Not run: make, check_play, the story check. The commit's co-author line names a model: the message is written again when the commit is taken onto the session branch.
- 2027-01-02, the orchestrator: reviewer set to 'tools.reviewer-39' (it was '-').
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, tools.reviewer-39: verdict accept for commit 5ed00734a622b9a33d79ada47432833e83ba0d64: Accept at 5ed00734, no must-fix; only the ticket's three paths changed. By the reviewer's own runs on scratch copies (one real download): the sum matches the download; a .build with another sum, with junk, empty, or a directory is replaced; fresh and second run; an old folder named and replaced; a failed unpack leaves no mgba and the next run installs whole; SIGKILL in the download, in the unpack and between the moves: the next run ends 0; two runs at once made one download; links named mgba, mgba.old, mgba.new or mgba.appimage: only the link is removed, the target outside survived; without flock the script stops at line 19 with exit 127 and installs nothing (util-linux is Essential here); nothing from the AppImage is run; a swap under a running emulator is safe on static grounds (ldd maps every file of usr/lib at start, no plugin folders, the Qt platform plugins are in the binary). Notes, none must-fix: 'whole' is checked only at install (a later run trusts .build and the binary's x bit); the lock waits silently and curl has no time limit or retry; a folder of today's script has no .build, so a setup run there while GitHub cannot be reached now ends 1 with the old folder kept. Not checked: no emulator started. On the session branch as 12087810 (the same change; the message without the model's name).
