# Text team (tickets `TXT`)

**Goal.** Every line fits its box, reads well, and says what is true at that point of the story, for all 18 types.

**Read, cheapest first**
1. `tests/play/results/story/`: the story check writes one sheet of text boxes per type there (not in git: run it first). Name the sheets and what to look for (overflow, a word alone on a line, a wrong name or type): the orchestrator starts an `inspector` and hands you its list.
2. `docs/STORY.md`: what each scene should say, in play order.
3. The players' reports that quote a line.

**Where the words live.** The mentor: `app/dev_scripts/monotype_mentor_text.py`. Bosses, the rival, Wally, people's type
lines, the villains' scenes: `app/dev_scripts/monotype_boss_text.py`. A coder edits there and runs the script (on a ticket; a
lead changes nothing under `app/`); nobody edits the generated header or `scripts.inc`.

**Typos, overflow and wrong facts need no yes. A changed scene or a new line of story does.**

**After a change**: the story check, then `docs/STORY.md` and the hints in `agents/mcp/play/story.py` together.
