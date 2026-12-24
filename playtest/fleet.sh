#!/bin/sh
# One machine of a fleet (each a cloud session on its own branch). TYPES="FIRE WATER": this machine's share.
#   sh playtest/fleet.sh check   story check and the short boss sim of its types -> playtest/results/fleet/ (about 25 minutes)
#   sh playtest/fleet.sh play    its games, four at once, until STOP_AT; backups are pushed every 15 minutes without the session
# The session that started the fleet collects both: git fetch, checkout of saved_runs and results/fleet, backup.py restore, --report.
cd "$(dirname "$0")/.." || exit 1
[ -n "$TYPES" ] || { echo 'TYPES="FIRE WATER" is missing'; exit 1; }
name=$(echo "$TYPES" | tr 'A-Z ' 'a-z-')
case "$1" in
check)
    mkdir -p playtest/results/fleet
    uv run playtest/story_check.py -j 3 $TYPES > "playtest/results/fleet/story-$name.txt" 2>&1
    uv run playtest/sim.py -j 4 -n 20 --offsets 0 --rerun 0 --weak 0 --types $TYPES --bosses ${BOSSES:-FLANNERY_1 NORMAN_1 TATE_AND_LIZA_1 JUAN_1 SIDNEY DRAKE BRENDAN_ROUTE_103_MUDKIP BRENDAN_ROUTE_110_MUDKIP} \
        --out "playtest/results/fleet/sim-$name.csv" --summary "playtest/results/fleet/summary-$name.csv" > "playtest/results/fleet/sim-$name.txt" 2>&1
    git checkout -q -- playtest/results/story  # the sheets of text boxes are too big for git
    tail -n 5 "playtest/results/fleet/story-$name.txt"; wc -l "playtest/results/fleet/sim-$name.csv" ;;
play)
    export MODEL="${MODEL:-sonnet}" EFFORT="${EFFORT:-medium}" TAG="${TAG:-sonnet}" LEVELS="${LEVELS:-average novice expert}" STARTERS="${STARTERS:-1 2}"
    export HOLD_FIVE="${HOLD_FIVE:-0.90}" HOLD_WEEK="${HOLD_WEEK:-0.98}" STOP_AT="${STOP_AT:-0}"
    mkdir -p playtest/results
    sh playtest/batch.sh
    sleep 5
    ROUNDS=100 setsid nohup sh playtest/keep.sh > playtest/results/keep.log 2>&1 < /dev/null &
    sleep 60; tail -n 8 playtest/results/batch.log ;;
*) echo "check or play"; exit 1 ;;
esac
