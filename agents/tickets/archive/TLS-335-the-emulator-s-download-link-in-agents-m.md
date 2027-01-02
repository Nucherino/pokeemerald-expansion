---
id: TLS-335
team: tools
owner_team: engineering
title: The emulator's download link in agents/mcp/setup.sh is dead: the mGBA project moved its builds
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: Jan 2, 2027, the play test play20: on two of three fresh machines setup.sh ended with curl 22 (403, S3 AccessDenied) for s3.amazonaws.com/mgba/mGBA-build-latest-appimage-x64.appimage; mgba.io/downloads.html names f001.backblazeb2.com/file/mgba-dl/ for the same file and a release 0.11.0 on GitHub; machines with a cached setup still had the emulator
depends_on: -
paths: agents/mcp/setup.sh, agents/mcp/README.md
assignee: coder-73
reviewer: tools.reviewer-37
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
2027-01-02: complete. Landed on dev with the eighteenth landing (12 local checks on the new emulator, five story parts on check machines); the reviewer's accept and QA's ready are on the ticket; what is left is TLS-336.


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
- 2027-01-02, the orchestrator: assignee set to 'coder-73' (it was '-').
- 2027-01-02, coder-73: Built in the main checkout (92d10148). setup.sh takes the release 0.11.0 from the project's GitHub, with link and sha256 in two variables; after the download the sum is compared, and a mismatch or a failed download ends with a message naming the link (and both sums) and a code other than 0; an emulator already there is left alone. Shown on a scratch copy: a fresh run ends with 0 and leaves the emulator; a second run downloads nothing; a wrong sum ends with 1 and leaves nothing behind; a wrong link ends with 1 and names it. The harness check passes with the scratch install; docs check, evidence check clean; tools_check 275. The sum was confirmed by the builder's own download. agents/mcp/README.md and tests/README.md name the build. Before the build the orchestrator ran the harness check, the server check and the whole smoke test (55 of 55) on that release.
- 2027-01-02, the orchestrator: paths set to 'agents/mcp/setup.sh, agents/mcp/README.md' (it was 'agents/mcp/setup.sh, agents/mcp/README.md, tests/README.md').
- 2027-01-02, orchestrator: approved to implementing.
- 2027-01-02, the orchestrator: reviewer set to 'tools.reviewer-37' (it was '-').
- 2027-01-02, tools.reviewer-37: verdict accept for commit 236032b31b89546539a048bd661731b589439eaf: Accept at 236032b3, no must-fix. Held: the project's downloads page links that release; the reviewer's own download matches the pinned sha256; a fresh run, a second run and a run from another directory end with 0; a failed download or a wrong sum ends with 1, names the link and leaves nothing; a stale partial file is overwritten; without sha256sum nothing is unpacked; nothing from the download runs; the offset code is unchanged; no document names the old link; the cloud setup is no worse. Should fix, for a follow-up: the comment says every machine plays on the same emulator, but the guard keeps any older build (true for new installs only); a failing unsquashfs leaves a half-unpacked mgba/ that the next run takes for ready (old behaviour): unpack beside it and move; record the installed build and reinstall on a mismatch. Notes: the tests' guide does not name the build (left to TLS-313's file on purpose); mgba.appimage from a killed run is not git-ignored.
- 2027-01-02, qa-release: verdict ready for commit 236032b31b89546539a048bd661731b589439eaf: Ready at 236032b3: Accepted when holds on 0.11.0. Rerun after the full disk (12:22 to 12:33 UTC): setup on a scratch copy ends with 0 (26.1M) and a second run ends with 0 without calling curl; a wrong sum ends with 1, names the link and both sums and leaves nothing; a wrong link ends with 1 and names it; with the fresh 0.11.0: harness check 52 s, server check 59 s, double KO 59 s, all exit 0; smoke 55 of 55 in 246 s; docs 0 faults; evidence 0 at the newer commit; config 0; tools_check 275 (4 skipped); after the restart the orchestrator's tests 1119 pass. Should fix, for TLS-336: setup.sh keeps any emulator already there (the main checkout has 0.12-9254), so 'the same emulator everywhere' is not yet true: look at each machine's build; with MGBA_QT set the server check's server still started the checkout's own emulator (QA reran it in a worktree with only 0.11.0: passed). Not run by QA: check_play (the landing's local gate runs it on 0.11.0), a story part, make. Noted: the harness check and the double KO check first failed in a bare worktree on missing generated headers; a checkout under /tmp hangs on an mGBA dialog with both builds.
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, orchestrator: review to complete. Landed on dev with the eighteenth landing (12 local checks on the new emulator, five story parts on check machines); the reviewer's accept and QA's ready are on the ticket; what is left is TLS-336.
