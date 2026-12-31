# Text team (tickets `TXT`)

**Goal.** Every line fits its box, reads well, and says what is true at that point of the story, for all 18 types.

**Before you write a line or a scene** read [the voices page](text-voices.md): how each person talks today, what a box
holds, what a line costs in versions. A change to a voice changes that page in the same commit. Before a scene is
rewritten, [`base_lines.py`](base_lines.py) lists Emerald's own lines still around it (`docs/WORKFLOWS.md`, "Dialogue and
scenes").

**Read, cheapest first**
1. `tests/play/results/story/`: the story check writes one sheet of text boxes per type there (not in git: run it first). Name the sheets and what to look for (overflow, a word alone on a line, a wrong name or type): the orchestrator starts an `inspector` and hands you its list.
2. `docs/STORY.md`: what each scene should say, in play order.
3. The players' reports that quote a line.

**From a play round** ([the teams' guide](README.md), "The cycle"):
`python3 agents/orchestrator/team_digest.py ROUND --team text`. Its lines: the answers on the words and the reports
that name the text team or, naming no team, hold a text word (a typo, a text box, an overflow), each as game,
file and line with its first words. Play cannot show a line no game showed: the story check's sheets (item 1 above) hold its scenes. How a shown line sat
in its box is for an inspector: `uv run agents/players/album.py --kinds text`, on the machine that played.

**Where the words live.** The mentor: `app/dev_scripts/monotype_mentor_text.py`. Bosses, the rival, Wally, people's type
lines, the villains' scenes: `app/dev_scripts/monotype_boss_text.py`. A coder edits there and runs the script (on a ticket; a
lead changes nothing under `app/`); nobody edits the generated header or `scripts.inc`.

**Typos, overflow and wrong facts need no yes. A changed scene or a new line of story does.**

**After a change**: the story check, then `docs/STORY.md` and the hints in `agents/mcp/play/story.py` together.
