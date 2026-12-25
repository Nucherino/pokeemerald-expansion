#!/bin/sh
# A folder for one coder and one ticket:  sh agents/teams/worktree.sh UI-002  ->  ../wt/UI-002 on branch t/UI-002.
# It starts with this folder's finished build (same time on every built file, newer than the checkout), so the coder's
# first `make` takes seconds, not ten minutes. Build this folder at the same commit first.
# When the branch is merged:  git worktree remove --force ../wt/UI-002 && git branch -d t/UI-002
set -e
ID=$1
MAIN=$(cd "$(dirname "$0")/../.." && pwd)
W=$(dirname "$MAIN")/wt/$ID
mkdir -p "$(dirname "$W")"
git -C "$MAIN" worktree add -q -b "t/$ID" "$W" HEAD
cd "$MAIN" && git ls-files -o -i --exclude-standard -z -- app | tar --null -T - -cf - | tar -xf - -C "$W"
cd "$W" && NOW=$(date +%s) && git ls-files -o -i --exclude-standard -z -- app | xargs -0 touch -d "@$NOW"
# the emulator is not in git: share this folder's (and keep the link out of the coder's commits)
if [ -e "$MAIN/agents/mcp/mgba" ]; then
    ln -s "$MAIN/agents/mcp/mgba" "$W/agents/mcp/mgba"
    grep -qx "agents/mcp/mgba" "$MAIN/.git/info/exclude" || echo "agents/mcp/mgba" >> "$MAIN/.git/info/exclude"
fi
echo "$W"
