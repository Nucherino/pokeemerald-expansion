#!/bin/sh
# The long balance run, read at level (user, Dec 16): every boss (29) x 18 types, 60 sampled teams each in average
# hands, 1 level under to 1 over the ace: about 31,000 battles on 11 emulators at low priority (an agent playthrough
# runs beside them; together under 90% CPU), about 4 hours. Then the League's level shifts and the Gyms' levels move
# toward their targets: one move from this run, then agents/sim/tune_loop.sh (four sims of the Gyms and the League,
# about 75 minutes each, three more moves).
# Run from the repo root after a build:  OWNER_YES=1 sh agents/sim/overnight.sh   (it detaches; log in agents/results/overnight.log)
# A stopped sim continues where it left off; delete agents/results/sim.csv to start over (always after a rebuild
# that changes teams, moves or stats: old rows would be mixed with new ones).
[ "$OWNER_YES" = 1 ] || { echo "overnight.sh: nothing was started. It changes bosses and rebuilds: OWNER_YES=1, after the owner's yes."; exit 2; }
cd "$(dirname "$0")/../.." || exit 1
mkdir -p agents/results
setsid nohup sh -c '
    PYTHONUNBUFFERED=1 nice -n 10 uv run agents/sim/sim.py -j 11 -n 60 --rerun 0 --weak 0 --offsets -1 0 1
    echo "=== full run $(date +%H:%M)"; python3 agents/sim/bands.py agents/results/sim.csv
    python3 agents/sim/rival_shift.py --owner-yes agents/results/sim.csv | tail -3
    python3 agents/sim/gym_level.py --owner-yes agents/results/sim.csv
    make -j12 > /dev/null 2>&1 || { echo "BUILD FAILED"; exit 1; }
    git checkout -q app/src/data/pokemon/all_learnables.json
    sh agents/sim/tune_loop.sh 4 n
' > agents/results/overnight.log 2>&1 &
echo "Started. Log: agents/results/overnight.log"
