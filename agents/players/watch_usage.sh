#!/bin/sh
# Stops the agent runs' tmux session when the plan's 5-hour usage reaches 85%: sh agents/players/watch_usage.sh &
# (read from the newest session log; the launchers resume the runs when started again)
cd "$(dirname "$0")/../.." || exit 1
while tmux has-session -t agents 2>/dev/null; do
    use=$(grep -o '"five_hour":{"utilization":[0-9.]*' $(ls -t agents/runs/*.sessions/*.json 2>/dev/null | head -n 1) 2>/dev/null | tail -n 1 | grep -o '[0-9.]*$')
    if [ -n "$use" ] && [ "$(echo "$use >= 0.85" | bc)" = 1 ]; then
        tmux kill-session -t agents; echo "$(date +%H:%M) stopped the runs at $use of the 5-hour window" >> agents/results/agents-watch.log
    fi
    sleep 300
done
