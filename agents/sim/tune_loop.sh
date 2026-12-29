#!/bin/sh
# Unattended tuning of the League's level shifts and the Gyms' levels, read at level: sim, shift, rebuild, repeat.
# (The rival and Wally are kept as they are since Dec 16: agents/sim/rival_shift.py skips them.)
# OWNER_YES=1 sh agents/sim/tune_loop.sh ROUNDS FIRST_TAG   (run with setsid nohup so it outlives the terminal; log in results/tune_loop.log)
# Each round sims the Gyms and the League as built, then moves League shifts and Gym levels and rebuilds; the last round only sims, so its
# results describe the ROM as built. An agent playthrough may run beside it: runs keep their own copy of the ROM.
[ "$OWNER_YES" = 1 ] || { echo "tune_loop.sh: nothing was started. It changes bosses and rebuilds: OWNER_YES=1, after the owner's yes."; exit 2; }
cd "$(dirname "$0")/../.." || exit 1
R=agents/results
SIM="nice -n 10 uv run agents/sim/sim.py -j 11 -n 60 --rerun 0 --fights 0 --weak 0 --offsets -1 0 1"
BOSSES="ROXANNE_1 BRAWLY_1 WATTSON_1 FLANNERY_1 NORMAN_1 WINONA_1 TATE_AND_LIZA_1 JUAN_1 SIDNEY PHOEBE GLACIA DRAKE WALLACE"
i=0
while [ $i -lt "$1" ]; do
    tag="$2$i"
    $SIM --bosses $BOSSES --out $R/tune-$tag/sim.csv --summary $R/tune-$tag/summary.csv > /dev/null 2>&1
    echo "=== round $tag $(date +%H:%M)"; python3 agents/sim/bands.py $R/tune-$tag/sim.csv
    i=$((i + 1))
    [ $i -lt "$1" ] || break  # the last round's results describe the ROM as built: no shift after it
    python3 agents/sim/rival_shift.py --owner-yes $R/tune-$tag/sim.csv | tail -3
    python3 agents/sim/gym_level.py --owner-yes $R/tune-$tag/sim.csv
    make -j12 > /dev/null 2>&1 || { echo "BUILD FAILED"; exit 1; }
    git checkout -q app/src/data/pokemon/all_learnables.json
done
echo "=== DONE $(date +%H:%M)"
