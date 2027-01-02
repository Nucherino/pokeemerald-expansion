---
id: TLS-336
team: tools
owner_team: engineering
title: setup.sh: a half-unpacked emulator is taken for ready, and an older build is kept without a word
status: implementing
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
reviewer: -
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
