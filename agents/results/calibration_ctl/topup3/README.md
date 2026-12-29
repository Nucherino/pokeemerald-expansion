# Top-up 3 of the measured run (Dec 29)

The owner chose (Dec 29) to read strong, neutral and weak from the measured fights without advice
(`agents/sim/calibration/matchups_measured.csv`), which regroups the pooled cells. What `plan.py --by pool --limit 1000`
gave with those classes after top-up 2 (290,668 rows), split by type like the others. Same configuration as the run
(`d2097c391be5`): fought in each machine's first checkout, on the first pass's ROM.

# 148 pooled cells need fights (4 are still unsure at the limit of 1,000): 38,636 fights, 4 machine-hours, about 4.3 hours on 1 machine at 2.5 fights a second.
# A line skips only the fights its own --out holds: a top-up has to write where the earlier fights are (see --out).
