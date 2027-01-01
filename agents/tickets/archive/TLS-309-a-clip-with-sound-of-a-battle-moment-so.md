---
id: TLS-309
team: tools
owner_team: engineering
title: A clip with sound of a battle moment, so the owner can hear a change
status: complete
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: orchestrator
evidence: -
depends_on: -
paths: tests/play/anim_sheet.py, tests/play/clip.py, tests/tools_check.py, tests/README.md, docs/WORKFLOWS.md, agents/mcp/README.md
assignee: coder-11
reviewer: merge.reviewer-2
tests: python3 tests/tools_check.py
tokens: 0
---

## What
ANI-036 and ANI-037 are accepted when the owner has seen and heard them. The tools film a move as pictures without sound (tests/play/anim_sheet.py), and no ROM leaves the repository, so the owner on a phone has no way to hear a change. On Jan 1, 2027 the owner asked: 'How do I hear the ani tickets?'

## Expected outcome
One command writes a short video file with the game's own sound of a chosen battle moment, at either battle speed, that plays on a phone.

## Proposed change
An option of tests/play/anim_sheet.py (or a small script beside it) that records the emulator's sound while it films and joins both into an mp4 with ffmpeg. The sound comes from the emulator itself (for example SDL's disk audio driver, or the emulator's own recorder), not from a made-up track. Picture and sound start together within two frames.

## Accepted when
The command writes a clip of the player's critical hit, one of a critical hit that is super effective, one at BATTLE SPEED FAST, and one of a shortened move at each speed; each plays with sound in a common player; a test in tests/tools_check.py covers the command's arguments and the joining step with a stand-in; tests/README.md and docs/WORKFLOWS.md name the command. The owner has the clips.

## Decided
2027-01-01: complete. On dev with the fourteenth landing of Jan 1, 2027 (43d82578); a merge reviewer accepted the files as landed. Its entry in the gate's table is the owner's to allow and is asked.


## Log
- 2027-01-01, the orchestrator: section 'What' written.
- 2027-01-01, the orchestrator: section 'Expected outcome' written.
- 2027-01-01, the orchestrator: section 'Proposed change' written.
- 2027-01-01, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: paths set to 'tests/play/anim_sheet.py, tests/play/clip.py, tests/tools_check.py, tests/README.md, docs/WORKFLOWS.md, agents/mcp/README.md' (it was '-').
- 2027-01-01, the orchestrator: tests set to 'python3 tests/tools_check.py' (it was '-').
- 2027-01-01, the orchestrator: discovered to analyzed.
- 2027-01-01, the orchestrator: analyzed to proposed.
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, orchestrator: Approved by the orchestrator: a tool, no rule, check or gate changes; the owner asked how to hear the two tickets.
- 2027-01-01, the orchestrator: assignee set to 'coder-11' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-11: Built on branch t/TLS-309 (b3ccc19b): tests/play/clip.py films a battle moment with the game's own sound (SDL into ALSA's file device, read at real speed; one pass; picture and sound within two frames, measured on a pair of clips with and without a critical hit) and writes an mp4; anim_sheet.py takes a held item and HP. Six clips made and given to the owner on Jan 1 (three critical hits, Flash Cannon at both speeds, a minute at FAST). tools_check 262 OK (3 skipped); docs_check clean. Not verified by ear or on a phone. For the merge: agents/config/test-routing.yaml does not know the new script.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, tools.reviewer-4: verdict accept for commit b3ccc19b6d6ae1a0ad42c6b87db45b01a4784253: Review of b3ccc19b: accept, no must-fix. Inside its paths; merges cleanly; the emulator lock is the usual one; no argument reaches a shell unquoted; the 5 clip tests pass. Not must-fix: a bad --out (no extension, a folder, ffmpeg missing) is found only after filming and the film is lost: check it first; a stop by signal leaves the temp folder and a display process behind (the display's from the shared play server, so other play tools share it); cut() can take out real silence with loud edges; filming itself and anim_sheet's item and HP have no test. For the merge: clip.py beside anim_sheet.py in the three lists of agents/config/test-routing.yaml.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-4' (it was '-').
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, orchestrator: At the merge the orchestrator tried the routing entry the reviewer named (clip.py beside anim_sheet.py in agents/config/test-routing.yaml) and took it out again: the test that no file may ask for fewer checks than before fails on it, by design, and a change of the push gate's table is the owner's. Without the entry a change to clip.py asks for every check.
- 2027-01-01, qa-release: verdict ready for commit 137b041ae6c3cdeffec08292ae431332122e429a: QA of the joined batch (137b041a): ready; tools check 262 tests; two clips filmed, each with a picture and a sound stream; the clips were not heard.
- 2027-01-01, the orchestrator: reviewer set to 'merge.reviewer-2' (it was 'tools.reviewer-4').
- 2027-01-01, merge.reviewer-2: verdict accept for commit 43d8257825d906d256441af4d8f8cdb5a25e0c16: Merge review at 43d82578: accept. clip.py, anim_sheet.py and agents/mcp/README.md are identical; tools_check.py differs by TLS-153's lines, docs/WORKFLOWS.md by TLS-307, TLS-310 and TLS-306, tests/README.md by TLS-306. Its Clip tests and sentences remain.
- 2027-01-01, qa-release: verdict ready for commit c4a0bdafc6187481db99e85b4256476ae548e1f9: QA of the tools batch at c4a0bdaf (the fourteenth landing's candidate): the whole candidate ready, no must-fix. For this ticket QA compared the files under its paths with 137b041a, where its word was ready: identical but for tests/tools_check.py, which differs only by TLS-153's lines; tools_check 264 OK. Paper: agents/work/ideas-1/reviews/qa-tools14.md.
- 2027-01-01, the orchestrator: review to complete. On dev with the fourteenth landing of Jan 1, 2027 (43d82578); a merge reviewer accepted the files as landed. Its entry in the gate's table is the owner's to allow and is asked.
