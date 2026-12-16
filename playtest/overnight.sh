#!/bin/sh
# The long balance run: every boss (29) x 18 types, 120 sampled teams each in average hands, a third of them also in
# weak hands: about 84,000 battles. No strong skill, carry teams or best/worst reruns (see sim.py: the first long run
# showed they add nothing). 10 emulators at low priority (an agent playthrough runs beside them; together under 90%
# CPU): about 2 battles/s, so about 12 hours. It runs detached (nohup).
# Run from the repo root after a build:  sh playtest/overnight.sh
# Watch: tail playtest/results/overnight.log ; wc -l playtest/results/sim.csv
# A stopped run continues where it left off; delete playtest/results/sim.csv to start over (always
# after a rebuild that changes teams, moves or stats: old rows would be mixed with new ones).
mkdir -p playtest/results
PYTHONUNBUFFERED=1 nohup nice -n 10 uv run playtest/sim.py -j 10 -n 120 --rerun 0 \
    > playtest/results/overnight.log 2>&1 &
echo "Started. Results: playtest/results/summary.csv when it ends."
