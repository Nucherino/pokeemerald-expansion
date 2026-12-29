#!/bin/sh
# A folder for one coder and one ticket:  sh agents/teams/worktree.sh UI-002  ->  ../wt/UI-002 on branch t/UI-002.
# It starts with this folder's finished build (same time on every built file, newer than the checkout), so the coder's
# first `make` takes seconds, not ten minutes. Build this folder at the same commit first: it refuses when app/ has
# changes or new files that are not committed, or a tracked file there is newer than the ROM.
# When the branch is merged:  git worktree remove --force ../wt/UI-002 && git branch -d t/UI-002
set -e
ID=$1
MAIN=$(cd "$(dirname "$0")/../.." && pwd)
W=$(dirname "$MAIN")/wt/$ID
# The build copied below has to be of HEAD, or the coder tests a stale ROM. Told by the files' times, not by asking
# make: reading app/Makefile already builds tools and generated files.
no() { echo "no worktree: $1" >&2; exit 1; }
[ -f "$MAIN/app/pokeemerald.gba" ] || no "this folder has no build: run 'make -j4' here, then again"
# (status, not diff: a new source not yet added is built into the ROM too. Ignored files, the build's own, don't count)
CHANGED=$(git -C "$MAIN" status --porcelain --untracked-files=normal -- app)
CHANGED=$(echo "$CHANGED" | head -n 1)
[ -z "$CHANGED" ] || no "app/ has changes that are not committed (${CHANGED#???}): commit or undo them, 'make -j4', then again"
NEWER=$(cd "$MAIN" && git ls-files -z -- app | xargs -0 sh -c 'find "$@" -maxdepth 0 -newer app/pokeemerald.gba' sh | head -n 1)
# (a plain make leaves the ROM alone when the newer file is not one it is built from, hence the rm)
[ -z "$NEWER" ] || no "the build is older than $NEWER: run 'rm app/pokeemerald.gba && make -j4' here, then again"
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
