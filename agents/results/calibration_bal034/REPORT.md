# Calibration: the simulator against the owner's bands

Made by `agents/sim/calibration/report.py` from 1 CSV file, 64,948 fights counted. Bands given by the owner, Dec 28 (`targets.json`). Rates are first-try wins in percent, brackets the 95% interval.

## What these numbers are

- **historical**: the owner's tables (`baseline_r5t_grid.csv`, `baseline_r5t_bosses.csv`), 50 fights a type and boss.
- **measured**: fights in the files given to this run.
- **predicted**: none. Nothing here is worked out from other rates.
- Configurations: `af438588a9c8`. Cells of two are never added.
- Away from the Gyms the advice is carried: the one followed at the last Gym before the fight.
- 930 rows left out: a level no team can stand at (impossible).
- 2 rows left out: no result (a timeout or a fault).

## Out of band, worst first

### Pooled cells (boss or all bosses, matchup class, advice, level)

Of 569 measured pooled cells with a band: 14 within, 25 below, 70 above, 460 too few fights to say, 0 incomplete.

| cell | rate | band | points |
|---|---|---|---|
| Tate and Liza · all weak types · full advice · 3-4 below | 70 (57–80) | 25–40 | +30 |
| Roxanne · all neutral types · partial advice · 3-4 below | 24 (18–31) | 50–65 | -26 |
| Rival Route 103 · all strong types · no advice · at ace level | 63 (51–74) | 88–95 | -25 |
| Drake · all weak types · full advice · 3-4 below | 63 (54–71) | 25–40 | +23 |
| all bosses · all strong types · no advice · 3-4 below | 73 (71–75) | 35–50 | +23 |
| Tate and Liza · all weak types · full advice · 1-2 below | 82 (70–89) | 45–60 | +22 |
| Brawly · all neutral types · partial advice · 3-4 below | 29 (22–36) | 50–65 | -21 |
| Phoebe · all neutral types · full advice · 3-4 below | 86 (79–91) | 50–65 | +21 |
| Winona · all neutral types · full advice · 3-4 below | 86 (79–91) | 50–65 | +21 |
| Flannery · all weak types · full advice · at ace level | 95 (88–98) | 60–75 | +20 |
| Phoebe · all neutral types · no advice · 3-4 below | 85 (78–90) | 50–65 | +20 |
| Flannery · all weak types · full advice · 1-2 below | 79 (69–86) | 45–60 | +19 |
| Norman · all neutral types · no advice · 3-4 below | 31 (26–38) | 50–65 | -19 |
| Wallace · all weak types · full advice · 3-4 below | 58 (48–67) | 25–40 | +18 |
| Winona · all strong types · full advice · 3-4 below | 98 (94–99) | 65–80 | +18 |
| Roxanne · all neutral types · full advice · 3-4 below | 48 (40–55) | 65–80 | -18 |
| Winona · all weak types · no advice · at ace level | 42 (32–53) | 60–75 | -18 |
| Juan · all weak types · full advice · 1-2 below | 77 (65–86) | 45–60 | +17 |
| Tate and Liza · all weak types · full advice · at ace level | 92 (82–96) | 60–75 | +17 |
| Glacia · all weak types · full advice · 3-4 below | 57 (44–68) | 25–40 | +17 |
| Winona · all neutral types · full advice · 1-2 below | 96 (92–98) | 68–80 | +16 |
| Rival Rustboro · all weak types · full advice · 1-2 below | 75 (66–82) | 45–60 | +15 |
| Phoebe · all neutral types · partial advice · 3-4 below | 80 (73–86) | 50–65 | +15 |
| Winona · all weak types · no advice · 1-2 below | 30 (21–41) | 45–60 | -15 |
| all bosses · all weak types · no advice · 3-4 below | 24 (23–27) | 0–10 | +14 |
| Norman · all neutral types · partial advice · 3-4 below | 36 (30–42) | 50–65 | -14 |
| Wallace · all weak types · full advice · 1-2 below | 74 (65–82) | 45–60 | +14 |
| Wally Mauville · all weak types · no advice · 3-4 below | 11 (6–19) | 25–40 | -14 |
| Brawly · all neutral types · full advice · 3-4 below | 51 (44–59) | 65–80 | -14 |
| all bosses · all neutral types · no advice · 3-4 below | 49 (47–50) | 20–35 | +14 |
| Drake · all strong types · no advice · 3-4 below | 94 (88–97) | 65–80 | +14 |
| Norman · all neutral types · no advice · 1-2 below | 55 (48–61) | 68–80 | -13 |
| Rival Ever Grande · all weak types · full advice · 3-4 below | 53 (44–62) | 25–40 | +13 |
| Tate and Liza · all weak types · no advice · 1-2 below | 32 (21–44) | 45–60 | -13 |
| Glacia · all weak types · full advice · 1-2 below | 73 (61–83) | 45–60 | +13 |
| all bosses · all strong types · no advice · 1-2 below | 88 (87–89) | 60–75 | +13 |
| Wallace · all neutral types · full advice · 3-4 below | 78 (70–84) | 50–65 | +13 |
| Glacia · all strong types · no advice · 3-4 below | 92 (85–97) | 65–80 | +12 |
| Glacia · all strong types · partial advice · 3-4 below | 92 (85–97) | 65–80 | +12 |
| Phoebe · all weak types · full advice · at ace level | 48 (37–58) | 60–75 | -12 |

55 more in `report.csv`.

### Boss x type cells, the breakdown

Of 3,255 measured boss x type cells with a band: 0 within, 219 below, 192 above, 2844 too few fights to say, 0 incomplete.

| cell | rate | band | points |
|---|---|---|---|
| Rival Route 103 · Fighting (neutral) · no advice · 1-2 below | 0 (0–66) | 68–80 | -68 |
| Brawly · Fire (neutral, unsure) · full advice · 3-4 below | 0 (0–16) | 65–80 | -65 |
| Roxanne · Dragon (neutral) · full advice · 3-4 below | 5 (1–24) | 65–80 | -60 |
| Winona · Grass (weak) · partial advice · at ace level | 5 (1–24) | 60–75 | -55 |
| Rival Route 119 · Bug (neutral) · full advice · 1-2 below | 15 (5–36) | 68–80 | -53 |
| Brawly · Fire (neutral, unsure) · partial advice · 3-4 below | 0 (0–16) | 50–65 | -50 |
| Rival Rustboro · Flying (weak, unsure) · full advice · 3-4 below | 90 (70–97) | 25–40 | +50 |
| Drake · Fighting (weak) · full advice · 3-4 below | 90 (70–97) | 25–40 | +50 |
| Roxanne · Dragon (neutral) · partial advice · 3-4 below | 0 (0–16) | 50–65 | -50 |
| Sidney · Dark (weak, unsure) · full advice · 3-4 below | 90 (70–97) | 25–40 | +50 |
| Wally Mauville · Psychic (weak) · partial advice · at ace level | 10 (3–30) | 60–75 | -50 |
| Wattson · Water (strong, unsure) · full advice · 3-4 below | 30 (15–52) | 80–90 | -50 |
| Brawly · Water (neutral) · partial advice · 3-4 below | 5 (1–24) | 50–65 | -45 |
| Flannery · Fire (neutral, unsure) · no advice · 3-4 below | 5 (1–24) | 50–65 | -45 |
| Roxanne · Fighting (neutral, unsure) · no advice · 3-4 below | 80 (58–92) | 20–35 | +45 |
| Roxanne · Flying (neutral) · partial advice · 3-4 below | 5 (1–24) | 50–65 | -45 |
| Roxanne · Rock (neutral, unsure) · full advice · 3-4 below | 20 (8–42) | 65–80 | -45 |
| Wally Mauville · Grass (weak) · no advice · at ace level | 15 (5–36) | 60–75 | -45 |
| Wally Mauville · Grass (weak) · no advice · 1-2 below | 0 (0–16) | 45–60 | -45 |
| Wally Mauville · Grass (weak) · partial advice · 1-2 below | 0 (0–16) | 45–60 | -45 |
| Wally Mauville · Psychic (weak) · full advice · at ace level | 15 (5–36) | 60–75 | -45 |
| Wally Mauville · Psychic (weak) · full advice · 1-2 below | 0 (0–16) | 45–60 | -45 |
| Wally Mauville · Psychic (weak) · no advice · at ace level | 15 (5–36) | 60–75 | -45 |
| Wally Mauville · Psychic (weak) · no advice · 1-2 below | 0 (0–16) | 45–60 | -45 |
| Wally Mauville · Psychic (weak) · partial advice · 1-2 below | 0 (0–16) | 45–60 | -45 |
| Wattson · Grass (weak) · full advice · 1-2 below | 15 (5–36) | 60–75 | -45 |
| Winona · Grass (weak) · no advice · at ace level | 15 (5–36) | 60–75 | -45 |
| Winona · Grass (weak) · partial advice · 1-2 below | 0 (0–16) | 45–60 | -45 |
| Rival Route 119 · Fighting (neutral, unsure) · partial advice · 1-2 below | 25 (11–47) | 68–80 | -43 |
| Drake · Fire (neutral) · full advice · at ace level | 35 (18–57) | 78–88 | -43 |
| Roxanne · Flying (neutral) · partial advice · 1-2 below | 25 (11–47) | 68–80 | -43 |
| Wally Victory Road · Water (neutral, unsure) · no advice · 1-2 below | 25 (11–47) | 68–80 | -43 |
| Brawly · Fire (neutral, unsure) · full advice · 1-2 below | 40 (22–61) | 80–90 | -40 |
| Brawly · Poison (weak) · full advice · 3-4 below | 0 (0–16) | 40–60 | -40 |
| Rival Ever Grande · Electric (weak) · full advice · 3-4 below | 80 (58–92) | 25–40 | +40 |
| Rival Lilycove · Steel (weak) · partial advice · at ace level | 20 (8–42) | 60–75 | -40 |
| Drake · Fighting (weak) · full advice · 1-2 below | 100 (84–100) | 45–60 | +40 |
| Drake · Water (weak) · full advice · 3-4 below | 80 (58–92) | 25–40 | +40 |
| Flannery · Normal (strong, unsure) · no advice · 3-4 below | 25 (11–47) | 65–80 | -40 |
| Flannery · Rock (neutral, unsure) · partial advice · 3-4 below | 10 (3–30) | 50–65 | -40 |

371 more in `report.csv`.

## Intended extremes

The corners the owner meant to be extreme: a rate there is no fault while it is in its band.

| corner | band | all bosses | boss × type cells |
|---|---|---|---|
| strong · full advice · at ace level | 95–100 | 95 (95–96) too few fights | 3 below, 109 too few fights to say |
| weak · no advice · 3-4 below | 0–10 | 24 (23–27) **above +14** | 1 above, 8 below, 79 too few fights to say |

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
