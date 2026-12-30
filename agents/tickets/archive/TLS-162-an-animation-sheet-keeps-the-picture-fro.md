---
id: TLS-162
team: tools
owner_team: art
title: An animation sheet keeps the picture from before the change
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: what QA, the reviewers and the three leads found
evidence: agents/results/audit-dec30/audit/leads.json, art: the verifier's missed points (no "before" is stored; anim_sheet.py has no test)
depends_on: -
paths: tests/play/anim_sheet.py, tests/tools_check.py
assignee: coder-126
reviewer: code-reviewer
tests: python3 tests/tools_check.py
tokens: 0
---

## What
`agents/teams/animation.md` asks for sheets from before and after a change. `tests/play/anim_sheet.py` writes one
folder a move and stores no "before", so the comparison is made by memory, and the script has no test.

## Expected outcome
A changed move has two sheets side by side, and the script that draws them has a test.

## Proposed change
An option that names where the sheet from before is kept, and a comparison sheet of both; a test with a stand-in
for the emulator.

## Accepted when
- A test: two runs with the option leave a "before" and an "after" and one sheet of both.
- No emulator is started by the test.

## Decided
2026-12-30: complete. QA found it ready on the merged state (`12f784b2`, a checkout of its own, an agent that built and reviewed none of it): no must-fix; refusals before the emulator, the output without --before as before, the new tests fail without the change


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-i.md.
- 2026-12-30, orchestrator: proposed to approved. a tool fix or a brief's correction that a verified finding of the audit of Dec 30 asks for; no decision about the game, the story or paid work
- 2026-12-30, orchestrator: For the builder (coder-126, a worktree of its own): an option that names where the sheets from before a change are kept, and one comparison sheet of both for each move; without the option the script does what it does today. No emulator is started, by the builder or by the test (a long check run uses this machine; the script is run for real only with `--list-shared`). In `tests/tools_check.py` one class is added and nothing else changes. The 'before' is never kept under `agents/results/`.
- 2026-12-30, the orchestrator: assignee set to 'coder-126' (it was '-').
- 2026-12-30, the orchestrator: approved to implementing.
- 2026-12-30, coder-126: TLS-162 (coder-126, ecf4e3f4): anim_sheet.py --before DIR keeps a move's sheet and GIF from before a change and later writes MOVE-compare.png (before over after); overwritten only with --replace-before; without the option the output is unchanged; 4 new tests (all fail on the base), tools_check 131 OK, docs and config checks 0 faults; no emulator run, so never drawn from a real game; guard check-scripts needs a second party's word; three documents to update.
- 2026-12-30, code-reviewer: verdict accept for commit ecf4e3f413c45468cb21737162836e167d72db62: Review of TLS-162 (ecf4e3f4): accept. Both acceptance lines are met, the 4 new tests fail on the base script, tools_check passes 131, and the sheet without --before is byte-identical. Four minor notes on edge inputs; the documents still need --before at the merge.
- 2026-12-30, doc-keeper-74: Documents of TLS-162 (0707e92a): docs/WORKFLOWS.md (the row 'a move's animation' uses `--before DIR` and `MOVE-compare.png`; the paragraph 'A move's animation:' says what the option keeps, compares and refuses), agents/teams/animation.md ('Before the pick', steps 1 and 4: `--before DIR` in place of two `--out` folders), tests/README.md (the rows of `anim_sheet.py` and `tools_check.py`). Not checked: no real sheet was drawn (no emulator, no game); read from the code and the 4 tests. One slip: `python3 tests/play/anim_sheet.py --help` was run once (it printed the help; no emulator started). No role file is untrue.
- 2026-12-30, code-reviewer: verdict accept for commit 0707e92abbda1c8280c7db579429803f10e9c215: Review of the documents of TLS-162 at 0707e92a: accept; the changed sentences in docs/WORKFLOWS.md, agents/teams/animation.md and tests/README.md match anim_sheet.py (tried with stand-ins, no emulator); reference.py --check, docs_check.py and ticket.py check report no fault, AnimSheet 4 tests OK; two notes, nothing to fix.
- 2026-12-30, orchestrator: The first two lines above are the builder's and the reviewer's own; the line of doc-keeper-74 is put together by the orchestrator from the writer's report (the writer gave no line of its own; every clause is the report's); the last is the documents' reviewer's own. Nobody has drawn a comparison from a real game: the tests use stand-ins for the emulator and the picture library, and the builder looked at sheets drawn from made-up pictures. The reviewer's four notes are edge inputs (a 'before' picture cut short ends in a traceback after the move has played; a last column drawn twice; the same move named twice compares the run with itself; `--before ""` keeps into the current folder): they go to a follow-up ticket of their own, since no open ticket holds this script. The documents' reviewer's note: the queue's kind `picture-sheets` does not pass `--before` (its pattern in `agents/config/resources.yaml`), so a queued job cannot keep or compare a 'before'; no sentence says it can. Decided: left as it is. The ticket asked for the option where the animation team's lead or the orchestrator runs the script by hand; a queued job would need a folder that outlives the machine's run, and the settings file is guarded twice. It is named for the audit's synthesis (a tool's option that the queue's kind does not know). Merged after the third landing's cut.
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, the orchestrator: implementing to testing.
- 2026-12-30, orchestrator: The orchestrator's checks on the merged state of this batch's four tickets (the whole folder of the orchestrator's tests once, under the third landing's load: 645 tests, three failed, all three among the tests TLS-127 names, each passed alone): written out in the Log of TLS-151.
- 2026-12-30, the orchestrator: testing to review.
- 2026-12-30, qa-release: verdict ready for commit 12f784b24276313a12acfeed12317d8c4cd9045d: QA of TLS-162 at ab8ffe16: ready; tools_check 131 OK, the 4 new tests fail on the old script, stand-in probes refuse before the emulator, sheets without --before same bytes as before; notes: a missing before .gif passes silently, links planted in DIR are written through; no emulator run.
- 2026-12-30, orchestrator: The line above is QA's own (in a checkout of its own at `12f784b2`, an agent that built and reviewed none of it): ready, no must-fix and no should-fix; the refusals come before the stand-in emulator is called, the sheets without --before are byte for byte the old script's (with a stand-in for Pillow, not the real one), and the four new tests fail on the old script. No emulator was started. Two notes: a 'before' whose .gif is gone was compared without a word (since put right by TLS-202, which reads the GIF too); only DIR itself is kept out of agents/results/, so a link planted by hand inside DIR is written through with --replace-before (kept as a known limit: the evidence check finds a stored file that changed). QA's sentence for the guard check-scripts is kept for the next landing.
- 2026-12-30, the orchestrator: review to complete. QA found it ready on the merged state (`12f784b2`, a checkout of its own, an agent that built and reviewed none of it): no must-fix; refusals before the emulator, the output without --before as before, the new tests fail without the change
