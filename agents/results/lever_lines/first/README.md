# The first lever run (Dec 29)

One file a type: the lines of `plan.py --profile NAME --first 20` for the 16 profiles in
`agents/sim/calibration/profiles/`, `baseline` first (the base every other is read against, fought on the same build
and emulator), then the switches in the order they matter to the first report. 20 fights for every boss, advice and
type at the ace's level, 10 at each lower level; the two advice profiles leave out the fights without advice (they are
the base's own). About 56,000 fights a type, a million in all, on the build of commit `26d8f2c7d8`. Results:
`agents/results/lever_PROFILE_TYPE.csv` on the branches `claude/lev-TYPE`, read with
`agents/sim/calibration/levers.py`.
