#!/bin/sh
# The overnight T2 run: the 8 gyms x 18 types, 240 sampled teams each, then the 6 best and 6 worst
# teams fight 10 more times (51,840 battles, about 7 hours).
# 8 emulators, at low priority: measured 62% CPU on this 16-core PC and 2.0 battles/s (12 emulators
# reach 100% for only 2.5/s). Raise -j only if the PC may run flat out.
# Run from the repo root after a build:  sh playtest/overnight.sh
# Watch: tail playtest/results/overnight.log ; wc -l playtest/results/sim.csv
# A stopped run continues where it left off; delete playtest/results/sim.csv to start over (always
# after a rebuild that changes teams, moves or stats: old rows would be mixed with new ones).
mkdir -p playtest/results
PYTHONUNBUFFERED=1 nohup nice -n 10 uv run playtest/sim.py -j 8 -n 240 --rerun 6 --fights 10 \
    --bosses ROXANNE_1 BRAWLY_1 WATTSON_1 FLANNERY_1 NORMAN_1 WINONA_1 TATE_AND_LIZA_1 JUAN_1 \
    > playtest/results/overnight.log 2>&1 &
echo "Started. Results: playtest/results/summary.csv when it ends."
