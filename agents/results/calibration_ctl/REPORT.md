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

Of 542 measured pooled cells with a band: 67 within, 146 below, 202 above, 127 too few fights to say, 0 incomplete.

| cell | rate | band | points |
|---|---|---|---|
| Brawly · all strong types · full advice · 3-4 below | 21 (17–25) | 80–90 | -59 |
| Brawly · all strong types · partial advice · 3-4 below | 10 (7–13) | 65–80 | -55 |
| Rival Route 110 · all strong types · no advice · 3-4 below | 16 (13–19) | 65–80 | -49 |
| Tate and Liza · all weak types · full advice · 3-4 below | 86 (81–90) | 25–40 | +46 |
| Rival Route 110 · all strong types · no advice · 1-2 below | 36 (32–41) | 80–90 | -44 |
| Brawly · all strong types · partial advice · 1-2 below | 36 (32–41) | 80–90 | -44 |
| Winona · all weak types · full advice · 3-4 below | 83 (78–88) | 25–40 | +43 |
| Rival Route 110 · all strong types · partial advice · 3-4 below | 22 (19–26) | 65–80 | -43 |
| Rival Route 110 · all strong types · full advice · 3-4 below | 25 (22–29) | 65–80 | -40 |
| Rival Lilycove · all strong types · no advice · 3-4 below | 27 (21–34) | 65–80 | -38 |
| Glacia · all weak types · full advice · 3-4 below | 78 (69–84) | 25–40 | +38 |
| Tate and Liza · all weak types · partial advice · 3-4 below | 77 (71–82) | 25–40 | +37 |
| Rival Route 110 · all strong types · partial advice · 1-2 below | 44 (40–49) | 80–90 | -36 |
| Rival Route 110 · all neutral types · partial advice · 1-2 below | 32 (26–39) | 68–80 | -36 |
| Rival Route 110 · all neutral types · no advice · 3-4 below | 14 (11–19) | 50–65 | -36 |
| Rival Route 110 · all neutral types · no advice · 1-2 below | 33 (26–40) | 68–80 | -35 |
| Glacia · all weak types · partial advice · 3-4 below | 75 (67–82) | 25–40 | +35 |
| Juan · all weak types · full advice · 3-4 below | 75 (70–79) | 25–40 | +35 |
| Brawly · all strong types · no advice · 1-2 below | 26 (22–30) | 60–75 | -34 |
| Tate and Liza · all weak types · full advice · 1-2 below | 94 (90–96) | 45–60 | +34 |
| Rival Route 110 · all neutral types · partial advice · 3-4 below | 16 (11–22) | 50–65 | -34 |
| Brawly · all neutral types · full advice · 3-4 below | 32 (25–39) | 65–80 | -33 |
| Flannery · all weak types · full advice · 1-2 below | 93 (89–96) | 45–60 | +33 |
| Drake · all weak types · full advice · 3-4 below | 73 (70–76) | 25–40 | +33 |
| Roxanne · all strong types · partial advice · 3-4 below | 32 (28–36) | 65–80 | -33 |
| Flannery · all weak types · full advice · 3-4 below | 72 (66–77) | 25–40 | +32 |
| Rival Route 110 · all strong types · full advice · 1-2 below | 48 (44–53) | 80–90 | -32 |
| Rival Route 110 · all strong types · no advice · at ace level | 56 (52–61) | 88–95 | -32 |
| Rival Route 110 · all neutral types · full advice · 3-4 below | 19 (14–25) | 50–65 | -31 |
| Wallace · all weak types · full advice · 3-4 below | 71 (65–76) | 25–40 | +31 |
| Rival Route 119 · all neutral types · full advice · 3-4 below | 20 (18–23) | 50–65 | -30 |
| Winona · all weak types · full advice · 1-2 below | 90 (85–93) | 45–60 | +30 |
| Roxanne · all strong types · full advice · 3-4 below | 51 (46–55) | 80–90 | -29 |
| Rival Route 119 · all neutral types · partial advice · 3-4 below | 21 (18–23) | 50–65 | -29 |
| Rival Lilycove · all strong types · no advice · 1-2 below | 51 (44–58) | 80–90 | -29 |
| Brawly · all strong types · no advice · 3-4 below | 6 (4–9) | 35–50 | -29 |
| Tate and Liza · all weak types · partial advice · 1-2 below | 89 (84–92) | 45–60 | +29 |
| Rival Route 110 · all neutral types · full advice · 1-2 below | 39 (33–47) | 68–80 | -29 |
| Rival Route 119 · all neutral types · no advice · 3-4 below | 22 (19–24) | 50–65 | -28 |
| Rival Route 119 · all neutral types · partial advice · 1-2 below | 40 (37–43) | 68–80 | -28 |

308 more in `report.csv`.

### Boss x type cells, the breakdown

Of 3,265 measured boss x type cells with a band: 28 within, 787 below, 1036 above, 1414 too few fights to say, 0 incomplete.

| cell | rate | band | points |
|---|---|---|---|
| Rival Route 103 · Fire (strong, unsure) · no advice · at ace level | 0 (0–56) | 88–95 | -88 |
| Brawly · Poison (strong, unsure) · full advice · 1-2 below | 5 (2–14) | 90–97 | -85 |
| Brawly · Poison (strong, unsure) · full advice · 3-4 below | 0 (0–6) | 80–90 | -80 |
| Rival Route 103 · Fire (strong, unsure) · no advice · 1-2 below | 0 (0–66) | 80–90 | -80 |
| Rival Route 103 · Poison (strong, unsure) · no advice · 1-2 below | 0 (0–66) | 80–90 | -80 |
| Brawly · Poison (strong, unsure) · partial advice · 1-2 below | 5 (2–14) | 80–90 | -75 |
| Roxanne · Fighting (strong, unsure) · full advice · 3-4 below | 7 (3–16) | 80–90 | -73 |
| Roxanne · Grass (strong, unsure) · full advice · 3-4 below | 8 (4–18) | 80–90 | -72 |
| Brawly · Normal (strong, unsure) · full advice · 3-4 below | 10 (5–20) | 80–90 | -70 |
| Rival Route 110 · Grass (neutral, unsure) · no advice · at ace level | 8 (4–16) | 78–88 | -70 |
| Rival Route 103 · Fighting (neutral) · no advice · 1-2 below | 0 (0–66) | 68–80 | -68 |
| Brawly · Ground (strong) · full advice · 3-4 below | 13 (7–24) | 80–90 | -67 |
| Brawly · Dark (strong, unsure) · full advice · 3-4 below | 15 (8–26) | 80–90 | -65 |
| Brawly · Poison (strong, unsure) · partial advice · 3-4 below | 0 (0–6) | 65–80 | -65 |
| Rival Route 110 · Ghost (strong, unsure) · full advice · 1-2 below | 15 (8–26) | 80–90 | -65 |
| Rival Route 110 · Steel (strong, unsure) · no advice · 3-4 below | 0 (0–6) | 65–80 | -65 |
| Rival Route 110 · Grass (neutral, unsure) · partial advice · 1-2 below | 3 (1–11) | 68–80 | -65 |
| Rival Route 110 · Steel (strong, unsure) · full advice · 3-4 below | 2 (0–9) | 65–80 | -63 |
| Rival Route 110 · Steel (strong, unsure) · partial advice · 3-4 below | 2 (0–9) | 65–80 | -63 |
| Roxanne · Rock (neutral, unsure) · full advice · 3-4 below | 2 (0–9) | 65–80 | -63 |
| Brawly · Fighting (strong, unsure) · full advice · 3-4 below | 17 (9–28) | 80–90 | -63 |
| Rival Route 110 · Steel (strong, unsure) · full advice · 1-2 below | 17 (9–28) | 80–90 | -63 |
| Rival Route 110 · Steel (strong, unsure) · no advice · 1-2 below | 17 (9–28) | 80–90 | -63 |
| Brawly · Poison (strong, unsure) · partial advice · at ace level | 25 (16–37) | 88–95 | -63 |
| Rival Route 110 · Grass (neutral, unsure) · no advice · 1-2 below | 5 (2–14) | 68–80 | -63 |
| Rival Route 110 · Grass (neutral, unsure) · partial advice · at ace level | 15 (8–26) | 78–88 | -63 |
| Rival Route 119 · Grass (neutral, unsure) · full advice · at ace level | 15 (8–26) | 78–88 | -63 |
| Brawly · Rock (strong, unsure) · full advice · 3-4 below | 18 (11–30) | 80–90 | -62 |
| Rival Route 110 · Ghost (strong, unsure) · no advice · 1-2 below | 18 (11–30) | 80–90 | -62 |
| Rival Route 110 · Ghost (strong, unsure) · partial advice · 1-2 below | 18 (11–30) | 80–90 | -62 |
| Roxanne · Electric (strong, unsure) · full advice · 3-4 below | 18 (11–30) | 80–90 | -62 |
| Brawly · Normal (strong, unsure) · partial advice · 3-4 below | 3 (1–11) | 65–80 | -62 |
| Rival Route 119 · Grass (neutral, unsure) · full advice · 1-2 below | 7 (3–16) | 68–80 | -61 |
| Rival Route 119 · Grass (neutral, unsure) · partial advice · 1-2 below | 7 (3–16) | 68–80 | -61 |
| Brawly · Dark (strong, unsure) · partial advice · 1-2 below | 20 (12–32) | 80–90 | -60 |
| Brawly · Dark (strong, unsure) · partial advice · 3-4 below | 5 (2–14) | 65–80 | -60 |
| Brawly · Ground (strong) · partial advice · 3-4 below | 5 (2–14) | 65–80 | -60 |
| Rival Route 110 · Ghost (strong, unsure) · full advice · 3-4 below | 5 (2–14) | 65–80 | -60 |
| Tate and Liza · Poison (weak, unsure) · full advice · 3-4 below | 100 (94–100) | 25–40 | +60 |
| Brawly · Fighting (strong, unsure) · partial advice · 3-4 below | 7 (3–16) | 65–80 | -58 |

1783 more in `report.csv`.

## Intended extremes

The corners the owner meant to be extreme: a rate there is no fault while it is in its band.

| corner | band | all bosses | boss × type cells |
|---|---|---|---|
| strong · full advice · at ace level | 95–100 | 91 (90–91) **below -4** | 10 above, 15 below, 59 too few fights to say, 4 within |
| weak · no advice · 3-4 below | 0–10 | 32 (31–33) **above +22** | 18 above, 13 below, 42 too few fights to say, 9 within |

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
