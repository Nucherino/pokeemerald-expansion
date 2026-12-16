#!/bin/sh
# The long balance run: every boss (29) x 18 types, 120 sampled teams each (a third of them one strong Pokémon and a weak bench), every team fought at the three
# skills (weak, average, strong), then the 4 best and 4 worst teams fight 6 more times: about 213,000 battles.
# 5 emulators at low priority (an agent playthrough runs beside them; together under 90% CPU): 1.7 battles/s measured, so about 35 hours. It runs detached (nohup).
# Run from the repo root after a build:  sh playtest/overnight.sh
# Watch: tail playtest/results/overnight.log ; wc -l playtest/results/sim.csv
# A stopped run continues where it left off; delete playtest/results/sim.csv to start over (always
# after a rebuild that changes teams, moves or stats: old rows would be mixed with new ones).
mkdir -p playtest/results
PYTHONUNBUFFERED=1 nohup nice -n 10 uv run playtest/sim.py -j 5 -n 120 --rerun 4 --fights 6 \
    > playtest/results/overnight.log 2>&1 &
echo "Started. Results: playtest/results/summary.csv when it ends."
