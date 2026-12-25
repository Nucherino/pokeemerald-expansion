# Handoff: the work in progress

For a session that starts on a new machine. Read this after `CLAUDE.md`. Keep it current: rewrite it when a step is
done, and commit it with the work. The repository is public: no names, addresses, ids or raw session logs in here.


**Dec 24, late.** The repository was reorganised for readers: `app/` the game, `tests/` the checks, `agents/` the AI
teams and their tools, `docs/` every document. `README.md` is for players; `docs/` is for readers curious about the
agent teams. `CLAUDE.md` holds the rules, `docs/WORKFLOWS.md` every command, `docs/ARCHITECTURE.md` how the parts fit.
The base is frozen at pokeemerald-expansion 1.18.1. The night round's 18 games were played on the build before the last four game fixes.

What the reorganisation did, so nobody looks for what is gone:
- The hack's C code is in `app/src/monotype/`, its tables in `app/src/monotype/data/`. The players' tools are
  `agents/mcp/play_tools.py` (registers them) and the modules in `agents/mcp/play/`.
- The base's FireRed and LeafGreen maps (419 folders) were removed. Saved games: only the last round's
  (`agents/saved_runs`). Dated notes were taken out of the documents and the code's comments.
- `python3 tests/docs_check.py` fails when a document names a file that does not exist. Run it after any move.
- Everything removed is in git: old diaries, fleet result files, runs' pictures and talk, the base's tutorials at
  commit `79a0751049`; the earlier fleets' saved games at `ebd52c087e`.

The checks on the reorganised code, all on the same build: unit tests 5,730 passed and 0 failed, smoke 54 of 54, story
check 18 of 18 types clean, document check 0 missing paths. The release build and its smoke test passed one commit
earlier (only one text box changed after). `master` has this layout.

**The night round (Dec 25, 01:45 to about 09:00 UTC, on the owner's word).** If this machine is lost, carry on from here:
1. Done and on `master`: the twelve tickets of the owner's list (`BUG-001`, `BUG-002`, `BUG-003`, `TXT-001`, `TXT-002`,
   `UI-002`, `UI-003`, `UI-005`, `UI-007`, `UI-008`, `TLS-001`, `ANI-001`) and, from what the night's games reported,
   four game bugs (`BUG-004` to `BUG-007`) and seventeen tool faults (`TLS-006` to `TLS-022`).
2. The games (`BAL-001`, done): 18 fresh average games, one a type (Haiku, high effort, tag `night1`), on five cloud
   sessions named "night1 m1" to "m5", archived like the story-check session. All 18 beat the Champion with eight Badges, in 248 hours of
   play and 652 sessions: 99M tokens of the small model, about $10. Their saves and books are in
   `agents/saved_runs` (they replaced the round before), the tables in `agents/results`. The players' talk and
   pictures are only on the machines' branches `claude/night1-m1` … `m5`, which are the owner's to delete.
3. What the games reported: two digests (151 and 145 notes) made 27 tickets. Every bug and tool fault among them is
   fixed; screen, animation and sprite ideas are NOT merged: pictures for the owner.
4. Checks, all passed. The final game build (commit `83ce022d7d`, ROM `3efb5894080d`, with `BUG-006` and `BUG-007`)
   on a fresh cloud machine: unit tests 5,740 passed and 0 failed (18 known failing), smoke 55 of 55, story check
   with every scene 18 of 18 types clean. Later commits changed only tools, tests, tickets and documents. Tool
   checks (`tests/play/check_play.py`, thirteen steps) pass on it. No release build this round.
5. The owner's picks from the report (Dec 25, afternoon), all built, checked and on `master`: the party screen in
   two columns of three cards (`UI-001`, `UI-006`, `UI-011`); all six reworked animations (`ANI-002` to `ANI-007`);
   Norman's and the weather scientist's lines (`TXT-003`, `TXT-004`); the Pokédex "caught" counter, grey unvisited
   places on the maps, the quest header (`UI-014`, `UI-013`, `UI-012`); START skips the credits (`UI-015`); a thin
   rim in the team type's colour on your own Pokémon in battle (`SPR-001`). Checked per change: the hack's unit
   tests, smoke 55 of 55, the tool checks, the story check's new steps. The work branch
   `claude/intelligent-ride-by2f3m` now holds the same files as `master`; the looks' switch headers are gone.
6. Also on `master` from the picks: richer colours for every Pokémon by one rule (`SPR-002`, made at build time by
   `app/dev_scripts/monotype_rich_palettes.py`). The full unit run on that build: 5,744 passed, 0 failed (18 known
   failing). The showcase was updated with the new looks (screenshots, sprites in the richer colours, caption).
   Still open from the picks: a harder Juan and League (`BAL-008`: levels and teams, to the design's targets, each
   League fight won about 86 in 100). The balance lead simulates proposals in the work folder `wt/BAL-008`; its
   proposal goes to the owner before anything is built into `master`. After it: one full unit run, smoke and the
   story check with every scene on the final build, and this round's row in `agents/results/rounds.md`
   (subagents so far about 1.9M tokens without the lead).
7. Also the owner's: Winona as the late wall, two guardians that resist the player's own type, `ANI-008` (Bulldoze
   looks as big as Earthquake) and the tickets marked `needs_owner`.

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

- `BAL-005`: leave Bloodmoon Ursaluna and Eternal Floette in the exchange list?
- Every other ticket marked **Owner** on the board.
- Known gap: battle animations are off in agent runs, so nobody sees those.
