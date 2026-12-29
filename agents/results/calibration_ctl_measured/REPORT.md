# Calibration: the simulator against the owner's bands

Made by `agents/sim/calibration/report.py` from 18 CSV files, 326,509 fights counted. Bands given by the owner, Dec 28 (`targets.json`). Rates are first-try wins in percent, brackets the 95% interval.

## What these numbers are

- **historical**: the owner's tables (`baseline_r5t_grid.csv`, `baseline_r5t_bosses.csv`), 50 fights a type and boss.
- **measured**: fights in the files given to this run.
- **predicted**: none. Nothing here is worked out from other rates.
- Configurations: `d2097c391be5`. Cells of two are never added.
- Away from the Gyms the advice is carried: the one followed at the last Gym before the fight.
- 2,792 rows left out: a level no team can stand at (impossible).
- 3 rows left out: no result (a timeout or a fault).

## Out of band, worst first

### Pooled cells (boss or all bosses, matchup class, advice, level)

Of 569 measured pooled cells with a band: 62 within, 151 below, 204 above, 152 too few fights to say, 0 incomplete.

| cell | rate | band | points |
|---|---|---|---|
| Tate and Liza · all weak types · full advice · 3-4 below | 84 (78–89) | 25–40 | +44 |
| Brawly · all neutral types · full advice · 3-4 below | 23 (19–27) | 65–80 | -42 |
| Brawly · all neutral types · partial advice · 3-4 below | 9 (7–12) | 50–65 | -41 |
| Brawly · all strong types · full advice · 3-4 below | 39 (34–45) | 80–90 | -41 |
| Winona · all weak types · full advice · 3-4 below | 77 (71–82) | 25–40 | +37 |
| Rival Route 110 · all strong types · no advice · 3-4 below | 28 (23–34) | 65–80 | -37 |
| Tate and Liza · all weak types · full advice · 1-2 below | 96 (92–98) | 45–60 | +36 |
| Rival Route 110 · all neutral types · no advice · 3-4 below | 14 (11–17) | 50–65 | -36 |
| Rival Route 110 · all strong types · partial advice · 3-4 below | 31 (25–37) | 65–80 | -34 |
| Brawly · all strong types · partial advice · 3-4 below | 31 (26–36) | 65–80 | -34 |
| Rival Route 110 · all neutral types · partial advice · 3-4 below | 17 (14–20) | 50–65 | -33 |
| Rival Route 110 · all weak types · no advice · 1-2 below | 12 (9–17) | 45–60 | -33 |
| Rival Route 110 · all strong types · full advice · 3-4 below | 32 (27–39) | 65–80 | -32 |
| Brawly · all weak types · full advice · 3-4 below | 8 (5–11) | 40–60 | -32 |
| Rival Route 110 · all weak types · no advice · at ace level | 28 (23–33) | 60–75 | -32 |
| Rival Route 110 · all neutral types · full advice · 3-4 below | 18 (15–21) | 50–65 | -32 |
| Rival Route 110 · all neutral types · no advice · 1-2 below | 36 (32–40) | 68–80 | -32 |
| Rival Route 119 · all neutral types · full advice · 3-4 below | 18 (15–21) | 50–65 | -32 |
| Glacia · all weak types · full advice · 3-4 below | 72 (65–78) | 25–40 | +32 |
| Rival Route 119 · all neutral types · partial advice · 3-4 below | 18 (16–22) | 50–65 | -32 |
| Rival Route 119 · all weak types · no advice · 1-2 below | 14 (10–19) | 45–60 | -31 |
| Rival Route 110 · all weak types · partial advice · at ace level | 29 (24–35) | 60–75 | -31 |
| Rival Route 110 · all weak types · partial advice · 1-2 below | 14 (11–19) | 45–60 | -31 |
| Tate and Liza · all weak types · partial advice · 3-4 below | 70 (63–76) | 25–40 | +30 |
| Rival Route 119 · all neutral types · no advice · 3-4 below | 20 (18–23) | 50–65 | -30 |
| Rival Route 119 · all strong types · full advice · 3-4 below | 36 (30–42) | 65–80 | -29 |
| Rival Route 110 · all neutral types · partial advice · 1-2 below | 39 (35–43) | 68–80 | -29 |
| Brawly · all weak types · partial advice · 1-2 below | 16 (12–21) | 45–60 | -29 |
| Rival Route 119 · all strong types · partial advice · 3-4 below | 36 (30–43) | 65–80 | -29 |
| Roxanne · all neutral types · partial advice · 3-4 below | 21 (18–25) | 50–65 | -29 |
| Rival Route 119 · all neutral types · partial advice · 1-2 below | 40 (36–43) | 68–80 | -28 |
| Rival Route 110 · all neutral types · full advice · 1-2 below | 40 (36–44) | 68–80 | -28 |
| Winona · all weak types · full advice · 1-2 below | 88 (84–92) | 45–60 | +28 |
| Roxanne · all neutral types · full advice · 3-4 below | 37 (33–41) | 65–80 | -28 |
| Winona · all neutral types · full advice · 3-4 below | 93 (90–95) | 50–65 | +28 |
| Glacia · all weak types · partial advice · 3-4 below | 67 (60–74) | 25–40 | +27 |
| Wallace · all weak types · full advice · 3-4 below | 67 (61–72) | 25–40 | +27 |
| Brawly · all neutral types · partial advice · 1-2 below | 41 (37–45) | 68–80 | -27 |
| Rival Lilycove · all neutral types · no advice · 1-2 below | 42 (39–45) | 68–80 | -26 |
| Rival Lilycove · all weak types · no advice · 1-2 below | 19 (15–23) | 45–60 | -26 |

315 more in `report.csv`.

### Boss x type cells, the breakdown

Of 3,265 measured boss x type cells with a band: 28 within, 740 below, 838 above, 1659 too few fights to say, 0 incomplete.

| cell | rate | band | points |
|---|---|---|---|
| Rival Route 103 · Fire (strong, unsure) · no advice · at ace level | 0 (0–56) | 88–95 | -88 |
| Rival Route 103 · Fire (strong, unsure) · no advice · 1-2 below | 0 (0–66) | 80–90 | -80 |
| Rival Route 103 · Poison (strong, unsure) · no advice · 1-2 below | 0 (0–66) | 80–90 | -80 |
| Rival Route 103 · Fighting (neutral) · no advice · 1-2 below | 0 (0–66) | 68–80 | -68 |
| Brawly · Fairy (strong) · full advice · 3-4 below | 15 (8–26) | 80–90 | -65 |
| Brawly · Fire (neutral, unsure) · full advice · 3-4 below | 2 (0–9) | 65–80 | -63 |
| Roxanne · Rock (neutral, unsure) · full advice · 3-4 below | 2 (0–9) | 65–80 | -63 |
| Brawly · Water (neutral) · full advice · 3-4 below | 3 (1–11) | 65–80 | -62 |
| Brawly · Fire (neutral, unsure) · full advice · 1-2 below | 22 (16–29) | 80–90 | -58 |
| Roxanne · Fighting (neutral, unsure) · full advice · 3-4 below | 7 (3–16) | 65–80 | -58 |
| Brawly · Bug (strong, unsure) · full advice · 3-4 below | 22 (13–34) | 80–90 | -58 |
| Tate and Liza · Fighting (weak) · full advice · 3-4 below | 97 (89–99) | 25–40 | +57 |
| Winona · Ghost (weak, unsure) · full advice · 3-4 below | 97 (89–99) | 25–40 | +57 |
| Roxanne · Grass (neutral) · full advice · 3-4 below | 8 (4–18) | 65–80 | -57 |
| Brawly · Poison (weak) · full advice · 1-2 below | 5 (2–14) | 60–75 | -55 |
| Brawly · Fire (neutral, unsure) · partial advice · 1-2 below | 13 (7–24) | 68–80 | -55 |
| Rival Route 110 · Fairy (neutral, unsure) · full advice · 1-2 below | 13 (7–24) | 68–80 | -55 |
| Roxanne · Dragon (neutral) · full advice · 3-4 below | 12 (8–17) | 65–80 | -53 |
| Roxanne · Ice (neutral) · full advice · 3-4 below | 12 (8–17) | 65–80 | -53 |
| Brawly · Ice (weak) · full advice · 1-2 below | 8 (4–13) | 60–75 | -52 |
| Brawly · Ground (neutral, unsure) · full advice · 3-4 below | 13 (7–24) | 65–80 | -52 |
| Rival Route 110 · Dragon (strong, unsure) · partial advice · 3-4 below | 13 (7–24) | 65–80 | -52 |
| Rival Route 110 · Grass (weak) · no advice · at ace level | 8 (4–16) | 60–75 | -52 |
| Rival Route 110 · Bug (neutral, unsure) · full advice · 1-2 below | 17 (9–28) | 68–80 | -51 |
| Rival Route 110 · Fairy (neutral, unsure) · partial advice · 1-2 below | 17 (9–28) | 68–80 | -51 |
| Rival Route 119 · Bug (neutral) · full advice · 1-2 below | 17 (9–28) | 68–80 | -51 |
| Rival Route 110 · Dragon (strong, unsure) · no advice · 3-4 below | 15 (10–21) | 65–80 | -50 |
| Brawly · Fairy (strong) · partial advice · 3-4 below | 15 (8–26) | 65–80 | -50 |
| Brawly · Fire (neutral, unsure) · partial advice · 3-4 below | 0 (0–6) | 50–65 | -50 |
| Rival Route 110 · Dragon (strong, unsure) · full advice · 3-4 below | 15 (8–26) | 65–80 | -50 |
| Rival Rustboro · Flying (weak, unsure) · full advice · 3-4 below | 90 (84–93) | 25–40 | +50 |
| Brawly · Water (neutral) · partial advice · 3-4 below | 2 (0–9) | 50–65 | -48 |
| Rival Lilycove · Steel (weak) · full advice · at ace level | 12 (6–22) | 60–75 | -48 |
| Rival Route 110 · Fairy (neutral, unsure) · full advice · 3-4 below | 2 (0–9) | 50–65 | -48 |
| Rival Route 110 · Ice (neutral, unsure) · full advice · 3-4 below | 2 (0–9) | 50–65 | -48 |
| Brawly · Bug (strong, unsure) · partial advice · 3-4 below | 17 (9–28) | 65–80 | -48 |
| Brawly · Fighting (neutral, unsure) · full advice · 3-4 below | 17 (9–28) | 65–80 | -48 |
| Rival Route 110 · Bug (neutral, unsure) · full advice · at ace level | 30 (20–43) | 78–88 | -48 |
| Rival Route 119 · Bug (neutral) · partial advice · 1-2 below | 20 (12–32) | 68–80 | -48 |
| Brawly · Rock (neutral) · full advice · 3-4 below | 18 (11–30) | 65–80 | -47 |

1538 more in `report.csv`.

## Intended extremes

The corners the owner meant to be extreme: a rate there is no fault while it is in its band.

| corner | band | all bosses | boss × type cells |
|---|---|---|---|
| strong · full advice · at ace level | 95–100 | 94 (93–94) **below -1** | 15 above, 13 below, 81 too few fights to say, 3 within |
| weak · no advice · 3-4 below | 0–10 | 25 (24–26) **above +15** | 8 above, 19 below, 53 too few fights to say, 8 within |

## Matchups (measured)

From the measured run's fights without advice (the owner's choice, Dec 29; `matchups_measured.csv`), the classes the bands are read with: of 378 boss × type cells 118 strong (64 unsure), 169 neutral (87 unsure), 91 weak (29 unsure). Unsure: the cell's own interval reaches across the 10-point line.


## As players arrived, all types (no band applies)

Real: the players' first tries. Then: the historical tables. Now, full and none: measured. No partial advice has been fought at these levels unless a number stands there.

| boss | real | as played then | as played now | full | partial | none |
|---|---|---|---|---|---|---|
| Rival Route 103 | 78 (65–87) | 90 (88–91) | not measured | does not exist | does not exist | not measured |
| Roxanne | 67 (53–78) | 68 (65–71) | not measured | not measured | not measured | not measured |
| Rival Rustboro | 64 (50–76) | 76 (73–78) | not measured | not measured | not measured | not measured |
| Brawly | 67 (53–78) | 54 (51–58) | not measured | not measured | not measured | not measured |
| Rival Route 110 | 31 (21–45) | 61 (57–64) | not measured | not measured | not measured | not measured |
| Wally Mauville | 59 (46–71) | 63 (59–66) | not measured | not measured | not measured | not measured |
| Wattson | 74 (61–84) | 72 (69–75) | not measured | not measured | not measured | not measured |
| Flannery | 54 (41–66) | 56 (53–59) | not measured | not measured | not measured | not measured |
| Norman | 61 (48–73) | 72 (69–75) | not measured | not measured | not measured | not measured |
| Rival Route 119 | 98 (90–100) | 97 (95–98) | not measured | not measured | not measured | not measured |
| Winona | 78 (65–87) | 71 (67–73) | not measured | not measured | not measured | not measured |
| Rival Lilycove | 62 (39–82) | 75 (72–77) | not measured | not measured | not measured | not measured |
| Tate and Liza | 74 (61–84) | 81 (78–83) | not measured | not measured | not measured | not measured |
| Juan | 75 (62–85) | 70 (67–73) | not measured | not measured | not measured | not measured |
| Wally Victory Road | 92 (82–97) | 94 (92–95) | not measured | not measured | not measured | not measured |
| Rival Ever Grande | 92 (82–97) | 82 (80–85) | not measured | not measured | not measured | not measured |
| Sidney | 83 (71–91) | 89 (87–91) | not measured | not measured | not measured | not measured |
| Phoebe | 94 (85–98) | 90 (88–92) | not measured | not measured | not measured | not measured |
| Glacia | 96 (87–99) | 92 (90–93) | not measured | not measured | not measured | not measured |
| Drake | 89 (77–95) | 89 (87–91) | not measured | not measured | not measured | not measured |
| Wallace | 91 (80–96) | 88 (86–90) | not measured | not measured | not measured | not measured |
| All bosses |  | 78 (77–78) | not measured | not measured | not measured | not measured |

A pool counts as many fights of each type as its least-fought one has; `left_out` in `report.csv` says how many that sets aside.

## Files

`report.csv` and `report.json` (every cell), `dashboard.csv`, `matchups.csv`, `TABLES.md` (the 27 cells for each boss).
- Full advice · at ace level: [PNG](heatmap_full_at.png), [SVG](heatmap_full_at.svg)
- Partial advice · at ace level: [PNG](heatmap_partial_at.png), [SVG](heatmap_partial_at.svg)
- No advice · at ace level: [PNG](heatmap_none_at.png), [SVG](heatmap_none_at.svg)
- Full advice · 1-2 below: [PNG](heatmap_full_below_1_2.png), [SVG](heatmap_full_below_1_2.svg)
- Partial advice · 1-2 below: [PNG](heatmap_partial_below_1_2.png), [SVG](heatmap_partial_below_1_2.svg)
- No advice · 1-2 below: [PNG](heatmap_none_below_1_2.png), [SVG](heatmap_none_below_1_2.svg)
- Full advice · 3-4 below: [PNG](heatmap_full_below_3_4.png), [SVG](heatmap_full_below_3_4.svg)
- Partial advice · 3-4 below: [PNG](heatmap_partial_below_3_4.png), [SVG](heatmap_partial_below_3_4.svg)
- No advice · 3-4 below: [PNG](heatmap_none_below_3_4.png), [SVG](heatmap_none_below_3_4.svg)
- Through the story · at ace level: [PNG](difficulty_at.png), [SVG](difficulty_at.svg)
