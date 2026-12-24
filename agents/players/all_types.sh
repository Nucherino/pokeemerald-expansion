#!/bin/sh
# The gameplay playthroughs: an average player, each type's three starters, one run at a time (54 runs).
# Finished and stuck runs are skipped, a stopped one resumes. Run inside tmux:  tmux new -d -s play sh agents/players/all_types.sh
for kind in FIRE WATER GRASS ELECTRIC NORMAL FIGHTING FLYING POISON GROUND ROCK BUG GHOST STEEL PSYCHIC ICE DRAGON DARK FAIRY; do
    uv run agents/players/playthrough.py $kind --levels average -j 1 2>&1 | tee -a agents/results/playthrough-all.log
done
