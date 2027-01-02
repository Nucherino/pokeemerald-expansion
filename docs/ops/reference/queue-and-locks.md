# The queue and the locks

This page is written by `agents/orchestrator/reference.py` from `agents/config/resources.yaml` and is not edited by hand: change the source, then run `python3 agents/orchestrator/reference.py`.

The live state: `python3 agents/orchestrator/scheduler.py status` and `python3 agents/orchestrator/locks.py status`.

As of 2027-01-01.

## Kinds of job

| Kind | Priority | Emulators | Cores | Groups | Time limit, minutes | Retries | Needs a model | Left running | Commit | Reads | May run |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `unit-tests` | `blocking-test` | 4 | 4 | `unit-tests` | 30 | 1 | no | - | `any` | - | `make check` |
| `story-check` | `blocking-test` | 4 | 4 | `story` | 150 | 1 | no | - | `any` | - | `uv run tests/play/story_check.py`; `uv run tests/play/check_harness.py`; `uv run tests/play/check_double_ko.py` |
| `play-checks` | `blocking-test` | 2 | 2 | `play-checks` | 20 | 1 | no | - | `any` | - | `uv run tests/play/check_play.py`; `uv run tests/play/check_server.py` |
| `smoke` | `ticket-test` | 4 | 4 | `smoke` | 10 | 1 | no | - | `any` | - | `uv run tests/play/smoke.py` |
| `fleet-check` | `blocking-test` | 4 | 4 | `story`, `sim` | 60 | 1 | no | - | `on dev` | - | `agents/players/fleet.sh check` |
| `targeted-play` | `targeted-play` | 4 | 4 | `players` | 120 | 0 | yes | `agents/players/batch.sh`, `agents/players/playthrough.py`, `agents/players/interview.py`, `agents/players/keep.sh` | `on dev` | - | `agents/players/fleet.sh play` |
| `sim-share` | `balance-experiment` | 4 | 4 | `sim` | 120 | 0 | no | - | `on dev` | - | `uv run agents/sim/sim.py` |
| `fleet-share` | `full-fleet` | 4 | 4 | `players` | 300 | 0 | yes | `agents/players/batch.sh`, `agents/players/playthrough.py`, `agents/players/interview.py`, `agents/players/keep.sh` | `on dev` | - | `agents/players/fleet.sh play` |
| `picture-sheets` | `picture-inspection` | 1 | 1 | `pictures` | 30 | 1 | no | - | `on dev` | - | `uv run tests/play/screens.py`; `uv run tests/play/anim_sheet.py` |
| `research` | `research` | 0 | 1 | - | 60 | 0 | yes | - | `on dev` | - | - |
| `build` | `blocking-test` | 0 | 4 | `story`, `sim`, `smoke`, `play-checks`, `players`, `pictures`, `unit-tests` | 30 | 1 | no | - | `any` | - | `make -j4` |
| `script-check` | `blocking-test` | 0 | 1 | - | 20 | 1 | no | - | `any` | `everything` | `python3 tests/tools_check.py`; `python3 tests/docs_check.py`; `python3 tests/evidence_check.py`; `python3 agents/orchestrator/check_config.py`; `python3 agents/tickets/ticket.py check`; `python3 agents/sim/check_sets.py`; `python3 agents/sim/calibration/check.py`; `python3 app/dev_scripts/monotype_rich_palettes.py --check`; `python3 -m unittest discover -s agents/orchestrator/tests`; `python3 -m unittest discover -s agents/sim/calibration/tests`; `python3 -m unittest discover -s agents/sim/tests`; `python3 -m unittest agents/orchestrator/tests/test_level_curve.py agents/orchestrator/tests/test_map_check.py agents/orchestrator/tests/test_map_sketch.py agents/orchestrator/tests/test_map_table.py` |
| `gate-part` | `blocking-test` | 0 | 4 | - | 150 | 0 | no | - | `any` | - | `python3 agents/orchestrator/pre_push.py --base` |
| `ticket-build` | `ticket-test` | 0 | 4 | - | 240 | 0 | yes | - | `any` | - | - |
| `idle-sim` | `idle-simulator` | 4 | 4 | `sim` | 120 | 0 | no | - | `on dev` | - | `uv run agents/sim/sim.py` |

Commit: `any` lets a pool machine run the kind on a commit that `dev` does not hold yet, and `on dev` runs it only on a commit that `dev` holds (a kind without the setting is read as `on dev`).

Reads: `everything` compares every tracked file with the job's commit, not only the SOURCES of `agents/orchestrator/run_job.py` (`whole_checkout` there says what is left out), and no other word runs.

## Groups

One checkout holds a group for one job at a time.

| Group | What it holds |
| --- | --- |
| `story` | the story check, check_harness.py, check_double_ko.py, the lag survey: the run folders story-TYPE |
| `sim` | the simulator: the run folders sim-N |
| `smoke` | the smoke test: the run folders smoke-TYPE-N |
| `play-checks` | check_play.py and check_server.py: the run folders check-play, check-a, check-b |
| `players` | games played by players: the run folders TYPE-TEMPER-STARTER-TAG |
| `pictures` | the screen, animation and boss-team sheets: the run folders screens, anim-SIDE, boss-teams |
| `unit-tests` | make check: the test build in app/, which no other build may run beside |

## Order of priorities

| Place | Priority |
| --- | --- |
| 1 | `blocking-test` |
| 2 | `ticket-test` |
| 3 | `targeted-play` |
| 4 | `balance-experiment` |
| 5 | `full-fleet` |
| 6 | `picture-inspection` |
| 7 | `research` |
| 8 | `idle-simulator` |

## This machine

| Setting of `machine` | Value |
| --- | --- |
| `cores` | 4 |
| `emulators` | 4 |

## Waiting for a lock

| Setting of `locks` | Value |
| --- | --- |
| `wait_minutes` | 10 |
| `poll_seconds` | 5 |

## The pool

| Setting of `pool` | Value |
| --- | --- |
| `slots` | 18 |
| `orchestrator_counts` | unknown |
| `test_slots` | 2 |
| `idle_simulator_slots` | 2 |
| `idle_simulator_allowed` | no |
| `players_run_measured` | no |

## Spending

| Spending approval | Value |
| --- | --- |
| Approved | yes |
| Since | 2026-12-30 |
| Kinds of job covered whatever their round (`covers`) | `script-check`, `build`, `unit-tests`, `smoke`, `play-checks`, `story-check`, `gate-part` |
| Pool slots at once | 10 |
| Until | no end day |
| Marks, in weighted tokens | 150,000,000; 300,000,000; 450,000,000 |

| Builders' machines (`builders`) | Value |
| --- | --- |
| Kinds of job | `ticket-build` |
| Pool slots at once, the checks' counted in them | 10 |
| Until | no end day |
| The owner's yes of | 2027-01-01 |

A job of any other kind is covered only by the entry that names its round and its kind.

| Paid round (`rounds`) | Kinds of job | Pool slots at once | Until | The owner's yes of |
| --- | --- | --- | --- | --- |
| `play20` | `targeted-play`, `fleet-share` | 3 | 2027-01-03T12:00:00Z | 2027-01-02 |
