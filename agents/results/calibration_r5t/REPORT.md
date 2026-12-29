# Calibration: the simulator against the owner's bands

Made by `agents/sim/calibration/report.py` from 18 CSV files, 33,300 fights counted. Bands given by the owner, Dec 28 (`targets.json`). Rates are first-try wins in percent, brackets the 95% interval.

## What these numbers are

- **historical**: the owner's tables (`baseline_r5t_grid.csv`, `baseline_r5t_bosses.csv`), 50 fights a type and boss.
- **measured**: fights in the files given to this run.
- **predicted**: none. Nothing here is worked out from other rates.
- **These files are the run the owner's tables were made from**: all 378 as-played cells are equal. So "now" is the same measurement as "then", not a second one.
- Configurations: `r5t`. Cells of two are never added.

## Out of band, worst first

**Nothing has been measured against a band yet.** A band belongs to a level against the boss's ace, and these fights were at the levels players arrived with. All the cells with a band are "not measured" (`TABLES.md`).

## Intended extremes

The corners the owner meant to be extreme: a rate there is no fault while it is in its band.

| corner | band | all bosses | boss × type cells |
|---|---|---|---|
| strong · full advice · at ace level | 95–100 | not measured | not measured |
| weak · no advice · 3-4 below | 0–10 | not measured | not measured |

## Matchups (preliminary)

From the historical grid (50 fights a cell), the classes the bands are read with: of 378 boss × type cells 94 strong (67 unsure), 199 neutral (143 unsure), 85 weak (54 unsure). Unsure: the cell's own interval reaches across the 10-point line.

No cell has been read again: that takes 250 or more as-played fights for the boss and type, and all 18 types of the boss.

## As players arrived, all types (no band applies)

Real: the players' first tries. Then: the historical tables. Now, full and none: measured. No partial advice has been fought at these levels unless a number stands there.

| boss | real | as played then | as played now | full | partial | none |
|---|---|---|---|---|---|---|
| Rival Route 103 | 78 (65–87) | 90 (88–91) | 90 (88–91) | does not exist | does not exist | not measured |
| Roxanne | 67 (53–78) | 68 (65–71) | 68 (65–71) | 87 (84–89) | not measured | 58 (55–61) |
| Rival Rustboro | 64 (50–76) | 76 (73–78) | 76 (73–78) | not measured | not measured | not measured |
| Brawly | 67 (53–78) | 54 (51–58) | 54 (51–58) | 78 (75–80) | not measured | 49 (46–52) |
| Rival Route 110 | 31 (21–45) | 61 (57–64) | 61 (57–64) | not measured | not measured | not measured |
| Wally Mauville | 59 (46–71) | 63 (59–66) | 63 (59–66) | not measured | not measured | not measured |
| Wattson | 74 (61–84) | 72 (69–75) | 72 (69–75) | 82 (79–84) | not measured | 62 (59–65) |
| Flannery | 54 (41–66) | 56 (53–59) | 56 (53–59) | 71 (68–74) | not measured | 53 (49–56) |
| Norman | 61 (48–73) | 72 (69–75) | 72 (69–75) | 87 (84–89) | not measured | 72 (69–75) |
| Rival Route 119 | 98 (90–100) | 97 (95–98) | 97 (95–98) | not measured | not measured | not measured |
| Winona | 78 (65–87) | 71 (67–73) | 71 (67–73) | 91 (89–93) | not measured | 68 (65–71) |
| Rival Lilycove | 62 (39–82) | 75 (72–77) | 75 (72–77) | not measured | not measured | not measured |
| Tate and Liza | 74 (61–84) | 81 (78–83) | 81 (78–83) | 92 (90–93) | not measured | 81 (79–84) |
| Juan | 75 (62–85) | 70 (67–73) | 70 (67–73) | 87 (85–89) | not measured | 72 (69–75) |
| Wally Victory Road | 92 (82–97) | 94 (92–95) | 94 (92–95) | not measured | not measured | not measured |
| Rival Ever Grande | 92 (82–97) | 82 (80–85) | 82 (80–85) | not measured | not measured | not measured |
| Sidney | 83 (71–91) | 89 (87–91) | 89 (87–91) | not measured | not measured | not measured |
| Phoebe | 94 (85–98) | 90 (88–92) | 90 (88–92) | not measured | not measured | not measured |
| Glacia | 96 (87–99) | 92 (90–93) | 92 (90–93) | not measured | not measured | not measured |
| Drake | 89 (77–95) | 89 (87–91) | 89 (87–91) | not measured | not measured | not measured |
| Wallace | 91 (80–96) | 88 (86–90) | 88 (86–90) | not measured | not measured | not measured |
| All bosses |  | 78 (77–78) | 78 (77–78) | 84 (83–85) incomplete: 144 of 360 cells | not measured | 64 (63–66) incomplete: 144 of 378 cells |

## The hardest boss × type cells as players arrived (as played)

Cells have 50 fights each: read the intervals.

| cell | rate |
|---|---|
| Wally Mauville · Psychic | 4 (1–13) |
| Rival Rustboro · Fairy | 14 (7–26) |
| Rival Route 110 · Flying | 14 (7–26) |
| Brawly · Dragon | 16 (8–29) |
| Roxanne · Fire | 18 (10–31) |
| Brawly · Grass | 20 (11–33) |
| Wally Mauville · Poison | 20 (11–33) |
| Brawly · Fire | 22 (13–35) |
| Rival Route 110 · Bug | 22 (13–35) |
| Flannery · Ice | 24 (14–37) |

## Files

`report.csv` and `report.json` (every cell), `dashboard.csv`, `matchups.csv`, `TABLES.md` (the 27 cells for each boss).
- As played · levels players arrived with: [PNG](heatmap_as_played_arrived.png), [SVG](heatmap_as_played_arrived.svg)
- Full advice · levels players arrived with: [PNG](heatmap_full_arrived.png), [SVG](heatmap_full_arrived.svg)
- No advice · levels players arrived with: [PNG](heatmap_none_arrived.png), [SVG](heatmap_none_arrived.svg)
- Through the story · levels players arrived with: [PNG](difficulty_arrived.png), [SVG](difficulty_arrived.svg)
