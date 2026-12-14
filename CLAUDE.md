# Project: monotype rom hack on pokeemerald-expansion

- Read `IDEAS.md` at the start of each session: it holds the design plan and open questions.
- Build the ROM: `make -j$(nproc)`
- Run the test suite: `make check -j$(nproc)`. Run it after gameplay changes.
- Then the playtest smoke test (all types × starters through the first battle, ~20 s): `uv run playtest/smoke.py`. Report any FAIL or WARN lines.
- Balance simulator (T2): `uv run playtest/sim.py -j 12 --bosses ROXANNE_1 --types FIRE` (no arguments: every type and boss, about 5 hours). About 3 battles/s; run long batches in the background. The long gym run is `sh playtest/overnight.sh`. Delete `playtest/results/sim.csv` after a rebuild that changes teams, moves or stats. Rows go to `playtest/results/sim.csv`, the weak/average/strong table to `playtest/results/summary.csv`.
- Boss tuning: `python3 playtest/gym_round.py ROUND.py` applies a round of teams and swap pairs, `python3 playtest/check_sets.py` lists boss moves a Pokémon can't learn, `python3 playtest/bands.py CSV…` reads results against the balance bands, `uv run playtest/boss_teams.py FIRE` shows the teams the game really builds. `python3 playtest/rival_shift.py CSV…` rewrites the rival's and Wally's level shifts from a sim of the shifts now in the source (run it once per sim: a second run adds the same change again). Never rebuild the ROM while a sim is running: the emulators reload it. `sh playtest/tune_loop.sh 5 t` runs sim, shift and rebuild for the rival, Wally and the League unattended. Run long sims inside a detached tmux session, under 90% CPU (about 13 emulators). The PC has faulty RAM and can crash at any time: commit often, and after a restart check `git status` for files a crash truncated.
- Showcase page: source in `showcase/`; regenerate its data with `python3 playtest/showcase_data.py CSV… > showcase/data.js`, then publish both files to the artifact.
- Remotes: `origin` is the user's fork, `upstream` is rh-hideout/pokeemerald-expansion.
- The user often works from their phone, so keep replies short and easy to read on a small screen.
