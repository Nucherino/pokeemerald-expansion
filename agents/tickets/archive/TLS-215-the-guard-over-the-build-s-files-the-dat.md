---
id: TLS-215
team: tools
owner_team: engineering
title: The guard over the build's files: the data file and the scripts that the build turns into rules or runs
status: complete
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
reviewer: code-reviewer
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
2026-12-31: complete. QA: ready at 3674d175, no must-fix in the change; its reviewer's verdict counts for that commit; merged on the audit branch as 07fd1d0f; not yet on dev (it lands with the next landing)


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
- 2026-12-30, doc-keeper-133: The documents (commit 61027574 on the integration branch): TLS-215 documents are committed on t/docs-j10 (61027574), not pushed. Untrue: the guard list left out the scripts the build runs, and said a build script such as these, or a module beside one, was unguarded. /home/user/wt/docs-j10/docs/WORKFLOWS.md ("Which checks for which change"): the bullet now names the scripts and the limit (music list, sources of compiled tools, app/tools/mgba programs). /home/user/wt/docs-j10/docs/learn/diagrams/3-layers-of-safety.md: its list of guarded files now includes the scripts the make files run. Still untrue, not mine (TLS-207): the opening text of agents/orchestrator/pre_push.py omits the other make files and the build's scripts, and calls .mk files and modules beside a script unguarded. Checked through the guard functions on real and made-up paths. Not checked: nothing was built, so what the build runs comes from the make files and test_routing's build_scripts. Where the text differs from the builder's proposal: "a module put beside a script outside those four tool folders" is too wide: the test folders and tests/unit/ are guarded whole. Written as "a new module beside a script in a folder that no guard takes whole, as app/dev_scripts/". "ordinary game work asks no second party's word" is written as "a change of it asks no second party's word", which is about midi.cfg only. The scripts clause also says that a module put beside a script in the four tool folders is guarded. "those make files" is now "these make files". Added one passage the builder did not name: the list of guarded files on the learn set's safety page.
- 2026-12-30, code-reviewer: verdict accept for commit 7d0da1868db5691cc512db037017024a48d4221b: Review of the documents of TLS-215 at 7d0da186: accept; the changed sentences match the guard table (tried on real and made-up paths), test_routing, test_pre_push and test_reference 141 OK, reference.py --check 0 differ; no must-fix.
- 2026-12-30, orchestrator: The two lines above are the documents' writer's (doc-keeper-133) and the reviewer's (accept at 7d0da186, nothing to fix; the pass for this ticket and TLS-180 together: 3 agents, 389,580 tokens). Decisions on the notes: (1) the student's page of the layers of safety sums the guard up as 'the files that say how the game is built and the scripts these run' without the exception of the list of music; the page says elsewhere that a guard does not cover what a guarded file reads, and the commands document states the limit in full: kept, a wording note for the last pass over the two sets (DOC-018); (2) the opening text of pre_push.py: TLS-207, noted there. Merged as ONE commit (code and documents).
- 2026-12-30, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-30, orchestrator: implementing to testing. merged as 07fd1d0f (code as reviewed at d0806baf, documents as reviewed at 7d0da186); its tests run on the merged state
- 2026-12-30, orchestrator: Tests on the merged state, in the orchestrator's own test checkout at 1c180c82 (this ticket's merge 07fd1d0f and TLS-180's on top; no file of this ticket's paths differs between the two): the three test files of the ticket's tests line ran in two commands, test_reference with test_tickets from 21:51:36 to 21:52:09 (Ran 123 tests in 32.198s, OK) and test_routing, test_pre_push and test_gate_parts from 21:52:09 to 21:56:32 (Ran 114 tests in 263.622s, OK), both beside four real emulators of the landing's story part and a load above 10; `reference.py --check`: 6 reference pages checked, 0 differ. Each of the three code files is byte for byte the reviewed commit's (d0806baf).
- 2026-12-30, orchestrator: testing to review. its tests passed on the merged state; QA reads it next
- 2026-12-31, qa-release: verdict ready for commit 3674d17555d6b513e86a224884418413754e06c1: QA of TLS-215 at 07fd1d0f: ready; 9 build scripts gain gate-inputs, midi.cfg left out as chosen, no path loses a check or guard (33,756 tracked, 252 made-up), its 4 new tests fail on the old table, the changed documents match the table. WHY: the guard gains exactly the build's 9 other scripts, nothing loses a check or guard, and the limit is written NOT CHECKED (the whole group): The whole orchestrator test folder (the orchestrator's 788 tests) was not rerun, and test_locks.py was not run. Nothing was built and no emulator was used: the list of build scripts comes from the make files. The gate itself was only listed (--list), not run or tried with --gate. The builders' own counts (2,992 and 21,936 made-up cases) were not reproduced; I made my own comparison. The Real class of test_tickets was left out of the old-against-new runs. The other five files under the test-folders guard belong to other QA agents. The changes in tests/tools_check.py from TLS-133 I read for the guard sentence but did not judge. The later edits of TLS-131 and TLS-234 to shared pages I did not judge beyond reference.py --check and docs_check. Known limits left out of the findings because they are decided or ticketed: the pre_push.py opening text (TLS-207), a standard-library name beside the palettes script (TLS-230), the tools check not running for every script (TLS-231), the unyes traceback on a damaged status (TLS-229), and QA-seat names such as 'qa-release-v2' or two names in one value.
- 2026-12-31, orchestrator: The line above is QA's, in its own words (an agent of the QA seat that built and reviewed none of this, in a checkout of its own at 3674d175; the run from Dec 30, 23:54:31 UTC). Ready, nothing to decide.
- 2026-12-31, orchestrator: review to complete. QA: ready at 3674d175, no must-fix in the change; its reviewer's verdict counts for that commit; merged on the audit branch as 07fd1d0f; not yet on dev (it lands with the next landing)
