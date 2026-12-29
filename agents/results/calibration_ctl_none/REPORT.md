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

Of 569 measured pooled cells with a band: 62 within, 135 below, 218 above, 154 too few fights to say, 0 incomplete.

| cell | rate | band | points |
|---|---|---|---|
| Glacia · all weak types · no advice · 3-4 below | 61 (53–67) | 0–10 | +51 |
| Phoebe · all neutral types · no advice · 3-4 below | 84 (80–87) | 20–35 | +49 |
| Glacia · all strong types · no advice · 3-4 below | 98 (96–99) | 35–50 | +48 |
| Glacia · all neutral types · no advice · 3-4 below | 83 (80–86) | 20–35 | +48 |
| Rival Route 110 · all strong types · full advice · 3-4 below | 32 (27–39) | 80–90 | -48 |
| Rival Route 110 · all neutral types · full advice · 3-4 below | 18 (15–21) | 65–80 | -47 |
| Rival Route 119 · all neutral types · full advice · 3-4 below | 18 (15–21) | 65–80 | -47 |
| Tate and Liza · all strong types · no advice · 3-4 below | 96 (92–98) | 35–50 | +46 |
| Rival Route 119 · all strong types · full advice · 3-4 below | 36 (30–42) | 80–90 | -44 |
| Phoebe · all strong types · no advice · 3-4 below | 94 (91–96) | 35–50 | +44 |
| Tate and Liza · all neutral types · no advice · 3-4 below | 78 (75–81) | 20–35 | +43 |
| Brawly · all neutral types · full advice · 3-4 below | 23 (19–27) | 65–80 | -42 |
| Drake · all strong types · no advice · 3-4 below | 92 (89–94) | 35–50 | +42 |
| Winona · all strong types · no advice · 3-4 below | 91 (88–94) | 35–50 | +41 |
| Brawly · all neutral types · partial advice · 3-4 below | 9 (7–12) | 50–65 | -41 |
| Brawly · all strong types · full advice · 3-4 below | 39 (34–45) | 80–90 | -41 |
| Rival Route 110 · all weak types · full advice · 1-2 below | 19 (15–24) | 60–75 | -41 |
| Rival Route 110 · all neutral types · full advice · 1-2 below | 40 (36–44) | 80–90 | -40 |
| Wally Victory Road · all strong types · no advice · 3-4 below | 90 (87–93) | 35–50 | +40 |
| Wallace · all strong types · no advice · 3-4 below | 89 (85–92) | 35–50 | +39 |
| Sidney · all strong types · no advice · 3-4 below | 89 (85–91) | 35–50 | +39 |
| Tate and Liza · all weak types · no advice · 3-4 below | 47 (40–54) | 0–10 | +37 |
| Sidney · all weak types · no advice · 3-4 below | 46 (39–53) | 0–10 | +36 |
| Rival Route 119 · all neutral types · full advice · 1-2 below | 44 (41–48) | 80–90 | -36 |
| Rival Route 110 · all weak types · full advice · 3-4 below | 5 (3–8) | 40–60 | -35 |
| Drake · all neutral types · no advice · 3-4 below | 69 (64–74) | 20–35 | +34 |
| Rival Route 110 · all strong types · partial advice · 3-4 below | 31 (25–37) | 65–80 | -34 |
| Brawly · all strong types · partial advice · 3-4 below | 31 (26–36) | 65–80 | -34 |
| Rival Ever Grande · all neutral types · full advice · 1-2 below | 46 (41–52) | 80–90 | -34 |
| Rival Route 110 · all weak types · full advice · at ace level | 42 (36–47) | 75–85 | -33 |
| Rival Route 110 · all neutral types · partial advice · 3-4 below | 17 (14–20) | 50–65 | -33 |
| Rival Lilycove · all neutral types · full advice · 3-4 below | 32 (29–36) | 65–80 | -33 |
| Wallace · all weak types · no advice · 3-4 below | 43 (37–48) | 0–10 | +33 |
| Drake · all weak types · no advice · 3-4 below | 42 (37–48) | 0–10 | +32 |
| Brawly · all weak types · full advice · 3-4 below | 8 (5–11) | 40–60 | -32 |
| Phoebe · all weak types · no advice · 3-4 below | 42 (36–48) | 0–10 | +32 |
| Juan · all strong types · no advice · 3-4 below | 82 (77–86) | 35–50 | +32 |
| Sidney · all neutral types · no advice · 3-4 below | 67 (63–71) | 20–35 | +32 |
| Rival Ever Grande · all neutral types · full advice · at ace level | 56 (51–61) | 88–95 | -32 |
| Rival Route 119 · all neutral types · partial advice · 3-4 below | 18 (16–22) | 50–65 | -32 |

313 more in `report.csv`.

### Boss x type cells, the breakdown

Of 3,265 measured boss x type cells with a band: 49 within, 668 below, 1028 above, 1520 too few fights to say, 0 incomplete.

| cell | rate | band | points |
|---|---|---|---|
| Rival Route 103 · Fire (strong, unsure) · no advice · at ace level | 0 (0–56) | 75–85 | -75 |
| Rival Route 110 · Fairy (neutral, unsure) · full advice · 1-2 below | 13 (7–24) | 80–90 | -67 |
| Brawly · Fairy (strong) · full advice · 3-4 below | 15 (8–26) | 80–90 | -65 |
| Rival Route 110 · Dragon (strong, unsure) · full advice · 3-4 below | 15 (8–26) | 80–90 | -65 |
| Brawly · Fire (neutral, unsure) · full advice · 3-4 below | 2 (0–9) | 65–80 | -63 |
| Rival Lilycove · Steel (weak) · full advice · at ace level | 12 (6–22) | 75–85 | -63 |
| Rival Route 110 · Fairy (neutral, unsure) · full advice · 3-4 below | 2 (0–9) | 65–80 | -63 |
| Rival Route 110 · Ice (neutral, unsure) · full advice · 3-4 below | 2 (0–9) | 65–80 | -63 |
| Roxanne · Rock (neutral, unsure) · full advice · 3-4 below | 2 (0–9) | 65–80 | -63 |
| Rival Route 110 · Bug (neutral, unsure) · full advice · 1-2 below | 17 (9–28) | 80–90 | -63 |
| Rival Route 119 · Bug (neutral, unsure) · full advice · 1-2 below | 17 (9–28) | 80–90 | -63 |
| Glacia · Electric (neutral, unsure) · no advice · 3-4 below | 97 (89–99) | 20–35 | +62 |
| Brawly · Water (neutral) · full advice · 3-4 below | 3 (1–11) | 65–80 | -62 |
| Rival Route 110 · Water (weak) · full advice · at ace level | 13 (7–24) | 75–85 | -62 |
| Rival Route 110 · Bug (neutral, unsure) · full advice · 3-4 below | 5 (2–14) | 65–80 | -60 |
| Rival Route 119 · Grass (weak) · full advice · at ace level | 15 (8–26) | 75–85 | -60 |
| Glacia · Bug (weak, unsure) · no advice · 3-4 below | 70 (57–80) | 0–10 | +60 |
| Tate and Liza · Electric (weak, unsure) · no advice · 3-4 below | 70 (57–80) | 0–10 | +60 |
| Brawly · Fire (neutral, unsure) · full advice · 1-2 below | 22 (16–29) | 80–90 | -58 |
| Roxanne · Fighting (neutral, unsure) · full advice · 3-4 below | 7 (3–16) | 65–80 | -58 |
| Brawly · Bug (strong, unsure) · full advice · 3-4 below | 22 (13–34) | 80–90 | -58 |
| Rival Ever Grande · Rock (neutral, unsure) · full advice · 1-2 below | 22 (13–34) | 80–90 | -58 |
| Glacia · Fire (neutral) · no advice · 3-4 below | 93 (84–97) | 20–35 | +58 |
| Rival Route 110 · Bug (neutral, unsure) · full advice · at ace level | 30 (20–43) | 88–95 | -58 |
| Rival Ever Grande · Normal (strong, unsure) · full advice · 3-4 below | 23 (14–35) | 80–90 | -57 |
| Rival Route 110 · Poison (strong) · full advice · 3-4 below | 23 (14–35) | 80–90 | -57 |
| Rival Route 119 · Normal (strong) · full advice · 3-4 below | 23 (14–35) | 80–90 | -57 |
| Rival Route 119 · Steel (neutral, unsure) · full advice · 1-2 below | 23 (14–35) | 80–90 | -57 |
| Phoebe · Ice (neutral, unsure) · no advice · 3-4 below | 92 (82–96) | 20–35 | +57 |
| Rival Route 110 · Water (weak) · full advice · 1-2 below | 3 (1–11) | 60–75 | -57 |
| Rival Route 119 · Steel (neutral, unsure) · full advice · 3-4 below | 8 (4–18) | 65–80 | -57 |
| Roxanne · Grass (neutral) · full advice · 3-4 below | 8 (4–18) | 65–80 | -57 |
| Rival Route 110 · Fairy (neutral, unsure) · full advice · at ace level | 32 (21–44) | 88–95 | -56 |
| Brawly · Poison (weak) · full advice · 1-2 below | 5 (2–14) | 60–75 | -55 |
| Rival Route 110 · Ice (neutral, unsure) · full advice · 1-2 below | 25 (16–37) | 80–90 | -55 |
| Wally Mauville · Psychic (weak) · full advice · at ace level | 20 (12–32) | 75–85 | -55 |
| Wally Mauville · Psychic (weak) · full advice · 1-2 below | 5 (2–14) | 60–75 | -55 |
| Brawly · Fire (neutral, unsure) · partial advice · 1-2 below | 13 (7–24) | 68–80 | -55 |
| Rival Route 119 · Bug (neutral, unsure) · full advice · at ace level | 33 (23–46) | 88–95 | -55 |
| Rival Route 119 · Steel (neutral, unsure) · full advice · at ace level | 33 (23–46) | 88–95 | -55 |

1656 more in `report.csv`.

## Intended extremes

The corners the owner meant to be extreme: a rate there is no fault while it is in its band.

| corner | band | all bosses | boss × type cells |
|---|---|---|---|
| strong · full advice · at ace level | 95–100 | 94 (93–94) **below -1** | 24 below, 71 too few fights to say, 17 within |
| weak · no advice · 3-4 below | 0–10 | 25 (24–26) **above +15** | 54 above, 18 too few fights to say, 15 within |

## Matchups (measured)

From the controlled fights without advice, 150 or more a boss and type (from the historical grid, for want of fights: Rival Route 103), the classes the bands are read with: of 378 boss × type cells 118 strong (65 unsure), 170 neutral (94 unsure), 90 weak (29 unsure). Unsure: the cell's own interval reaches across the 10-point line.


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
