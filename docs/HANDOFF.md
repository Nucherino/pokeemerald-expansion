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
   four game bugs (`BUG-004` to `BUG-007`) and sixteen tool faults (`TLS-006` to `TLS-017`, `TLS-019` to `TLS-022`).
   `TLS-018` (a switch in a double battle can loop) was the last to be merged.
2. The games (`BAL-001`): 18 fresh average games, one a type (Haiku, high effort, tag `night1`), on five cloud
   sessions named "night1 m1" to "m5", each on its branch `claude/night1-m1` … `m5`. Seventeen beat the Champion;
   Psychic was at Victory Road at 08:00. Their saves and books are in `agents/saved_runs` (they replaced the round
   before), the tables in `agents/results`: 98M tokens of the small model and about $10 for the 18. The players' talk
   and pictures are only on the machines' branches. Left to do when Psychic ends: fetch `claude/night1-m3`, copy its
   run again, rerun `uv run agents/players/playthrough.py --report`, set `BAL-001` done, archive the six sessions.
3. What the games reported: two digests (151 and 145 notes) made 27 tickets. Every bug and tool fault among them is
   fixed or being built; screen, animation and sprite ideas are NOT merged: pictures for the owner.
4. Checks. The build before the last two game fixes (ROM `b406c8443c20`) passed on a fresh cloud machine: unit tests
   5,739 passed and 0 failed, smoke 55 of 55, story check 18 of 18 types clean. The build with `BUG-006` and `BUG-007`
   (ROM `3efb5894080d`): the hack's unit tests 67 of 67, smoke 55 of 55, the story check's new rematch scene 18 of 18;
   the full unit run and full story check were asked of the cloud session named "night1 story check" and their result
   is not in yet. Tool checks (`tests/play/check_play.py`, twelve steps) pass on it. No release build this round.
5. Waiting for the owner's keep or drop, as pictures in the private artifact "Monotype night round report" (ten
   picks): three layouts of the party screen (`UI-001`, `UI-006`); six reworked move animations (`ANI-002` to
   `ANI-007`); the party's type chips, the quest log's NEW tags, Norman's line (`UI-011`, `UI-012`, `TXT-003`); the
   weather scientist's storm line, the Pokédex type counter, the town map (`TXT-004`, `UI-014`, `UI-013`); the credits
   (`UI-015`); three sprite looks as samples (`SPR-001`). The built variants sit behind switches, all off, in two
   headers (`monotype_looks.h`, `monotype_looks2.h`) that exist only on the work branch
   `claude/intelligent-ride-by2f3m`, above `master` with the animation commits: never on `master` without the yes
   (keep one by cherry-picking its commits, then give it its test and documents; drop one by leaving it there).
6. Also the owner's: the balance findings in the report (the League is won first try four levels above; Winona is
   the late wall; two guardians resist the player's own type) and the tickets marked `needs_owner`.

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
