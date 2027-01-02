---
id: TLS-335
team: tools
owner_team: engineering
title: The emulator's download link in agents/mcp/setup.sh is dead: the mGBA project moved its builds
status: approved
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: Jan 2, 2027, the play test play20: on two of three fresh machines setup.sh ended with curl 22 (403, S3 AccessDenied) for s3.amazonaws.com/mgba/mGBA-build-latest-appimage-x64.appimage; mgba.io/downloads.html names f001.backblazeb2.com/file/mgba-dl/ for the same file and a release 0.11.0 on GitHub; machines with a cached setup still had the emulator
depends_on: -
paths: agents/mcp/setup.sh, agents/mcp/README.md, tests/README.md
assignee: -
reviewer: -
tests: bash agents/mcp/setup.sh on a checkout without the emulator; uv run tests/play/check_harness.py; uv run tests/play/check_server.py; uv run tests/play/smoke.py
tokens: 0
---

## What
agents/mcp/setup.sh downloads mGBA from a link that now answers 403 (the bucket is closed): a fresh machine gets no emulator, and every play check, the story check and every player's game on it fail at their first start. Machines whose setup was cached still have it, so the fault shows only on some.

## Expected outcome
A fresh machine gets a working emulator from the project's own current download, and the same build every time.

## Proposed change
setup.sh takes the link the project's downloads page names today. Prefer a pinned build over 'latest' (the release 0.11.0 if the harness check, the server check, the smoke test and a story check part pass with it; else the development build from the new host), with its sha256 checked after the download, and a clear message naming the link when the download fails. The build in use so far is 0.12-9254; the new host's latest (0.12-9263) passed the harness check and a smoke run of two types here. Lands only when no play job is authorized: a change under agents/mcp makes an authorized job refuse to start.

## Accepted when
On a machine without agents/mcp/mgba, setup.sh ends with 0 and the harness check, the server check and the smoke test pass; a wrong sha256 or a failed download ends with a message that names the link; tests/README.md or agents/mcp's guide names the build.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'agents/mcp/setup.sh, agents/mcp/README.md, tests/README.md' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'bash agents/mcp/setup.sh on a checkout without the emulator; uv run tests/play/check_harness.py; uv run tests/play/check_server.py; uv run tests/play/smoke.py' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, orchestrator: proposed to approved. A tool repair (CLAUDE.md, Who decides; the owner's blanket yes of Jan 2, 2027 for tool faults found in these twelve hours).
