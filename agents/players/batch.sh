#!/bin/sh
# Every type, full games, Haiku at high effort (docs/HANDOFF.md). Starts or resumes; the runs live on without this shell.
# MODEL, EFFORT, TAG, LEVELS: another player (haiku, high, high, average). HOLD_FIVE, HOLD_WEEK, STOP_AT: playthrough.py.
# J=4: games at once (4 cores).  TYPES="DARK STEEL": only these. STARTERS: which starters (0: one game a type, then it ends; the user, Dec 23). Stop it: kill the process id in agents/results/batch-TAG.pid, one file a tag (no TAG: batch-high.pid; kill -- -PID: its games too).
# agents/players/batch.sh DRAW=FILE (from the repository's root): temper and way of travel as this draw names them
# (agents/orchestrator/draw.py). The one word this line takes. A DRAW in the environment is not read: fleet.sh play runs
# this line without words, so what a machine has lying around neither draws an authorized job's games nor refuses them.
cd "$(dirname "$0")/../.." || exit 1
# Every setting becomes words of the launcher's command line below: none may bring an option of its own.
set -f
for word in ${TYPES:-ALL} ${LEVELS:-average} ${STARTERS:-0} ${J:-4} ${MODEL:-haiku} ${EFFORT:-high} ${TAG:-high}; do
    case "$word" in -*|*[!A-Za-z0-9._-]*) echo "not a plain word in a setting: $word"; exit 2 ;; esac
done
set +f
draw=
for word in "$@"; do
    case "$word" in DRAW=?*) draw=${word#DRAW=} ;; *) echo "batch.sh takes one word, DRAW=FILE (the rest from the environment): $word"; exit 2 ;; esac
done
case "$draw" in -*) echo "not a file in DRAW: $draw"; exit 2 ;; esac
[ -z "$draw" ] || [ -f "$draw" ] || { echo "no such draw: $draw"; exit 2; }
[ -n "$draw" ] || [ -z "${DRAW-}" ] || echo "the DRAW of the environment is not read; a draw is a word of this line: agents/players/batch.sh DRAW=FILE"
# One launcher a tag: a machine may run several lines with different tags (fleet_machine.md, "A machine with several start lines").
pgrep -f "playthrough.py .*[-]-tag ${TAG:-high}\$" > /dev/null && { echo "already running with tag ${TAG:-high}"; exit 1; }
# The launcher reads the draw first, and starts nothing by it: a draw it refuses is said here, not only in the log.
[ -z "$draw" ] || uv run agents/players/playthrough.py ${TYPES:-ALL} --levels ${LEVELS:-average} --starters ${STARTERS:-0} --draw "$draw" --check-draw || exit $?
setsid nohup uv run agents/players/playthrough.py ${TYPES:-ALL} --levels ${LEVELS:-average} --starters ${STARTERS:-0} -j "${J:-4}" ${draw:+--draw "$draw"} \
    --model ${MODEL:-haiku} --effort ${EFFORT:-high} --tag ${TAG:-high} >> agents/results/batch.log 2>&1 < /dev/null &
echo $! > "agents/results/batch-${TAG:-high}.pid"
echo "started, log in agents/results/batch.log"
