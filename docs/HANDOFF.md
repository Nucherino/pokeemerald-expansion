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
1. Done and on `master`: the twelve tickets of the owner's list (`BUG-001`, `BUG-002`, `BUG-003`, `TXT-001`, `TXT-002`,
   `UI-002`, `UI-003`, `UI-005`, `UI-007`, `UI-008`, `TLS-001`, `ANI-001`) and, from the night's games, `BUG-004`,
   `BUG-005`, `TLS-006` to `TLS-014`. Checks on the build with the twelve (ROM `4df4091aa476`):
   unit tests 5,738 passed and 0 failed, smoke 54 of 54, tool checks ok, and the story check on a fresh cloud
   machine: 18 of 18 types clean, exit 0. `BUG-004` and `BUG-005` came after it: unit `test/monotype.c` 66 of 66 and
   smoke 55 of 55, no full check and no story check yet. A fresh checkout did not build until `025c3ec`.
2. Running since 02:42: `BAL-001`, 18 fresh average games (Haiku, high effort, tag `night1`) on five cloud sessions
   named "night1 m1" to "m5". Each pushes its saved games every 15 minutes to its branch `claude/night1-m1` … `m5`
   (`agents/saved_runs/*-night1`, with each run's `bugs.md`). Collect with `git fetch origin claude/night1-mN` and
   `git show`. At 05:42 twelve games had beaten the Champion and seventeen had eight Badges; machine m5 has ended
   (about 5M tokens a game). The machines took every tool fix while playing (only `agents/mcp/play` and
   `play_tools.py`). When they end: archive the sessions, copy the saved runs to `master`, set `BAL-001` done.
3. What the games reported: a first digest of 151 notes made thirteen tickets; the eleven bug and tool faults among
   them are fixed and on `master` (`BUG-004`, `BUG-005`, `TLS-007` to `TLS-014`). A second digest of the 145 later
   notes made thirteen more (`BUG-006`, `TLS-015` to `TLS-022`, and four for the owner). Screen, animation and
   sprite ideas are NOT merged: pictures for the owner. The final game build (`b406c8443c20`) passed on a fresh
   cloud machine: unit tests 5,739 passed and 0 failed, smoke 55 of 55, story check 18 of 18 types clean.
   The owner's page with every pick, picture and table: the private artifact "Monotype night round report".
4. Waiting for the owner's keep or drop, as pictures in the morning report: three layouts of the party screen
   (`UI-001`, `UI-006`); six reworked move animations (`ANI-002` to `ANI-007`); the party's type chips, the quest
   log's NEW tags and Norman's line (`UI-011`, `UI-012`, `TXT-003`: variants behind switches in a header
   `monotype_looks.h` that exists only on the work branch, all off); three sprite looks as samples (`SPR-001`). The animation and looks
   commits sit on the work branch `claude/intelligent-ride-by2f3m` above `master`, never on `master` without the yes
   (keep one by cherry-picking its commits, drop one by leaving it there).
5. In the morning: one report with the pictures, the new tickets, and the round's cost in `agents/results/rounds.md`.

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
- Known gap: battle animations are off in agent runs, so nobody sees those.
