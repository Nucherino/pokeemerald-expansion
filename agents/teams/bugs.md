# Bug team (tickets `BUG`)

**Goal.** Nothing breaks, blocks or misleads the player.

**Read, cheapest first**
1. `make check -j4` (the game's own tests), `uv run tests/play/smoke.py` (every type and starter through the first battle), `uv run tests/play/story_check.py -j 4` (every scene, 18 types, about 85 minutes on four cores).
2. `agents/results/agent_reports.md`: what the players filed (`uv run agents/players/playthrough.py --report` collects it). Each report keeps a save of its moment in the run's `states/`.
3. Players (tokens: ask the orchestrator). Each game starts at the beginning (`agents/teams/README.md`, rule 5).

**Before proposing a ticket**, reproduce it: load the report's save with `agents/players/lab.py`, or describe the
failing case so that a coder can write it as a test in `tests/unit/monotype.c` (a lead does not edit tests). Check `known_not_faults.md`. If the tool misbehaved and the game did not, it is a `TLS`
ticket for the tools team.

**A bug fix needs no yes from the owner.** A fix that changes what the game does on purpose (a rule, a reward) does.

**A fix is done when** a test or a story check step fails without it and passes with it.
