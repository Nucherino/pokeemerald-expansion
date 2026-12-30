#!/bin/sh
# While batch.sh runs: every 15 minutes the backup and the reports are committed and pushed. Ends with the batch, or after
# ROUNDS rounds (7: under the two hours a cloud session's background command may last), with the table.
# It commits those paths only: what someone else has staged is neither committed nor unstaged. It commits and pushes a
# session's own branch: on dev, on master or with no branch it ends with 1. A backup that did not reach GitHub is said in
# agents/results/backup-failed.log (git ignores it, and no path below holds it): the time, the branch and git's last line.
# The next commit and push that work remove it.
cd "$(dirname "$0")/../.." || exit 1
failed=agents/results/backup-failed.log
fail() {
    mkdir -p agents/results
    echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) ${branch:-no branch}: $*" > "$failed"
}
last_line() { printf '%s\n' "$said" | tail -n 1; }
own_branch() {
    ref=$(git symbolic-ref --quiet HEAD)
    branch=${ref#refs/heads/}
    case "$ref" in
    refs/heads/dev|refs/heads/master) ;;
    refs/heads/*) return ;;
    esac
    fail "no backup: the keeper commits and pushes a session's own branch only"
    echo "NO BACKUP: keep.sh commits and pushes a session's own branch only, and this checkout is on ${branch:-no branch}"
    exit 1
}
own_branch
n=0
while pgrep -f "playthrough.py .*[-]-tag" > /dev/null && [ $n -lt "${ROUNDS:-7}" ]; do
    sleep 900; n=$((n + 1))
    own_branch
    uv run agents/players/playthrough.py --report > agents/results/batch-table.txt 2>/dev/null
    wrong=
    set --
    for path in agents/saved_runs agents/results/agent_reports.md agents/results/gym_attempts.* agents/results/playthrough_runs.csv agents/results/interview_cost.csv; do
        if [ -e "$path" ]; then said=$(git add -- "$path" 2>&1) || wrong="git add failed: $(last_line)"; fi
        git diff --cached --quiet -- "$path" || set -- "$@" "$path"
    done
    if [ $# -gt 0 ]; then
        said=$(git commit -q --author="$(git log -1 --format='%an <%ae>' origin/master)" -m "Playtest: backup and reports of the running games" -- "$@" 2>&1) ||
            wrong="git commit failed: $(last_line)"
    fi
    said=$(git push -q origin HEAD 2>&1) || wrong="git push failed: $(last_line)"
    [ -z "$said" ] || last_line
    if [ -z "$wrong" ]; then rm -f "$failed"; else fail "$wrong"; fi
done
cat agents/results/batch-table.txt; tail -n 5 agents/results/batch.log
[ ! -f "$failed" ] || echo "BACKUP FAILED ($failed): $(cat "$failed")"
pgrep -f "playthrough.py .*[-]-tag" > /dev/null && echo "BATCH STILL RUNNING: start keep.sh again" || echo "BATCH NOT RUNNING"
