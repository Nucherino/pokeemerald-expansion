#!/bin/sh
# Every type, full games, Haiku at high effort (docs/HANDOFF.md). Starts or resumes; the runs live on without this shell.
# MODEL, EFFORT, TAG, LEVELS: another player (haiku, high, high, average). HOLD_FIVE, HOLD_WEEK, STOP_AT: playthrough.py.
# J=4: games at once (4 cores).  TYPES="DARK STEEL": only these. STARTERS: which starters (0: one game a type, then it ends; the user, Dec 23). Stop it: kill the process id in agents/results/batch.pid (kill -- -PID: its games too).
cd "$(dirname "$0")/../.." || exit 1
# Every setting becomes words of the launcher's command line below: none may bring an option of its own.
set -f
for word in ${TYPES:-ALL} ${LEVELS:-average} ${STARTERS:-0} ${J:-4} ${MODEL:-haiku} ${EFFORT:-high} ${TAG:-high}; do
    case "$word" in -*|*[!A-Za-z0-9._-]*) echo "not a plain word in a setting: $word"; exit 2 ;; esac
done
set +f
# One launcher a tag: a machine may run several lines with different tags (fleet_machine.md, "A machine with several start lines").
pgrep -f "playthrough.py .*[-]-tag ${TAG:-high}\$" > /dev/null && { echo "already running with tag ${TAG:-high}"; exit 1; }
setsid nohup uv run agents/players/playthrough.py ${TYPES:-ALL} --levels ${LEVELS:-average} --starters ${STARTERS:-0} -j "${J:-4}" \
    --model ${MODEL:-haiku} --effort ${EFFORT:-high} --tag ${TAG:-high} >> agents/results/batch.log 2>&1 < /dev/null &
echo $! > agents/results/batch.pid
echo "started, log in agents/results/batch.log"
