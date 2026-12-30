---
id: TLS-215
team: tools
owner_team: engineering
title: The guard over the build's files: the data file and the scripts that the build turns into rules or runs
status: implementing
resume: -
priority: low
needs_owner: yes
owner_yes: 2026-12-30: Best for us: scripts only. The guard also names the scripts the build runs, not the music list; the limit is written where the guard is described (ticket TLS-215, built now). [The option the owner chose, as it was put to them on Dec 30; answered at 19:31 UTC.]
size: small
seen: 1
found_by: The orchestrator, the audit of Dec 30: from an accident on the orchestrator's machine and from five reviews
evidence: TLS-199's Log (Dec 30): the builder's and the reviewer's notes and the orchestrator's decision (4); `app/audio_rules.mk` turns each line of `app/sound/songs/midi/midi.cfg` into a make rule and its options; the build runs `app/check_history.sh` and Python under `app/tools/`; `agents/config/test-routing.yaml`, the guard `gate-inputs`, names make files only
depends_on: -
paths: agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md
assignee: coder-175
reviewer: -
tests: cd agents/orchestrator/tests && python3 -m unittest test_routing test_pre_push test_reference; python3 agents/orchestrator/reference.py --check
tokens: 0
---

## What
Since TLS-199 a push that changes a make file of the game's build needs a second party's word. A line of
`app/sound/songs/midi/midi.cfg` becomes a make rule with its options, and the build runs a shell script and
Python tools of the repository: a change of one of these can change what the build does as a make file can,
and needs no second party's word.

## Expected outcome
The owner decides how far the guard reaches: the list of music (`midi.cfg`) changes whenever a song is added,
so a guard on it asks a second party's word for ordinary game work.

## Proposed change
One of three, the owner's choice: the guard also names `midi.cfg` and the scripts the build runs; or only the
scripts (not the music list); or nothing changes and the limit stays written in `docs/WORKFLOWS.md`.

## Accepted when
- The chosen files are in the guard and a test finds them from the build's own files, or the limit is
  written where the guard is described.
- No path asks for fewer checks or guards than before.

## Decided


## Log
- 2026-12-30, the orchestrator: filed as proposed from audit-dec30-ap.md.
- 2026-12-30, orchestrator: Filed from TLS-199's builder and reviewer (Dec 30). The owner's choice of three (the ticket's Proposed change): the list of music is changed by ordinary game work, so a guard on it asks a second party's word for every new song.
- 2026-12-30, the orchestrator: the owner's yes of 2026-12-30 recorded: "Best for us: scripts only. The guard also names the scripts the build runs, not the music list; the limit is written where the guard is described (ticket TLS-215, built now). [The option the owner chose, as it was put to them on Dec 30; answered at 19:31 UTC.]"
- 2026-12-30, orchestrator: proposed to approved.
- 2026-12-30, the orchestrator: paths set to 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md' (it was 'agents/config/test-routing.yaml, agents/orchestrator/tests/test_routing.py, docs/ops/reference/push-gate-checks.md, docs/WORKFLOWS.md').
- 2026-12-30, the orchestrator: assignee set to 'coder-175' (it was '-').
- 2026-12-30, orchestrator: approved to implementing. to coder-175 (fixer coder-176); the commands document's sentence is written by the batch's one writer, so that file leaves this ticket's paths
- 2026-12-30, coder-175: TLS-215: `gate-inputs` now names the scripts the build runs (9 files gain it), not midi.cfg, and its `why` says so (d0806baf); test_routing 26 OK, test_pre_push/reference/gate_parts 130 OK, reference --check 0 differ, config, docs, evidence and ticket checks clean; docs/WORKFLOWS.md and pre_push.py's opening text still to update; tool sources and app/tools/mgba binaries stay unguarded.
- 2026-12-30, code-reviewer: verdict accept for commit d0806baf1c2430fb2575d33c917eb01d9d326345: Review of d0806baf: accept. gate-inputs gains the 9 build scripts, no path loses a guard or check, the music list stays out and the limit is written; the new tests fail when the change is broken. Notes for the merge: pre_push.py's opening text and docs/WORKFLOWS.md are out of date; a module put beside app/dev_scripts/monotype_rich_palettes.py is under no guard.
- 2026-12-30, orchestrator: The two lines above are the builder's (coder-175) and the reviewer's (accept at d0806baf, nothing in the paths to fix; 2 agents, 218,952 tokens). Nine tracked files gain the guard `gate-inputs` (28 to 37): app/check_history.sh, the five learnset helpers, analyze_sprites.py, make_scr_cmd_constants.py and wild_encounters_to_header.py; over 33,679 tracked paths none loses a check or a guard (builder and reviewer, each by their own run). Nothing under app/ changed. Decisions on the notes: (1) a new file with a standard module's name beside the palettes script in app/dev_scripts/ would be loaded by the build and is under no guard: follow-up TLS-230 (approved; a fault of the settings check, no guard: the owner's O40 keeps ordinary game work free of a second party's word). (2) The limit the owner chose (O40, scripts only) is written in the table's comment, the guard's `why` and the generated page: the list of music, the sources of the tools the build compiles and the ready-made emulator programs in app/tools/mgba/ stay under no guard; the final report names them as that limit. (3) The test does not see a script that a make line names without an ending and that has no `#!` line or is not tracked: no such line exists, the test's own text says so; no ticket. (4) The opening text of agents/orchestrator/pre_push.py is out of date on this guard: a note for TLS-207, which holds that file. (5) docs/WORKFLOWS.md is the writer's, next.
