# Project: monotype rom hack on pokeemerald-expansion

- Read `IDEAS.md` at the start of each session: it holds the design plan and open questions.
- Build the ROM: `make -j$(nproc)`
- Run the test suite: `make check -j$(nproc)`. Run it after gameplay changes.
- Then the playtest smoke test (all types × starters through the first battle, ~20 s): `uv run playtest/smoke.py`. Report any FAIL or WARN lines.
- Balance simulator (T2): `uv run playtest/sim.py -j 12 --bosses ROXANNE_1 --types FIRE` (no arguments: every type and boss, about 5 hours). About 3 battles/s; run long batches in the background. The long gym run is `sh playtest/overnight.sh`. Delete `playtest/results/sim.csv` after a rebuild that changes teams, moves or stats. Rows go to `playtest/results/sim.csv`, the weak/average/strong table to `playtest/results/summary.csv`.
- Remotes: `origin` is the user's fork, `upstream` is rh-hideout/pokeemerald-expansion.
- The user often works from their phone, so keep replies short and easy to read on a small screen.
