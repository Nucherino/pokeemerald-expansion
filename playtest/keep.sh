#!/bin/sh
# While batch.sh runs: every 15 minutes the backup and the reports are committed and pushed. Ends with the batch, or after
# ROUNDS rounds (7: under the two hours a cloud session's background command may last), with the table.
cd "$(dirname "$0")/.." || exit 1
n=0
while pgrep -f "playthrough.py .*[-]-tag" > /dev/null && [ $n -lt "${ROUNDS:-7}" ]; do
    sleep 900; n=$((n + 1))
    uv run playtest/playthrough.py --report > playtest/results/batch-table.txt 2>/dev/null
    git add playtest/saved_runs playtest/results/agent_reports.md playtest/results/gym_attempts.* playtest/results/playthrough_*.csv
    git diff --cached --quiet || git commit -q -m "Playtest: backup and reports of the running games

Co-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU8rgEi2W4YxeopK9igjwn"
    git push -q origin HEAD 2>&1 | tail -n 1
done
cat playtest/results/batch-table.txt; tail -n 5 playtest/results/batch.log
pgrep -f "playthrough.py .*[-]-tag" > /dev/null && echo "BATCH STILL RUNNING: start keep.sh again" || echo "BATCH NOT RUNNING"
