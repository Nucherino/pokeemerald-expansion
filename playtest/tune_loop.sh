#!/bin/sh
# Unattended tuning of the rival's, Wally's and the League's level shifts: sim, shift, rebuild, repeat.
# sh playtest/tune_loop.sh ROUNDS FIRST_TAG   (run with setsid nohup so it outlives the terminal; log in results/tune_loop.log)
cd "$(dirname "$0")/.." || exit 1
R=playtest/results
SIM="nice -n 10 uv run playtest/sim.py -j 8 --rerun 0 --fights 0 --offsets -3 -2 -1"
RIVAL="BRENDAN_RUSTBORO_MUDKIP BRENDAN_ROUTE_110_MUDKIP WALLY_MAUVILLE BRENDAN_ROUTE_119_MUDKIP BRENDAN_LILYCOVE_MUDKIP WALLY_VR_1 BRENDAN_EVER_GRANDE"
i=0
while [ $i -lt "$1" ]; do
    tag="$2$i"
    $SIM -n 30 --bosses SIDNEY PHOEBE GLACIA DRAKE WALLACE --out $R/e4-$tag/sim.csv --summary $R/e4-$tag/summary.csv > /dev/null 2>&1
    $SIM -n 30 --bosses $RIVAL --out $R/rv-$tag/sim.csv --summary $R/rv-$tag/summary.csv > /dev/null 2>&1
    if [ $i -eq 0 ]; then  # the villains have no shifts: one sim for hand tuning
        $SIM -n 20 --bosses MAXIE_MT_CHIMNEY SHELLY_WEATHER_INSTITUTE MATT TABITHA_MAGMA_HIDEOUT SHELLY_SEAFLOOR_CAVERN ARCHIE --out $R/vl-$tag/sim.csv --summary $R/vl-$tag/summary.csv > /dev/null 2>&1
    fi
    echo "=== round $tag $(date +%H:%M)"; python3 playtest/bands.py $R/e4-$tag/sim.csv $R/rv-$tag/sim.csv
    i=$((i + 1))
    [ $i -lt "$1" ] || break  # the last round's results describe the ROM as built: no shift after it
    python3 playtest/rival_shift.py $R/e4-$tag/sim.csv $R/rv-$tag/sim.csv | tail -3
    make -j12 > /dev/null 2>&1 || { echo "BUILD FAILED"; exit 1; }
    git checkout -q src/data/pokemon/all_learnables.json
done
echo "=== DONE $(date +%H:%M)"
