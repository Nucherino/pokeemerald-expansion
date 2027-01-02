# Animation team (tickets `ANI`)

**Goal.** The player's moves feel strong: clear hits, weight on the big moves, nothing that drags.

**What exists.** `tests/play/anim_sheet.py`: one sheet and one GIF per move, from a real battle with animations on
([`docs/WORKFLOWS.md`](../../docs/WORKFLOWS.md), "The look"). Players run with animations off and read text, so they
report nothing about them. Start the list with `--list-shared`.

**From a play round**: nothing. Players see still pictures, so nothing they say speaks for or against an animation.

**A round**
1. Pick about ten moves per type: the strongest moves the starters and the teams at each boss can have (`agents/results/gym_attempts.md` has the teams).
2. `uv run tests/play/anim_sheet.py MOVE…`, one sheet per move. Name the sheets and ask: does the hit read, does the screen react, how many frames does it take? The orchestrator starts an `inspector` for each and hands you its list. (The frames before the one the sheet's title names, "animation from frame N", are text being written. `--step 1` or `2` for a shake.)
3. Propose what would make it stronger with the smallest change: a screen shake, a flash in the type's colour, a faster start. Name the script (`app/data/battle_anim_scripts.s`) and the commands.

**Every change needs the owner's yes**: this is taste.

**A new picture** goes to the owner only after the style kit and a style reviewer: [art-style.md](art-style.md), which has no rules for a move's animation yet.

**Before the pick**, each proposal gets a trial build (the owner, Dec 30, 2026). It is not yours to make: a lead never changes the game and starts no agent. For each proposal the orchestrator starts an agent of the animation artist's seat (`art.animation-artist`), which works in a git worktree made for that proposal alone (`sh agents/teams/worktree.sh NAME`, a new name each time), so that one proposal's sheet "after" never shows another proposal. A trial build is never merged and never pushed, so it reaches no lasting branch. In that worktree the proposal gets only the cheap checks, in this order:
1. The sheet of the move before the change, from the ROM built before it: `uv run tests/play/anim_sheet.py MOVE --before DIR`, `DIR` a new folder for this proposal (a "before" already there is compared with, not replaced). The run keeps the move's "before" in it ([`docs/WORKFLOWS.md`](../../docs/WORKFLOWS.md), "The look").
2. The change, then the build (`make -j4`, [`docs/WORKFLOWS.md`](../../docs/WORKFLOWS.md), "Build").
3. The animation's own unit tests, narrowed by hand. `T_SHOULD_RUN_MOVE_ANIM` (`app/include/config/test.h`, line 1146) decides which tests in `tests/unit/battle/move_animations/all_anims.c` are compiled. At `TRUE` they are the "Move Animations don't leak", "Z-Moves don't leak" and "Tera Blast doesn't leak" tests and "Move Animations occur before their stat change animations"; at `FALSE` (the commit's value) they are the "Move Animations work Gen1" to "Gen9" tests, "Z-Moves animations work", "Tera Blast animations work" and "Gimmick Form Change animations work". Only the `TRUE` tests of the "Move Animations" prefix read both range macros: with the switch at `FALSE`, that prefix runs the Gen tests, which are not narrowed to the move (only Gen1 reads the start macro). Set the switch to `TRUE`, set `ANIM_TEST_START_MOVE` (line 7) and `ANIM_TEST_END_MOVE` (line 8) to the move's `MOVE_…` constant, and run `make check -j4 TESTS="Move Animations"`, which runs the tests whose names start with those words. The comment at the head of `app/include/test/battle.h` shows the forms of `TESTS=`; [`docs/WORKFLOWS.md`](../../docs/WORKFLOWS.md), "Build", shows only the one with a file's name. Then restore the three lines: the switch to `FALSE`, line 7 to `ANIM_TEST_START_MOVE 1`, line 8 to `ANIM_TEST_END_MOVE   MOVES_COUNT-1`. End the step with `git diff --stat -- app/include/config/test.h tests/unit/battle/move_animations/all_anims.c`, which prints nothing when the proposal changes neither file.
4. The same command again after the change: it writes `MOVE.png` and, next to it, `MOVE-compare.png` ("before" over "after"). Look at that one, and at the two GIFs for the timing.

Rule 2 of [`CLAUDE.md`](../../CLAUDE.md) holds for a trial build as for any, and this brief adds the sheet: never build while a sheet, a simulation, a story check or a player runs. Step 3's switch is in a header that most of the game includes (`app/include/config/test.h`, which `app/include/constants/global.h` includes and `app/include/global.h` through it): turning it on and back recompiles widely and leaves the header newer than the ROM. The trial's worktree has a header and a build of its own, so the main checkout's build is not touched. Never turn the switch in the main checkout: `agents/teams/worktree.sh` would then refuse to make any new worktree until the ROM is built again (the script says how).

The owner sees the two sheets, before and after, of each proposal. Each proposal is filed as any team's is ([the teams' guide](README.md), "A round", steps 3 and 4): a ticket in the state `proposed` that needs the owner. The pick is the owner's dated yes on the picked proposal's ticket, which a coder then builds again from the artist's change, with a reviewer and QA as any ticket: a trial build is not the ticket's build, and the ticket is not built before the yes. The tickets of the proposals that were not picked are rejected, with that as the reason. The orchestrator removes the worktrees of the proposals that were not picked, and the picked one's once its ticket is built, each with its branch (`git branch -D t/NAME`: a trial's commits are never merged, so `-d` would refuse a branch that has any). The full checks run once, on the batch the owner approved ([`docs/WORKFLOWS.md`](../../docs/WORKFLOWS.md), "Which checks for which change").

**Cost.** Pictures are the dearest thing an agent reads. One move per sheet, one sheet per inspector call, ten moves a
type, one type a round.
