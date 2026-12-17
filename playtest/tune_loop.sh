#!/bin/sh
# Unattended tuning of the League's level shifts, read at level: sim, shift, rebuild, repeat. (The rival and Wally
# are kept as they are since Dec 16: playtest/rival_shift.py skips them.)
# sh playtest/tune_loop.sh ROUNDS FIRST_TAG   (run with setsid nohup so it outlives the terminal; log in results/tune_loop.log)
# Each round sims the League with the shifts now built, then shifts and rebuilds; the last round only sims, so its
# results describe the ROM as built. An agent playthrough may run beside it: runs keep their own copy of the ROM.
cd "$(dirname "$0")/.." || exit 1
R=playtest/results
SIM="nice -n 10 uv run playtest/sim.py -j 11 -n 60 --rerun 0 --fights 0 --weak 0 --offsets -1 0 1"
i=0
while [ $i -lt "$1" ]; do
    tag="$2$i"
    $SIM --bosses SIDNEY PHOEBE GLACIA DRAKE WALLACE --out $R/e4-$tag/sim.csv --summary $R/e4-$tag/summary.csv > /dev/null 2>&1
    echo "=== round $tag $(date +%H:%M)"; python3 playtest/bands.py $R/e4-$tag/sim.csv
    i=$((i + 1))
    [ $i -lt "$1" ] || break  # the last round's results describe the ROM as built: no shift after it
    python3 playtest/rival_shift.py $R/e4-$tag/sim.csv | tail -3
    make -j12 > /dev/null 2>&1 || { echo "BUILD FAILED"; exit 1; }
    git checkout -q src/data/pokemon/all_learnables.json
done
echo "=== DONE $(date +%H:%M)"
