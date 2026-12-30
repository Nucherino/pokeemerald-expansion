# Animation team (tickets `ANI`)

**Goal.** The player's moves feel strong: clear hits, weight on the big moves, nothing that drags.

**What exists.** `tests/play/anim_sheet.py`: one sheet and one GIF per move, from a real battle with animations on
([`docs/WORKFLOWS.md`](../../docs/WORKFLOWS.md), "The look"). Players run with animations off and read text, so they
report nothing about them. Start the list with `--list-shared`.

**A round**
1. Pick about ten moves per type: the strongest moves the starters and the teams at each boss can have (`agents/results/gym_attempts.md` has the teams).
2. `uv run tests/play/anim_sheet.py MOVE…`, one sheet per move. Name the sheets and ask: does the hit read, does the screen react, how many frames does it take? The orchestrator starts an `inspector` for each and hands you its list. (The frames before the one the sheet's title names, "animation from frame N", are text being written. `--step 1` or `2` for a shake.)
3. Propose what would make it stronger with the smallest change: a screen shake, a flash in the type's colour, a faster start. Name the script (`app/data/battle_anim_scripts.s`) and the commands.

**Every change needs the owner's yes**: this is taste. Bring before and after sheets.

**Before the pick**, a proposal gets only the cheap checks, in this order:
1. The sheet of the move before the change, from the ROM built before it: `uv run tests/play/anim_sheet.py MOVE --before DIR`, `DIR` a new folder for this proposal (a "before" already there is compared with, not replaced). The run keeps the move's "before" in it ([`docs/WORKFLOWS.md`](../../docs/WORKFLOWS.md), "The look").
2. The change, then the build (`make -j4`, [`docs/WORKFLOWS.md`](../../docs/WORKFLOWS.md), "Build").
3. The animation's own unit tests, narrowed by hand. `T_SHOULD_RUN_MOVE_ANIM` (`app/include/config/test.h`, line 1146) decides which tests in `tests/unit/battle/move_animations/all_anims.c` are compiled. At `TRUE` they are the "Move Animations don't leak", "Z-Moves don't leak" and "Tera Blast doesn't leak" tests and "Move Animations occur before their stat change animations"; at `FALSE` (the commit's value) they are the "Move Animations work Gen1" to "Gen9" tests, "Z-Moves animations work", "Tera Blast animations work" and "Gimmick Form Change animations work". Only the `TRUE` tests of the "Move Animations" prefix read both range macros: with the switch at `FALSE`, that prefix runs the Gen tests, which are not narrowed to the move (only Gen1 reads the start macro). Set the switch to `TRUE`, set `ANIM_TEST_START_MOVE` (line 7) and `ANIM_TEST_END_MOVE` (line 8) to the move's `MOVE_…` constant, and run `make check -j4 TESTS="Move Animations"` (the same section of [`docs/WORKFLOWS.md`](../../docs/WORKFLOWS.md), "Build", and [`tests/README.md`](../../tests/README.md)). Then restore the three lines: the switch to `FALSE`, line 7 to `ANIM_TEST_START_MOVE 1`, line 8 to `ANIM_TEST_END_MOVE   MOVES_COUNT-1`. End the step with `git diff --stat -- app/include/config/test.h tests/unit/battle/move_animations/all_anims.c`, which prints nothing when the proposal changes neither file.
4. The same command again after the change: it writes `MOVE.png` and, next to it, `MOVE-compare.png` ("before" over "after"). Look at that one, and at the two GIFs for the timing.

Never build while a sheet, a simulation, a story check or a player runs. A proposal the owner does not pick is dropped: its files go back to the commit they came from, `git status` is checked, and the ROM is built again before any later check. The full checks run once, on the batch the owner approved ([`docs/WORKFLOWS.md`](../../docs/WORKFLOWS.md), "Which checks for which change").

**Cost.** Pictures are the dearest thing an agent reads. One move per sheet, one sheet per inspector call, ten moves a
type, one type a round.
