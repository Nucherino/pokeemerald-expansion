#!/bin/sh
# Every type, full games, Haiku at high effort (HANDOFF.md). Starts or resumes; the runs live on without this shell.
# J=4: games at once (4 cores).  TYPES="DARK STEEL": only these. STARTERS: which starters (0: one game a type, then it ends; the user, Dec 23). Stop it: kill the process id in playtest/results/batch.pid (kill -- -PID: its games too).
cd "$(dirname "$0")/.." || exit 1
pgrep -f "[-]-tag high" > /dev/null && { echo "already running"; exit 1; }
setsid nohup uv run playtest/playthrough.py ${TYPES:-ALL} --levels average --starters ${STARTERS:-0} -j "${J:-4}" \
    --model haiku --effort high --tag high >> playtest/results/batch.log 2>&1 < /dev/null &
echo $! > playtest/results/batch.pid
echo "started, log in playtest/results/batch.log"
