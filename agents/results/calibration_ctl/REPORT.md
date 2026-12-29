# Calibration: the simulator against the owner's bands

Made by `agents/sim/calibration/report.py` from 18 CSV files, 287,873 fights counted. Bands given by the owner, Dec 28 (`targets.json`). Rates are first-try wins in percent, brackets the 95% interval.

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

Of 542 measured pooled cells with a band: 74 within, 147 below, 233 above, 88 too few fights to say, 0 incomplete.

| cell | rate | band | points |
|---|---|---|---|
| Brawly · all strong types · full advice · 3-4 below | 21 (17–25) | 80–90 | -59 |
| Brawly · all strong types · partial advice · 3-4 below | 10 (7–13) | 65–80 | -55 |
| Rival Route 110 · all strong types · full advice · 3-4 below | 25 (22–29) | 80–90 | -55 |
| Tate and Liza · all weak types · no advice · 3-4 below | 63 (57–69) | 0–10 | +53 |
| Glacia · all weak types · no advice · 3-4 below | 62 (54–71) | 0–10 | +52 |
| Glacia · all neutral types · no advice · 3-4 below | 85 (83–87) | 20–35 | +50 |
| Rival Route 110 · all neutral types · full advice · 3-4 below | 19 (14–25) | 65–80 | -46 |
| Drake · all weak types · no advice · 3-4 below | 56 (50–62) | 0–10 | +46 |
| Phoebe · all neutral types · no advice · 3-4 below | 80 (77–82) | 20–35 | +45 |
| Rival Route 119 · all neutral types · full advice · 3-4 below | 20 (18–23) | 65–80 | -45 |
| Brawly · all strong types · partial advice · 1-2 below | 36 (32–41) | 80–90 | -44 |
| Phoebe · all strong types · no advice · 3-4 below | 93 (89–96) | 35–50 | +43 |
| Rival Route 110 · all strong types · partial advice · 3-4 below | 22 (19–26) | 65–80 | -43 |
| Wallace · all weak types · no advice · 3-4 below | 52 (46–58) | 0–10 | +42 |
| Rival Route 110 · all strong types · full advice · 1-2 below | 48 (44–53) | 90–97 | -42 |
| Drake · all strong types · no advice · 3-4 below | 92 (88–94) | 35–50 | +42 |
| Flannery · all weak types · no advice · 3-4 below | 51 (45–58) | 0–10 | +41 |
| Rival Route 110 · all neutral types · full advice · 1-2 below | 39 (33–47) | 80–90 | -41 |
| Rival Lilycove · all strong types · full advice · 3-4 below | 40 (33–47) | 80–90 | -40 |
| Sidney · all strong types · no advice · 3-4 below | 90 (80–95) | 35–50 | +40 |
| Tate and Liza · all strong types · no advice · 3-4 below | 90 (86–93) | 35–50 | +40 |
| Tate and Liza · all neutral types · no advice · 3-4 below | 75 (71–78) | 20–35 | +40 |
| Wallace · all strong types · no advice · 3-4 below | 89 (83–93) | 35–50 | +39 |
| Tate and Liza · all weak types · no advice · 1-2 below | 79 (73–83) | 25–40 | +39 |
| Sidney · all neutral types · no advice · 3-4 below | 74 (71–76) | 20–35 | +39 |
| Winona · all neutral types · no advice · 3-4 below | 73 (70–77) | 20–35 | +38 |
| Juan · all weak types · no advice · 3-4 below | 48 (42–54) | 0–10 | +38 |
| Tate and Liza · all weak types · partial advice · 3-4 below | 77 (71–82) | 25–40 | +37 |
| Rival Route 119 · all neutral types · full advice · 1-2 below | 44 (41–47) | 80–90 | -36 |
| Rival Route 110 · all strong types · partial advice · 1-2 below | 44 (40–49) | 80–90 | -36 |
| Rival Route 110 · all neutral types · partial advice · 1-2 below | 32 (26–39) | 68–80 | -36 |
| Flannery · all weak types · no advice · 1-2 below | 75 (69–80) | 25–40 | +35 |
| Glacia · all weak types · partial advice · 3-4 below | 75 (67–82) | 25–40 | +35 |
| Winona · all weak types · no advice · 3-4 below | 45 (38–51) | 0–10 | +35 |
| Brawly · all strong types · no advice · 1-2 below | 26 (22–30) | 60–75 | -34 |
| Winona · all strong types · no advice · 3-4 below | 84 (79–88) | 35–50 | +34 |
| Sidney · all weak types · full advice · at ace level | 41 (32–50) | 75–85 | -34 |
| Rival Route 110 · all neutral types · partial advice · 3-4 below | 16 (11–22) | 50–65 | -34 |
| Brawly · all neutral types · full advice · 3-4 below | 32 (25–39) | 65–80 | -33 |
| Tate and Liza · all weak types · no advice · at ace level | 88 (83–91) | 40–55 | +33 |

340 more in `report.csv`.

### Boss x type cells, the breakdown

Of 3,265 measured boss x type cells with a band: 42 within, 726 below, 1148 above, 1349 too few fights to say, 0 incomplete.

| cell | rate | band | points |
|---|---|---|---|
| Brawly · Poison (strong, unsure) · full advice · 1-2 below | 5 (2–14) | 90–97 | -85 |
| Brawly · Poison (strong, unsure) · full advice · 3-4 below | 0 (0–6) | 80–90 | -80 |
| Rival Route 110 · Steel (strong, unsure) · full advice · 3-4 below | 2 (0–9) | 80–90 | -78 |
| Brawly · Poison (strong, unsure) · partial advice · 1-2 below | 5 (2–14) | 80–90 | -75 |
| Rival Route 103 · Fire (strong, unsure) · no advice · at ace level | 0 (0–56) | 75–85 | -75 |
| Rival Route 110 · Ghost (strong, unsure) · full advice · 1-2 below | 15 (8–26) | 90–97 | -75 |
| Rival Route 110 · Ghost (strong, unsure) · full advice · 3-4 below | 5 (2–14) | 80–90 | -75 |
| Rival Route 110 · Steel (strong, unsure) · full advice · 1-2 below | 17 (9–28) | 90–97 | -73 |
| Rival Route 119 · Grass (neutral, unsure) · full advice · 1-2 below | 7 (3–16) | 80–90 | -73 |
| Roxanne · Fighting (strong, unsure) · full advice · 3-4 below | 7 (3–16) | 80–90 | -73 |
| Tate and Liza · Bug (weak, unsure) · no advice · 3-4 below | 83 (72–91) | 0–10 | +73 |
| Rival Route 119 · Grass (neutral, unsure) · full advice · at ace level | 15 (8–26) | 88–95 | -73 |
| Roxanne · Grass (strong, unsure) · full advice · 3-4 below | 8 (4–18) | 80–90 | -72 |
| Brawly · Normal (strong, unsure) · full advice · 3-4 below | 10 (5–20) | 80–90 | -70 |
| Brawly · Ground (strong) · full advice · 3-4 below | 13 (7–24) | 80–90 | -67 |
| Phoebe · Psychic (neutral) · full advice · 1-2 below | 13 (7–24) | 80–90 | -67 |
| Brawly · Dark (strong, unsure) · full advice · 3-4 below | 15 (8–26) | 80–90 | -65 |
| Brawly · Poison (strong, unsure) · partial advice · 3-4 below | 0 (0–6) | 65–80 | -65 |
| Rival Route 110 · Psychic (strong, unsure) · full advice · 3-4 below | 15 (8–26) | 80–90 | -65 |
| Drake · Bug (weak, unsure) · no advice · 3-4 below | 75 (63–84) | 0–10 | +65 |
| Flannery · Flying (weak, unsure) · no advice · 3-4 below | 75 (63–84) | 0–10 | +65 |
| Rival Route 110 · Grass (neutral, unsure) · partial advice · 1-2 below | 3 (1–11) | 68–80 | -65 |
| Rival Lilycove · Steel (weak, unsure) · full advice · at ace level | 12 (6–22) | 75–85 | -63 |
| Rival Route 110 · Steel (strong, unsure) · partial advice · 3-4 below | 2 (0–9) | 65–80 | -63 |
| Rival Route 119 · Grass (neutral, unsure) · full advice · 3-4 below | 2 (0–9) | 65–80 | -63 |
| Roxanne · Rock (neutral, unsure) · full advice · 3-4 below | 2 (0–9) | 65–80 | -63 |
| Brawly · Fighting (strong, unsure) · full advice · 3-4 below | 17 (9–28) | 80–90 | -63 |
| Rival Route 110 · Fire (strong, unsure) · full advice · 3-4 below | 17 (9–28) | 80–90 | -63 |
| Rival Route 119 · Bug (neutral, unsure) · full advice · 1-2 below | 17 (9–28) | 80–90 | -63 |
| Glacia · Dark (neutral) · no advice · 3-4 below | 98 (91–100) | 20–35 | +63 |
| Glacia · Fighting (neutral) · no advice · 3-4 below | 98 (91–100) | 20–35 | +63 |
| Glacia · Rock (neutral) · no advice · 3-4 below | 98 (91–100) | 20–35 | +63 |
| Glacia · Steel (neutral, unsure) · no advice · 3-4 below | 98 (91–100) | 20–35 | +63 |
| Tate and Liza · Dragon (neutral, unsure) · no advice · 3-4 below | 98 (91–100) | 20–35 | +63 |
| Wallace · Fire (weak, unsure) · no advice · 3-4 below | 73 (61–83) | 0–10 | +63 |
| Brawly · Poison (strong, unsure) · partial advice · at ace level | 25 (16–37) | 88–95 | -63 |
| Rival Route 110 · Grass (neutral, unsure) · partial advice · at ace level | 15 (8–26) | 78–88 | -63 |
| Phoebe · Psychic (neutral) · full advice · at ace level | 25 (17–35) | 88–95 | -63 |
| Brawly · Rock (strong, unsure) · full advice · 3-4 below | 18 (11–30) | 80–90 | -62 |
| Rival Ever Grande · Steel (neutral, unsure) · full advice · 1-2 below | 18 (11–30) | 80–90 | -62 |

1834 more in `report.csv`.

## Intended extremes

The corners the owner meant to be extreme: a rate there is no fault while it is in its band.

| corner | band | all bosses | boss × type cells |
|---|---|---|---|
| strong · full advice · at ace level | 95–100 | 91 (90–91) **below -4** | 21 below, 54 too few fights to say, 13 within |
| weak · no advice · 3-4 below | 0–10 | 32 (31–33) **above +22** | 58 above, 12 too few fights to say, 12 within |

## Matchups (preliminary)

From the historical grid (50 fights a cell), the classes the bands are read with: of 378 boss × type cells 94 strong (67 unsure), 199 neutral (143 unsure), 85 weak (54 unsure). Unsure: the cell's own interval reaches across the 10-point line.

No cell has been read again: that takes 250 or more as-played fights for the boss and type, and all 18 types of the boss.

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
