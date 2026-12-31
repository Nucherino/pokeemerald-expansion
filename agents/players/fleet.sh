#!/bin/sh
# One machine of a fleet (each a cloud session on its own branch). TYPES="FIRE WATER": this machine's share.
#   agents/players/fleet.sh check TYPES="FIRE WATER"   story check and the short boss sim of its types -> agents/results/fleet/ (about 25 minutes)
#                                                      ends with a failure when either of the two did
#   agents/players/fleet.sh play JOB=ID                the games of one authorized job, until its STOP_AT (0: to their end); a game that has used its GAME_KTOKENS gets no further session, so its last one can end over them; backups are pushed every 15 minutes without the session
#                                                      ends with batch.sh's failure, and with 4 when its launcher is not running after the wait
# play starts paid players. The project's settings (`.claude/settings.json`) let no command run without a question, but
# a session whose own mode does not ask can still run this line, so its own check of an authorized job stays the gate.
# It takes one word, JOB=ID, and none of its settings from the environment: they are the job's, as the branch dev has
# them in agents/orchestrator/authorized_jobs.json, and agents/orchestrator/job_auth.py says when a job may start (the
# owner's dated yes, this machine's branch, this commit, this ROM, every value checked) and what that check cannot
# hold. Without such a job it starts nothing.
# A job may name END_BADGE, 1 to 8: its games end at that many Badges (none named: at the Hall of Fame). STOP_AT is a
# moment, not a Badge. check plays no game and takes no END_BADGE.
# check takes its settings as NAME=value words after the mode (or the environment), these names only: TYPES TAG MODEL
# EFFORT LEVELS STARTERS J STOP_AT GAME_KTOKENS HOLD_FIVE HOLD_WEEK TRAVEL INTERVIEW BOSSES. Any other ends it with 2.
#   TRAVEL=mixed: half the games walk past the trainers (explorers), half fly first on far trips (flyers); playthrough.py, travel()
# INTERVIEW=1: one interviewer a machine asks the running players one question at a time, on eight topics in turn (interview.py).
# The session that started the fleet collects both: git fetch, checkout of saved_runs and results/fleet, backup.py restore, --report.
cd "$(dirname "$0")/../.." || exit 1
mode=$1; [ $# -gt 0 ] && shift
if [ "$mode" = play ]; then
    case "$#$1" in 1JOB=?*) ;; *) echo "no players: the play line is 'agents/players/fleet.sh play JOB=ID' and nothing else"; exit 2 ;; esac
    unset TYPES TAG MODEL EFFORT LEVELS STARTERS J STOP_AT END_BADGE GAME_KTOKENS HOLD_FIVE HOLD_WEEK TRAVEL INTERVIEW BOSSES EVERY JOB_ROM  # EVERY: interview.py's
    # -I: Python loads no module from this folder or the environment
    settings=$(python3 -I agents/orchestrator/job_auth.py play "${1#JOB=}") || { printf '%s\n' "${settings:-no players: job_auth.py failed}"; exit 3; }
    while IFS= read -r word; do export "$word"; done <<SETTINGS
$settings
SETTINGS
    set --
    # The ROM that job_auth.py has just compared with the job's: playthrough.py plays on no game that is on another.
    JOB_ROM=$(python3 -I -c 'import hashlib; print(hashlib.sha1(open("app/pokeemerald.gba", "rb").read()).hexdigest())') || { echo "no players: the built ROM cannot be read"; exit 3; }
    export JOB_ROM
fi
for word in "$@"; do
    case "$word" in
    TYPES=*|TAG=*|MODEL=*|EFFORT=*|LEVELS=*|STARTERS=*|J=*|STOP_AT=*|GAME_KTOKENS=*|HOLD_FIVE=*|HOLD_WEEK=*|TRAVEL=*|INTERVIEW=*|BOSSES=*) ;;
    *=*) echo "unknown name in $word. It takes: TYPES TAG MODEL EFFORT LEVELS STARTERS J STOP_AT GAME_KTOKENS HOLD_FIVE HOLD_WEEK TRAVEL INTERVIEW BOSSES"; exit 2 ;;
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
    # Every setting is the job's, tied to the owner's yes by its digest (job_auth.py). Every required setting is named;
    # END_BADGE alone may be left out, and the games then go to the Hall of Fame (the longest).
    mkdir -p agents/results
    sh agents/players/batch.sh || exit $?  # no batch: nothing is started beside it
    sleep 5
    if [ "${INTERVIEW:-0}" = 1 ] && ! pgrep -f "players/interview.py" > /dev/null; then  # asks the players questions (costs tokens)
        setsid nohup uv run agents/players/interview.py > agents/results/interview.log 2>&1 < /dev/null &
    fi
    pgrep -f "players/keep.sh" > /dev/null || ROUNDS=100 setsid nohup sh agents/players/keep.sh > agents/results/keep.log 2>&1 < /dev/null &  # one keeper for every line
    sleep 60; tail -n 8 agents/results/batch.log
    # No launcher by now: the job failed (run_job.py records an end with 0 as done, which is final). ps: a dead one may be left as Z.
    case "$(ps -o stat= -p "$(cat "agents/results/batch-${TAG:-high}.pid")")" in
    ''|Z*) echo "no games: the launcher of tag ${TAG:-high} is not running after the wait (agents/results/batch.log)"; exit 4 ;;
    esac ;;
*) echo "check or play"; exit 1 ;;
esac
