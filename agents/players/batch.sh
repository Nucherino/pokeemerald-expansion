#!/bin/sh
# Every type, full games, Haiku at high effort (docs/HANDOFF.md). Starts or resumes; the runs live on without this shell.
# MODEL, EFFORT, TAG, LEVELS: another player (haiku, high, high, average). HOLD_FIVE, HOLD_WEEK, STOP_AT: playthrough.py.
# J=4: games at once (4 cores).  TYPES="DARK STEEL": only these. STARTERS: which starters (0: one game a type, then it ends; the user, Dec 23). Stop it: kill the process id in agents/results/batch.pid (kill -- -PID: its games too).
cd "$(dirname "$0")/../.." || exit 1
# One launcher a tag: a machine may run several lines with different tags (fleet_machine.md, "A machine with several start lines").
pgrep -f "playthrough.py .*[-]-tag ${TAG:-high}\$" > /dev/null && { echo "already running with tag ${TAG:-high}"; exit 1; }
setsid nohup uv run agents/players/playthrough.py ${TYPES:-ALL} --levels ${LEVELS:-average} --starters ${STARTERS:-0} -j "${J:-4}" \
    --model ${MODEL:-haiku} --effort ${EFFORT:-high} --tag ${TAG:-high} >> agents/results/batch.log 2>&1 < /dev/null &
echo $! > agents/results/batch.pid
echo "started, log in agents/results/batch.log"
