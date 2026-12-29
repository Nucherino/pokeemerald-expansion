#!/bin/sh
# One machine of a fleet (each a cloud session on its own branch). TYPES="FIRE WATER": this machine's share.
#   agents/players/fleet.sh check TYPES="FIRE WATER"   story check and the short boss sim of its types -> agents/results/fleet/ (about 25 minutes)
#                                                      ends with a failure when either of the two did
#   agents/players/fleet.sh play TYPES="FIRE" TAG=r5   its games, four at once, until STOP_AT; backups are pushed every 15 minutes without the session
# The settings are NAME=value words after the mode (or the environment, as before). A cloud session runs the play line
# as written above, alone: `.claude/settings.json` allows exactly that form, by the owner's rule of Dec 28.
# As words it takes these names only: TYPES TAG MODEL EFFORT LEVELS STARTERS J STOP_AT HOLD_FIVE HOLD_WEEK TRAVEL
# INTERVIEW BOSSES. Any other ends it with 2 before it starts anything: that line is run unasked, so it must not set
# PATH and the like.
#   TRAVEL=mixed: half the games walk past the trainers (explorers), half fly first on far trips (flyers); playthrough.py, travel()
# INTERVIEW=1: one interviewer a machine asks the running players about bosses, party and fun (interview.py).
# The session that started the fleet collects both: git fetch, checkout of saved_runs and results/fleet, backup.py restore, --report.
cd "$(dirname "$0")/../.." || exit 1
mode=$1; [ $# -gt 0 ] && shift
for word in "$@"; do
    case "$word" in
    TYPES=*|TAG=*|MODEL=*|EFFORT=*|LEVELS=*|STARTERS=*|J=*|STOP_AT=*|HOLD_FIVE=*|HOLD_WEEK=*|TRAVEL=*|INTERVIEW=*|BOSSES=*) ;;
    *=*) echo "unknown name in $word. It takes: TYPES TAG MODEL EFFORT LEVELS STARTERS J STOP_AT HOLD_FIVE HOLD_WEEK TRAVEL INTERVIEW BOSSES"; exit 2 ;;
    *) echo "not NAME=value: $word"; exit 1 ;;
    esac
done
for word in "$@"; do export "$word"; done
[ -n "$TYPES" ] || { echo 'TYPES="FIRE WATER" is missing'; exit 1; }
name=$(echo "$TYPES" | tr 'A-Z ' 'a-z-')
case "$mode" in
check)
    mkdir -p agents/results/fleet
    failed=0  # the simulator runs even when the story check failed
    uv run tests/play/story_check.py -j 3 $TYPES > "agents/results/fleet/story-$name.txt" 2>&1 || failed=1
    uv run agents/sim/sim.py -j 4 -n 20 --offsets 0 --rerun 0 --weak 0 --types $TYPES --bosses ${BOSSES:-FLANNERY_1 NORMAN_1 TATE_AND_LIZA_1 JUAN_1 SIDNEY DRAKE BRENDAN_ROUTE_103_MUDKIP BRENDAN_ROUTE_110_MUDKIP} \
        --out "agents/results/fleet/sim-$name.csv" --summary "agents/results/fleet/summary-$name.csv" > "agents/results/fleet/sim-$name.txt" 2>&1 || failed=1
    tail -n 5 "agents/results/fleet/story-$name.txt"; wc -l "agents/results/fleet/sim-$name.csv" || failed=1
    exit $failed ;;
play)
    export MODEL="${MODEL:-sonnet}" EFFORT="${EFFORT:-medium}" TAG="${TAG:-sonnet}" LEVELS="${LEVELS:-average novice expert}" STARTERS="${STARTERS:-1 2}"
    export HOLD_FIVE="${HOLD_FIVE:-0.90}" HOLD_WEEK="${HOLD_WEEK:-1}" STOP_AT="${STOP_AT:-0}"
    mkdir -p agents/results
    sh agents/players/batch.sh
    sleep 5
    if [ "${INTERVIEW:-0}" = 1 ] && ! pgrep -f "players/interview.py" > /dev/null; then  # asks the players questions (costs tokens)
        setsid nohup uv run agents/players/interview.py > agents/results/interview.log 2>&1 < /dev/null &
    fi
    pgrep -f "players/keep.sh" > /dev/null || ROUNDS=100 setsid nohup sh agents/players/keep.sh > agents/results/keep.log 2>&1 < /dev/null &  # one keeper for every line
    sleep 60; tail -n 8 agents/results/batch.log ;;
*) echo "check or play"; exit 1 ;;
esac
