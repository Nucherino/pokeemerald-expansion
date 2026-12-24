#!/bin/sh
# move_run.sh NAME: put an agent run onto the current build (a run keeps its own ROM, and its snapshots are of
# that ROM: they can't be loaded on another). Ends a battle that is on, saves in the game on the old ROM, swaps
# the ROM, and starts once from the save file so a new snapshot is written. Nothing is changed if the save fails.
# Only while no session plays the run. All of them: ls agents/runs | grep -v sessions | xargs -P 8 -n 1 sh agents/players/move_run.sh
cd "$(dirname "$0")/../.." || exit 1
run=agents/runs/$1
[ -f "$run/game.sav" ] || { echo "$1: no such run"; exit 1; }
steps=$(mktemp)
play() { PLAY_RUN=$1 PLAY_STUCK_MINUTES=100000 timeout 900 uv run -q agents/players/try_play.py "$steps" > "$steps.out" 2>&1; }
# FROM_SAVE=1: skip the save and go back to the run's last save in the game, for a game that froze or crashed (it cannot save).
if [ -z "$FROM_SAVE" ]; then
printf '%s\n' "battle {\"name\":\"$1\",\"action\":\"auto\"}" "advance {\"name\":\"$1\"}" "save {\"name\":\"$1\"}" > "$steps"
play "$1"
grep -q "saved the game" "$steps.out" || { echo "$1: NOT moved, the save failed: $(tail -n 2 "$steps.out" | cut -c1-200)"; exit 1; }
fi
cp app/pokeemerald.gba "$run/game.gba" && cp app/pokeemerald.map "$run/game.map" && nm app/pokeemerald.elf > "$run/game.syms" || exit 1
rm -f "$run/states/auto.ss.0" "$run/states/auto.ss.1"
printf '%s\n' "state {\"name\":\"$1\"}" > "$steps"
play "$1"
echo "$1: $(sed -n 2p "$steps.out" | cut -c1-90)"
