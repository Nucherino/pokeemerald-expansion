#!/bin/sh
# While batch.sh runs: every 15 minutes the backup and the reports are committed and pushed. Ends with the batch, or after
# ROUNDS rounds (7: under the two hours a cloud session's background command may last), with the table.
cd "$(dirname "$0")/../.." || exit 1
n=0
while pgrep -f "playthrough.py .*[-]-tag" > /dev/null && [ $n -lt "${ROUNDS:-7}" ]; do
    sleep 900; n=$((n + 1))
    uv run agents/players/playthrough.py --report > agents/results/batch-table.txt 2>/dev/null
    git add agents/saved_runs agents/results/agent_reports.md agents/results/gym_attempts.* agents/results/playthrough_runs.csv
    [ -f agents/results/interview_cost.csv ] && git add agents/results/interview_cost.csv
    git diff --cached --quiet || git commit -q --author="$(git log -1 --format='%an <%ae>' origin/master)" -m "Playtest: backup and reports of the running games

Co-Authored-By: Claude Fable 5.2 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XU8rgEi2W4YxeopK9igjwn"
    git push -q origin HEAD 2>&1 | tail -n 1
done
cat agents/results/batch-table.txt; tail -n 5 agents/results/batch.log
pgrep -f "playthrough.py .*[-]-tag" > /dev/null && echo "BATCH STILL RUNNING: start keep.sh again" || echo "BATCH NOT RUNNING"
