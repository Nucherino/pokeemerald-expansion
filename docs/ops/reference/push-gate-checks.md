# The push gate's checks

This page is written by `agents/orchestrator/reference.py` from `agents/config/test-routing.yaml` and is not edited by hand: change the source, then run `python3 agents/orchestrator/reference.py`.

The live state: `python3 agents/orchestrator/pre_push.py --list`.

| Setting | Value |
| --- | --- |
| As of | 2026-12-31 |
| Tiers, in the order they run | `quick`, `build`, `play` |
| Run for every change | `docs`, `evidence`, `tickets` |
| Second parties | `owner`, `code-reviewer`, `qa-release` |
| `master` takes pushes | yes |

## Checks

| Check | Tier | Kind of job | Command | Needs the ROM | Parts |
| --- | --- | --- | --- | --- | --- |
| `docs` | quick | `script-check` | `python3 tests/docs_check.py` | no | - |
| `evidence` | quick | `script-check` | `python3 tests/evidence_check.py` | no | - |
| `tickets` | quick | `script-check` | `python3 agents/tickets/ticket.py check` | no | - |
| `config` | quick | `script-check` | `python3 agents/orchestrator/check_config.py` | no | - |
| `orchestrator-tests` | quick | `script-check` | `python3 -m unittest discover -s agents/orchestrator/tests` | no | - |
| `game-tables` | quick | `script-check` | `python3 -m unittest agents/orchestrator/tests/test_level_curve.py agents/orchestrator/tests/test_map_check.py agents/orchestrator/tests/test_map_sketch.py agents/orchestrator/tests/test_map_table.py` | no | - |
| `tools` | quick | `script-check` | `python3 tests/tools_check.py` | no | - |
| `sets` | quick | `script-check` | `python3 agents/sim/check_sets.py` | no | - |
| `sim-tests` | quick | `script-check` | `python3 -m unittest discover -s agents/sim/tests` | no | - |
| `calibration-tests` | quick | `script-check` | `python3 -m unittest discover -s agents/sim/calibration/tests` | no | - |
| `calibration-check` | quick | `script-check` | `python3 agents/sim/calibration/check.py` | no | - |
| `build` | build | `build` | `make -j4` | no | - |
| `unit-tests` | build | `unit-tests` | `make check -j4` | no | - |
| `palettes` | build | `script-check` | `python3 app/dev_scripts/monotype_rich_palettes.py --check` | yes | - |
| `smoke` | play | `smoke` | `uv run tests/play/smoke.py -j 4` | yes | - |
| `server` | play | `play-checks` | `uv run tests/play/check_server.py` | yes | - |
| `play-tools` | play | `play-checks` | `uv run tests/play/check_play.py` | yes | - |
| `harness` | play | `story-check` | `uv run tests/play/check_harness.py` | yes | - |
| `double-ko` | play | `story-check` | `uv run tests/play/check_double_ko.py` | yes | - |
| `story` | play | `story-check` | `uv run tests/play/story_check.py -j 4` | yes | BUG, DARK, DRAGON, ELECTRIC, FAIRY, FIGHTING, FIRE, FLYING, GHOST, GRASS, GROUND, ICE, NORMAL, POISON, PSYCHIC, ROCK, STEEL, WATER |

## Which paths ask for which check

A changed path that no rule names gets every check.

| Paths | Except | Checks | Why |
| --- | --- | --- | --- |
| `app/**`, `Makefile` | `app/**/*.md` | `unit-tests`, `smoke`, `story` | what the game is built from |
| `app/src/battle*`, `app/src/monotype/**`, `app/data/battle_*`, `app/include/battle*` | - | `double-ko` | the battle's turns, its menus and the knock-out animations |
| `app/src/data/**`, `app/src/monotype/data/**`, `app/include/constants/**`, `app/include/config/**` | - | `sets` | teams, moves, stats and levels |
| `app/src/data/trainers.party`, `app/src/data/pokemon/**`, `app/data/maps/**`, `app/data/layouts/**`, `app/data/tilesets/**`, `app/src/data/tilesets/*.h`, `app/src/graphics.c`, `app/src/metatile_behavior.c`, `app/include/constants/metatile_behaviors.h`, `app/include/constants/event_objects.h`, `app/include/constants/species.h`, `app/include/constants/monotype_quests.h`, `app/src/battle_script_commands.c`, `app/src/data/wild_encounters.json`, `app/src/data/region_map/region_map_sections.json`, `app/src/monotype/data/bosses.h`, `app/src/monotype/data/rivals.h` | - | `game-tables` | tests read the game's trainers, species and maps as they are |
| `agents/orchestrator/tests/test_level_curve.py`, `agents/orchestrator/tests/test_map_check.py`, `agents/orchestrator/tests/test_map_sketch.py`, `agents/orchestrator/tests/test_map_table.py`, `agents/orchestrator/level_curve.py`, `agents/orchestrator/map_check.py`, `agents/orchestrator/map_sketch.py`, `agents/orchestrator/map_table.py`, `agents/orchestrator/digest.py`, `agents/orchestrator/team_digest.py` | - | `game-tables` | the tests of game-tables and what they import |
| `app/graphics/**`, `app/dev_scripts/monotype_rich_palettes.py`, `app/src/data/graphics/**`, `app/src/data/pokemon_graphics/**` | - | `palettes` | the Pokémon's colours, pictures and palettes |
| `agents/mcp/**` | `agents/mcp/**/*.md` | `play-tools`, `server`, `tools`, `smoke`, `harness`, `double-ko`, `story` | the emulator server, its script inside the emulator and the players' tools |
| `agents/mcp/play/__init__.py`, `agents/mcp/play/common.py` | - | `sets` | check_sets.py imports them for the names it prints |
| `app/dev_scripts/monotype_boss_text.py` | - | `double-ko`, `harness` | story_check.py imports it, and these two checks import story_check.py |
| `agents/players/playthrough.py`, `agents/players/backup.py` | - | `server`, `play-tools` | check_server.py and check_play.py import them |
| `agents/players/bosses.py`, `agents/players/interview.py` | - | `play-tools` | check_play.py imports them |
| `agents/players/**`, `agents/teams/**`, `agents/sim/check_sets.py`, `tests/tools_check.py`, `tests/docs_check.py`, `tests/evidence_check.py`, `tests/play/screens.py`, `tests/play/lag_survey.py`, `tests/play/anim_sheet.py`, `tests/play/story_check.py` | - | `tools` | tools that have their tests in tests/tools_check.py |
| `agents/config/resources.yaml`, `agents/orchestrator/authorized_jobs.json`, `agents/orchestrator/aggregate.py`, `agents/orchestrator/conf.py`, `agents/orchestrator/draw.py`, `agents/orchestrator/job_auth.py`, `app/data/maps/Route101/scripts.inc`, `app/include/constants/pokemon.h`, `app/include/constants/species.h`, `app/src/monotype/trials.c` | - | `tools` | tests/tools_check.py loads, copies or reads them by path |
| `.claude/**/*.py`, `.githooks/**/*.py`, `.github/**/*.py`, `agents/config/**/*.py`, `agents/orchestrator/**/*.py`, `agents/tickets/**/*.py`, `agents/results/**/*.py`, `agents/saved_runs/**/*.py`, `agents/work/**/*.py`, `docs/**/*.py`, `showcase/**/*.py`, `tests/unit/**/*.py`, `tests/play/smoke.py`, `tests/play/check_server.py`, `tests/play/check_play.py`, `tests/play/check_harness.py`, `tests/play/check_double_ko.py` | - | `tools` | tests/tools_check.py reads every tracked Python file outside app/ for an import of agents/sim/sim.py; it is not asked for here for a Python file whose name does not end in .py (the check knows one by its first line) |
| `.claude/**`, `agents/config/**`, `agents/orchestrator/**`, `agents/tickets/**`, `agents/teams/README.md`, `.githooks/**` | `agents/tickets/BOARD.md`, `agents/tickets/CLOSED.md`, `agents/tickets/open/*.md`, `agents/tickets/archive/*.md` | `config`, `orchestrator-tests` | roles, seats, settings, tickets and the orchestrator's scripts |
| `agents/players/**`, `app/Makefile`, `agents/saved_runs/**`, `agents/results/rounds/**`, `agents/results/playthrough_runs.csv` | - | `config`, `orchestrator-tests` | the settings check or the orchestrator's tests read them |
| `docs/ops/reference/**`, `tests/docs_check.py`, `tests/evidence_check.py`, `tests/tools_check.py`, `agents/teams/worktree.sh`, `agents/results/audit-dec30/risks.md`, `app/src/monotype/trials.c`, `app/data/maps/Route101/scripts.inc` | - | `orchestrator-tests` | the orchestrator's tests read them |
| `agents/sim/**` | - | `sim-tests`, `sets`, `tools`, `calibration-tests`, `calibration-check` | the simulator and the scripts that read its results |
| `agents/results/calibration*/**`, `agents/results/sim_*` | - | `calibration-check` | the committed calibration reports and the fights they are made from |
| `tests/unit/**` | - | `unit-tests` | the tests inside the game |
| `tests/play/smoke.py` | - | `smoke` | the check itself |
| `tests/play/story_check.py` | - | `story`, `double-ko`, `harness` | the story check, which check_double_ko.py and check_harness.py import |
| `tests/play/check_play.py` | - | `play-tools` | the check itself |
| `tests/play/check_server.py` | - | `server` | the check itself |
| `tests/play/check_harness.py` | - | `harness` | the check itself |
| `tests/play/check_double_ko.py` | - | `double-ko` | the check itself |
| `docs/**`, `**/*.md`, `*.md`, `agents/results/**`, `agents/saved_runs/**`, `.gitignore`, `.gitattributes` | - | only those of every change | documents and stored results: the checks run for every change read them |
| `agents/work/**` | - | `config` | a running round's working papers |
| `.github/**` | - | `config`, `orchestrator-tests` | the orchestrator's tests hold the workflow against this table; it runs on GitHub's machines, so only a run there proves the rest |
| `showcase/**` | - | only those of every change | the showcase's page has no check of its own; it is looked at before it is updated |
| `Makefile`, `app/*.mk`, `app/dev_scripts/**`, `agents/mcp/**`, `agents/sim/**`, `agents/teams/**`, `agents/results/**/*.sh`, `agents/results/**/*.bash`, `agents/results/**/*.zsh`, `agents/results/**/*.py`, `agents/results/**/*.js`, `agents/results/**/*.mjs`, `agents/results/**/*.cjs`, `agents/results/**/*.ts`, `agents/results/**/*.mk`, `agents/results/**/Makefile`, `docs/**`, `showcase/**`, `tests/unit/**`, `tests/docs_check.py`, `tests/evidence_check.py`, `tests/tools_check.py`, `tests/play/anim_sheet.py`, `tests/play/check_double_ko.py`, `tests/play/check_harness.py`, `tests/play/check_play.py`, `tests/play/check_server.py`, `tests/play/lag_survey.py`, `tests/play/screens.py`, `tests/play/smoke.py`, `tests/play/story_check.py` | `**/*.md` | `config` | the settings check reads them |
| `**/.claude/**/*.md`, `app/**/.claude/**`, `agents/results/**/.claude/**` | - | `config` | the settings check reads every .claude/ folder in the tree |
| `**/.claudE/**/*.md`, `app/**/.claudE/**`, `agents/results/**/.claudE/**`, `**/.clauDe/**/*.md`, `app/**/.clauDe/**`, `agents/results/**/.clauDe/**`, `**/.clauDE/**/*.md`, `app/**/.clauDE/**`, `agents/results/**/.clauDE/**`, `**/.claUde/**/*.md`, `app/**/.claUde/**`, `agents/results/**/.claUde/**`, `**/.claUdE/**/*.md`, `app/**/.claUdE/**`, `agents/results/**/.claUdE/**`, `**/.claUDe/**/*.md`, `app/**/.claUDe/**`, `agents/results/**/.claUDe/**`, `**/.claUDE/**/*.md`, `app/**/.claUDE/**`, `agents/results/**/.claUDE/**`, `**/.clAude/**/*.md`, `app/**/.clAude/**`, `agents/results/**/.clAude/**`, `**/.clAudE/**/*.md`, `app/**/.clAudE/**`, `agents/results/**/.clAudE/**`, `**/.clAuDe/**/*.md`, `app/**/.clAuDe/**`, `agents/results/**/.clAuDe/**`, `**/.clAuDE/**/*.md`, `app/**/.clAuDE/**`, `agents/results/**/.clAuDE/**`, `**/.clAUde/**/*.md`, `app/**/.clAUde/**`, `agents/results/**/.clAUde/**`, `**/.clAUdE/**/*.md`, `app/**/.clAUdE/**`, `agents/results/**/.clAUdE/**`, `**/.clAUDe/**/*.md`, `app/**/.clAUDe/**`, `agents/results/**/.clAUDe/**`, `**/.clAUDE/**/*.md`, `app/**/.clAUDE/**`, `agents/results/**/.clAUDE/**`, `**/.cLaude/**/*.md`, `app/**/.cLaude/**`, `agents/results/**/.cLaude/**`, `**/.cLaudE/**/*.md`, `app/**/.cLaudE/**`, `agents/results/**/.cLaudE/**`, `**/.cLauDe/**/*.md`, `app/**/.cLauDe/**`, `agents/results/**/.cLauDe/**`, `**/.cLauDE/**/*.md`, `app/**/.cLauDE/**`, `agents/results/**/.cLauDE/**`, `**/.cLaUde/**/*.md`, `app/**/.cLaUde/**`, `agents/results/**/.cLaUde/**`, `**/.cLaUdE/**/*.md`, `app/**/.cLaUdE/**`, `agents/results/**/.cLaUdE/**`, `**/.cLaUDe/**/*.md`, `app/**/.cLaUDe/**`, `agents/results/**/.cLaUDe/**`, `**/.cLaUDE/**/*.md`, `app/**/.cLaUDE/**`, `agents/results/**/.cLaUDE/**`, `**/.cLAude/**/*.md`, `app/**/.cLAude/**`, `agents/results/**/.cLAude/**`, `**/.cLAudE/**/*.md`, `app/**/.cLAudE/**`, `agents/results/**/.cLAudE/**`, `**/.cLAuDe/**/*.md`, `app/**/.cLAuDe/**`, `agents/results/**/.cLAuDe/**`, `**/.cLAuDE/**/*.md`, `app/**/.cLAuDE/**`, `agents/results/**/.cLAuDE/**`, `**/.cLAUde/**/*.md`, `app/**/.cLAUde/**`, `agents/results/**/.cLAUde/**`, `**/.cLAUdE/**/*.md`, `app/**/.cLAUdE/**`, `agents/results/**/.cLAUdE/**`, `**/.cLAUDe/**/*.md`, `app/**/.cLAUDe/**`, `agents/results/**/.cLAUDe/**`, `**/.cLAUDE/**/*.md`, `app/**/.cLAUDE/**`, `agents/results/**/.cLAUDE/**`, `**/.Claude/**/*.md`, `app/**/.Claude/**`, `agents/results/**/.Claude/**`, `**/.ClaudE/**/*.md`, `app/**/.ClaudE/**`, `agents/results/**/.ClaudE/**`, `**/.ClauDe/**/*.md`, `app/**/.ClauDe/**`, `agents/results/**/.ClauDe/**`, `**/.ClauDE/**/*.md`, `app/**/.ClauDE/**`, `agents/results/**/.ClauDE/**`, `**/.ClaUde/**/*.md`, `app/**/.ClaUde/**`, `agents/results/**/.ClaUde/**`, `**/.ClaUdE/**/*.md`, `app/**/.ClaUdE/**`, `agents/results/**/.ClaUdE/**`, `**/.ClaUDe/**/*.md`, `app/**/.ClaUDe/**`, `agents/results/**/.ClaUDe/**`, `**/.ClaUDE/**/*.md`, `app/**/.ClaUDE/**`, `agents/results/**/.ClaUDE/**`, `**/.ClAude/**/*.md`, `app/**/.ClAude/**`, `agents/results/**/.ClAude/**`, `**/.ClAudE/**/*.md`, `app/**/.ClAudE/**`, `agents/results/**/.ClAudE/**`, `**/.ClAuDe/**/*.md`, `app/**/.ClAuDe/**`, `agents/results/**/.ClAuDe/**`, `**/.ClAuDE/**/*.md`, `app/**/.ClAuDE/**`, `agents/results/**/.ClAuDE/**`, `**/.ClAUde/**/*.md`, `app/**/.ClAUde/**`, `agents/results/**/.ClAUde/**`, `**/.ClAUdE/**/*.md`, `app/**/.ClAUdE/**`, `agents/results/**/.ClAUdE/**`, `**/.ClAUDe/**/*.md`, `app/**/.ClAUDe/**`, `agents/results/**/.ClAUDe/**`, `**/.ClAUDE/**/*.md`, `app/**/.ClAUDE/**`, `agents/results/**/.ClAUDE/**`, `**/.CLaude/**/*.md`, `app/**/.CLaude/**`, `agents/results/**/.CLaude/**`, `**/.CLaudE/**/*.md`, `app/**/.CLaudE/**`, `agents/results/**/.CLaudE/**`, `**/.CLauDe/**/*.md`, `app/**/.CLauDe/**`, `agents/results/**/.CLauDe/**`, `**/.CLauDE/**/*.md`, `app/**/.CLauDE/**`, `agents/results/**/.CLauDE/**`, `**/.CLaUde/**/*.md`, `app/**/.CLaUde/**`, `agents/results/**/.CLaUde/**`, `**/.CLaUdE/**/*.md`, `app/**/.CLaUdE/**`, `agents/results/**/.CLaUdE/**`, `**/.CLaUDe/**/*.md`, `app/**/.CLaUDe/**`, `agents/results/**/.CLaUDe/**`, `**/.CLaUDE/**/*.md`, `app/**/.CLaUDE/**`, `agents/results/**/.CLaUDE/**`, `**/.CLAude/**/*.md`, `app/**/.CLAude/**`, `agents/results/**/.CLAude/**`, `**/.CLAudE/**/*.md`, `app/**/.CLAudE/**`, `agents/results/**/.CLAudE/**`, `**/.CLAuDe/**/*.md`, `app/**/.CLAuDe/**`, `agents/results/**/.CLAuDe/**`, `**/.CLAuDE/**/*.md`, `app/**/.CLAuDE/**`, `agents/results/**/.CLAuDE/**`, `**/.CLAUde/**/*.md`, `app/**/.CLAUde/**`, `agents/results/**/.CLAUde/**`, `**/.CLAUdE/**/*.md`, `app/**/.CLAUdE/**`, `agents/results/**/.CLAUdE/**`, `**/.CLAUDe/**/*.md`, `app/**/.CLAUDe/**`, `agents/results/**/.CLAUDe/**`, `**/.CLAUDE/**/*.md`, `app/**/.CLAUDE/**`, `agents/results/**/.CLAUDE/**` | - | `config` | the settings check reads a .claude/ folder written in any case |
| `agents/results/**` | `agents/results/**/*.*` | `config` | a file without an ending may be a script, which the settings check reads |
| `*.md`, `app/*.md`, `app/dev_scripts/**/*.md`, `agents/**/*.md`, `docs/**/*.md`, `showcase/**/*.md`, `tests/**/*.md` | `agents/runs/**`, `agents/saved_runs/**`, `agents/results/**`, `agents/tickets/**` | `config` | the settings check reads them |
| `app/*.mk`, `.gitignore`, `agents/mcp/**/*.py`, `agents/mcp/**/*.sh`, `agents/sim/**/*.py`, `agents/sim/**/*.sh`, `agents/sim/calibration/matchups_measured.csv`, `agents/sim/calibration/targets.json`, `agents/results/**/*.py`, `agents/results/**/*.sh`, `agents/teams/**/*.py`, `agents/teams/**/*.sh`, `agents/work/**/*.py`, `agents/work/**/*.sh`, `tests/unit/**/*.py`, `tests/play/anim_sheet.py`, `tests/play/check_double_ko.py`, `tests/play/check_harness.py`, `tests/play/check_play.py`, `tests/play/check_server.py`, `tests/play/lag_survey.py`, `tests/play/screens.py`, `tests/play/smoke.py`, `tests/play/story_check.py`, `app/dev_scripts/monotype_boss_text.py`, `app/dev_scripts/monotype_rich_palettes.py` | - | `orchestrator-tests` | the orchestrator's tests read them |

## Guards

A push that changes a guarded file needs a second party's word.

| Guard | Paths | Why |
| --- | --- | --- |
| `gate` | `agents/orchestrator/pre_push.py`, `agents/orchestrator/conf.py`, `agents/orchestrator/locks.py`, `.githooks/**`, `agents/config/test-routing.yaml` | the gate, its hook and this table: they say what a push is asked |
| `gate-inputs` | GNUmakefile (no such file today), makefile (no such file today), `Makefile`, app/GNUmakefile (no such file today), app/makefile (no such file today), `app/Makefile`, `agents/config/resources.yaml`, `app/*.mk`, `app/libagbsyscall/**/GNUmakefile`, `app/libagbsyscall/**/makefile`, `app/libagbsyscall/**/Makefile`, `app/tools/**/GNUmakefile`, `app/tools/**/makefile`, `app/tools/**/Makefile`, `app/check_history.sh`, `app/tools/learnset_helpers/**/*.py`, `app/tools/mining_minigame/**/*.py`, `app/tools/misc/**/*.py`, `app/tools/wild_encounters/**/*.py` | what the gate and the build run from: the locks of each kind of job, the Makefiles behind build and unit-tests and the scripts they run; not the sources of the tools they compile, nor the data they read, such as the list of music (app/sound/songs/midi/midi.cfg), which changes with every new song |
| `approvals` | `agents/orchestrator/job_auth.py`, `agents/orchestrator/scheduler.py`, `agents/orchestrator/run_job.py`, `agents/config/resources.yaml`, `agents/orchestrator/authorized_jobs.json`, `.claude/settings.json`, `agents/players/fleet.sh`, `agents/players/batch.sh`, `agents/players/playthrough.py`, `agents/players/interview.py`, `agents/players/backup.py`, `agents/players/keep.sh`, `agents/mcp/mcp_server.py`, `agents/orchestrator/queue.json` | what decides whether a job that costs money may start: the owner's yes, what reads it, and what starts the job |
| `check-scripts` | `tests/docs_check.py`, `tests/evidence_check.py`, `tests/tools_check.py`, `agents/tickets/ticket.py`, `agents/orchestrator/check_config.py`, `agents/sim/check_sets.py`, `agents/sim/calibration/check.py`, `app/dev_scripts/monotype_rich_palettes.py`, `tests/play/smoke.py`, `tests/play/check_server.py`, `tests/play/check_play.py`, `tests/play/check_harness.py`, `tests/play/check_double_ko.py`, `tests/play/story_check.py` | the scripts the checks run: one can be made to pass what it should refuse |
| `test-folders` | `agents/orchestrator/tests/**`, `agents/sim/tests/**`, `agents/sim/calibration/tests/**` | the tests that three checks discover: a test taken out or weakened still leaves a pass |
| `unit-tests` | `tests/unit/**` | the tests inside the game, which the check unit-tests runs |
