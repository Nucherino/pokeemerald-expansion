# UI team (tickets `UI`)

**Goal.** Every screen is clear at a glance, in the hack's look: flat cards in the type's colour, nothing crowded,
nothing clipped, nothing overlapping.

**Read, cheapest first**
1. Sheets of every menu from a saved game: `uv run tests/play/screens.py OUT --run RUN`. Name the sheets and what to look for: the orchestrator starts an `inspector` and hands you its list.
2. The players' `ui` reports in `agents/results/agent_reports.md` (one upgrade suggested per stretch).
3. `uv run agents/players/album.py --new`: what the players saw that no earlier sheet showed.

**From a play round** ([the teams' guide](README.md), "The cycle"):
`python3 agents/orchestrator/team_digest.py ROUND --team ui`. Its lines: the answers on what a player saw and the
`ui` reports, each as game, file and line with its first words. Play cannot show a screen no `ui` report names (the
same command without `--team` lists those), and the pictures go to an inspector (items 1 and 3 above).

**Propose a ticket for** clipped or overlapping text, a value with no label, a screen that needs a second look to read,
a wish many players share (give the count in `seen`).

**Small faults need no yes** (a clipped letter, a stray tile, an overlap). **A new element or a new layout does**: bring
the owner three options as pictures, as for the TM shop. The script that drew them for old tickets
(`monotype_ui_options.py`) went on Dec 27 with DOC-002, so a new option needs a drawing of its own.

**A new picture** goes to the owner only after the style kit and a style reviewer: [art-style.md](art-style.md), which has no rules for screens yet.

**How screens are changed.** The redrawn art comes from scripts in `app/dev_scripts/monotype_*_gfx.py` that read the
original art from git: a coder changes the script and runs it (on a ticket), never the picture. A change is done when a new picture of the
screen has been looked at, with the longest text that can appear there.
