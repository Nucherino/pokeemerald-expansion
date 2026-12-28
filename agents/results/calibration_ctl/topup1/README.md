# Top-up 1 of the controlled first pass (Dec 28)

The `sim.py` lines `plan.py --by pool --limit 1000` gave after the first pass (60 fights a cell at ace level, 30 at each lower level), split by type: each machine runs its own type's file into the CSV its first pass wrote.

# 153 pooled cells need fights (2 are still unsure at the limit of 1,000): 59,360 fights, 7 machine-hours, about 6.6 hours on 1 machine at 2.5 fights a second.
# A line skips only the fights its own --out holds: a top-up has to write where the earlier fights are (see --out).
