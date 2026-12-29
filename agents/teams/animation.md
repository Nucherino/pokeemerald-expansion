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

**Cost.** Pictures are the dearest thing an agent reads. One move per sheet, one sheet per inspector call, ten moves a
type, one type a round.
