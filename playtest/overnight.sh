#!/bin/sh
# The long balance run, read at level (user, Dec 16): every boss (29) x 18 types, 60 sampled teams each in average
# hands, 1 level under to 1 over the ace: about 31,000 battles on 11 emulators at low priority (an agent playthrough
# runs beside them; together under 90% CPU), about 4 hours. Then the League's level shifts and the Gyms' levels move
# toward their targets: one move from this run, then playtest/tune_loop.sh (four sims of the Gyms and the League,
# about 75 minutes each, three more moves).
# Run from the repo root after a build:  sh playtest/overnight.sh   (it detaches; log in playtest/results/overnight.log)
# A stopped sim continues where it left off; delete playtest/results/sim.csv to start over (always after a rebuild
# that changes teams, moves or stats: old rows would be mixed with new ones).
cd "$(dirname "$0")/.." || exit 1
mkdir -p playtest/results
setsid nohup sh -c '
    PYTHONUNBUFFERED=1 nice -n 10 uv run playtest/sim.py -j 11 -n 60 --rerun 0 --weak 0 --offsets -1 0 1
    echo "=== full run $(date +%H:%M)"; python3 playtest/bands.py playtest/results/sim.csv
    python3 playtest/rival_shift.py playtest/results/sim.csv | tail -3
    python3 playtest/gym_level.py playtest/results/sim.csv
    make -j12 > /dev/null 2>&1 || { echo "BUILD FAILED"; exit 1; }
    git checkout -q src/data/pokemon/all_learnables.json
    sh playtest/tune_loop.sh 4 n
' > playtest/results/overnight.log 2>&1 &
echo "Started. Log: playtest/results/overnight.log"
