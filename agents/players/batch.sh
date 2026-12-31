#!/bin/sh
# Every type, full games (docs/HANDOFF.md). Starts or resumes; the runs live on without this shell.
# MODEL and STARTERS (0: one game a type; "0 1 2": three): a start must name both, there is no default for either.
# EFFORT, TAG, LEVELS: another player (high, high, average). HOLD_FIVE, HOLD_WEEK, STOP_AT: playthrough.py.
# GAME_KTOKENS=9000: no further session of a game that has used that many thousand weighted tokens (none named: no bound).
# END_BADGE=3 (1 to 8): the games end at that many Badges, the launcher's --until (none named: at the Hall of Fame).
# J=4: games at once (4 cores).  TYPES="DARK STEEL": only these. Stop it: kill the process id in agents/results/batch-TAG.pid, one file a tag (no TAG: batch-high.pid; kill -- -PID: its games too).
# agents/players/batch.sh DRAW=FILE (from the repository's root): temper and way of travel as this draw names them
# (agents/orchestrator/draw.py). The one word this line takes. A DRAW in the environment is not read: fleet.sh play runs
# this line without words, so what a machine has lying around neither draws an authorized job's games nor refuses them.
cd "$(dirname "$0")/../.." || exit 1
# Every setting becomes words of the launcher's command line below: none may bring an option of its own.
set -f
for word in ${TYPES:-ALL} ${LEVELS:-average} ${STARTERS-} ${J:-4} ${MODEL:-haiku} ${EFFORT:-high} ${TAG:-high} ${GAME_KTOKENS-}; do
    case "$word" in -*|*[!A-Za-z0-9._-]*) echo "not a plain word in a setting: $word"; exit 2 ;; esac
done
set +f
# Said here, not only in the log. Set and empty is refused too: an unset variable in a line would mean a game without a bound.
case "${GAME_KTOKENS-1}" in ''|0*|*[!0-9]*|??????*) bad=1 ;; *) [ "${GAME_KTOKENS-1}" -le 20000 ] && bad= || bad=1 ;; esac
[ -z "$bad" ] || { echo "not a number from 1 to 20000 in GAME_KTOKENS: $GAME_KTOKENS"; exit 2; }
# Set and empty is refused here too: an unset variable in a line would mean games to the Hall of Fame.
case "${END_BADGE-1}" in [1-8]) ;; *) echo "not a number of Badges from 1 to 8 in END_BADGE: $END_BADGE"; exit 2 ;; esac
draw=
for word in "$@"; do
    case "$word" in DRAW=?*) draw=${word#DRAW=} ;; *) echo "batch.sh takes one word, DRAW=FILE (the rest from the environment): $word"; exit 2 ;; esac
done
case "$draw" in -*) echo "not a file in DRAW: $draw"; exit 2 ;; esac
[ -z "$draw" ] || [ -f "$draw" ] || { echo "no such draw: $draw"; exit 2; }
missing=  # said here, not only in the log. "none" is the launcher's own mark for no model
case "${MODEL-}" in none) missing=MODEL ;; *[A-Za-z0-9]*) ;; *) missing=MODEL ;; esac
case "${STARTERS-}" in *[A-Za-z0-9]*) ;; *) missing="${missing:+$missing and }STARTERS" ;; esac
[ -z "$missing" ] || { echo "batch.sh: a start must name $missing: there is no default"; exit 2; }
[ -n "$draw" ] || [ -z "${DRAW-}" ] || echo "the DRAW of the environment is not read; a draw is a word of this line: agents/players/batch.sh DRAW=FILE"
# One launcher a tag: a machine may run several lines with different tags (fleet_machine.md, "A machine with several start lines").
pgrep -f "playthrough.py .*[-]-tag ${TAG:-high}\$" > /dev/null && { echo "already running with tag ${TAG:-high}"; exit 1; }
# The launcher reads the draw first, and starts nothing by it: a draw it refuses is said here, not only in the log.
[ -z "$draw" ] || uv run agents/players/playthrough.py ${TYPES:-ALL} --levels ${LEVELS:-average} --starters $STARTERS --draw "$draw" --check-draw || exit $?
# The word haiku in ${MODEL:-haiku} never reaches the launcher, MODEL is named by now: check_config.py reads the player seat's model there.
setsid nohup uv run agents/players/playthrough.py ${TYPES:-ALL} --levels ${LEVELS:-average} --starters $STARTERS -j "${J:-4}" ${draw:+--draw "$draw"} ${GAME_KTOKENS:+--game-ktokens "$GAME_KTOKENS"} ${END_BADGE:+--until "$END_BADGE"} \
    --model ${MODEL:-haiku} --effort ${EFFORT:-high} --tag ${TAG:-high} >> agents/results/batch.log 2>&1 < /dev/null &
echo $! > "agents/results/batch-${TAG:-high}.pid"
echo "started, log in agents/results/batch.log"
