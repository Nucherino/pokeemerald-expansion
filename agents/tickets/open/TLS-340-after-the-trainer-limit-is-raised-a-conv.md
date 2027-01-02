---
id: TLS-340
team: tools
owner_team: engineering
title: After the trainer limit is raised: a converter for the tools' saved games, the save-size test and the numbers in the documents
status: approved
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: hard
seen: 1
found_by: orchestrator
evidence: BAL-055's builder, Jan 2, 2027 (56d9d6cc): tests/unit/save.c 'EXPECT_EQ(15764, 15744) failed'; agents/mcp/saves/*.sav misread (variables moved 18 bytes), tests/play/check_play.py fails (cable car 'Repel wore off'; walk_to stopped in Littleroot). docs/DESIGN.md:41: the next version starts as a new game, today's saved games need not load (the owner, Dec 31).
depends_on: BAL-055
paths: agents/mcp/convert_saves.py, agents/mcp/README.md, tests/play/check_convert_saves.py, tests/unit/save.c, app/README.md, app/include/constants/flags.h, agents/sim/check_sets.py, tests/README.md
assignee: senior-coder-10
reviewer: tools.reviewer-41
tests: uv run tests/play/check_convert_saves.py; make check -j4; uv run tests/play/check_play.py (on a scratch copy with the converted files); python3 tests/tools_check.py; python3 tests/docs_check.py; python3 tests/evidence_check.py
tokens: 0
---

## What
BAL-055 raises the trainer limit from 864 to 1000, as the owner approved (a save from before need not load: docs/DESIGN.md). The flags after the trainers' move up by 136 and everything stored after the flags moves with them, so the save is 20 bytes larger. Three things the tools hold are then wrong: the unit test that pins the save's size (tests/unit/save.c: 15744, now 15764); the five saved games the play tools and the simulator start from (agents/mcp/saves: cable-car, league, route101-bag, victory-road, wally), which the new game misreads; and the numbers in app/README.md's limits and two comments in flags.h. BRANDON_1 is missing from check_sets.py's default list.

## Expected outcome
One command turns a saved game of the old layout into the same game in the new layout, and proves it: every stored value is where the new game reads it. The unit suite passes with BAL-055. The five converted saved games exist as files outside the repository, ready to be put in place by TLS-341 on the owner's yes; this ticket changes no file under agents/mcp/saves.

## Proposed change
A script agents/mcp/convert_saves.py (standard library only; it starts no emulator and imports nothing of the simulator). It takes the two layouts from two built games (the old and the new .elf or .map: the offsets and sizes of the save's blocks and of the flags array, the first and last trainer flag), not from numbers written into it; reads both save slots of a .sav, moves the bits of the flags after the trainers' up by the difference, moves what follows the flags array, splits the blocks over the save's sectors again and writes every sector's checksum and size as the game does; refuses a file that is not of the old layout (size, checksums, signature) and never writes over its input. A mode --check OLD NEW compares two saved games value by value through the two layouts and prints what differs. Tests with a made-up small layout and with a copy of one real saved game. tests/unit/save.c gets the new size, with a comment naming BAL-055 and the owner's choice in DESIGN.md; app/README.md's limits and the two flags.h comments get the new numbers; check_sets.py's default gains BRANDON_1. agents/mcp/README.md says how the saved games are renewed after a change of the save's layout.

## Accepted when
On BAL-055's build: the five saved games converted into a scratch folder; --check says for each that nothing differs but the layout; with those five files in a scratch copy of the checkout tests/play/check_play.py passes whole (today, on the old files, it fails at the cable car and at Littleroot), and so do the harness check, the double-KO check, tests/play/smoke.py and one battle of tests/play/anim_sheet.py from route101-bag.sav. A file of the new layout, a cut-short file and a file with a wrong checksum are each refused with a message. The converter's tests and the whole unit suite (make check) pass; tools_check, docs_check and check_config stay clean; the evidence check reports nothing new (no file under agents/mcp/saves is changed by this ticket). The reply names what else reads route101-bag.sav's bytes (the simulator's hash) and what renewing it will mean for stored simulator results.

## Decided


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'agents/mcp/convert_saves.py, agents/mcp/README.md, tests/play/check_convert_saves.py, tests/unit/save.c, app/README.md, app/include/constants/flags.h, agents/sim/check_sets.py, tests/README.md' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'uv run tests/play/check_convert_saves.py; make check -j4; uv run tests/play/check_play.py (on a scratch copy with the converted files); python3 tests/tools_check.py; python3 tests/docs_check.py; python3 tests/evidence_check.py' (it was '-').
- 2027-01-02, the orchestrator: depends_on set to 'BAL-055' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, orchestrator: proposed to approved. A tool repair that follows from a change the owner approved (BAL-055: 'Raise the limit once, for the whole campaign', a save from before need not load). It changes no rule and loosens no check: the size test keeps pinning the save's size, at the size the approved change gives; no watched file changes here (that is TLS-341, which waits for the owner). The owner's blanket yes of Jan 2, 2027 for tool faults.
- 2027-01-02, the orchestrator: assignee set to 'senior-coder-10' (it was '-').
- 2027-01-02, orchestrator: Being built by senior-coder-10 on top of BAL-055's commit 56d9d6cc (branch tls-340-build) while BAL-055 is with its reviewer: the tool keeps the state at approved until BAL-055 is complete, and neither lands before the other. The orchestrator's choice, to use the hours the owner is away; if BAL-055's review changes the layout, this build is done again on the new commit.
- 2027-01-02, senior-coder-10: Built in a worktree (8ba531f5 on tls-340-build, over BAL-055's 56d9d6cc); nothing under agents/mcp/saves changed. The layouts: the .elf holds no struct debug information, so the script compiles the headers beside each build and reads every member's place; three tables in the .elf must agree (sector sizes, Badge flags, member offsets), and new headers beside the old .elf were refused. Only the flags array changed: vars moves 18 bytes, the 54 members after it 20; SaveBlock2, SaveBlock3 and the PC are identical. The five converted into the scratch folder tls340/converted (with SHA256SUMS); --check on each: 'nothing differs but the layout' (199,448 values, 2,400 flags a slot). On the new ROM with the OLD files check_play stops in Littleroot and the cable car check gives 'Repel's effect wore off!'; with the converted files in a copy: check_play rc 0, harness ok, double-KO 3 of 3, smoke 55 of 55, the Tackle sheet fine. Both ROMs after CONTINUE: Badges (5, 8, 0, 8, 2), variables, bag, money and PC equal; the rest of memory differs only in clock, random numbers, encryption key and script addresses. Refusals: 'already of the newer build's layout'; '100000 bytes ... cut short'; 'sector 4 (slot 1, part 12): wrong checksum'. make check rc 0: 5,884 passed, 0 failed, 18 assumptions failed as in earlier records; save.c passes. The new check ok, also with real files; without an older build it skips that part and says so. tools_check 275; docs check clean; check_config 0 faults; the evidence check: 11 newer dev records missing, no saves. The simulator's hash: sim.py's settings_of puts the save's sha1 into config; 46 stored settings files name today's; the ROM is hashed too, so BAL-055 alone already changes config; old and new fights are never pooled and what-if runs need a new baseline; no calibration check compares with the current file; the evidence check goes red when TLS-341 replaces the files until it allows them. Outside the paths: agents/config/test-routing.yaml and docs/WORKFLOWS.md do not route the new check. Limits: flag numbers stored inside variables are not moved (none in these five); mGBA refuses ROMs under /tmp, so the copy ran in the worktree's ignored agents/runs. Not run: the story check. Made again by: python3 agents/mcp/convert_saves.py OLD.elf app/pokeemerald.elf OUT agents/mcp/saves/*.sav.
- 2027-01-02, the orchestrator: reviewer set to 'tools.reviewer-41' (it was '-').
