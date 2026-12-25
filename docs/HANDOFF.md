# Handoff: the work in progress

For a session that starts on a new machine. Read this after `CLAUDE.md`. Keep it current: rewrite it when a step is
done, and commit it with the work. The repository is public: no names, addresses, ids or raw session logs in here.


**Dec 24, late.** The repository was reorganised for readers: `app/` the game, `tests/` the checks, `agents/` the AI
teams and their tools, `docs/` every document. `README.md` is for players; `docs/` is for readers curious about the
agent teams. `CLAUDE.md` holds the rules, `docs/WORKFLOWS.md` every command, `docs/ARCHITECTURE.md` how the parts fit.
The base is frozen at pokeemerald-expansion 1.18.1. **No game has been played on the current build.**

What the reorganisation did, so nobody looks for what is gone:
- The hack's C code is in `app/src/monotype/`, its tables in `app/src/monotype/data/`. The players' tools are
  `agents/mcp/play_tools.py` (registers them) and the modules in `agents/mcp/play/`.
- The base's FireRed and LeafGreen maps (419 folders) were removed. Saved games: only the last fleet's 53
  (`agents/saved_runs`, tag `sonnet3`). Dated notes were taken out of the documents and the code's comments.
- `python3 tests/docs_check.py` fails when a document names a file that does not exist. Run it after any move.
- Everything removed is in git: old diaries, fleet result files, runs' pictures and talk, the base's tutorials at
  commit `79a0751049`; the earlier fleets' saved games at `ebd52c087e`.

The checks on the reorganised code, all on the same build: unit tests 5,730 passed and 0 failed, smoke 54 of 54, story
check 18 of 18 types clean, document check 0 missing paths. The release build and its smoke test passed one commit
earlier (only one text box changed after). `master` has this layout.

**The night round (started Dec 25, 01:45 UTC, on the owner's word).** If this machine is lost, carry on from here:
1. Build the approved tickets, three coders at a time, each in `../wt/ID` on branch `t/ID`
   (`sh agents/teams/worktree.sh ID`): `BUG-001`, `BUG-002`, `TXT-001`, `TXT-002`, `UI-002`, `UI-003`, `UI-005`,
   `UI-007`, `UI-008`, `TLS-001`, then `ANI-001`. The board says which are done. Review each, merge into the work branch,
   run the batch's checks (unit tests, smoke, the tools' checks), push to `master`.
2. Then start `BAL-001`: 18 fresh average games, one per type, Haiku at high effort, on other cloud machines
   (`agents/players/fleet.sh play`, four games a machine, `TAG=night1 LEVELS=average STARTERS=0 MODEL=haiku
   EFFORT=high`). Run the full story check here while they play.
3. While they play: a bugs lead turns the players' reports into tickets. Bug and tool faults are fixed and merged
   without asking. Screen, animation and sprite ideas are NOT merged: each is built on the `night` branch with a before
   and an after picture for the owner to keep or drop in the morning.
4. `UI-001` and `UI-006` (the party's rows) are one redesign: three layouts as pictures for the owner, not merged.
5. Sprites: the owner wants the team's Pokémon to look cooler by small means (recolours, slight touch-ups), and
   animations reworked so that moves feel unique and strong. No look was picked: prepare samples of three (a type-coloured
   rim in battle; richer shading by palette; a second palette earned at a milestone) as pictures.
6. In the morning: one report with the pictures, the new tickets, and the round's cost in `agents/results/rounds.md`.

**Waiting for the owner:**
- The GitHub page's description, topics and Wiki switch (a session may not change repository settings: 403).
- The first release: `make_bps.py` needs a clean Emerald ROM, which no cloud machine has (`docs/WORKFLOWS.md`,
  "Release"). The README says that no patch is released yet: change that line with the release.
- The CI workflow (`.github/workflows/ci.yml`) has never been seen to run: look at the Actions tab after a push.

## How work is organised now

- Findings are tickets in `agents/tickets` (board: `agents/tickets/BOARD.md`), filed by teams (`agents/teams/README.md`):
  balance, bugs, ui, text, animation, sprites, docs, tools, release. Done and dropped tickets are in
  `agents/tickets/archive`.
- The orchestrator builds bug, visual, text, tool and document fixes without asking;
  balance, story, wild lists, new art and redesigns wait for the owner's yes. No fixed budget yet: teams are to be as
  cheap as they can, and each round's cost is recorded in `agents/results/rounds.md`. **The owner starts every round.**
- Code is written by `coder` (Sonnet, high effort), hard tickets by `senior-coder` (Opus, medium effort):
  `.claude/agents/`.
- First team to run, on the owner's word: **balance**, with `BAL-001` (18 fresh average games, one per type, on the
  current build; they use the plan's weekly limit). Watch Route 103, Winona, Juan and the League against
  `DESIGN.md`, "Win targets".

## Where things are

- `master` is the only lasting branch; every commit has the owner as author. No pull request unless the owner asks.
  Other branches on GitHub are the owner's to delete (a session may not: 403).
- No machine plays now. The cloud sessions that played are archived; the last fleet's games (saves and books, without
  pictures and talk) are in `agents/saved_runs`, the tables made from all games in `agents/results`.
- The cloud environment's setup script must name the new paths (`agents/mcp/cloud_setup.sh` is the copy to compare).
- How a fleet of machines is run: `agents/players/fleet.sh`, `batch.sh`, one branch a machine. Keep a machine awake
  by waiting on the process id.

## The goal (user, Dec 23)

Play every type with every starter through the whole game (18 x 3 = 54 runs). Report every bug, **visual ones too**, to
a file, and suggestions that would make the game more enjoyable. Agents as close to a human player as possible for the
fewest tokens. The user asked whether to rent more machines and whether Sonnet at medium effort is the right player.

## Traps

- A cloud container cuts tool calls off after 60 seconds (`MCP_TOOL_TIMEOUT`); `playthrough.py` raises it.
- Never rebuild the ROM while emulators run. Two emulators and one test at a time is what 4 cores carry well.
- `check_play.py` takes about 5 minutes, `check_server.py` 1. Run both after changing `play_tools.py`, `play/` or `mcp_server.py`.
- To try a tool: `agents/players/lab.py` (its first lines say how), on a copy of a run whose name ends in `-lab`.
- The two pilot runs began before runs got their own hour of the day: all their outdoor pictures are at night.

## Open with the owner

- `BAL-001`: start 18 fresh average games on the current build?
- `BAL-005`: leave Bloodmoon Ursaluna and Eternal Floette in the exchange list?
- Every other ticket marked **Owner** on the board.
- Known gap: battle animations are off in agent runs, so nobody sees those. Medicine inside the League sometimes fails
  for the agents' tool.
