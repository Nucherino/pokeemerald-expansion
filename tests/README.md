# tests/: how the game is checked

| Folder | What | Run it | Time on 4 cores |
|---|---|---|---|
| `unit/` | about 6,000 tests that run inside the game: battles, moves, abilities, items, saves. The hack's own are in `unit/monotype.c`, `unit/battle/monotype_practice.c` and `unit/battle/form_change/monotype_mega_anim.c`; the rest came with the expansion | `make check -j4` | the longest build step, then a few minutes |
| `play/` | checks that play the built ROM in the mGBA emulator | below | |
| `docs_check.py` | checks that every file a document names exists, and that its commands can run: each `--option` after `python3`, `uv run`, `sh` or `bash` and a script is in that script, and each `make` target in code is in a Makefile. With `--since BASE` it checks none of that: it lists, with the line, what a document names of the files and folders that the commits since BASE changed, removed or renamed (a top folder such as `tests/` named alone does not count), the pages that name a file before those that only name a folder, for a person to read again; it writes nothing and ends with 0 whatever it lists (2 when BASE is empty or git cannot compare with it) | `python3 tests/docs_check.py`; `python3 tests/docs_check.py --since origin/dev` | a second |
| `evidence_check.py` | checks against two commits (git only), the audit's and `origin/dev` as this machine last fetched it, that the stored games and results, the calibration method, the simulator's hashed files and the closed tickets' text are unchanged, both in the working tree and in the last commit: what `dev` already holds is as fixed as what the audit's commit holds. A link in place of a file or folder, a changed mode (not of a ticket) and changed line endings are found too. Its first line says which commits it used; in a clone without `origin/dev` it compares with the audit's commit alone. Not watched: files that neither commit holds (but the later records below) and everything else, so the rest of `app/` and the open tickets. A branch behind the fetched `origin/dev` is told that what `dev` gained is missing, until it takes `dev` in. Its `ALLOWED` table names what may differ from either commit (new rows in `rounds.md` and in the two tables of games; every run of `playthrough.py` writes those tables again from one machine's games alone, which the check reports; the documents of the audit of Dec 30 in `agents/results/audit-dec30/`, until that audit ends), and its `PINNED` table names later records kept as they are (the audit of Dec 29). Exit code 3 means "not run" (a shallow clone without the audit's commit, or an `origin/dev` that is there and cannot be read as a commit), which is not a pass | `python3 tests/evidence_check.py` | a second |
| `tools_check.py` | checks some of the tools without a build or an emulator: which end with a failure on a fault, that a failed start of the emulator leaves none running, that the players' scripts and `screens.py` stop when not told what to read, how the story check reads `--bosses`, `agents/teams/worktree.sh`'s look at the build, and the two checks above, `docs_check.py`'s commands and its `--since` list, and `evidence_check.py` | `python3 tests/tools_check.py` | a few seconds |

`app/test` is a link to `unit/`, because the build names its tests `test/...`.

## tests/play

| Script | What it plays | When to run it | Time |
|---|---|---|---|
| `smoke.py` | every type with every starter through the first battle (54 games), the summary's header with stray data past its windows, and the Pokédex's search results (which way A, B and START lead) | after any change to the game | 1 minute |
| `story_check.py -j 4` | every scene of the hack for all 18 types: the mentor, the quest log, the trials, the rival, lost fights, bosses, the road to the League, the credits (watched and skipped; the save file is whole), New Game+. Writes a sheet of text boxes per type to `play/results/story/` (not in git) | after any change to the game or to the code under `agents/mcp/` | about 85 minutes here; GitHub plays the 18 types at once |
| `check_harness.py` | the commands of the script that runs inside mGBA (`agents/mcp/harness.lua`), and that a snapshot taken in the middle of a save does not damage the save file | after changing the code under `agents/mcp/`, `story_check.py` or `app/dev_scripts/monotype_boss_text.py` | 1 minute |
| `check_double_ko.py` | a double battle after a knock-out with nobody left to send out: the next move and target chosen at once, while the foe's knock-out animation still plays (the battle froze there, BUG-017) | after a change to the battle's turns, the target cursor or the knock-out animations, the code under `agents/mcp/`, `story_check.py` or `app/dev_scripts/monotype_boss_text.py` | 20 seconds |
| `check_save.py GAME.sav …` | nothing: it reads save files and names the damaged sectors (plain `python3`, no ROM) | when a game says its save is corrupted | a second |
| `check_play.py`, `check_server.py` | the players' tools and the emulator server | after changing `agents/mcp/play_tools.py`, `play/` or `mcp_server.py` | 8 minutes, 1 minute |
| `screens.py OUT --run RUN` | takes a picture of every menu from a saved game; ends with 1 when it reports a picture it could not take | after a change to a screen; then look at the pictures | 1 minute |
| `anim_sheet.py MOVE…` | one move per sheet and GIF, with battle animations on; `--side foe`: the other side uses it; `--step N`: every Nth frame; `--list-shared` names the moves that play another's animation | after a change to a move's animation; then look at the sheet | about 6 seconds a move |
| `lag_survey.py` | measures slow frames on every outdoor map; ends with 1 when a map could not be measured (a slow map is a result, not a fault) | after a change to the map engine | |

All but `check_save.py` start with `uv run`, for example `uv run tests/play/smoke.py`. They need the built ROM (`make -j4`) and
mGBA (`bash agents/mcp/setup.sh`, once). **Never rebuild the ROM while one of them runs**: the emulators load it.

Which checks a change needs: [`docs/WORKFLOWS.md`](../docs/WORKFLOWS.md), "Which checks for which change". As a file a
script reads: `agents/config/test-routing.yaml`; `python3 agents/orchestrator/pre_push.py --list` names the checks for
the change at hand, and without `--list` it runs them and keeps a record of each in `agents/results/checks/<commit>/`.
The orchestrator's own scripts have their tests in `agents/orchestrator/tests/`
(`python3 -m unittest discover -s agents/orchestrator/tests`).
