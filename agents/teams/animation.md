# Animation team (tickets `ANI`)

**Goal.** The player's moves feel strong: clear hits, weight on the big moves, nothing that drags.

**What exists.** Nothing yet. Players run with animations off and read text, so nobody has looked at them. The first
ticket (`ANI-001`) is the tool: one sheet per move with every fourth frame.

**A round, once the tool exists**
1. Pick about ten moves per type: the strongest moves the starters and the teams at each boss can have (`agents/results/gym_attempts.md` has the teams).
2. One sheet per move to an `inspector`: does the hit read, does the screen react, how many frames does it take?
3. File what would make it stronger with the smallest change: a screen shake, a flash in the type's colour, a faster start. Name the script (`app/data/battle_anim_scripts.s`) and the commands.

**Every change needs the owner's yes**: this is taste. Bring before and after sheets.

**Cost.** Pictures are the dearest thing an agent reads. One move per sheet, one sheet per inspector call, ten moves a
type, one type a round.
