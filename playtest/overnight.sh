#!/bin/sh
# The overnight T2 run: the 8 gyms x 18 types, 300 sampled teams each, then the 10 best and 10 worst
# teams fight 10 more times (57,600 battles, about 6 to 7 hours on 12 emulators).
# Run from the repo root after a build:  sh playtest/overnight.sh
# Watch: tail playtest/results/overnight.log ; wc -l playtest/results/sim.csv
# A stopped run continues where it left off; delete playtest/results/sim.csv to start over (always
# after a rebuild that changes teams, moves or stats: old rows would be mixed with new ones).
mkdir -p playtest/results
PYTHONUNBUFFERED=1 nohup uv run playtest/sim.py -j 12 -n 300 --rerun 10 --fights 10 \
    --bosses ROXANNE_1 BRAWLY_1 WATTSON_1 FLANNERY_1 NORMAN_1 WINONA_1 TATE_AND_LIZA_1 JUAN_1 \
    > playtest/results/overnight.log 2>&1 &
echo "Started. Results: playtest/results/summary.csv when it ends."
