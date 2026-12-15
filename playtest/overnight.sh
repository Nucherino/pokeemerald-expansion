#!/bin/sh
# The long balance run: every boss (29) x 18 types, 100 sampled teams each, every team fought at the three
# skills (weak, average, strong), then the 4 best and 4 worst teams fight 6 more times: about 182,000 battles.
# 8 emulators at low priority: 1.7 battles/s measured, so about 30 hours. It runs detached (nohup).
# Run from the repo root after a build:  sh playtest/overnight.sh
# Watch: tail playtest/results/overnight.log ; wc -l playtest/results/sim.csv
# A stopped run continues where it left off; delete playtest/results/sim.csv to start over (always
# after a rebuild that changes teams, moves or stats: old rows would be mixed with new ones).
mkdir -p playtest/results
PYTHONUNBUFFERED=1 nohup nice -n 10 uv run playtest/sim.py -j 8 -n 100 --rerun 4 --fights 6 \
    > playtest/results/overnight.log 2>&1 &
echo "Started. Results: playtest/results/summary.csv when it ends."
