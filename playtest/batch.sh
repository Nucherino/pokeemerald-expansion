#!/bin/sh
# Every type and starter, full games, Haiku at high effort (HANDOFF.md). Starts or resumes; the runs live on without this shell.
# J=4: games at once (4 cores). Stop it: kill the process id in playtest/results/batch.pid (kill -- -PID: its games too).
cd "$(dirname "$0")/.." || exit 1
pgrep -f "[p]laythrough.py ALL" > /dev/null && { echo "already running"; exit 1; }
setsid nohup uv run playtest/playthrough.py ALL --levels average --starters 0 1 2 -j "${J:-4}" \
    --model haiku --effort high --tag high >> playtest/results/batch.log 2>&1 < /dev/null &
echo $! > playtest/results/batch.pid
echo "started, log in playtest/results/batch.log"
