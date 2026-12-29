# What each switch moved

Made by `agents/sim/calibration/levers.py`: 17 what-if runs beside the game as it is (configuration `12abda0099dc`). Matchup classes: from the measured run's fights without advice (the owner's choice, Dec 29; `matchups_measured.csv`). Rates are first-try wins in percent; a change is the rate with the switch minus without, in points.

- Every rate and change is measured. **Calculated**: a mean (of the changes of the cells counted), the distance to the bands (the sum, over those cells, of how many points each measured rate is outside its band) and the share of it closed.
- Counted: each boss's pooled cells (boss × matchup class × advice × level step) fought on both sides with 50 fights or more and every type. "All bosses" cells are in `levers.csv` only.
- "In the band" is the measured rate; `before_status` and `after_status` in `levers.csv` say whether its interval settles that. A change can be told when its 95% interval leaves out 0.
- Two switches may have been fought on different cells: compare the counts before the shares.
- 930 rows left out: base: a level no team can stand at (impossible).
- 85,761 rows left out: variants: a level no team can stand at (impossible).
- 5 rows left out: variants: no result (a timeout or a fault).

## The runs

| switch | levers | configuration | fights | cells read by pairs | as two samples |
|---|---|---|---|---|---|
| advice_no_tm | `advised_tm=0` | `1995652802bc` | 43,200 | 2,538 | 0 |
| advice_one | `advised=1` | `85e1ac70232b` | 43,200 | 2,538 | 0 |
| boss_no_items | `boss_items=0` | `61d635cff6de` | 64,950 | 3,816 | 0 |
| boss_no_relief | `boss_relief=0` | `92cdefdbbeac` | 65,169 | 3,816 | 0 |
| boss_one_fewer | `boss_size=-1` | `0354e4f88261` | 64,800 | 3,807 | 0 |
| boss_own_first_two | `boss_pair=0` | `27e17eed0f54` | 64,950 | 3,816 | 0 |
| boss_plain | `boss_ai=plain` | `94e33bc38cac` | 64,950 | 3,816 | 0 |
| boss_sharp | `boss_ai=sharp` | `f683083c4171` | 64,950 | 3,816 | 0 |
| boss_soft_pair | `boss_pair=2` | `27764ddefc5b` | 42,120 | 2,484 | 0 |
| boss_spread_far | `boss_spread=-2` | `e02dcd5abdce` | 64,800 | 3,807 | 0 |
| boss_spread_near | `boss_spread=2` | `ea492d50acec` | 64,798 | 3,807 | 0 |
| catch_earlier | `catch=-1` | `6d2b92635ad3` | 61,559 | 3,618 | 0 |
| catch_later | `catch=1` | `fd0495d83506` | 42,270 | 2,493 | 0 |
| combined_1 | `boss_ai=sharp boss_pair=0 boss_spread=4 | boss_ai=sharp boss_spread=4 | boss_pair=0 | boss_pair=0 boss_spread=4 | boss_relief=0 boss_spread=4 | boss_size=-1 | boss_size=-1 boss_spread=-2 | boss_spread=-2 | boss_spread=2 | boss_spread=4` | `ae65333a2a16` | 64,950 | 3,816 | 0 |
| combined_2 | `boss_ai=plain | boss_ai=sharp | boss_ai=sharp boss_spread=4 | boss_items=0 | boss_pair=0 | boss_pair=0 boss_spread=4 | boss_relief=0 | boss_size=-1 boss_spread=-1 | boss_size=-1 boss_spread=-2 | boss_spread=1 | boss_spread=2 | boss_spread=4` | `04953dc8aa6e` | 64,950 | 3,816 | 0 |
| tm_move_more | `tm_moves=1` | `39b3283ae6fb` | 64,948 | 3,816 | 0 |
| tms_later | `tms=1` | `7600f869e56f` | 42,270 | 2,493 | 0 |

## Every switch, all its cells

| switch | cells | can be told | mean change (calculated) | most | brought in | jumped past | thrown out | distance to the bands (calculated) | closed (calculated) |
|---|---|---|---|---|---|---|---|---|---|
| advice_no_tm | 360 | 90 | -4 | -31 | 10 | 4 | 13 | 3501 → 3638 | -4% |
| advice_one | 360 | 63 | -2 | -22 | 14 | 1 | 9 | 3501 → 3380 | 3% |
| boss_no_items | 542 | 209 | +6 | +32 | 27 | 8 | 51 | 4847 → 5579 | -15% |
| boss_no_relief | 542 | 79 | -1 | -30 | 19 | 6 | 15 | 4847 → 4954 | -2% |
| boss_one_fewer | 540 | 297 | +9 | +34 | 58 | 18 | 74 | 4819 → 5001 | -4% |
| boss_own_first_two | 542 | 89 | 0 | -27 | 33 | 1 | 14 | 4847 → 4412 | 9% |
| boss_plain | 542 | 438 | +19 | +55 | 46 | 102 | 109 | 4847 → 7841 | -62% |
| boss_sharp | 542 | 73 | -2 | -32 | 16 | 5 | 18 | 4847 → 5188 | -7% |
| boss_soft_pair | 351 | 162 | +8 | +44 | 19 | 18 | 53 | 2774 → 3852 | -39% |
| boss_spread_far | 540 | 266 | +8 | +30 | 49 | 12 | 56 | 4819 → 4831 | -0% |
| boss_spread_near | 540 | 297 | -9 | -35 | 57 | 15 | 56 | 4819 → 6396 | -33% |
| catch_earlier | 513 | 46 | -1 | -20 | 5 | 3 | 12 | 4680 → 5016 | -7% |
| catch_later | 353 | 34 | +1 | +18 | 8 | 0 | 5 | 3531 → 3465 | 2% |
| combined_1 | 542 | 335 | -2 | -45 | 123 | 66 | 50 | 4847 → 2542 | 48% |
| combined_2 | 542 | 289 | +2 | +46 | 147 | 25 | 31 | 4847 → 1735 | 64% |
| tm_move_more | 542 | 136 | +4 | +28 | 29 | 0 | 25 | 4847 → 4416 | 9% |
| tms_later | 353 | 16 | 0 | +10 | 2 | 0 | 2 | 3531 → 3552 | -1% |

## advice_no_tm

Picture: [PNG](lever_advice_no_tm.png), [SVG](lever_advice_no_tm.svg)

### By boss

| boss | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| Roxanne | 18 | 16 | -14 | -31 | Roxanne · strong types · full advice · 3-4 below |
| Rival Rustboro | 18 | 8 | -7 | -21 | Rival Rustboro · weak types · full advice · 3-4 below |
| Brawly | 18 | 13 | -10 | -26 | Brawly · weak types · full advice · 1-2 below |
| Rival Route 110 | 18 | 2 | -3 | -15 | Rival Route 110 · weak types · full advice · at ace level |
| Wally Mauville | 18 | 2 | -1 | -9 | Wally Mauville · weak types · full advice · 1-2 below |
| Wattson | 18 | 5 | -6 | -14 | Wattson · neutral types · full advice · 3-4 below |
| Flannery | 18 | 2 | -2 | -14 | Flannery · weak types · full advice · 1-2 below |
| Norman | 18 | 8 | -6 | -17 | Norman · neutral types · full advice · 3-4 below |
| Rival Route 119 | 18 | 3 | -3 | -11 | Rival Route 119 · strong types · full advice · 1-2 below |
| Winona | 18 | 8 | -6 | -19 | Winona · weak types · full advice · 3-4 below |
| Rival Lilycove | 18 | 5 | -2 | -16 | Rival Lilycove · weak types · full advice · at ace level |
| Tate and Liza | 18 | 2 | -3 | -9 | Tate and Liza · neutral types · full advice · 3-4 below |
| Juan | 18 | 3 | -4 | -14 | Juan · neutral types · full advice · 3-4 below |
| Wally Victory Road | 18 | 0 | 0 | +7 | Wally Victory Road · weak types · full advice · 3-4 below |
| Rival Ever Grande | 18 | 0 | 0 | -7 | Rival Ever Grande · neutral types · full advice · 3-4 below |
| Sidney | 18 | 2 | -1 | -12 | Sidney · weak types · partial advice · at ace level |
| Phoebe | 18 | 2 | -2 | -9 | Phoebe · weak types · partial advice · 1-2 below |
| Glacia | 18 | 3 | -3 | -15 | Glacia · weak types · full advice · 1-2 below |
| Drake | 18 | 1 | +2 | +11 | Drake · weak types · full advice · 1-2 below |
| Wallace | 18 | 5 | -4 | -17 | Wallace · weak types · full advice · 1-2 below |

### By advice

| advice | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| full advice | 180 | 60 | -5 | -31 | Roxanne · strong types · full advice · 3-4 below |
| partial advice | 180 | 30 | -2 | -13 | Roxanne · weak types · partial advice · 1-2 below |

### By level step

| level step | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| At ace level | 120 | 25 | -3 | -18 | Roxanne · weak types · full advice · at ace level |
| 1-2 below | 120 | 35 | -4 | -28 | Roxanne · weak types · full advice · 1-2 below |
| 3-4 below | 120 | 30 | -4 | -31 | Roxanne · strong types · full advice · 3-4 below |

### By matchup class

| matchup class | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| strong | 120 | 19 | -2 | -31 | Roxanne · strong types · full advice · 3-4 below |
| neutral | 120 | 35 | -4 | -26 | Brawly · neutral types · full advice · 1-2 below |
| weak | 120 | 36 | -5 | -28 | Roxanne · weak types · full advice · 1-2 below |

### Out-of-band cells brought into the band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Rival Rustboro · weak types · full advice · 3-4 below | 52 (42–62) | 31 (23–41) | -21 (-31 to -11) | 25–40 |
| Norman · weak types · full advice · 3-4 below | 47 (35–59) | 30 (20–43) | -17 (-30 to -3) | 25–40 |
| Rival Rustboro · neutral types · full advice · 3-4 below | 66 (55–76) | 50 (39–61) | -16 (-28 to -4) | 50–65 |
| Rival Rustboro · weak types · full advice · 1-2 below | 75 (66–82) | 59 (49–68) | -16 (-27 to -5) | 45–60 |
| Norman · weak types · full advice · at ace level | 87 (76–93) | 73 (61–83) | -13 (-24 to -7) | 60–75 |
| Wallace · weak types · full advice · at ace level | 88 (80–93) | 75 (66–82) | -13 (-22 to -5) | 60–75 |
| Juan · neutral types · full advice · 1-2 below | 92 (88–95) | 80 (74–85) | -12 (-18 to -7) | 68–80 |
| Norman · strong types · full advice · 3-4 below | 88 (78–93) | 76 (66–84) | -11 (-23 to 0) | 65–80 |
| Rival Rustboro · weak types · full advice · at ace level | 85 (77–91) | 74 (65–82) | -11 (-21 to -2) | 60–75 |
| Roxanne · neutral types · partial advice · at ace level | 90 (84–94) | 82 (75–87) | -8 (-14 to -4) | 78–88 |

### Cells that jumped past their band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Roxanne · weak types · full advice · 1-2 below | 78 (69–84) | 50 (41–59) | -28 (-37 to -19) | 60–75 |
| Roxanne · strong types · full advice · 1-2 below | 98 (91–99) | 71 (61–80) | -26 (-37 to -18) | 90–97 |
| Rival Rustboro · neutral types · full advice · 1-2 below | 84 (74–90) | 65 (54–75) | -19 (-29 to -12) | 68–80 |
| Roxanne · weak types · full advice · at ace level | 92 (86–96) | 74 (66–81) | -18 (-26 to -12) | 75–85 |

### In-band cells thrown out

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Roxanne · weak types · full advice · 3-4 below | 45 (36–54) | 26 (19–34) | -19 (-28 to -11) | 40–60 |
| Norman · neutral types · full advice · 3-4 below | 61 (55–68) | 45 (38–51) | -17 (-24 to -10) | 50–65 |
| Brawly · weak types · full advice · at ace level | 76 (67–83) | 60 (50–69) | -16 (-25 to -8) | 75–85 |
| Roxanne · weak types · partial advice · 1-2 below | 52 (43–60) | 38 (30–47) | -13 (-21 to -7) | 45–60 |
| Sidney · weak types · partial advice · at ace level | 65 (52–76) | 53 (41–65) | -12 (-24 to -1) | 60–75 |
| Wattson · neutral types · full advice · 1-2 below | 81 (73–87) | 70 (61–77) | -11 (-20 to -2) | 80–90 |
| Roxanne · strong types · partial advice · 1-2 below | 84 (74–90) | 74 (63–82) | -10 (-20 to -2) | 80–90 |
| Roxanne · weak types · partial advice · 3-4 below | 25 (18–33) | 16 (10–23) | -9 (-16 to -4) | 25–40 |
| Rival Rustboro · strong types · full advice · 1-2 below | 84 (78–89) | 75 (68–81) | -9 (-15 to -4) | 80–90 |
| Phoebe · weak types · partial advice · 1-2 below | 45 (35–56) | 36 (27–47) | -9 (-18 to -2) | 45–60 |
| Wattson · neutral types · full advice · at ace level | 95 (90–98) | 87 (79–92) | -8 (-15 to -3) | 88–95 |
| Roxanne · strong types · full advice · at ace level | 100 (95–100) | 92 (85–97) | -8 (-15 to -3) | 95–100 |
| Roxanne · neutral types · full advice · at ace level | 92 (87–95) | 85 (79–90) | -7 (-13 to -1) | 88–95 |

## advice_one

Picture: [PNG](lever_advice_one.png), [SVG](lever_advice_one.svg)

### By boss

| boss | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| Roxanne | 18 | 9 | -6 | -20 | Roxanne · strong types · full advice · 3-4 below |
| Rival Rustboro | 18 | 4 | -3 | -22 | Rival Rustboro · weak types · full advice · 3-4 below |
| Brawly | 18 | 6 | -6 | -19 | Brawly · weak types · full advice · 1-2 below |
| Rival Route 110 | 18 | 3 | -1 | -18 | Rival Route 110 · weak types · full advice · at ace level |
| Wally Mauville | 18 | 2 | +1 | +10 | Wally Mauville · neutral types · full advice · 1-2 below |
| Wattson | 18 | 2 | -4 | -11 | Wattson · weak types · full advice · at ace level |
| Flannery | 18 | 3 | -3 | -21 | Flannery · weak types · full advice · 1-2 below |
| Norman | 18 | 3 | -4 | -19 | Norman · neutral types · full advice · 3-4 below |
| Rival Route 119 | 18 | 4 | -1 | -22 | Rival Route 119 · weak types · full advice · at ace level |
| Winona | 18 | 4 | -3 | -14 | Winona · neutral types · full advice · 3-4 below |
| Rival Lilycove | 18 | 2 | -3 | -10 | Rival Lilycove · weak types · partial advice · 3-4 below |
| Tate and Liza | 18 | 3 | -2 | -13 | Tate and Liza · weak types · full advice · 1-2 below |
| Juan | 18 | 5 | -5 | -14 | Juan · neutral types · full advice · 3-4 below |
| Wally Victory Road | 18 | 2 | +1 | -13 | Wally Victory Road · neutral types · full advice · 3-4 below |
| Rival Ever Grande | 18 | 2 | -1 | -15 | Rival Ever Grande · weak types · full advice · 1-2 below |
| Sidney | 18 | 1 | 0 | +8 | Sidney · strong types · full advice · at ace level |
| Phoebe | 18 | 2 | +3 | +16 | Phoebe · weak types · full advice · 1-2 below |
| Glacia | 18 | 2 | -1 | -12 | Glacia · weak types · partial advice · 1-2 below |
| Drake | 18 | 4 | 0 | +20 | Drake · neutral types · full advice · 1-2 below |
| Wallace | 18 | 0 | -2 | -7 | Wallace · weak types · full advice · 3-4 below |

### By advice

| advice | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| full advice | 180 | 44 | -3 | -22 | Rival Route 119 · weak types · full advice · at ace level |
| partial advice | 180 | 19 | -1 | -12 | Juan · weak types · partial advice · at ace level |

### By level step

| level step | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| At ace level | 120 | 20 | -2 | -22 | Rival Route 119 · weak types · full advice · at ace level |
| 1-2 below | 120 | 23 | -2 | -21 | Flannery · weak types · full advice · 1-2 below |
| 3-4 below | 120 | 20 | -3 | -22 | Rival Rustboro · weak types · full advice · 3-4 below |

### By matchup class

| matchup class | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| strong | 120 | 10 | 0 | -20 | Roxanne · strong types · full advice · 3-4 below |
| neutral | 120 | 25 | -2 | +20 | Drake · neutral types · full advice · 1-2 below |
| weak | 120 | 28 | -4 | -22 | Rival Route 119 · weak types · full advice · at ace level |

### Out-of-band cells brought into the band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Rival Rustboro · weak types · full advice · 3-4 below | 52 (42–62) | 30 (22–40) | -22 (-32 to -13) | 25–40 |
| Phoebe · weak types · full advice · 1-2 below | 36 (27–47) | 52 (42–63) | +16 (+4 to +28) | 45–60 |
| Phoebe · weak types · full advice · at ace level | 51 (40–62) | 65 (54–75) | +14 (+1 to +26) | 60–75 |
| Wally Victory Road · neutral types · full advice · 3-4 below | 72 (63–80) | 59 (49–68) | -13 (-24 to -3) | 50–65 |
| Juan · weak types · partial advice · at ace level | 83 (72–91) | 72 (59–81) | -12 (-23 to -2) | 60–75 |
| Wattson · weak types · full advice · at ace level | 88 (78–93) | 76 (66–84) | -11 (-22 to -1) | 75–85 |
| Rival Rustboro · neutral types · full advice · 1-2 below | 84 (74–90) | 74 (63–82) | -10 (-20 to -1) | 68–80 |
| Roxanne · weak types · full advice · 1-2 below | 78 (69–84) | 68 (60–76) | -9 (-18 to -1) | 60–75 |
| Roxanne · neutral types · partial advice · at ace level | 90 (84–94) | 81 (74–87) | -9 (-14 to -5) | 78–88 |
| Rival Route 119 · strong types · partial advice · 1-2 below | 76 (66–84) | 85 (76–91) | +9 (+1 to +18) | 80–90 |
| Roxanne · weak types · full advice · at ace level | 92 (86–96) | 85 (78–90) | -8 (-14 to -2) | 75–85 |
| Drake · weak types · partial advice · at ace level | 77 (68–83) | 70 (61–77) | -7 (-14 to 0) | 60–75 |
| Rival Rustboro · strong types · full advice · 3-4 below | 61 (53–67) | 67 (59–73) | +6 (0 to +12) | 65–80 |
| Flannery · strong types · partial advice · 3-4 below | 85 (77–91) | 80 (71–87) | -5 (-11 to -1) | 65–80 |

### Cells that jumped past their band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Roxanne · strong types · full advice · 1-2 below | 98 (91–99) | 88 (78–93) | -10 (-19 to -5) | 90–97 |

### In-band cells thrown out

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Drake · neutral types · full advice · 1-2 below | 68 (58–76) | 88 (80–93) | +20 (+11 to +30) | 68–80 |
| Norman · neutral types · full advice · 3-4 below | 61 (55–68) | 43 (36–49) | -19 (-26 to -12) | 50–65 |
| Brawly · weak types · full advice · at ace level | 76 (67–83) | 61 (51–70) | -15 (-24 to -7) | 75–85 |
| Rival Ever Grande · weak types · full advice · 1-2 below | 55 (46–64) | 40 (32–49) | -15 (-25 to -5) | 45–60 |
| Wally Victory Road · weak types · full advice · 3-4 below | 31 (23–40) | 42 (33–51) | +11 (+1 to +21) | 25–40 |
| Wally Mauville · neutral types · full advice · 1-2 below | 79 (69–86) | 89 (80–94) | +10 (+2 to +20) | 68–80 |
| Roxanne · weak types · full advice · 3-4 below | 45 (36–54) | 37 (29–46) | -8 (-16 to -1) | 40–60 |
| Sidney · strong types · full advice · at ace level | 90 (83–94) | 98 (93–99) | +8 (+4 to +14) | 88–95 |
| Drake · neutral types · partial advice · 1-2 below | 80 (71–87) | 87 (79–92) | +7 (+1 to +15) | 68–80 |

## boss_no_items

Picture: [PNG](lever_boss_no_items.png), [SVG](lever_boss_no_items.svg)

### By boss

| boss | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| Rival Route 103 | 2 | 0 | 0 | 0 | Rival Route 103 · strong types · no advice · at ace level |
| Roxanne | 27 | 0 | 0 | 0 | Roxanne · strong types · full advice · at ace level |
| Rival Rustboro | 27 | 0 | 0 | 0 | Rival Rustboro · strong types · full advice · at ace level |
| Brawly | 27 | 1 | +2 | +6 | Brawly · weak types · partial advice · at ace level |
| Rival Route 110 | 27 | 12 | +5 | +15 | Rival Route 110 · strong types · full advice · 3-4 below |
| Wally Mauville | 27 | 4 | +3 | +10 | Wally Mauville · neutral types · partial advice · 3-4 below |
| Wattson | 27 | 3 | +2 | +12 | Wattson · weak types · no advice · 1-2 below |
| Flannery | 27 | 11 | +4 | +21 | Flannery · weak types · no advice · 1-2 below |
| Norman | 27 | 4 | +3 | +12 | Norman · neutral types · partial advice · 3-4 below |
| Rival Route 119 | 27 | 15 | +9 | +18 | Rival Route 119 · neutral types · partial advice · 1-2 below |
| Winona | 27 | 1 | +1 | +9 | Winona · weak types · no advice · 1-2 below |
| Rival Lilycove | 27 | 17 | +9 | +16 | Rival Lilycove · weak types · partial advice · 1-2 below |
| Tate and Liza | 27 | 1 | +1 | +7 | Tate and Liza · weak types · partial advice · 1-2 below |
| Juan | 27 | 12 | +8 | +23 | Juan · weak types · no advice · 1-2 below |
| Wally Victory Road | 27 | 16 | +10 | +30 | Wally Victory Road · weak types · full advice · 3-4 below |
| Rival Ever Grande | 27 | 26 | +15 | +28 | Rival Ever Grande · neutral types · full advice · at ace level |
| Sidney | 27 | 19 | +10 | +28 | Sidney · weak types · no advice · at ace level |
| Phoebe | 27 | 14 | +11 | +32 | Phoebe · weak types · full advice · 1-2 below |
| Glacia | 27 | 17 | +7 | +20 | Glacia · weak types · partial advice · 3-4 below |
| Drake | 27 | 17 | +10 | +25 | Drake · weak types · partial advice · 3-4 below |
| Wallace | 27 | 19 | +9 | +21 | Wallace · neutral types · no advice · 3-4 below |

### By advice

| advice | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| full advice | 180 | 69 | +6 | +32 | Phoebe · weak types · full advice · 1-2 below |
| partial advice | 180 | 66 | +6 | +26 | Phoebe · weak types · partial advice · at ace level |
| no advice | 182 | 74 | +6 | +28 | Rival Ever Grande · neutral types · no advice · 1-2 below |

### By level step

| level step | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| At ace level | 182 | 64 | +5 | +31 | Phoebe · weak types · full advice · at ace level |
| 1-2 below | 180 | 71 | +6 | +32 | Phoebe · weak types · full advice · 1-2 below |
| 3-4 below | 180 | 74 | +7 | +30 | Wally Victory Road · weak types · full advice · 3-4 below |

### By matchup class

| matchup class | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| strong | 181 | 38 | +3 | +21 | Rival Ever Grande · strong types · partial advice · 3-4 below |
| neutral | 181 | 86 | +6 | +28 | Rival Ever Grande · neutral types · full advice · at ace level |
| weak | 180 | 85 | +9 | +32 | Phoebe · weak types · full advice · 1-2 below |

### Out-of-band cells brought into the band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Rival Ever Grande · neutral types · full advice · at ace level | 51 (42–60) | 79 (71–85) | +28 (+21 to +37) | 78–88 |
| Rival Ever Grande · neutral types · no advice · 1-2 below | 45 (36–54) | 73 (65–80) | +28 (+18 to +38) | 68–80 |
| Rival Ever Grande · neutral types · partial advice · at ace level | 55 (46–64) | 80 (72–86) | +25 (+16 to +34) | 78–88 |
| Rival Ever Grande · neutral types · partial advice · 1-2 below | 50 (41–59) | 74 (66–81) | +24 (+15 to +34) | 68–80 |
| Flannery · weak types · no advice · 1-2 below | 38 (28–48) | 59 (48–69) | +21 (+10 to +33) | 45–60 |
| Rival Ever Grande · neutral types · full advice · 1-2 below | 51 (42–60) | 72 (63–79) | +21 (+13 to +30) | 68–80 |
| Rival Ever Grande · neutral types · no advice · 3-4 below | 37 (29–46) | 57 (48–65) | +20 (+10 to +30) | 50–65 |
| Sidney · weak types · full advice · at ace level | 53 (41–65) | 73 (61–83) | +20 (+8 to +33) | 60–75 |
| Rival Ever Grande · strong types · no advice · 3-4 below | 62 (53–70) | 79 (71–85) | +18 (+8 to +27) | 65–80 |
| Rival Ever Grande · weak types · no advice · 1-2 below | 36 (28–45) | 52 (44–61) | +17 (+9 to +25) | 45–60 |
| Rival Ever Grande · strong types · full advice · 3-4 below | 64 (55–72) | 79 (71–85) | +15 (+7 to +23) | 65–80 |
| Rival Ever Grande · weak types · partial advice · at ace level | 50 (41–59) | 64 (55–72) | +14 (+5 to +24) | 60–75 |
| Rival Lilycove · strong types · no advice · 3-4 below | 60 (47–71) | 73 (61–83) | +13 (0 to +27) | 65–80 |
| Rival Ever Grande · strong types · partial advice · 1-2 below | 75 (67–82) | 88 (81–93) | +13 (+7 to +21) | 80–90 |
| Rival Ever Grande · neutral types · full advice · 3-4 below | 42 (33–51) | 55 (46–64) | +13 (+5 to +22) | 50–65 |
| Rival Ever Grande · neutral types · partial advice · 3-4 below | 47 (38–56) | 60 (51–68) | +13 (+3 to +24) | 50–65 |
| Rival Route 119 · strong types · no advice · at ace level | 76 (66–84) | 89 (80–94) | +12 (+4 to +22) | 88–95 |
| Norman · neutral types · partial advice · 3-4 below | 40 (34–47) | 52 (46–59) | +12 (+5 to +19) | 50–65 |
| Rival Ever Grande · strong types · full advice · 1-2 below | 76 (67–83) | 88 (80–92) | +12 (+4 to +20) | 80–90 |
| Wally Mauville · neutral types · partial advice · 3-4 below | 45 (35–56) | 55 (44–65) | +10 (+2 to +20) | 50–65 |
| Rival Lilycove · strong types · partial advice · 3-4 below | 63 (51–74) | 73 (61–83) | +10 (+1 to +21) | 65–80 |
| Rival Ever Grande · strong types · partial advice · at ace level | 78 (70–85) | 88 (81–93) | +10 (+3 to +18) | 88–95 |
| Rival Ever Grande · strong types · no advice · 1-2 below | 75 (67–82) | 85 (78–90) | +10 (+2 to +18) | 80–90 |
| Rival Ever Grande · weak types · full advice · at ace level | 59 (50–68) | 68 (60–76) | +9 (0 to +18) | 60–75 |
| Norman · neutral types · no advice · 1-2 below | 67 (60–73) | 76 (70–81) | +9 (+2 to +16) | 68–80 |
| Wally Mauville · strong types · full advice · 3-4 below | 57 (49–64) | 66 (58–72) | +9 (+4 to +15) | 65–80 |
| Rival Ever Grande · weak types · partial advice · 1-2 below | 42 (34–51) | 50 (41–59) | +8 (0 to +15) | 45–60 |

### Cells that jumped past their band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Phoebe · weak types · full advice · 1-2 below | 36 (27–47) | 69 (58–78) | +32 (+22 to +44) | 45–60 |
| Phoebe · weak types · full advice · at ace level | 51 (40–62) | 82 (73–89) | +31 (+21 to +42) | 60–75 |
| Sidney · weak types · no advice · at ace level | 57 (44–68) | 85 (74–92) | +28 (+16 to +41) | 60–75 |
| Phoebe · weak types · no advice · at ace level | 56 (45–67) | 84 (74–90) | +28 (+16 to +39) | 60–75 |
| Phoebe · weak types · partial advice · at ace level | 56 (45–67) | 82 (73–89) | +26 (+16 to +38) | 60–75 |
| Rival Ever Grande · strong types · partial advice · 3-4 below | 62 (53–70) | 82 (75–88) | +21 (+14 to +29) | 65–80 |
| Wally Victory Road · neutral types · no advice · at ace level | 76 (67–83) | 96 (90–98) | +20 (+12 to +29) | 78–88 |
| Rival Lilycove · strong types · no advice · at ace level | 85 (74–92) | 97 (89–99) | +12 (+5 to +22) | 88–95 |

### In-band cells thrown out

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Wally Victory Road · weak types · full advice · 3-4 below | 31 (23–40) | 61 (52–69) | +30 (+21 to +39) | 25–40 |
| Phoebe · weak types · full advice · 3-4 below | 34 (24–45) | 62 (52–72) | +29 (+18 to +40) | 25–40 |
| Phoebe · weak types · partial advice · 1-2 below | 45 (35–56) | 71 (61–80) | +26 (+14 to +38) | 45–60 |
| Phoebe · weak types · no advice · 1-2 below | 52 (42–63) | 79 (69–86) | +26 (+17 to +37) | 45–60 |
| Phoebe · weak types · no advice · 3-4 below | 39 (29–50) | 64 (53–73) | +25 (+12 to +37) | 25–40 |
| Juan · weak types · no advice · 1-2 below | 57 (44–68) | 80 (68–88) | +23 (+8 to +38) | 45–60 |
| Wally Victory Road · weak types · no advice · 1-2 below | 50 (41–59) | 72 (64–80) | +22 (+13 to +32) | 45–60 |
| Phoebe · weak types · partial advice · 3-4 below | 29 (20–39) | 51 (40–62) | +22 (+13 to +33) | 25–40 |
| Wallace · neutral types · no advice · 3-4 below | 64 (55–71) | 84 (77–89) | +21 (+12 to +30) | 50–65 |
| Glacia · weak types · no advice · 1-2 below | 57 (44–68) | 77 (65–86) | +20 (+12 to +32) | 45–60 |
| Wally Victory Road · neutral types · partial advice · 3-4 below | 62 (52–71) | 81 (72–87) | +19 (+9 to +29) | 50–65 |
| Wally Victory Road · neutral types · no advice · 3-4 below | 58 (48–67) | 77 (68–84) | +19 (+9 to +30) | 50–65 |
| Wally Victory Road · weak types · full advice · at ace level | 63 (54–71) | 82 (74–88) | +18 (+10 to +27) | 60–75 |
| Wally Victory Road · weak types · partial advice · 3-4 below | 38 (29–46) | 56 (47–64) | +18 (+8 to +28) | 25–40 |
| Sidney · weak types · full advice · 1-2 below | 55 (42–67) | 73 (61–83) | +18 (+7 to +31) | 45–60 |
| Wally Victory Road · weak types · no advice · 3-4 below | 36 (28–45) | 53 (44–62) | +18 (+7 to +28) | 25–40 |
| Drake · neutral types · full advice · 1-2 below | 68 (58–76) | 85 (77–91) | +17 (+9 to +26) | 68–80 |
| Drake · neutral types · no advice · 1-2 below | 80 (71–87) | 96 (90–98) | +16 (+8 to +25) | 68–80 |
| Rival Ever Grande · weak types · full advice · 3-4 below | 38 (29–46) | 53 (44–62) | +16 (+7 to +25) | 25–40 |
| Rival Ever Grande · weak types · no advice · 3-4 below | 28 (20–36) | 43 (35–52) | +16 (+7 to +25) | 25–40 |
| Wally Victory Road · weak types · no advice · at ace level | 65 (56–73) | 80 (72–86) | +15 (+6 to +24) | 60–75 |
| Glacia · weak types · partial advice · at ace level | 73 (61–83) | 88 (78–94) | +15 (+8 to +26) | 60–75 |
| Wallace · weak types · no advice · 1-2 below | 60 (50–69) | 75 (66–82) | +15 (+4 to +26) | 45–60 |
| Wally Victory Road · weak types · partial advice · 1-2 below | 60 (51–68) | 74 (66–81) | +14 (+4 to +24) | 45–60 |
| Juan · weak types · no advice · at ace level | 72 (59–81) | 85 (74–92) | +13 (+1 to +26) | 60–75 |
| Wally Victory Road · weak types · full advice · 1-2 below | 56 (47–64) | 69 (60–77) | +13 (+4 to +23) | 45–60 |
| Wally Victory Road · weak types · partial advice · at ace level | 67 (58–74) | 80 (72–86) | +13 (+4 to +23) | 60–75 |
| Sidney · weak types · partial advice · at ace level | 65 (52–76) | 78 (66–87) | +13 (0 to +27) | 60–75 |
| Wally Victory Road · neutral types · no advice · 1-2 below | 73 (64–81) | 86 (78–91) | +13 (+4 to +23) | 68–80 |
| Wallace · weak types · partial advice · at ace level | 75 (66–82) | 88 (80–93) | +13 (+5 to +22) | 60–75 |
| Drake · weak types · no advice · at ace level | 71 (62–78) | 83 (76–89) | +12 (+4 to +21) | 60–75 |
| Drake · neutral types · partial advice · at ace level | 83 (74–89) | 95 (89–98) | +12 (+4 to +21) | 78–88 |
| Juan · neutral types · no advice · 3-4 below | 58 (51–64) | 70 (63–75) | +12 (+4 to +20) | 50–65 |
| Norman · weak types · no advice · 1-2 below | 52 (39–64) | 63 (51–74) | +12 (+1 to +24) | 45–60 |
| Rival Lilycove · strong types · partial advice · 1-2 below | 85 (74–92) | 97 (89–99) | +12 (+2 to +23) | 80–90 |
| Sidney · strong types · partial advice · 1-2 below | 87 (79–92) | 98 (94–100) | +12 (+5 to +19) | 80–90 |
| Flannery · weak types · no advice · at ace level | 65 (54–75) | 76 (66–84) | +11 (+4 to +21) | 60–75 |
| Juan · strong types · partial advice · 1-2 below | 89 (80–94) | 100 (95–100) | +11 (+6 to +20) | 80–90 |
| Drake · neutral types · partial advice · 1-2 below | 80 (71–87) | 91 (84–95) | +11 (+3 to +20) | 68–80 |
| Rival Ever Grande · weak types · full advice · 1-2 below | 55 (46–64) | 65 (56–73) | +10 (+1 to +19) | 45–60 |

11 more in `levers.csv`.

## boss_no_relief

Picture: [PNG](lever_boss_no_relief.png), [SVG](lever_boss_no_relief.svg)

### By boss

| boss | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| Rival Route 103 | 2 | 2 | -27 | -30 | Rival Route 103 · strong types · no advice · at ace level |
| Roxanne | 27 | 0 | 0 | +3 | Roxanne · neutral types · no advice · 1-2 below |
| Rival Rustboro | 27 | 0 | 0 | +3 | Rival Rustboro · strong types · full advice · 1-2 below |
| Brawly | 27 | 3 | +1 | +10 | Brawly · weak types · full advice · at ace level |
| Rival Route 110 | 27 | 9 | -5 | -17 | Rival Route 110 · neutral types · full advice · at ace level |
| Wally Mauville | 27 | 1 | 0 | +4 | Wally Mauville · weak types · no advice · at ace level |
| Wattson | 27 | 11 | +5 | +26 | Wattson · weak types · no advice · 1-2 below |
| Flannery | 27 | 1 | 0 | +11 | Flannery · weak types · no advice · 1-2 below |
| Norman | 27 | 1 | 0 | -2 | Norman · neutral types · partial advice · 1-2 below |
| Rival Route 119 | 27 | 4 | -1 | -9 | Rival Route 119 · strong types · full advice · at ace level |
| Winona | 27 | 0 | 0 | -2 | Winona · weak types · no advice · 1-2 below |
| Rival Lilycove | 27 | 0 | 0 | +2 | Rival Lilycove · weak types · partial advice · 1-2 below |
| Tate and Liza | 27 | 1 | +1 | +12 | Tate and Liza · weak types · no advice · 1-2 below |
| Juan | 27 | 3 | +1 | +12 | Juan · weak types · full advice · 1-2 below |
| Wally Victory Road | 27 | 2 | +1 | +16 | Wally Victory Road · weak types · full advice · 3-4 below |
| Rival Ever Grande | 27 | 4 | 0 | -10 | Rival Ever Grande · neutral types · no advice · at ace level |
| Sidney | 27 | 1 | 0 | -7 | Sidney · weak types · no advice · 1-2 below |
| Phoebe | 27 | 1 | 0 | +5 | Phoebe · weak types · full advice · at ace level |
| Glacia | 27 | 0 | 0 | -5 | Glacia · weak types · full advice · 1-2 below |
| Drake | 27 | 21 | -10 | -19 | Drake · neutral types · full advice · 3-4 below |
| Wallace | 27 | 14 | -9 | -22 | Wallace · neutral types · no advice · 1-2 below |

### By advice

| advice | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| full advice | 180 | 26 | -1 | -19 | Drake · neutral types · full advice · 3-4 below |
| partial advice | 180 | 22 | -1 | +21 | Wattson · weak types · partial advice · 1-2 below |
| no advice | 182 | 31 | -1 | -30 | Rival Route 103 · strong types · no advice · at ace level |

### By level step

| level step | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| At ace level | 182 | 27 | -1 | -30 | Rival Route 103 · strong types · no advice · at ace level |
| 1-2 below | 180 | 28 | -1 | +26 | Wattson · weak types · no advice · 1-2 below |
| 3-4 below | 180 | 24 | -1 | -19 | Drake · neutral types · full advice · 3-4 below |

### By matchup class

| matchup class | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| strong | 181 | 20 | -1 | -30 | Rival Route 103 · strong types · no advice · at ace level |
| neutral | 181 | 31 | -2 | -24 | Rival Route 103 · neutral types · no advice · at ace level |
| weak | 180 | 28 | 0 | +26 | Wattson · weak types · no advice · 1-2 below |

### Out-of-band cells brought into the band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Drake · neutral types · partial advice · 3-4 below | 76 (67–83) | 58 (48–67) | -18 (-28 to -8) | 50–65 |
| Wattson · weak types · partial advice · 3-4 below | 24 (16–34) | 40 (30–51) | +16 (+8 to +26) | 25–40 |
| Drake · neutral types · no advice · 3-4 below | 77 (68–84) | 61 (51–70) | -16 (-26 to -6) | 50–65 |
| Wallace · strong types · partial advice · 3-4 below | 92 (86–96) | 77 (68–83) | -16 (-24 to -9) | 65–80 |
| Drake · strong types · full advice · 3-4 below | 91 (86–95) | 76 (68–82) | -16 (-23 to -9) | 65–80 |
| Wallace · strong types · no advice · 3-4 below | 91 (84–95) | 76 (67–83) | -15 (-23 to -8) | 65–80 |
| Wallace · neutral types · partial advice · 3-4 below | 75 (67–81) | 60 (52–68) | -15 (-22 to -8) | 50–65 |
| Wallace · neutral types · partial advice · 1-2 below | 85 (78–90) | 71 (63–78) | -14 (-21 to -8) | 68–80 |
| Drake · strong types · partial advice · 3-4 below | 91 (86–95) | 78 (70–84) | -14 (-21 to -7) | 65–80 |
| Wallace · weak types · no advice · at ace level | 76 (67–83) | 64 (54–73) | -12 (-23 to -1) | 60–75 |
| Drake · weak types · full advice · 1-2 below | 72 (63–79) | 60 (51–68) | -12 (-21 to -3) | 45–60 |
| Flannery · weak types · no advice · 1-2 below | 38 (28–48) | 49 (38–60) | +11 (+4 to +21) | 45–60 |
| Wallace · strong types · partial advice · 1-2 below | 95 (90–98) | 87 (79–92) | -8 (-16 to -2) | 80–90 |
| Sidney · weak types · no advice · 1-2 below | 65 (52–76) | 58 (46–70) | -7 (-16 to 0) | 45–60 |
| Wallace · strong types · no advice · 1-2 below | 92 (86–96) | 86 (78–91) | -7 (-14 to -1) | 80–90 |
| Drake · strong types · full advice · at ace level | 97 (93–99) | 91 (85–94) | -6 (-12 to -2) | 88–95 |
| Drake · strong types · partial advice · at ace level | 99 (96–100) | 93 (87–96) | -6 (-12 to -3) | 88–95 |
| Drake · strong types · no advice · at ace level | 99 (95–100) | 94 (89–97) | -4 (-9 to -2) | 88–95 |
| Rival Ever Grande · strong types · full advice · 3-4 below | 64 (55–72) | 68 (59–75) | +3 (0 to +8) | 65–80 |

### Cells that jumped past their band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Rival Route 103 · neutral types · no advice · at ace level | 91 (83–96) | 68 (57–77) | -24 (-34 to -16) | 78–88 |
| Wallace · neutral types · no advice · 1-2 below | 86 (79–91) | 64 (55–71) | -22 (-30 to -15) | 68–80 |
| Drake · neutral types · full advice · 3-4 below | 67 (57–75) | 48 (38–58) | -19 (-29 to -10) | 50–65 |
| Wallace · neutral types · no advice · at ace level | 89 (82–93) | 71 (63–78) | -18 (-25 to -12) | 78–88 |
| Drake · neutral types · no advice · at ace level | 91 (84–95) | 75 (66–82) | -16 (-25 to -8) | 78–88 |
| Wallace · neutral types · partial advice · at ace level | 89 (83–93) | 76 (69–83) | -13 (-20 to -7) | 78–88 |

### In-band cells thrown out

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Wattson · weak types · no advice · 1-2 below | 25 (17–35) | 51 (40–62) | +26 (+16 to +38) | 25–40 |
| Wattson · weak types · partial advice · 1-2 below | 51 (40–62) | 72 (62–81) | +21 (+11 to +32) | 45–60 |
| Wattson · weak types · no advice · at ace level | 54 (43–64) | 71 (61–80) | +18 (+11 to +27) | 40–55 |
| Wallace · neutral types · no advice · 3-4 below | 64 (55–71) | 47 (39–55) | -16 (-25 to -8) | 50–65 |
| Wattson · weak types · full advice · 1-2 below | 70 (59–79) | 86 (77–92) | +16 (+10 to +26) | 60–75 |
| Wally Victory Road · weak types · full advice · 3-4 below | 31 (23–40) | 47 (38–56) | +16 (+7 to +25) | 25–40 |
| Drake · neutral types · no advice · 1-2 below | 80 (71–87) | 65 (55–74) | -15 (-24 to -7) | 68–80 |
| Drake · neutral types · full advice · at ace level | 81 (72–87) | 67 (57–75) | -14 (-23 to -5) | 78–88 |
| Drake · neutral types · partial advice · 1-2 below | 80 (71–87) | 67 (57–75) | -13 (-22 to -4) | 68–80 |
| Drake · neutral types · partial advice · at ace level | 83 (74–89) | 71 (61–79) | -12 (-21 to -4) | 78–88 |
| Tate and Liza · weak types · no advice · 1-2 below | 55 (42–67) | 67 (54–77) | +12 (+1 to +24) | 45–60 |
| Drake · weak types · no advice · at ace level | 71 (62–78) | 59 (50–68) | -12 (-21 to -3) | 60–75 |
| Drake · neutral types · full advice · 1-2 below | 68 (58–76) | 57 (47–66) | -11 (-21 to -2) | 68–80 |
| Brawly · weak types · full advice · at ace level | 76 (67–83) | 86 (78–91) | +10 (+3 to +18) | 75–85 |
| Wattson · weak types · no advice · 3-4 below | 4 (1–10) | 14 (8–23) | +10 (+3 to +19) | 0–10 |

## boss_one_fewer

Picture: [PNG](lever_boss_one_fewer.png), [SVG](lever_boss_one_fewer.svg)

### By boss

| boss | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| Roxanne | 27 | 21 | +15 | +34 | Roxanne · weak types · no advice · at ace level |
| Rival Rustboro | 27 | 24 | +14 | +26 | Rival Rustboro · strong types · no advice · 3-4 below |
| Brawly | 27 | 19 | +9 | +21 | Brawly · strong types · full advice · 3-4 below |
| Rival Route 110 | 27 | 23 | +14 | +24 | Rival Route 110 · weak types · no advice · at ace level |
| Wally Mauville | 27 | 24 | +11 | +22 | Wally Mauville · strong types · full advice · 3-4 below |
| Wattson | 27 | 4 | +5 | +12 | Wattson · strong types · no advice · 3-4 below |
| Flannery | 27 | 5 | +3 | +19 | Flannery · weak types · no advice · 1-2 below |
| Norman | 27 | 10 | +7 | +19 | Norman · neutral types · partial advice · 3-4 below |
| Rival Route 119 | 27 | 26 | +19 | +32 | Rival Route 119 · strong types · full advice · 3-4 below |
| Winona | 27 | 10 | +7 | +25 | Winona · neutral types · no advice · 3-4 below |
| Rival Lilycove | 27 | 21 | +15 | +25 | Rival Lilycove · strong types · partial advice · 3-4 below |
| Tate and Liza | 27 | 8 | +4 | +23 | Tate and Liza · weak types · no advice · 1-2 below |
| Juan | 27 | 14 | +9 | +27 | Juan · weak types · no advice · 3-4 below |
| Wally Victory Road | 27 | 14 | +11 | +30 | Wally Victory Road · weak types · full advice · 3-4 below |
| Rival Ever Grande | 27 | 25 | +17 | +25 | Rival Ever Grande · neutral types · full advice · at ace level |
| Sidney | 27 | 10 | +7 | +18 | Sidney · weak types · full advice · at ace level |
| Phoebe | 27 | 10 | +6 | +24 | Phoebe · weak types · full advice · 1-2 below |
| Glacia | 27 | 7 | +5 | +23 | Glacia · weak types · no advice · 1-2 below |
| Drake | 27 | 9 | +5 | +18 | Drake · weak types · partial advice · 3-4 below |
| Wallace | 27 | 13 | +7 | +14 | Wallace · weak types · full advice · 3-4 below |

### By advice

| advice | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| full advice | 180 | 97 | +9 | +32 | Rival Route 119 · strong types · full advice · 3-4 below |
| partial advice | 180 | 93 | +9 | +30 | Rival Route 119 · weak types · partial advice · 1-2 below |
| no advice | 180 | 107 | +10 | +34 | Roxanne · weak types · no advice · at ace level |

### By level step

| level step | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| At ace level | 180 | 80 | +7 | +34 | Roxanne · weak types · no advice · at ace level |
| 1-2 below | 180 | 100 | +10 | +32 | Roxanne · neutral types · no advice · 1-2 below |
| 3-4 below | 180 | 117 | +11 | +32 | Rival Route 119 · strong types · full advice · 3-4 below |

### By matchup class

| matchup class | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| strong | 180 | 72 | +6 | +32 | Rival Route 119 · strong types · full advice · 3-4 below |
| neutral | 180 | 113 | +10 | +32 | Roxanne · neutral types · no advice · 1-2 below |
| weak | 180 | 112 | +12 | +34 | Roxanne · weak types · no advice · at ace level |

### Out-of-band cells brought into the band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Rival Route 119 · strong types · full advice · 3-4 below | 39 (29–50) | 71 (61–80) | +32 (+20 to +45) | 65–80 |
| Rival Route 119 · weak types · partial advice · 1-2 below | 20 (13–30) | 50 (39–61) | +30 (+20 to +41) | 45–60 |
| Rival Route 119 · weak types · partial advice · at ace level | 39 (29–50) | 68 (57–77) | +29 (+19 to +40) | 60–75 |
| Rival Route 119 · strong types · partial advice · 3-4 below | 48 (37–58) | 74 (63–82) | +26 (+15 to +38) | 65–80 |
| Rival Route 119 · weak types · full advice · 1-2 below | 28 (19–38) | 54 (43–64) | +26 (+16 to +38) | 45–60 |
| Rival Ever Grande · neutral types · no advice · 1-2 below | 45 (36–54) | 70 (61–77) | +25 (+15 to +35) | 68–80 |
| Roxanne · neutral types · full advice · 1-2 below | 66 (58–73) | 89 (84–93) | +24 (+17 to +31) | 80–90 |
| Phoebe · weak types · full advice · 1-2 below | 36 (27–47) | 60 (49–70) | +24 (+11 to +36) | 45–60 |
| Rival Ever Grande · neutral types · partial advice · at ace level | 55 (46–64) | 78 (70–85) | +23 (+15 to +33) | 78–88 |
| Phoebe · weak types · full advice · at ace level | 51 (40–62) | 74 (63–82) | +22 (+12 to +34) | 60–75 |
| Wally Mauville · strong types · full advice · 3-4 below | 57 (49–64) | 79 (72–84) | +22 (+16 to +29) | 65–80 |
| Wally Mauville · strong types · partial advice · 3-4 below | 58 (50–65) | 80 (74–85) | +22 (+15 to +30) | 65–80 |
| Rival Ever Grande · weak types · no advice · 1-2 below | 36 (28–45) | 58 (49–66) | +22 (+12 to +31) | 45–60 |
| Rival Route 119 · strong types · no advice · 3-4 below | 52 (42–63) | 74 (63–82) | +21 (+10 to +33) | 65–80 |
| Rival Ever Grande · weak types · no advice · at ace level | 42 (34–51) | 63 (54–71) | +21 (+12 to +30) | 60–75 |
| Rival Route 119 · weak types · full advice · at ace level | 54 (43–64) | 74 (63–82) | +20 (+9 to +32) | 60–75 |
| Rival Ever Grande · neutral types · partial advice · 1-2 below | 50 (41–59) | 69 (60–77) | +19 (+11 to +28) | 68–80 |
| Rival Ever Grande · neutral types · no advice · at ace level | 63 (54–71) | 82 (75–88) | +19 (+10 to +29) | 78–88 |
| Rival Lilycove · neutral types · full advice · 1-2 below | 50 (43–56) | 69 (62–74) | +19 (+13 to +26) | 68–80 |
| Brawly · weak types · partial advice · at ace level | 43 (34–53) | 62 (52–71) | +19 (+10 to +29) | 60–75 |
| Flannery · weak types · no advice · 1-2 below | 38 (28–48) | 56 (45–67) | +19 (+8 to +30) | 45–60 |
| Norman · neutral types · partial advice · 3-4 below | 40 (34–47) | 59 (52–65) | +19 (+11 to +26) | 50–65 |
| Rival Ever Grande · neutral types · full advice · 1-2 below | 51 (42–60) | 69 (60–77) | +18 (+10 to +27) | 68–80 |
| Rival Ever Grande · neutral types · no advice · 3-4 below | 37 (29–46) | 55 (46–64) | +18 (+8 to +29) | 50–65 |
| Sidney · weak types · full advice · at ace level | 53 (41–65) | 72 (59–81) | +18 (+5 to +32) | 60–75 |
| Roxanne · neutral types · partial advice · 1-2 below | 60 (52–67) | 78 (70–83) | +18 (+10 to +25) | 68–80 |
| Rival Route 119 · weak types · partial advice · 3-4 below | 12 (7–22) | 30 (21–41) | +18 (+9 to +28) | 25–40 |
| Rival Route 110 · weak types · full advice · at ace level | 45 (36–55) | 62 (52–71) | +17 (+7 to +27) | 60–75 |
| Brawly · neutral types · no advice · at ace level | 52 (44–59) | 69 (61–75) | +17 (+10 to +24) | 60–75 |
| Rival Lilycove · strong types · no advice · 3-4 below | 60 (47–71) | 77 (65–86) | +17 (+4 to +30) | 65–80 |
| Rival Ever Grande · strong types · partial advice · 3-4 below | 62 (53–70) | 78 (70–85) | +17 (+8 to +26) | 65–80 |
| Rival Ever Grande · weak types · partial advice · at ace level | 50 (41–59) | 67 (58–74) | +17 (+7 to +26) | 60–75 |
| Wally Mauville · neutral types · partial advice · 3-4 below | 45 (35–56) | 61 (50–71) | +16 (+6 to +27) | 50–65 |
| Rival Lilycove · weak types · full advice · at ace level | 46 (36–57) | 62 (52–72) | +16 (+6 to +27) | 60–75 |
| Rival Ever Grande · strong types · no advice · 3-4 below | 62 (53–70) | 78 (69–84) | +16 (+7 to +25) | 65–80 |
| Wally Mauville · neutral types · no advice · 3-4 below | 45 (35–56) | 60 (49–70) | +15 (+7 to +25) | 50–65 |
| Rival Lilycove · neutral types · full advice · at ace level | 64 (58–70) | 79 (73–84) | +15 (+8 to +21) | 78–88 |
| Rival Ever Grande · strong types · no advice · at ace level | 77 (68–83) | 91 (84–95) | +14 (+7 to +22) | 88–95 |
| Brawly · strong types · full advice · 1-2 below | 76 (67–83) | 90 (83–94) | +14 (+7 to +22) | 90–97 |
| Wally Mauville · weak types · full advice · at ace level | 56 (46–65) | 70 (60–78) | +14 (+5 to +23) | 60–75 |

18 more in `levers.csv`.

### Cells that jumped past their band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Roxanne · neutral types · no advice · 1-2 below | 39 (32–47) | 71 (64–78) | +32 (+24 to +40) | 45–60 |
| Roxanne · neutral types · no advice · 3-4 below | 12 (8–18) | 40 (33–48) | +28 (+20 to +36) | 20–35 |
| Rival Lilycove · strong types · partial advice · 3-4 below | 63 (51–74) | 88 (78–94) | +25 (+12 to +38) | 65–80 |
| Rival Rustboro · neutral types · no advice · 3-4 below | 42 (32–53) | 66 (55–76) | +24 (+13 to +35) | 50–65 |
| Rival Rustboro · neutral types · partial advice · 1-2 below | 64 (53–73) | 86 (77–92) | +22 (+12 to +34) | 68–80 |
| Rival Rustboro · strong types · partial advice · 3-4 below | 61 (53–67) | 82 (76–87) | +22 (+14 to +29) | 65–80 |
| Rival Lilycove · strong types · no advice · 1-2 below | 73 (61–83) | 95 (86–98) | +22 (+11 to +34) | 80–90 |
| Rival Ever Grande · weak types · partial advice · 1-2 below | 42 (34–51) | 63 (54–71) | +21 (+12 to +30) | 45–60 |
| Rival Rustboro · strong types · full advice · 3-4 below | 61 (53–67) | 81 (74–86) | +20 (+14 to +27) | 65–80 |
| Rival Rustboro · neutral types · partial advice · 3-4 below | 46 (36–57) | 66 (55–76) | +20 (+9 to +31) | 50–65 |
| Rival Rustboro · neutral types · no advice · 1-2 below | 62 (52–72) | 82 (73–89) | +20 (+9 to +31) | 68–80 |
| Wally Mauville · strong types · no advice · 3-4 below | 63 (56–70) | 83 (77–88) | +20 (+14 to +27) | 65–80 |
| Wally Mauville · neutral types · full advice · 3-4 below | 49 (38–60) | 69 (58–78) | +20 (+9 to +31) | 50–65 |
| Rival Ever Grande · neutral types · partial advice · 3-4 below | 47 (38–56) | 66 (57–74) | +19 (+10 to +28) | 50–65 |
| Rival Ever Grande · strong types · partial advice · 1-2 below | 75 (67–82) | 92 (86–96) | +18 (+10 to +26) | 80–90 |
| Rival Ever Grande · strong types · no advice · 1-2 below | 75 (67–82) | 92 (85–95) | +17 (+9 to +25) | 80–90 |
| Wally Victory Road · neutral types · no advice · at ace level | 76 (67–83) | 92 (85–96) | +16 (+9 to +25) | 78–88 |
| Rival Route 119 · strong types · no advice · 1-2 below | 79 (69–86) | 91 (83–96) | +12 (+5 to +22) | 80–90 |

### In-band cells thrown out

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Roxanne · weak types · no advice · at ace level | 40 (32–49) | 74 (66–81) | +34 (+25 to +43) | 40–55 |
| Wally Victory Road · weak types · full advice · 3-4 below | 31 (23–40) | 61 (52–69) | +30 (+20 to +40) | 25–40 |
| Roxanne · weak types · partial advice · 1-2 below | 52 (43–60) | 78 (70–85) | +27 (+18 to +36) | 45–60 |
| Wally Victory Road · weak types · partial advice · 3-4 below | 38 (29–46) | 64 (55–72) | +27 (+18 to +36) | 25–40 |
| Wally Victory Road · weak types · no advice · 3-4 below | 36 (28–45) | 62 (54–71) | +27 (+17 to +36) | 25–40 |
| Rival Rustboro · strong types · no advice · 3-4 below | 66 (58–72) | 91 (86–94) | +26 (+19 to +33) | 65–80 |
| Roxanne · weak types · partial advice · 3-4 below | 25 (18–33) | 50 (41–59) | +25 (+17 to +34) | 25–40 |
| Winona · neutral types · no advice · 3-4 below | 59 (51–67) | 84 (77–89) | +25 (+18 to +33) | 50–65 |
| Rival Rustboro · weak types · no advice · 3-4 below | 25 (18–34) | 49 (39–59) | +24 (+14 to +34) | 25–40 |
| Tate and Liza · weak types · no advice · 1-2 below | 55 (42–67) | 78 (66–87) | +23 (+11 to +37) | 45–60 |
| Glacia · weak types · no advice · 1-2 below | 57 (44–68) | 80 (68–88) | +23 (+12 to +36) | 45–60 |
| Roxanne · weak types · no advice · 1-2 below | 25 (18–33) | 47 (38–56) | +22 (+14 to +30) | 25–40 |
| Juan · weak types · no advice · 1-2 below | 57 (44–68) | 78 (66–87) | +22 (+7 to +36) | 45–60 |
| Roxanne · weak types · partial advice · at ace level | 72 (63–79) | 92 (86–96) | +21 (+15 to +29) | 60–75 |
| Wally Victory Road · weak types · no advice · 1-2 below | 50 (41–59) | 71 (62–78) | +21 (+11 to +31) | 45–60 |
| Rival Rustboro · weak types · partial advice · 1-2 below | 60 (50–69) | 80 (71–87) | +20 (+10 to +31) | 45–60 |
| Rival Ever Grande · weak types · partial advice · 3-4 below | 28 (20–36) | 47 (38–56) | +19 (+10 to +28) | 25–40 |
| Wally Victory Road · neutral types · partial advice · 3-4 below | 62 (52–71) | 81 (72–87) | +19 (+9 to +30) | 50–65 |
| Drake · neutral types · full advice · 1-2 below | 68 (58–76) | 86 (78–91) | +18 (+8 to +28) | 68–80 |
| Roxanne · strong types · no advice · 1-2 below | 75 (65–83) | 92 (85–97) | +18 (+8 to +28) | 60–75 |
| Juan · strong types · no advice · 3-4 below | 79 (69–86) | 96 (90–99) | +18 (+8 to +28) | 65–80 |
| Phoebe · weak types · no advice · 3-4 below | 39 (29–50) | 56 (45–67) | +18 (+7 to +29) | 25–40 |
| Juan · neutral types · no advice · 3-4 below | 58 (51–64) | 75 (68–80) | +17 (+9 to +24) | 50–65 |
| Norman · weak types · partial advice · 3-4 below | 25 (16–37) | 42 (30–54) | +17 (+2 to +31) | 25–40 |
| Wally Victory Road · weak types · full advice · 1-2 below | 56 (47–64) | 72 (64–80) | +17 (+8 to +26) | 45–60 |
| Sidney · weak types · full advice · 1-2 below | 55 (42–67) | 72 (59–81) | +17 (+1 to +32) | 45–60 |
| Glacia · weak types · partial advice · at ace level | 73 (61–83) | 90 (80–95) | +17 (+5 to +29) | 60–75 |
| Wally Mauville · neutral types · full advice · 1-2 below | 79 (69–86) | 95 (88–98) | +16 (+8 to +26) | 68–80 |
| Rival Rustboro · weak types · partial advice · 3-4 below | 36 (27–46) | 52 (42–62) | +16 (+7 to +26) | 25–40 |
| Roxanne · weak types · full advice · 3-4 below | 45 (36–54) | 61 (52–69) | +16 (+8 to +25) | 40–60 |
| Roxanne · weak types · no advice · 3-4 below | 5 (2–10) | 21 (15–29) | +16 (+10 to +23) | 0–10 |
| Norman · weak types · partial advice · 1-2 below | 47 (35–59) | 62 (49–73) | +15 (+2 to +29) | 45–60 |
| Norman · weak types · no advice · 3-4 below | 28 (19–41) | 43 (32–56) | +15 (+1 to +29) | 25–40 |
| Wally Victory Road · weak types · no advice · at ace level | 65 (56–73) | 80 (72–86) | +15 (+6 to +24) | 60–75 |
| Rival Ever Grande · weak types · full advice · 3-4 below | 38 (29–46) | 52 (44–61) | +15 (+6 to +24) | 25–40 |
| Wally Victory Road · weak types · full advice · at ace level | 63 (54–71) | 78 (69–84) | +14 (+4 to +24) | 60–75 |
| Wally Victory Road · weak types · partial advice · at ace level | 67 (58–74) | 81 (73–87) | +14 (+4 to +24) | 60–75 |
| Rival Rustboro · weak types · no advice · 1-2 below | 57 (47–66) | 71 (61–79) | +14 (+3 to +25) | 45–60 |
| Wallace · weak types · partial advice · at ace level | 75 (66–82) | 89 (81–94) | +14 (+5 to +23) | 60–75 |
| Roxanne · strong types · no advice · 3-4 below | 44 (33–55) | 58 (47–68) | +14 (+1 to +26) | 35–50 |

34 more in `levers.csv`.

## boss_own_first_two

Picture: [PNG](lever_boss_own_first_two.png), [SVG](lever_boss_own_first_two.svg)

### By boss

| boss | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| Rival Route 103 | 2 | 0 | 0 | 0 | Rival Route 103 · strong types · no advice · at ace level |
| Roxanne | 27 | 9 | +4 | +20 | Roxanne · neutral types · full advice · 1-2 below |
| Rival Rustboro | 27 | 0 | 0 | 0 | Rival Rustboro · strong types · full advice · at ace level |
| Brawly | 27 | 18 | +9 | +26 | Brawly · strong types · no advice · 3-4 below |
| Rival Route 110 | 27 | 0 | 0 | 0 | Rival Route 110 · strong types · full advice · at ace level |
| Wally Mauville | 27 | 0 | 0 | 0 | Wally Mauville · strong types · full advice · at ace level |
| Wattson | 27 | 6 | +1 | +12 | Wattson · weak types · full advice · 1-2 below |
| Flannery | 27 | 8 | -1 | -15 | Flannery · strong types · no advice · 1-2 below |
| Norman | 27 | 4 | 0 | +12 | Norman · strong types · partial advice · 3-4 below |
| Rival Route 119 | 27 | 0 | 0 | 0 | Rival Route 119 · strong types · full advice · at ace level |
| Winona | 27 | 12 | -5 | -21 | Winona · weak types · no advice · 1-2 below |
| Rival Lilycove | 27 | 0 | 0 | 0 | Rival Lilycove · strong types · full advice · at ace level |
| Tate and Liza | 27 | 0 | -1 | -5 | Tate and Liza · strong types · partial advice · 1-2 below |
| Juan | 27 | 15 | -6 | -27 | Juan · weak types · full advice · 3-4 below |
| Wally Victory Road | 27 | 0 | 0 | 0 | Wally Victory Road · strong types · full advice · at ace level |
| Rival Ever Grande | 27 | 0 | 0 | 0 | Rival Ever Grande · strong types · full advice · at ace level |
| Sidney | 27 | 2 | -1 | -17 | Sidney · weak types · partial advice · at ace level |
| Phoebe | 27 | 3 | +1 | +12 | Phoebe · weak types · full advice · at ace level |
| Glacia | 27 | 1 | +2 | +18 | Glacia · weak types · no advice · 1-2 below |
| Drake | 27 | 4 | -1 | -10 | Drake · neutral types · no advice · 1-2 below |
| Wallace | 27 | 7 | -3 | -15 | Wallace · neutral types · no advice · 3-4 below |

### By advice

| advice | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| full advice | 180 | 23 | 0 | -27 | Juan · weak types · full advice · 3-4 below |
| partial advice | 180 | 29 | 0 | +19 | Brawly · strong types · partial advice · 3-4 below |
| no advice | 182 | 37 | 0 | +26 | Brawly · strong types · no advice · 3-4 below |

### By level step

| level step | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| At ace level | 182 | 29 | -1 | +19 | Brawly · weak types · partial advice · at ace level |
| 1-2 below | 180 | 32 | 0 | -21 | Winona · weak types · no advice · 1-2 below |
| 3-4 below | 180 | 28 | 0 | -27 | Juan · weak types · full advice · 3-4 below |

### By matchup class

| matchup class | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| strong | 181 | 18 | +1 | +26 | Brawly · strong types · no advice · 3-4 below |
| neutral | 181 | 34 | -1 | +20 | Roxanne · neutral types · full advice · 1-2 below |
| weak | 180 | 37 | -1 | -27 | Juan · weak types · full advice · 3-4 below |

### Out-of-band cells brought into the band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Brawly · strong types · no advice · 3-4 below | 22 (15–31) | 48 (38–58) | +26 (+18 to +35) | 35–50 |
| Winona · weak types · no advice · 1-2 below | 68 (57–77) | 46 (36–57) | -21 (-33 to -10) | 45–60 |
| Roxanne · neutral types · full advice · 1-2 below | 66 (58–73) | 86 (79–90) | +20 (+13 to +27) | 80–90 |
| Brawly · weak types · partial advice · at ace level | 43 (34–53) | 62 (52–71) | +19 (+11 to +28) | 60–75 |
| Winona · weak types · partial advice · at ace level | 89 (80–94) | 70 (59–79) | -19 (-29 to -12) | 60–75 |
| Winona · weak types · partial advice · 1-2 below | 75 (65–83) | 59 (48–69) | -16 (-26 to -8) | 45–60 |
| Winona · weak types · no advice · at ace level | 76 (66–84) | 61 (50–71) | -15 (-25 to -7) | 60–75 |
| Juan · weak types · partial advice · at ace level | 83 (72–91) | 68 (56–79) | -15 (-26 to -8) | 60–75 |
| Flannery · weak types · no advice · 1-2 below | 38 (28–48) | 51 (40–62) | +14 (+2 to +26) | 45–60 |
| Juan · weak types · partial advice · 1-2 below | 67 (54–77) | 53 (41–65) | -13 (-25 to -2) | 45–60 |
| Phoebe · weak types · full advice · at ace level | 51 (40–62) | 64 (53–73) | +12 (+3 to +23) | 60–75 |
| Roxanne · neutral types · no advice · 1-2 below | 39 (32–47) | 51 (44–59) | +12 (+3 to +21) | 45–60 |
| Roxanne · neutral types · no advice · 3-4 below | 12 (8–18) | 24 (18–31) | +12 (+5 to +19) | 20–35 |
| Roxanne · strong types · full advice · 3-4 below | 70 (59–79) | 81 (71–88) | +11 (0 to +23) | 80–90 |
| Phoebe · weak types · full advice · 1-2 below | 36 (27–47) | 48 (37–58) | +11 (+2 to +21) | 45–60 |
| Brawly · weak types · no advice · at ace level | 33 (25–43) | 43 (34–53) | +10 (+3 to +18) | 40–55 |
| Wattson · neutral types · no advice · at ace level | 82 (74–88) | 72 (63–79) | -10 (-18 to -3) | 60–75 |
| Flannery · strong types · no advice · at ace level | 98 (93–99) | 88 (80–93) | -10 (-17 to -6) | 88–95 |
| Juan · weak types · no advice · 3-4 below | 42 (30–54) | 32 (21–44) | -10 (-21 to -1) | 25–40 |
| Phoebe · weak types · no advice · at ace level | 56 (45–67) | 66 (55–76) | +10 (+2 to +20) | 60–75 |
| Wallace · neutral types · partial advice · 1-2 below | 85 (78–90) | 75 (67–81) | -10 (-17 to -3) | 68–80 |
| Wallace · neutral types · no advice · 1-2 below | 86 (79–91) | 76 (69–83) | -9 (-16 to -3) | 68–80 |
| Juan · neutral types · partial advice · at ace level | 89 (84–93) | 80 (74–85) | -9 (-15 to -4) | 78–88 |
| Brawly · strong types · partial advice · at ace level | 81 (72–87) | 90 (83–94) | +9 (+5 to +16) | 88–95 |
| Roxanne · neutral types · no advice · at ace level | 76 (69–82) | 68 (61–75) | -8 (-16 to -1) | 60–75 |
| Brawly · weak types · full advice · 1-2 below | 53 (43–62) | 61 (51–70) | +8 (+1 to +16) | 60–75 |
| Wallace · neutral types · no advice · at ace level | 89 (82–93) | 81 (73–86) | -8 (-15 to -2) | 78–88 |
| Juan · neutral types · no advice · 1-2 below | 83 (78–88) | 75 (69–81) | -8 (-13 to -3) | 68–80 |
| Roxanne · neutral types · partial advice · at ace level | 90 (84–94) | 82 (76–88) | -8 (-14 to -1) | 78–88 |
| Wallace · neutral types · partial advice · at ace level | 89 (83–93) | 82 (75–88) | -7 (-13 to -3) | 78–88 |
| Wattson · neutral types · partial advice · at ace level | 89 (82–94) | 82 (75–88) | -7 (-13 to -1) | 78–88 |
| Drake · neutral types · no advice · at ace level | 91 (84–95) | 85 (77–91) | -6 (-12 to -2) | 78–88 |
| Flannery · neutral types · no advice · 1-2 below | 81 (75–86) | 76 (69–82) | -5 (-10 to -1) | 68–80 |

### Cells that jumped past their band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Flannery · strong types · no advice · 1-2 below | 94 (88–97) | 79 (70–86) | -15 (-23 to -9) | 80–90 |

### In-band cells thrown out

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Juan · weak types · no advice · at ace level | 72 (59–81) | 53 (41–65) | -18 (-30 to -11) | 60–75 |
| Glacia · weak types · no advice · 1-2 below | 57 (44–68) | 75 (63–84) | +18 (+4 to +33) | 45–60 |
| Roxanne · strong types · no advice · 3-4 below | 44 (33–55) | 61 (50–71) | +18 (+5 to +30) | 35–50 |
| Brawly · strong types · no advice · 1-2 below | 66 (56–75) | 83 (74–89) | +17 (+11 to +26) | 60–75 |
| Sidney · weak types · partial advice · at ace level | 65 (52–76) | 48 (36–61) | -17 (-29 to -5) | 60–75 |
| Juan · weak types · no advice · 1-2 below | 57 (44–68) | 42 (30–54) | -15 (-27 to -4) | 45–60 |
| Wallace · neutral types · no advice · 3-4 below | 64 (55–71) | 49 (40–57) | -15 (-23 to -8) | 50–65 |
| Wattson · weak types · full advice · 1-2 below | 70 (59–79) | 82 (73–89) | +12 (+4 to +22) | 60–75 |
| Norman · strong types · partial advice · 3-4 below | 71 (61–80) | 84 (74–90) | +12 (+1 to +24) | 65–80 |
| Wattson · weak types · no advice · at ace level | 54 (43–64) | 65 (54–75) | +11 (+2 to +21) | 40–55 |
| Brawly · strong types · no advice · at ace level | 80 (71–87) | 89 (81–94) | +9 (+5 to +16) | 75–85 |
| Winona · neutral types · no advice · 3-4 below | 59 (51–67) | 66 (58–74) | +7 (+2 to +13) | 50–65 |
| Roxanne · neutral types · full advice · at ace level | 92 (87–95) | 99 (96–100) | +7 (+4 to +12) | 88–95 |
| Juan · strong types · partial advice · 1-2 below | 89 (80–94) | 94 (86–97) | +5 (0 to +12) | 80–90 |

## boss_plain

Picture: [PNG](lever_boss_plain.png), [SVG](lever_boss_plain.svg)

### By boss

| boss | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| Rival Route 103 | 2 | 1 | +11 | +17 | Rival Route 103 · strong types · no advice · at ace level |
| Roxanne | 27 | 23 | +17 | +36 | Roxanne · neutral types · no advice · 1-2 below |
| Rival Rustboro | 27 | 0 | 0 | 0 | Rival Rustboro · strong types · full advice · at ace level |
| Brawly | 27 | 27 | +22 | +37 | Brawly · strong types · no advice · 3-4 below |
| Rival Route 110 | 27 | 27 | +29 | +46 | Rival Route 110 · weak types · no advice · at ace level |
| Wally Mauville | 27 | 27 | +19 | +36 | Wally Mauville · neutral types · partial advice · 3-4 below |
| Wattson | 27 | 24 | +18 | +35 | Wattson · weak types · no advice · 1-2 below |
| Flannery | 27 | 21 | +17 | +51 | Flannery · weak types · no advice · 3-4 below |
| Norman | 27 | 22 | +18 | +40 | Norman · weak types · partial advice · 1-2 below |
| Rival Route 119 | 27 | 27 | +35 | +55 | Rival Route 119 · weak types · no advice · 1-2 below |
| Winona | 27 | 17 | +11 | +36 | Winona · weak types · partial advice · 3-4 below |
| Rival Lilycove | 27 | 27 | +34 | +55 | Rival Lilycove · weak types · no advice · at ace level |
| Tate and Liza | 27 | 14 | +7 | +32 | Tate and Liza · weak types · no advice · 1-2 below |
| Juan | 27 | 23 | +17 | +43 | Juan · weak types · no advice · 1-2 below |
| Wally Victory Road | 27 | 25 | +20 | +49 | Wally Victory Road · weak types · full advice · 3-4 below |
| Rival Ever Grande | 27 | 27 | +34 | +51 | Rival Ever Grande · weak types · no advice · 1-2 below |
| Sidney | 27 | 26 | +22 | +50 | Sidney · weak types · partial advice · 3-4 below |
| Phoebe | 27 | 15 | +13 | +49 | Phoebe · weak types · full advice · 1-2 below |
| Glacia | 27 | 18 | +11 | +38 | Glacia · weak types · no advice · 1-2 below |
| Drake | 27 | 21 | +16 | +39 | Drake · weak types · no advice · 3-4 below |
| Wallace | 27 | 26 | +16 | +42 | Wallace · weak types · no advice · 3-4 below |

### By advice

| advice | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| full advice | 180 | 142 | +17 | +52 | Rival Route 119 · strong types · full advice · 3-4 below |
| partial advice | 180 | 146 | +19 | +50 | Rival Lilycove · weak types · partial advice · 1-2 below |
| no advice | 182 | 150 | +21 | +55 | Rival Route 119 · weak types · no advice · 1-2 below |

### By level step

| level step | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| At ace level | 182 | 132 | +14 | +55 | Rival Lilycove · weak types · no advice · at ace level |
| 1-2 below | 180 | 145 | +19 | +55 | Rival Route 119 · weak types · no advice · 1-2 below |
| 3-4 below | 180 | 161 | +24 | +52 | Rival Route 119 · strong types · full advice · 3-4 below |

### By matchup class

| matchup class | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| strong | 181 | 112 | +10 | +52 | Rival Route 119 · strong types · full advice · 3-4 below |
| neutral | 181 | 161 | +19 | +48 | Rival Ever Grande · neutral types · no advice · 1-2 below |
| weak | 180 | 165 | +28 | +55 | Rival Route 119 · weak types · no advice · 1-2 below |

### Out-of-band cells brought into the band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Rival Route 110 · weak types · no advice · at ace level | 23 (16–32) | 69 (59–77) | +46 (+37 to +56) | 60–75 |
| Rival Route 119 · neutral types · full advice · 3-4 below | 20 (15–27) | 64 (57–70) | +44 (+37 to +51) | 50–65 |
| Rival Route 119 · neutral types · no advice · 1-2 below | 37 (31–44) | 80 (74–85) | +43 (+36 to +50) | 68–80 |
| Rival Lilycove · neutral types · no advice · 3-4 below | 22 (17–28) | 64 (58–70) | +42 (+36 to +49) | 50–65 |
| Rival Route 110 · weak types · full advice · 1-2 below | 17 (11–26) | 58 (48–67) | +41 (+32 to +51) | 45–60 |
| Rival Route 119 · neutral types · no advice · 3-4 below | 21 (16–27) | 62 (55–68) | +41 (+34 to +48) | 50–65 |
| Rival Route 110 · neutral types · no advice · 1-2 below | 35 (28–42) | 74 (67–80) | +39 (+32 to +46) | 68–80 |
| Rival Route 110 · strong types · full advice · 3-4 below | 35 (25–46) | 74 (63–82) | +39 (+29 to +50) | 65–80 |
| Rival Route 110 · neutral types · full advice · 1-2 below | 37 (30–44) | 76 (69–81) | +38 (+31 to +46) | 68–80 |
| Rival Route 110 · weak types · partial advice · at ace level | 30 (22–40) | 68 (58–76) | +38 (+27 to +49) | 60–75 |
| Brawly · neutral types · no advice · 1-2 below | 21 (15–28) | 56 (49–64) | +36 (+28 to +44) | 45–60 |
| Brawly · neutral types · partial advice · 1-2 below | 35 (28–43) | 70 (62–77) | +35 (+27 to +43) | 68–80 |
| Rival Route 110 · weak types · partial advice · 1-2 below | 14 (9–22) | 49 (39–59) | +35 (+26 to +45) | 45–60 |
| Brawly · strong types · partial advice · 3-4 below | 33 (25–43) | 67 (57–75) | +34 (+25 to +44) | 65–80 |
| Rival Route 110 · weak types · no advice · 1-2 below | 15 (9–23) | 49 (39–59) | +34 (+25 to +44) | 45–60 |
| Rival Route 110 · neutral types · partial advice · 1-2 below | 38 (31–45) | 72 (65–78) | +34 (+27 to +41) | 68–80 |
| Rival Lilycove · neutral types · partial advice · 1-2 below | 47 (41–54) | 80 (74–85) | +33 (+26 to +40) | 68–80 |
| Brawly · weak types · full advice · 3-4 below | 12 (7–20) | 44 (35–54) | +32 (+23 to +42) | 40–60 |
| Rival Route 110 · strong types · partial advice · 3-4 below | 35 (25–46) | 65 (54–75) | +30 (+21 to +41) | 65–80 |
| Rival Route 119 · weak types · partial advice · 3-4 below | 12 (7–22) | 40 (30–51) | +28 (+18 to +39) | 25–40 |
| Rival Route 110 · neutral types · full advice · at ace level | 61 (53–67) | 88 (82–92) | +27 (+21 to +34) | 78–88 |
| Rival Route 119 · neutral types · partial advice · at ace level | 60 (53–67) | 86 (81–91) | +26 (+20 to +33) | 78–88 |
| Rival Route 119 · weak types · no advice · 3-4 below | 6 (3–14) | 32 (23–43) | +26 (+18 to +37) | 25–40 |
| Roxanne · strong types · partial advice · 3-4 below | 44 (33–55) | 69 (58–78) | +25 (+15 to +36) | 65–80 |
| Rival Route 110 · neutral types · partial advice · at ace level | 62 (55–69) | 87 (81–91) | +24 (+18 to +32) | 78–88 |
| Roxanne · neutral types · full advice · 1-2 below | 66 (58–73) | 89 (84–93) | +24 (+18 to +31) | 80–90 |
| Rival Route 110 · weak types · full advice · 3-4 below | 3 (1–8) | 26 (18–35) | +23 (+16 to +32) | 25–40 |
| Rival Route 110 · strong types · full advice · 1-2 below | 62 (52–72) | 85 (76–91) | +22 (+15 to +33) | 80–90 |
| Rival Route 110 · strong types · no advice · 1-2 below | 59 (48–69) | 80 (70–87) | +21 (+12 to +32) | 80–90 |
| Wally Mauville · weak types · no advice · 3-4 below | 11 (6–19) | 32 (24–42) | +21 (+13 to +30) | 25–40 |
| Brawly · strong types · full advice · 1-2 below | 76 (67–83) | 96 (90–98) | +20 (+12 to +29) | 90–97 |
| Brawly · neutral types · full advice · 1-2 below | 64 (57–71) | 84 (77–89) | +19 (+13 to +27) | 80–90 |
| Brawly · weak types · full advice · 1-2 below | 53 (43–62) | 72 (63–80) | +19 (+13 to +28) | 60–75 |
| Brawly · neutral types · no advice · 3-4 below | 2 (1–6) | 21 (16–28) | +19 (+13 to +26) | 20–35 |
| Wattson · neutral types · full advice · 3-4 below | 57 (48–65) | 75 (67–82) | +18 (+9 to +28) | 65–80 |
| Brawly · strong types · partial advice · 1-2 below | 63 (53–72) | 81 (72–87) | +18 (+10 to +27) | 80–90 |
| Rival Route 110 · strong types · partial advice · 1-2 below | 65 (54–75) | 82 (73–89) | +18 (+9 to +28) | 80–90 |
| Rival Ever Grande · strong types · no advice · at ace level | 77 (68–83) | 94 (88–97) | +18 (+10 to +26) | 88–95 |
| Brawly · weak types · no advice · at ace level | 33 (25–43) | 50 (40–60) | +17 (+7 to +27) | 40–55 |
| Roxanne · strong types · full advice · 3-4 below | 70 (59–79) | 86 (77–92) | +16 (+7 to +27) | 80–90 |

6 more in `levers.csv`.

### Cells that jumped past their band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Rival Route 119 · weak types · no advice · 1-2 below | 15 (9–24) | 70 (59–79) | +55 (+44 to +65) | 45–60 |
| Rival Lilycove · weak types · no advice · at ace level | 35 (25–46) | 90 (81–95) | +55 (+43 to +66) | 60–75 |
| Rival Route 119 · strong types · full advice · 3-4 below | 39 (29–50) | 91 (83–96) | +52 (+40 to +64) | 65–80 |
| Rival Ever Grande · weak types · no advice · 1-2 below | 36 (28–45) | 87 (79–92) | +51 (+41 to +60) | 45–60 |
| Rival Lilycove · weak types · partial advice · 1-2 below | 21 (14–31) | 71 (61–80) | +50 (+39 to +61) | 45–60 |
| Flannery · weak types · no advice · 1-2 below | 38 (28–48) | 86 (77–92) | +49 (+37 to +60) | 45–60 |
| Rival Route 119 · weak types · partial advice · 1-2 below | 20 (13–30) | 69 (58–78) | +49 (+36 to +60) | 45–60 |
| Rival Route 119 · weak types · no advice · at ace level | 30 (21–41) | 79 (69–86) | +49 (+37 to +60) | 60–75 |
| Rival Lilycove · weak types · partial advice · at ace level | 36 (27–47) | 85 (76–91) | +49 (+37 to +60) | 60–75 |
| Phoebe · weak types · full advice · 1-2 below | 36 (27–47) | 85 (76–91) | +49 (+38 to +60) | 45–60 |
| Rival Ever Grande · neutral types · no advice · 1-2 below | 45 (36–54) | 93 (87–97) | +48 (+39 to +58) | 68–80 |
| Rival Route 119 · neutral types · partial advice · 3-4 below | 18 (14–24) | 66 (60–73) | +48 (+41 to +55) | 50–65 |
| Rival Lilycove · weak types · no advice · 1-2 below | 20 (13–30) | 68 (57–77) | +48 (+37 to +58) | 45–60 |
| Rival Route 119 · weak types · partial advice · at ace level | 39 (29–50) | 85 (76–91) | +46 (+36 to +57) | 60–75 |
| Rival Route 119 · weak types · full advice · 1-2 below | 28 (19–38) | 72 (62–81) | +45 (+35 to +56) | 45–60 |
| Rival Lilycove · neutral types · full advice · 3-4 below | 30 (25–37) | 75 (69–80) | +45 (+38 to +51) | 50–65 |
| Rival Ever Grande · neutral types · no advice · 3-4 below | 37 (29–46) | 81 (73–87) | +44 (+35 to +53) | 50–65 |
| Rival Route 119 · neutral types · partial advice · 1-2 below | 38 (32–45) | 82 (76–87) | +44 (+37 to +51) | 68–80 |
| Sidney · weak types · full advice · at ace level | 53 (41–65) | 97 (89–99) | +43 (+32 to +56) | 60–75 |
| Rival Lilycove · neutral types · no advice · 1-2 below | 40 (34–47) | 83 (78–88) | +43 (+36 to +49) | 68–80 |
| Rival Ever Grande · neutral types · full advice · at ace level | 51 (42–60) | 92 (86–96) | +42 (+33 to +51) | 78–88 |
| Rival Ever Grande · neutral types · full advice · 3-4 below | 42 (33–51) | 83 (76–89) | +42 (+33 to +51) | 50–65 |
| Rival Lilycove · weak types · full advice · 1-2 below | 29 (20–39) | 70 (59–79) | +41 (+31 to +52) | 45–60 |
| Rival Ever Grande · weak types · no advice · at ace level | 42 (34–51) | 83 (76–89) | +41 (+31 to +50) | 60–75 |
| Rival Lilycove · neutral types · full advice · 1-2 below | 50 (43–56) | 90 (85–93) | +40 (+33 to +47) | 68–80 |
| Rival Lilycove · neutral types · partial advice · 3-4 below | 28 (22–34) | 68 (61–74) | +40 (+33 to +47) | 50–65 |
| Rival Lilycove · weak types · full advice · 3-4 below | 9 (4–17) | 49 (38–60) | +40 (+30 to +51) | 25–40 |
| Rival Ever Grande · neutral types · full advice · 1-2 below | 51 (42–60) | 91 (84–95) | +40 (+31 to +49) | 68–80 |
| Rival Lilycove · weak types · full advice · at ace level | 46 (36–57) | 85 (76–91) | +39 (+28 to +50) | 60–75 |
| Norman · neutral types · partial advice · 3-4 below | 40 (34–47) | 79 (73–84) | +39 (+31 to +46) | 50–65 |
| Sidney · weak types · no advice · at ace level | 57 (44–68) | 95 (86–98) | +38 (+25 to +51) | 60–75 |
| Phoebe · weak types · full advice · at ace level | 51 (40–62) | 89 (80–94) | +38 (+26 to +49) | 60–75 |
| Brawly · strong types · no advice · 3-4 below | 22 (15–31) | 59 (49–68) | +37 (+26 to +48) | 35–50 |
| Rival Lilycove · strong types · no advice · 3-4 below | 60 (47–71) | 97 (89–99) | +37 (+26 to +49) | 65–80 |
| Rival Ever Grande · neutral types · partial advice · at ace level | 55 (46–64) | 92 (85–95) | +37 (+29 to +46) | 78–88 |
| Rival Ever Grande · neutral types · partial advice · 1-2 below | 50 (41–59) | 87 (79–92) | +37 (+27 to +46) | 68–80 |
| Rival Ever Grande · neutral types · partial advice · 3-4 below | 47 (38–56) | 83 (76–89) | +37 (+27 to +46) | 50–65 |
| Wally Mauville · neutral types · partial advice · 3-4 below | 45 (35–56) | 81 (71–88) | +36 (+25 to +48) | 50–65 |
| Rival Route 119 · strong types · partial advice · 3-4 below | 48 (37–58) | 84 (74–90) | +36 (+25 to +48) | 65–80 |
| Norman · neutral types · no advice · 3-4 below | 40 (33–46) | 75 (69–81) | +36 (+28 to +43) | 50–65 |

62 more in `levers.csv`.

### In-band cells thrown out

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Flannery · weak types · no advice · 3-4 below | 28 (19–38) | 79 (69–86) | +51 (+40 to +62) | 25–40 |
| Wally Victory Road · weak types · full advice · 3-4 below | 31 (23–40) | 80 (72–86) | +49 (+40 to +58) | 25–40 |
| Flannery · weak types · partial advice · 3-4 below | 38 (28–48) | 85 (76–91) | +48 (+35 to +59) | 25–40 |
| Wally Victory Road · weak types · no advice · 3-4 below | 36 (28–45) | 82 (75–88) | +47 (+37 to +56) | 25–40 |
| Rival Ever Grande · weak types · partial advice · 3-4 below | 28 (20–36) | 73 (65–80) | +46 (+37 to +55) | 25–40 |
| Rival Ever Grande · weak types · full advice · 3-4 below | 38 (29–46) | 82 (74–88) | +44 (+35 to +53) | 25–40 |
| Juan · weak types · no advice · 1-2 below | 57 (44–68) | 100 (94–100) | +43 (+32 to +56) | 45–60 |
| Rival Ever Grande · weak types · no advice · 3-4 below | 28 (20–36) | 70 (61–77) | +42 (+33 to +52) | 25–40 |
| Wally Victory Road · weak types · partial advice · 3-4 below | 38 (29–46) | 78 (70–85) | +41 (+31 to +51) | 25–40 |
| Norman · weak types · partial advice · 1-2 below | 47 (35–59) | 87 (76–93) | +40 (+29 to +53) | 45–60 |
| Sidney · weak types · partial advice · 1-2 below | 57 (44–68) | 97 (89–99) | +40 (+29 to +53) | 45–60 |
| Sidney · weak types · full advice · 1-2 below | 55 (42–67) | 93 (84–97) | +38 (+25 to +51) | 45–60 |
| Glacia · weak types · no advice · 1-2 below | 57 (44–68) | 95 (86–98) | +38 (+25 to +51) | 45–60 |
| Wally Victory Road · weak types · no advice · 1-2 below | 50 (41–59) | 88 (80–92) | +38 (+29 to +47) | 45–60 |
| Phoebe · weak types · full advice · 3-4 below | 34 (24–45) | 71 (61–80) | +38 (+27 to +49) | 25–40 |
| Norman · weak types · no advice · 1-2 below | 52 (39–64) | 88 (78–94) | +37 (+24 to +50) | 45–60 |
| Flannery · neutral types · no advice · 3-4 below | 54 (47–61) | 90 (85–94) | +36 (+29 to +44) | 50–65 |
| Juan · neutral types · no advice · 3-4 below | 58 (51–64) | 94 (90–96) | +36 (+29 to +43) | 50–65 |
| Wattson · weak types · no advice · 1-2 below | 25 (17–35) | 60 (49–70) | +35 (+23 to +47) | 25–40 |
| Norman · weak types · partial advice · 3-4 below | 25 (16–37) | 60 (47–71) | +35 (+22 to +48) | 25–40 |
| Winona · weak types · no advice · 3-4 below | 40 (30–51) | 75 (65–83) | +35 (+23 to +47) | 25–40 |
| Wattson · weak types · full advice · 3-4 below | 41 (31–52) | 75 (65–83) | +34 (+23 to +45) | 40–60 |
| Phoebe · weak types · partial advice · 3-4 below | 29 (20–39) | 62 (52–72) | +34 (+22 to +46) | 25–40 |
| Norman · weak types · no advice · 3-4 below | 28 (19–41) | 62 (49–73) | +33 (+21 to +46) | 25–40 |
| Wally Victory Road · weak types · full advice · 1-2 below | 56 (47–64) | 89 (82–94) | +33 (+24 to +43) | 45–60 |
| Wally Victory Road · neutral types · no advice · 3-4 below | 58 (48–67) | 91 (84–95) | +33 (+23 to +43) | 50–65 |
| Roxanne · weak types · no advice · at ace level | 40 (32–49) | 72 (64–80) | +32 (+23 to +42) | 40–55 |
| Wattson · weak types · partial advice · 1-2 below | 51 (40–62) | 84 (74–90) | +32 (+20 to +44) | 45–60 |
| Wattson · weak types · no advice · at ace level | 54 (43–64) | 86 (77–92) | +32 (+22 to +44) | 40–55 |
| Tate and Liza · weak types · no advice · 1-2 below | 55 (42–67) | 87 (76–93) | +32 (+21 to +44) | 45–60 |
| Flannery · weak types · no advice · at ace level | 65 (54–75) | 96 (90–99) | +31 (+22 to +42) | 60–75 |
| Phoebe · weak types · partial advice · 1-2 below | 45 (35–56) | 76 (66–84) | +31 (+18 to +44) | 45–60 |
| Wally Victory Road · weak types · full advice · at ace level | 63 (54–71) | 94 (88–97) | +31 (+23 to +40) | 60–75 |
| Winona · neutral types · no advice · 3-4 below | 59 (51–67) | 90 (84–94) | +31 (+22 to +39) | 50–65 |
| Rival Lilycove · strong types · full advice · 3-4 below | 68 (56–79) | 98 (91–100) | +30 (+20 to +43) | 65–80 |
| Wally Victory Road · weak types · partial advice · at ace level | 67 (58–74) | 97 (92–99) | +30 (+23 to +39) | 60–75 |
| Sidney · weak types · partial advice · at ace level | 65 (52–76) | 95 (86–98) | +30 (+16 to +44) | 60–75 |
| Wallace · neutral types · no advice · 3-4 below | 64 (55–71) | 94 (88–97) | +30 (+22 to +39) | 50–65 |
| Wallace · weak types · no advice · 1-2 below | 60 (50–69) | 90 (83–94) | +30 (+20 to +40) | 45–60 |
| Rival Ever Grande · weak types · full advice · 1-2 below | 55 (46–64) | 84 (77–90) | +29 (+21 to +38) | 45–60 |

69 more in `levers.csv`.

## boss_sharp

Picture: [PNG](lever_boss_sharp.png), [SVG](lever_boss_sharp.svg)

### By boss

| boss | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| Rival Route 103 | 2 | 0 | 0 | 0 | Rival Route 103 · strong types · no advice · at ace level |
| Roxanne | 27 | 3 | 0 | +12 | Roxanne · neutral types · no advice · 1-2 below |
| Rival Rustboro | 27 | 27 | -19 | -32 | Rival Rustboro · strong types · full advice · 3-4 below |
| Brawly | 27 | 1 | 0 | -10 | Brawly · weak types · full advice · 1-2 below |
| Rival Route 110 | 27 | 0 | -1 | -6 | Rival Route 110 · strong types · partial advice · at ace level |
| Wally Mauville | 27 | 2 | -1 | -8 | Wally Mauville · neutral types · no advice · 1-2 below |
| Wattson | 27 | 3 | -1 | -21 | Wattson · neutral types · full advice · 3-4 below |
| Flannery | 27 | 4 | -1 | +14 | Flannery · weak types · no advice · 1-2 below |
| Norman | 27 | 1 | +1 | +12 | Norman · weak types · full advice · 1-2 below |
| Rival Route 119 | 27 | 2 | -1 | -9 | Rival Route 119 · neutral types · full advice · 1-2 below |
| Winona | 27 | 0 | 0 | +5 | Winona · neutral types · full advice · 3-4 below |
| Rival Lilycove | 27 | 5 | -3 | +10 | Rival Lilycove · strong types · no advice · 1-2 below |
| Tate and Liza | 27 | 0 | 0 | -1 | Tate and Liza · neutral types · partial advice · 3-4 below |
| Juan | 27 | 6 | -4 | -16 | Juan · neutral types · partial advice · 3-4 below |
| Wally Victory Road | 27 | 2 | -3 | -11 | Wally Victory Road · neutral types · full advice · 1-2 below |
| Rival Ever Grande | 27 | 3 | -3 | -12 | Rival Ever Grande · neutral types · full advice · 3-4 below |
| Sidney | 27 | 5 | -3 | +13 | Sidney · weak types · full advice · at ace level |
| Phoebe | 27 | 1 | 0 | +14 | Phoebe · weak types · full advice · 1-2 below |
| Glacia | 27 | 6 | -1 | +15 | Glacia · weak types · no advice · 1-2 below |
| Drake | 27 | 2 | 0 | +9 | Drake · weak types · no advice · 1-2 below |
| Wallace | 27 | 0 | 0 | 0 | Wallace · strong types · full advice · at ace level |

### By advice

| advice | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| full advice | 180 | 23 | -2 | -32 | Rival Rustboro · strong types · full advice · 3-4 below |
| partial advice | 180 | 24 | -3 | -26 | Rival Rustboro · weak types · partial advice · at ace level |
| no advice | 182 | 26 | -2 | -24 | Rival Rustboro · neutral types · no advice · at ace level |

### By level step

| level step | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| At ace level | 182 | 20 | -2 | -26 | Rival Rustboro · weak types · partial advice · at ace level |
| 1-2 below | 180 | 28 | -2 | -23 | Rival Rustboro · weak types · no advice · 1-2 below |
| 3-4 below | 180 | 25 | -3 | -32 | Rival Rustboro · strong types · full advice · 3-4 below |

### By matchup class

| matchup class | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| strong | 181 | 21 | -2 | -32 | Rival Rustboro · strong types · full advice · 3-4 below |
| neutral | 181 | 35 | -3 | -24 | Rival Rustboro · neutral types · no advice · at ace level |
| weak | 180 | 17 | -1 | -26 | Rival Rustboro · weak types · partial advice · at ace level |

### Out-of-band cells brought into the band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Rival Rustboro · weak types · full advice · 1-2 below | 75 (66–82) | 55 (45–64) | -20 (-31 to -9) | 45–60 |
| Rival Rustboro · weak types · full advice · 3-4 below | 52 (42–62) | 33 (25–43) | -19 (-29 to -10) | 25–40 |
| Rival Rustboro · weak types · full advice · at ace level | 85 (77–91) | 67 (57–75) | -18 (-28 to -9) | 60–75 |
| Juan · neutral types · partial advice · 3-4 below | 66 (60–72) | 50 (43–57) | -16 (-24 to -9) | 50–65 |
| Flannery · weak types · no advice · 1-2 below | 38 (28–48) | 51 (40–62) | +14 (+1 to +26) | 45–60 |
| Phoebe · weak types · full advice · 1-2 below | 36 (27–47) | 50 (39–61) | +14 (+2 to +26) | 45–60 |
| Sidney · weak types · full advice · at ace level | 53 (41–65) | 67 (54–77) | +13 (0 to +27) | 60–75 |
| Roxanne · neutral types · no advice · 1-2 below | 39 (32–47) | 51 (44–59) | +12 (+5 to +19) | 45–60 |
| Juan · neutral types · no advice · 1-2 below | 83 (78–88) | 71 (65–77) | -12 (-19 to -5) | 68–80 |
| Wally Victory Road · neutral types · full advice · 1-2 below | 85 (77–91) | 74 (65–82) | -11 (-20 to -3) | 68–80 |
| Flannery · neutral types · partial advice · 1-2 below | 88 (82–92) | 77 (71–83) | -11 (-17 to -4) | 68–80 |
| Sidney · strong types · partial advice · 3-4 below | 87 (79–92) | 78 (69–84) | -9 (-18 to 0) | 65–80 |
| Sidney · neutral types · no advice · 1-2 below | 87 (82–91) | 78 (72–84) | -9 (-16 to -2) | 68–80 |
| Juan · neutral types · partial advice · 1-2 below | 83 (77–87) | 74 (68–79) | -9 (-15 to -2) | 68–80 |
| Sidney · strong types · no advice · at ace level | 98 (93–99) | 92 (85–95) | -6 (-12 to 0) | 88–95 |
| Wally Mauville · strong types · no advice · at ace level | 97 (93–98) | 94 (90–97) | -2 (-6 to 0) | 88–95 |

### Cells that jumped past their band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Rival Rustboro · weak types · partial advice · at ace level | 83 (74–89) | 57 (47–66) | -26 (-36 to -16) | 60–75 |
| Rival Rustboro · neutral types · partial advice · at ace level | 89 (80–94) | 66 (55–76) | -22 (-34 to -12) | 78–88 |
| Rival Rustboro · neutral types · full advice · 1-2 below | 84 (74–90) | 62 (52–72) | -21 (-32 to -12) | 68–80 |
| Rival Rustboro · neutral types · full advice · 3-4 below | 66 (55–76) | 45 (35–56) | -21 (-32 to -12) | 50–65 |
| Rival Rustboro · neutral types · full advice · at ace level | 89 (80–94) | 76 (66–84) | -12 (-23 to -3) | 78–88 |

### In-band cells thrown out

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Rival Rustboro · neutral types · no advice · at ace level | 84 (74–90) | 60 (49–70) | -24 (-34 to -16) | 78–88 |
| Rival Rustboro · weak types · no advice · at ace level | 70 (60–78) | 47 (38–57) | -23 (-33 to -14) | 60–75 |
| Rival Rustboro · weak types · no advice · 1-2 below | 57 (47–66) | 34 (25–44) | -23 (-34 to -13) | 45–60 |
| Rival Rustboro · strong types · no advice · 3-4 below | 66 (58–72) | 43 (36–51) | -22 (-29 to -16) | 65–80 |
| Rival Rustboro · weak types · partial advice · 1-2 below | 60 (50–69) | 38 (29–48) | -22 (-32 to -12) | 45–60 |
| Rival Rustboro · strong types · full advice · 1-2 below | 84 (78–89) | 63 (56–70) | -21 (-28 to -14) | 80–90 |
| Rival Rustboro · strong types · partial advice · at ace level | 95 (91–97) | 76 (69–82) | -19 (-26 to -13) | 88–95 |
| Rival Rustboro · strong types · no advice · 1-2 below | 86 (80–90) | 67 (59–73) | -19 (-26 to -13) | 80–90 |
| Rival Rustboro · strong types · no advice · at ace level | 95 (91–97) | 77 (71–83) | -18 (-24 to -12) | 88–95 |
| Rival Rustboro · strong types · partial advice · 1-2 below | 80 (74–85) | 63 (56–70) | -17 (-24 to -10) | 80–90 |
| Juan · strong types · no advice · 3-4 below | 79 (69–86) | 64 (53–73) | -15 (-27 to -3) | 65–80 |
| Glacia · weak types · no advice · 1-2 below | 57 (44–68) | 72 (59–81) | +15 (+1 to +29) | 45–60 |
| Rival Rustboro · weak types · partial advice · 3-4 below | 36 (27–46) | 24 (17–33) | -12 (-21 to -4) | 25–40 |
| Rival Rustboro · weak types · no advice · 3-4 below | 25 (18–34) | 14 (9–22) | -11 (-20 to -2) | 25–40 |
| Rival Rustboro · strong types · full advice · at ace level | 88 (83–92) | 78 (71–83) | -11 (-16 to -6) | 88–95 |
| Wattson · weak types · full advice · 1-2 below | 70 (59–79) | 80 (70–87) | +10 (0 to +20) | 60–75 |
| Juan · neutral types · no advice · 3-4 below | 58 (51–64) | 49 (43–56) | -9 (-16 to -1) | 50–65 |
| Roxanne · weak types · partial advice · at ace level | 72 (63–79) | 78 (70–85) | +7 (0 to +14) | 60–75 |

## boss_soft_pair

Picture: [PNG](lever_boss_soft_pair.png), [SVG](lever_boss_soft_pair.svg)

### By boss

| boss | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| Roxanne | 27 | 23 | +19 | +40 | Roxanne · strong types · partial advice · 3-4 below |
| Brawly | 27 | 27 | +27 | +44 | Brawly · strong types · partial advice · 3-4 below |
| Wattson | 27 | 21 | +15 | +35 | Wattson · weak types · no advice · 1-2 below |
| Flannery | 27 | 19 | +12 | +36 | Flannery · weak types · no advice · 1-2 below |
| Norman | 27 | 11 | +7 | +25 | Norman · weak types · partial advice · 1-2 below |
| Winona | 27 | 10 | +4 | +20 | Winona · neutral types · no advice · 3-4 below |
| Tate and Liza | 27 | 5 | +5 | +22 | Tate and Liza · weak types · no advice · 1-2 below |
| Juan | 27 | 23 | +12 | +27 | Juan · weak types · no advice · 1-2 below |
| Sidney | 27 | 7 | +5 | +15 | Sidney · neutral types · partial advice · 3-4 below |
| Phoebe | 27 | 3 | -2 | -9 | Phoebe · strong types · partial advice · 3-4 below |
| Glacia | 27 | 4 | +2 | +7 | Glacia · weak types · full advice · 1-2 below |
| Drake | 27 | 5 | -1 | -15 | Drake · neutral types · no advice · 3-4 below |
| Wallace | 27 | 4 | +4 | +16 | Wallace · weak types · no advice · 1-2 below |

### By advice

| advice | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| full advice | 117 | 37 | +7 | +40 | Brawly · strong types · full advice · 3-4 below |
| partial advice | 117 | 61 | +8 | +44 | Brawly · strong types · partial advice · 3-4 below |
| no advice | 117 | 64 | +10 | +44 | Brawly · strong types · no advice · 3-4 below |

### By level step

| level step | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| At ace level | 117 | 38 | +5 | +39 | Brawly · weak types · partial advice · at ace level |
| 1-2 below | 117 | 55 | +9 | +44 | Brawly · weak types · partial advice · 1-2 below |
| 3-4 below | 117 | 69 | +12 | +44 | Brawly · strong types · partial advice · 3-4 below |

### By matchup class

| matchup class | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| strong | 117 | 37 | +6 | +44 | Brawly · strong types · partial advice · 3-4 below |
| neutral | 117 | 66 | +7 | +35 | Brawly · neutral types · full advice · 3-4 below |
| weak | 117 | 59 | +12 | +44 | Brawly · weak types · partial advice · 1-2 below |

### Out-of-band cells brought into the band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Brawly · strong types · partial advice · 3-4 below | 33 (25–43) | 77 (68–84) | +44 (+33 to +54) | 65–80 |
| Brawly · weak types · full advice · 3-4 below | 12 (7–20) | 50 (40–60) | +38 (+29 to +48) | 40–60 |
| Brawly · neutral types · no advice · 1-2 below | 21 (15–28) | 51 (44–59) | +31 (+23 to +39) | 45–60 |
| Brawly · weak types · partial advice · 3-4 below | 4 (2–10) | 33 (25–43) | +29 (+21 to +39) | 25–40 |
| Brawly · weak types · no advice · 1-2 below | 13 (8–21) | 37 (28–47) | +24 (+16 to +34) | 25–40 |
| Roxanne · neutral types · full advice · 3-4 below | 43 (36–51) | 65 (57–72) | +22 (+14 to +30) | 65–80 |
| Brawly · strong types · full advice · 1-2 below | 76 (67–83) | 97 (92–99) | +21 (+13 to +30) | 90–97 |
| Roxanne · neutral types · partial advice · 1-2 below | 60 (52–67) | 80 (73–85) | +20 (+13 to +28) | 68–80 |
| Brawly · neutral types · partial advice · at ace level | 68 (60–74) | 87 (81–91) | +19 (+13 to +27) | 78–88 |
| Roxanne · neutral types · no advice · 3-4 below | 12 (8–18) | 31 (24–38) | +19 (+12 to +26) | 20–35 |
| Wattson · strong types · full advice · 3-4 below | 69 (61–75) | 86 (80–91) | +18 (+12 to +24) | 80–90 |
| Drake · neutral types · no advice · 3-4 below | 77 (68–84) | 62 (52–71) | -15 (-25 to -6) | 50–65 |
| Wattson · neutral types · full advice · 3-4 below | 57 (48–65) | 71 (62–78) | +14 (+4 to +25) | 65–80 |
| Norman · neutral types · partial advice · 3-4 below | 40 (34–47) | 54 (47–61) | +14 (+7 to +21) | 50–65 |
| Norman · neutral types · no advice · 3-4 below | 40 (33–46) | 50 (44–57) | +11 (+4 to +18) | 50–65 |
| Sidney · weak types · no advice · at ace level | 57 (44–68) | 67 (54–77) | +10 (+1 to +21) | 60–75 |
| Norman · neutral types · no advice · 1-2 below | 67 (60–73) | 76 (70–81) | +10 (+4 to +16) | 68–80 |
| Brawly · strong types · full advice · at ace level | 92 (85–96) | 100 (96–100) | +8 (+4 to +15) | 95–100 |
| Drake · neutral types · no advice · at ace level | 91 (84–95) | 84 (76–90) | -7 (-15 to -1) | 78–88 |

### Cells that jumped past their band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Brawly · strong types · no advice · 3-4 below | 22 (15–31) | 66 (56–75) | +44 (+34 to +54) | 35–50 |
| Brawly · weak types · partial advice · 1-2 below | 19 (13–28) | 63 (53–72) | +44 (+35 to +54) | 45–60 |
| Roxanne · strong types · partial advice · 3-4 below | 44 (33–55) | 84 (74–90) | +40 (+29 to +51) | 65–80 |
| Brawly · weak types · partial advice · at ace level | 43 (34–53) | 82 (73–88) | +39 (+29 to +49) | 60–75 |
| Flannery · weak types · no advice · 1-2 below | 38 (28–48) | 74 (63–82) | +36 (+27 to +47) | 45–60 |
| Roxanne · neutral types · no advice · 1-2 below | 39 (32–47) | 71 (63–77) | +31 (+23 to +39) | 45–60 |
| Brawly · strong types · partial advice · 1-2 below | 63 (53–72) | 94 (88–97) | +31 (+21 to +41) | 80–90 |
| Wattson · neutral types · partial advice · 3-4 below | 40 (32–49) | 71 (62–78) | +31 (+21 to +41) | 50–65 |
| Brawly · weak types · no advice · at ace level | 33 (25–43) | 62 (52–71) | +29 (+20 to +39) | 40–55 |
| Brawly · weak types · full advice · 1-2 below | 53 (43–62) | 81 (72–87) | +28 (+19 to +38) | 60–75 |
| Roxanne · neutral types · full advice · 1-2 below | 66 (58–73) | 93 (88–96) | +28 (+20 to +35) | 80–90 |
| Roxanne · strong types · full advice · 3-4 below | 70 (59–79) | 96 (90–99) | +26 (+16 to +38) | 80–90 |
| Brawly · neutral types · full advice · 1-2 below | 64 (57–71) | 91 (85–94) | +26 (+20 to +34) | 80–90 |
| Brawly · neutral types · no advice · at ace level | 52 (44–59) | 78 (71–84) | +26 (+19 to +34) | 60–75 |
| Wattson · strong types · partial advice · 3-4 below | 63 (55–70) | 82 (75–87) | +19 (+11 to +26) | 65–80 |
| Wattson · weak types · partial advice · 3-4 below | 24 (16–34) | 41 (31–52) | +18 (+7 to +29) | 25–40 |
| Brawly · strong types · partial advice · at ace level | 81 (72–87) | 97 (92–99) | +16 (+9 to +25) | 88–95 |
| Brawly · neutral types · full advice · at ace level | 86 (80–91) | 99 (96–100) | +12 (+8 to +19) | 88–95 |

### In-band cells thrown out

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Wattson · weak types · no advice · 1-2 below | 25 (17–35) | 60 (49–70) | +35 (+23 to +47) | 25–40 |
| Roxanne · strong types · no advice · 3-4 below | 44 (33–55) | 78 (67–85) | +34 (+21 to +46) | 35–50 |
| Flannery · weak types · no advice · 3-4 below | 28 (19–38) | 61 (50–71) | +34 (+22 to +45) | 25–40 |
| Flannery · neutral types · no advice · 3-4 below | 54 (47–61) | 87 (82–91) | +33 (+27 to +41) | 50–65 |
| Roxanne · weak types · no advice · at ace level | 40 (32–49) | 72 (64–80) | +32 (+22 to +43) | 40–55 |
| Wattson · weak types · no advice · 3-4 below | 4 (1–10) | 35 (25–46) | +31 (+21 to +42) | 0–10 |
| Wattson · neutral types · no advice · 3-4 below | 35 (27–44) | 64 (55–72) | +29 (+19 to +39) | 20–35 |
| Roxanne · weak types · no advice · 1-2 below | 25 (18–33) | 53 (44–62) | +28 (+19 to +38) | 25–40 |
| Wattson · strong types · no advice · 3-4 below | 48 (41–56) | 76 (69–82) | +28 (+20 to +37) | 35–50 |
| Flannery · weak types · partial advice · 3-4 below | 38 (28–48) | 65 (54–75) | +28 (+17 to +39) | 25–40 |
| Juan · weak types · no advice · 1-2 below | 57 (44–68) | 83 (72–91) | +27 (+17 to +39) | 45–60 |
| Wattson · weak types · no advice · at ace level | 54 (43–64) | 80 (70–87) | +26 (+15 to +38) | 40–55 |
| Norman · weak types · partial advice · 1-2 below | 47 (35–59) | 72 (59–81) | +25 (+9 to +40) | 45–60 |
| Roxanne · weak types · partial advice · 1-2 below | 52 (43–60) | 76 (67–83) | +24 (+15 to +34) | 45–60 |
| Brawly · strong types · no advice · 1-2 below | 66 (56–75) | 90 (83–94) | +24 (+13 to +35) | 60–75 |
| Flannery · neutral types · partial advice · 3-4 below | 62 (55–69) | 86 (80–90) | +24 (+18 to +31) | 50–65 |
| Flannery · weak types · no advice · at ace level | 65 (54–75) | 89 (80–94) | +24 (+16 to +34) | 60–75 |
| Juan · neutral types · no advice · 3-4 below | 58 (51–64) | 81 (76–86) | +24 (+17 to +31) | 50–65 |
| Norman · weak types · partial advice · 3-4 below | 25 (16–37) | 48 (36–61) | +23 (+11 to +37) | 25–40 |
| Norman · weak types · no advice · 3-4 below | 28 (19–41) | 52 (39–64) | +23 (+8 to +38) | 25–40 |
| Roxanne · weak types · full advice · 3-4 below | 45 (36–54) | 67 (58–74) | +22 (+12 to +31) | 40–60 |
| Tate and Liza · weak types · no advice · 1-2 below | 55 (42–67) | 77 (65–86) | +22 (+13 to +34) | 45–60 |
| Brawly · weak types · full advice · at ace level | 76 (67–83) | 97 (92–99) | +21 (+13 to +30) | 75–85 |
| Roxanne · weak types · partial advice · 3-4 below | 25 (18–33) | 46 (37–55) | +21 (+12 to +30) | 25–40 |
| Roxanne · strong types · no advice · 1-2 below | 75 (65–83) | 95 (88–98) | +20 (+10 to +31) | 60–75 |
| Winona · neutral types · no advice · 3-4 below | 59 (51–67) | 79 (72–85) | +20 (+12 to +29) | 50–65 |
| Juan · strong types · no advice · 3-4 below | 79 (69–86) | 98 (91–99) | +19 (+9 to +29) | 65–80 |
| Roxanne · weak types · partial advice · at ace level | 72 (63–79) | 89 (82–94) | +18 (+9 to +26) | 60–75 |
| Roxanne · weak types · no advice · 3-4 below | 5 (2–10) | 22 (16–31) | +18 (+11 to +26) | 0–10 |
| Brawly · strong types · no advice · at ace level | 80 (71–87) | 97 (92–99) | +17 (+10 to +26) | 75–85 |
| Norman · weak types · no advice · 1-2 below | 52 (39–64) | 68 (56–79) | +17 (+3 to +30) | 45–60 |
| Juan · weak types · no advice · at ace level | 72 (59–81) | 88 (78–94) | +17 (+5 to +29) | 60–75 |
| Wattson · weak types · partial advice · 1-2 below | 51 (40–62) | 68 (57–77) | +16 (+4 to +28) | 45–60 |
| Flannery · strong types · no advice · 3-4 below | 73 (64–81) | 89 (81–94) | +16 (+8 to +25) | 65–80 |
| Wallace · weak types · no advice · 1-2 below | 60 (50–69) | 76 (67–83) | +16 (+5 to +27) | 45–60 |
| Wattson · neutral types · partial advice · 1-2 below | 71 (62–78) | 86 (78–91) | +15 (+7 to +23) | 68–80 |
| Wattson · weak types · partial advice · at ace level | 74 (63–82) | 89 (80–94) | +15 (+6 to +25) | 60–75 |
| Brawly · weak types · no advice · 3-4 below | 1 (0–5) | 15 (9–23) | +14 (+7 to +22) | 0–10 |
| Roxanne · strong types · partial advice · 1-2 below | 84 (74–90) | 98 (91–99) | +14 (+6 to +23) | 80–90 |
| Winona · weak types · no advice · 3-4 below | 40 (30–51) | 54 (43–64) | +14 (+3 to +25) | 25–40 |

13 more in `levers.csv`.

## boss_spread_far

Picture: [PNG](lever_boss_spread_far.png), [SVG](lever_boss_spread_far.svg)

### By boss

| boss | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| Roxanne | 27 | 23 | +14 | +27 | Roxanne · neutral types · no advice · 1-2 below |
| Rival Rustboro | 27 | 14 | +7 | +18 | Rival Rustboro · neutral types · no advice · 1-2 below |
| Brawly | 27 | 27 | +16 | +29 | Brawly · neutral types · no advice · at ace level |
| Rival Route 110 | 27 | 24 | +10 | +17 | Rival Route 110 · weak types · no advice · at ace level |
| Wally Mauville | 27 | 20 | +10 | +24 | Wally Mauville · neutral types · partial advice · 3-4 below |
| Wattson | 27 | 11 | +7 | +16 | Wattson · strong types · no advice · 3-4 below |
| Flannery | 27 | 11 | +7 | +26 | Flannery · weak types · no advice · 1-2 below |
| Norman | 27 | 13 | +8 | +23 | Norman · weak types · partial advice · 1-2 below |
| Rival Route 119 | 27 | 20 | +14 | +30 | Rival Route 119 · weak types · partial advice · at ace level |
| Winona | 27 | 12 | +6 | +19 | Winona · weak types · partial advice · 3-4 below |
| Rival Lilycove | 27 | 17 | +12 | +29 | Rival Lilycove · weak types · partial advice · at ace level |
| Tate and Liza | 27 | 8 | +5 | +22 | Tate and Liza · weak types · no advice · 1-2 below |
| Juan | 27 | 8 | +6 | +17 | Juan · neutral types · no advice · 3-4 below |
| Wally Victory Road | 27 | 12 | +6 | +17 | Wally Victory Road · weak types · full advice · 3-4 below |
| Rival Ever Grande | 27 | 13 | +7 | +17 | Rival Ever Grande · strong types · no advice · 3-4 below |
| Sidney | 27 | 6 | +5 | +15 | Sidney · weak types · full advice · 3-4 below |
| Phoebe | 27 | 9 | +5 | +15 | Phoebe · weak types · full advice · 1-2 below |
| Glacia | 27 | 2 | +3 | +18 | Glacia · weak types · no advice · 1-2 below |
| Drake | 27 | 5 | +4 | +15 | Drake · weak types · no advice · 3-4 below |
| Wallace | 27 | 11 | +6 | +14 | Wallace · neutral types · no advice · 3-4 below |

### By advice

| advice | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| full advice | 180 | 85 | +7 | +24 | Brawly · strong types · full advice · 3-4 below |
| partial advice | 180 | 85 | +8 | +30 | Rival Route 119 · weak types · partial advice · at ace level |
| no advice | 180 | 96 | +9 | +29 | Brawly · neutral types · no advice · at ace level |

### By level step

| level step | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| At ace level | 180 | 73 | +6 | +30 | Rival Route 119 · weak types · partial advice · at ace level |
| 1-2 below | 180 | 97 | +8 | +27 | Roxanne · neutral types · no advice · 1-2 below |
| 3-4 below | 180 | 96 | +9 | +24 | Brawly · strong types · full advice · 3-4 below |

### By matchup class

| matchup class | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| strong | 180 | 68 | +6 | +24 | Brawly · strong types · full advice · 3-4 below |
| neutral | 180 | 103 | +8 | +29 | Brawly · neutral types · no advice · at ace level |
| weak | 180 | 95 | +10 | +30 | Rival Route 119 · weak types · partial advice · at ace level |

### Out-of-band cells brought into the band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Rival Route 119 · weak types · partial advice · at ace level | 39 (29–50) | 69 (58–78) | +30 (+20 to +41) | 60–75 |
| Rival Lilycove · weak types · partial advice · at ace level | 36 (27–47) | 65 (54–75) | +29 (+16 to +41) | 60–75 |
| Brawly · weak types · partial advice · at ace level | 43 (34–53) | 69 (59–77) | +26 (+18 to +36) | 60–75 |
| Rival Route 119 · weak types · full advice · 1-2 below | 28 (19–38) | 51 (40–62) | +24 (+16 to +34) | 45–60 |
| Brawly · strong types · no advice · 3-4 below | 22 (15–31) | 45 (36–55) | +23 (+13 to +34) | 35–50 |
| Roxanne · strong types · partial advice · 3-4 below | 44 (33–55) | 66 (55–76) | +22 (+11 to +34) | 65–80 |
| Wally Mauville · strong types · full advice · 3-4 below | 57 (49–64) | 79 (72–84) | +22 (+17 to +29) | 65–80 |
| Brawly · strong types · partial advice · 1-2 below | 63 (53–72) | 85 (77–91) | +22 (+13 to +32) | 80–90 |
| Norman · neutral types · partial advice · 3-4 below | 40 (34–47) | 62 (55–68) | +22 (+14 to +29) | 50–65 |
| Wally Mauville · strong types · partial advice · 3-4 below | 58 (50–65) | 79 (73–85) | +22 (+15 to +29) | 65–80 |
| Roxanne · neutral types · full advice · 1-2 below | 66 (58–73) | 87 (81–91) | +21 (+15 to +29) | 80–90 |
| Brawly · neutral types · full advice · 1-2 below | 64 (57–71) | 86 (79–90) | +21 (+15 to +28) | 80–90 |
| Rival Route 119 · weak types · full advice · at ace level | 54 (43–64) | 75 (65–83) | +21 (+10 to +33) | 60–75 |
| Roxanne · strong types · full advice · 3-4 below | 70 (59–79) | 90 (81–95) | +20 (+11 to +30) | 80–90 |
| Roxanne · neutral types · no advice · 3-4 below | 12 (8–18) | 32 (25–39) | +20 (+13 to +28) | 20–35 |
| Brawly · neutral types · partial advice · at ace level | 68 (60–74) | 86 (80–91) | +19 (+12 to +26) | 78–88 |
| Rival Route 119 · strong types · partial advice · 3-4 below | 48 (37–58) | 66 (55–76) | +19 (+9 to +29) | 65–80 |
| Rival Rustboro · neutral types · no advice · 1-2 below | 62 (52–72) | 80 (70–87) | +18 (+9 to +28) | 68–80 |
| Rival Ever Grande · strong types · no advice · 3-4 below | 62 (53–70) | 78 (70–85) | +17 (+8 to +26) | 65–80 |
| Rival Lilycove · weak types · full advice · 1-2 below | 29 (20–39) | 45 (35–56) | +16 (+7 to +27) | 45–60 |
| Rival Lilycove · neutral types · full advice · at ace level | 64 (58–70) | 80 (74–84) | +15 (+10 to +21) | 78–88 |
| Phoebe · weak types · full advice · 1-2 below | 36 (27–47) | 51 (40–62) | +15 (+5 to +26) | 45–60 |
| Phoebe · weak types · no advice · at ace level | 56 (45–67) | 71 (61–80) | +15 (+4 to +26) | 60–75 |
| Rival Rustboro · strong types · full advice · 3-4 below | 61 (53–67) | 75 (68–81) | +14 (+9 to +21) | 65–80 |
| Brawly · strong types · full advice · 1-2 below | 76 (67–83) | 90 (83–94) | +14 (+6 to +23) | 90–97 |
| Brawly · weak types · full advice · 1-2 below | 53 (43–62) | 67 (57–75) | +14 (+6 to +23) | 60–75 |
| Brawly · weak types · no advice · at ace level | 33 (25–43) | 47 (38–57) | +14 (+6 to +23) | 40–55 |
| Rival Rustboro · neutral types · partial advice · 1-2 below | 64 (53–73) | 78 (67–85) | +14 (+3 to +25) | 68–80 |
| Wally Mauville · neutral types · no advice · 3-4 below | 45 (35–56) | 59 (48–69) | +14 (+5 to +24) | 50–65 |
| Rival Route 119 · weak types · full advice · 3-4 below | 15 (9–24) | 29 (20–39) | +14 (+8 to +23) | 25–40 |
| Phoebe · weak types · partial advice · at ace level | 56 (45–67) | 70 (59–79) | +14 (+3 to +25) | 60–75 |
| Sidney · weak types · full advice · at ace level | 53 (41–65) | 67 (54–77) | +13 (+2 to +25) | 60–75 |
| Rival Rustboro · neutral types · no advice · 3-4 below | 42 (32–53) | 55 (44–65) | +12 (+3 to +23) | 50–65 |
| Norman · neutral types · no advice · 3-4 below | 40 (33–46) | 52 (45–58) | +12 (+5 to +19) | 50–65 |
| Rival Ever Grande · strong types · full advice · 3-4 below | 64 (55–72) | 76 (67–83) | +12 (+4 to +20) | 65–80 |
| Rival Ever Grande · strong types · partial advice · at ace level | 78 (70–85) | 90 (83–94) | +12 (+6 to +19) | 88–95 |
| Phoebe · weak types · full advice · at ace level | 51 (40–62) | 62 (52–72) | +11 (0 to +23) | 60–75 |
| Wally Mauville · weak types · full advice · at ace level | 56 (46–65) | 67 (57–75) | +11 (+3 to +20) | 60–75 |
| Wally Victory Road · neutral types · no advice · at ace level | 76 (67–83) | 87 (79–92) | +11 (+3 to +20) | 78–88 |
| Rival Route 110 · strong types · full advice · at ace level | 80 (70–87) | 90 (81–95) | +10 (+3 to +19) | 88–95 |

9 more in `levers.csv`.

### Cells that jumped past their band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Brawly · neutral types · no advice · at ace level | 52 (44–59) | 81 (74–87) | +29 (+22 to +37) | 60–75 |
| Roxanne · neutral types · no advice · 1-2 below | 39 (32–47) | 66 (59–73) | +27 (+19 to +35) | 45–60 |
| Flannery · weak types · no advice · 1-2 below | 38 (28–48) | 64 (53–73) | +26 (+15 to +38) | 45–60 |
| Wally Mauville · neutral types · partial advice · 3-4 below | 45 (35–56) | 69 (58–78) | +24 (+16 to +34) | 50–65 |
| Roxanne · neutral types · partial advice · 1-2 below | 60 (52–67) | 82 (76–88) | +22 (+16 to +30) | 68–80 |
| Wally Mauville · neutral types · full advice · 3-4 below | 49 (38–60) | 68 (57–77) | +19 (+10 to +29) | 50–65 |
| Wally Mauville · strong types · no advice · 3-4 below | 63 (56–70) | 82 (75–87) | +18 (+12 to +25) | 65–80 |
| Rival Lilycove · strong types · no advice · 1-2 below | 73 (61–83) | 92 (82–96) | +18 (+7 to +31) | 80–90 |
| Brawly · strong types · partial advice · at ace level | 81 (72–87) | 97 (92–99) | +16 (+10 to +24) | 88–95 |
| Norman · neutral types · no advice · 1-2 below | 67 (60–73) | 83 (77–87) | +16 (+10 to +22) | 68–80 |
| Rival Lilycove · strong types · no advice · at ace level | 85 (74–92) | 97 (89–99) | +12 (+2 to +23) | 88–95 |
| Brawly · neutral types · full advice · at ace level | 86 (80–91) | 96 (91–98) | +9 (+5 to +15) | 88–95 |

### In-band cells thrown out

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Roxanne · weak types · no advice · at ace level | 40 (32–49) | 65 (56–73) | +25 (+17 to +34) | 40–55 |
| Roxanne · weak types · full advice · 3-4 below | 45 (36–54) | 68 (60–76) | +23 (+15 to +32) | 40–60 |
| Norman · weak types · partial advice · 1-2 below | 47 (35–59) | 70 (57–80) | +23 (+12 to +36) | 45–60 |
| Tate and Liza · weak types · no advice · 1-2 below | 55 (42–67) | 77 (65–86) | +22 (+9 to +35) | 45–60 |
| Flannery · weak types · no advice · at ace level | 65 (54–75) | 86 (77–92) | +21 (+12 to +32) | 60–75 |
| Roxanne · strong types · no advice · 3-4 below | 44 (33–55) | 62 (52–72) | +19 (+8 to +30) | 35–50 |
| Winona · weak types · no advice · 3-4 below | 40 (30–51) | 59 (48–69) | +19 (+8 to +30) | 25–40 |
| Flannery · neutral types · no advice · 3-4 below | 54 (47–61) | 72 (65–78) | +18 (+11 to +26) | 50–65 |
| Glacia · weak types · no advice · 1-2 below | 57 (44–68) | 75 (63–84) | +18 (+5 to +32) | 45–60 |
| Juan · neutral types · no advice · 3-4 below | 58 (51–64) | 75 (68–80) | +17 (+9 to +24) | 50–65 |
| Juan · weak types · no advice · 1-2 below | 57 (44–68) | 73 (61–83) | +17 (+2 to +31) | 45–60 |
| Wally Victory Road · weak types · full advice · 3-4 below | 31 (23–40) | 48 (39–56) | +17 (+9 to +25) | 25–40 |
| Winona · neutral types · no advice · 3-4 below | 59 (51–67) | 76 (68–82) | +16 (+9 to +24) | 50–65 |
| Wattson · strong types · no advice · 3-4 below | 48 (41–56) | 64 (57–71) | +16 (+9 to +24) | 35–50 |
| Wally Victory Road · neutral types · partial advice · 3-4 below | 62 (52–71) | 78 (69–85) | +16 (+8 to +25) | 50–65 |
| Roxanne · strong types · no advice · 1-2 below | 75 (65–83) | 90 (81–95) | +15 (+4 to +26) | 60–75 |
| Roxanne · weak types · partial advice · 1-2 below | 52 (43–60) | 67 (58–74) | +15 (+7 to +24) | 45–60 |
| Brawly · strong types · no advice · 1-2 below | 66 (56–75) | 81 (72–87) | +15 (+7 to +24) | 60–75 |
| Brawly · weak types · full advice · at ace level | 76 (67–83) | 91 (84–95) | +15 (+9 to +23) | 75–85 |
| Flannery · neutral types · partial advice · 3-4 below | 62 (55–69) | 77 (71–83) | +15 (+8 to +22) | 50–65 |
| Norman · neutral types · full advice · 3-4 below | 61 (55–68) | 76 (70–81) | +15 (+8 to +21) | 50–65 |
| Wallace · neutral types · no advice · 3-4 below | 64 (55–71) | 78 (70–84) | +14 (+6 to +23) | 50–65 |
| Roxanne · weak types · partial advice · at ace level | 72 (63–79) | 86 (78–91) | +14 (+8 to +22) | 60–75 |
| Wally Mauville · neutral types · full advice · 1-2 below | 79 (69–86) | 92 (85–97) | +14 (+5 to +24) | 68–80 |
| Wally Mauville · neutral types · no advice · 1-2 below | 79 (69–86) | 92 (85–97) | +14 (+6 to +23) | 68–80 |
| Flannery · weak types · no advice · 3-4 below | 28 (19–38) | 41 (31–52) | +14 (+3 to +25) | 25–40 |
| Norman · strong types · partial advice · 3-4 below | 71 (61–80) | 85 (76–91) | +14 (+6 to +23) | 65–80 |
| Rival Ever Grande · weak types · full advice · 3-4 below | 38 (29–46) | 51 (42–60) | +13 (+6 to +22) | 25–40 |
| Sidney · weak types · full advice · 1-2 below | 55 (42–67) | 68 (56–79) | +13 (0 to +27) | 45–60 |
| Wallace · weak types · partial advice · at ace level | 75 (66–82) | 88 (80–93) | +13 (+3 to +23) | 60–75 |
| Roxanne · strong types · partial advice · 1-2 below | 84 (74–90) | 96 (90–99) | +12 (+5 to +22) | 80–90 |
| Wattson · weak types · no advice · at ace level | 54 (43–64) | 66 (55–76) | +12 (+3 to +23) | 40–55 |
| Wally Victory Road · weak types · partial advice · at ace level | 67 (58–74) | 79 (71–85) | +12 (+5 to +21) | 60–75 |
| Tate and Liza · weak types · no advice · at ace level | 75 (63–84) | 87 (76–93) | +12 (+5 to +22) | 60–75 |
| Wally Victory Road · weak types · partial advice · 3-4 below | 38 (29–46) | 49 (40–58) | +12 (+3 to +21) | 25–40 |
| Wally Victory Road · weak types · no advice · 1-2 below | 50 (41–59) | 62 (53–70) | +12 (+3 to +21) | 45–60 |
| Wally Mauville · strong types · full advice · 1-2 below | 82 (75–87) | 93 (88–96) | +11 (+7 to +17) | 80–90 |
| Brawly · strong types · no advice · at ace level | 80 (71–87) | 91 (84–95) | +11 (+5 to +19) | 75–85 |
| Wally Victory Road · weak types · full advice · 1-2 below | 56 (47–64) | 67 (58–74) | +11 (+2 to +20) | 45–60 |
| Rival Rustboro · weak types · partial advice · 3-4 below | 36 (27–46) | 46 (37–56) | +10 (+1 to +20) | 25–40 |

16 more in `levers.csv`.

## boss_spread_near

Picture: [PNG](lever_boss_spread_near.png), [SVG](lever_boss_spread_near.svg)

### By boss

| boss | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| Roxanne | 27 | 26 | -18 | -32 | Roxanne · strong types · partial advice · 1-2 below |
| Rival Rustboro | 27 | 18 | -9 | -18 | Rival Rustboro · weak types · full advice · 3-4 below |
| Brawly | 27 | 24 | -17 | -29 | Brawly · neutral types · partial advice · at ace level |
| Rival Route 110 | 27 | 22 | -12 | -22 | Rival Route 110 · weak types · full advice · at ace level |
| Wally Mauville | 27 | 22 | -12 | -20 | Wally Mauville · strong types · no advice · 1-2 below |
| Wattson | 27 | 13 | -8 | -26 | Wattson · neutral types · full advice · 3-4 below |
| Flannery | 27 | 11 | -6 | -18 | Flannery · weak types · full advice · 3-4 below |
| Norman | 27 | 17 | -11 | -22 | Norman · neutral types · no advice · 3-4 below |
| Rival Route 119 | 27 | 24 | -16 | -35 | Rival Route 119 · strong types · full advice · 1-2 below |
| Winona | 27 | 13 | -5 | -17 | Winona · neutral types · partial advice · 3-4 below |
| Rival Lilycove | 27 | 11 | -8 | -23 | Rival Lilycove · strong types · full advice · 3-4 below |
| Tate and Liza | 27 | 9 | -5 | -22 | Tate and Liza · weak types · no advice · 3-4 below |
| Juan | 27 | 12 | -7 | -25 | Juan · weak types · partial advice · 3-4 below |
| Wally Victory Road | 27 | 10 | -7 | -19 | Wally Victory Road · weak types · full advice · 1-2 below |
| Rival Ever Grande | 27 | 15 | -9 | -19 | Rival Ever Grande · neutral types · full advice · 3-4 below |
| Sidney | 27 | 12 | -7 | -20 | Sidney · weak types · no advice · 1-2 below |
| Phoebe | 27 | 8 | -4 | -16 | Phoebe · weak types · partial advice · 1-2 below |
| Glacia | 27 | 6 | -5 | -20 | Glacia · weak types · no advice · 3-4 below |
| Drake | 27 | 9 | -6 | -19 | Drake · neutral types · partial advice · 3-4 below |
| Wallace | 27 | 15 | -7 | -15 | Wallace · weak types · no advice · 3-4 below |

### By advice

| advice | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| full advice | 180 | 86 | -8 | -35 | Rival Route 119 · strong types · full advice · 1-2 below |
| partial advice | 180 | 104 | -9 | -32 | Roxanne · strong types · partial advice · 1-2 below |
| no advice | 180 | 107 | -9 | -31 | Roxanne · neutral types · no advice · at ace level |

### By level step

| level step | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| At ace level | 180 | 92 | -8 | -31 | Roxanne · neutral types · no advice · at ace level |
| 1-2 below | 180 | 99 | -9 | -35 | Rival Route 119 · strong types · full advice · 1-2 below |
| 3-4 below | 180 | 106 | -9 | -30 | Roxanne · strong types · full advice · 3-4 below |

### By matchup class

| matchup class | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| strong | 180 | 84 | -8 | -35 | Rival Route 119 · strong types · full advice · 1-2 below |
| neutral | 180 | 126 | -10 | -31 | Roxanne · neutral types · no advice · at ace level |
| weak | 180 | 87 | -8 | -29 | Brawly · weak types · full advice · 1-2 below |

### Out-of-band cells brought into the band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Juan · weak types · partial advice · 3-4 below | 60 (47–71) | 35 (24–48) | -25 (-39 to -11) | 25–40 |
| Tate and Liza · weak types · no advice · 3-4 below | 55 (42–67) | 33 (23–46) | -22 (-35 to -8) | 25–40 |
| Sidney · weak types · no advice · 1-2 below | 65 (52–76) | 45 (33–58) | -20 (-32 to -12) | 45–60 |
| Glacia · weak types · no advice · 3-4 below | 60 (47–71) | 40 (29–53) | -20 (-33 to -7) | 25–40 |
| Sidney · strong types · partial advice · 3-4 below | 87 (79–92) | 68 (59–75) | -19 (-29 to -10) | 65–80 |
| Drake · neutral types · partial advice · 3-4 below | 76 (67–83) | 57 (47–66) | -19 (-30 to -7) | 50–65 |
| Drake · neutral types · no advice · 3-4 below | 77 (68–84) | 58 (48–67) | -19 (-31 to -7) | 50–65 |
| Norman · strong types · full advice · 3-4 below | 88 (78–93) | 69 (58–78) | -19 (-30 to -8) | 65–80 |
| Glacia · weak types · partial advice · 1-2 below | 73 (61–83) | 55 (42–67) | -18 (-33 to -4) | 45–60 |
| Rival Rustboro · weak types · full advice · 3-4 below | 52 (42–62) | 34 (25–44) | -18 (-28 to -8) | 25–40 |
| Drake · weak types · partial advice · 1-2 below | 73 (65–80) | 56 (47–64) | -18 (-27 to -8) | 45–60 |
| Winona · neutral types · partial advice · 3-4 below | 80 (73–86) | 63 (55–70) | -17 (-25 to -10) | 50–65 |
| Norman · weak types · full advice · 3-4 below | 47 (35–59) | 30 (20–43) | -17 (-31 to -2) | 25–40 |
| Sidney · strong types · no advice · 3-4 below | 92 (85–95) | 75 (67–82) | -17 (-25 to -9) | 65–80 |
| Rival Rustboro · neutral types · full advice · 3-4 below | 66 (55–76) | 50 (39–61) | -16 (-28 to -5) | 50–65 |
| Wattson · neutral types · no advice · at ace level | 82 (74–88) | 66 (57–74) | -16 (-25 to -7) | 60–75 |
| Rival Rustboro · weak types · partial advice · at ace level | 83 (74–89) | 68 (58–76) | -15 (-25 to -6) | 60–75 |
| Juan · weak types · partial advice · at ace level | 83 (72–91) | 68 (56–79) | -15 (-27 to -5) | 60–75 |
| Drake · neutral types · full advice · 3-4 below | 67 (57–75) | 52 (42–62) | -15 (-26 to -4) | 50–65 |
| Wallace · weak types · no advice · 3-4 below | 44 (35–54) | 29 (21–39) | -15 (-25 to -5) | 25–40 |
| Wally Victory Road · strong types · no advice · 3-4 below | 92 (86–96) | 78 (70–84) | -14 (-21 to -8) | 65–80 |
| Roxanne · weak types · full advice · at ace level | 92 (86–96) | 78 (70–85) | -14 (-22 to -9) | 75–85 |
| Wallace · weak types · partial advice · 3-4 below | 52 (42–62) | 38 (29–48) | -14 (-25 to -3) | 25–40 |
| Norman · strong types · partial advice · 1-2 below | 98 (91–99) | 84 (74–90) | -14 (-23 to -6) | 80–90 |
| Winona · weak types · no advice · 1-2 below | 68 (57–77) | 54 (43–64) | -14 (-25 to -3) | 45–60 |
| Phoebe · strong types · full advice · 3-4 below | 89 (82–93) | 75 (67–81) | -14 (-22 to -6) | 65–80 |
| Sidney · neutral types · no advice · 1-2 below | 87 (82–91) | 74 (67–80) | -13 (-20 to -7) | 68–80 |
| Juan · neutral types · partial advice · 3-4 below | 66 (60–72) | 53 (47–60) | -13 (-20 to -7) | 50–65 |
| Sidney · neutral types · no advice · 3-4 below | 69 (62–76) | 57 (49–64) | -13 (-21 to -5) | 50–65 |
| Wattson · neutral types · no advice · 1-2 below | 62 (53–70) | 49 (40–58) | -12 (-24 to -1) | 45–60 |
| Wallace · weak types · no advice · at ace level | 76 (67–83) | 64 (54–73) | -12 (-23 to -1) | 60–75 |
| Norman · neutral types · full advice · 1-2 below | 81 (76–86) | 70 (63–75) | -12 (-18 to -6) | 68–80 |
| Sidney · neutral types · partial advice · at ace level | 91 (85–94) | 79 (72–84) | -12 (-18 to -5) | 78–88 |
| Norman · neutral types · partial advice · at ace level | 92 (87–95) | 80 (75–85) | -11 (-17 to -7) | 78–88 |
| Sidney · neutral types · full advice · 3-4 below | 76 (69–82) | 65 (58–72) | -11 (-19 to -3) | 50–65 |
| Flannery · strong types · partial advice · 3-4 below | 85 (77–91) | 74 (65–82) | -11 (-19 to -4) | 65–80 |
| Drake · weak types · no advice · 1-2 below | 63 (54–71) | 52 (44–61) | -11 (-21 to -1) | 45–60 |
| Wallace · strong types · no advice · 3-4 below | 91 (84–95) | 80 (72–86) | -11 (-19 to -4) | 65–80 |
| Winona · neutral types · no advice · 1-2 below | 83 (76–88) | 72 (64–79) | -11 (-19 to -3) | 68–80 |
| Wally Mauville · neutral types · partial advice · 1-2 below | 85 (76–91) | 75 (65–83) | -10 (-20 to -1) | 68–80 |

17 more in `levers.csv`.

### Cells that jumped past their band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Roxanne · neutral types · no advice · at ace level | 76 (69–82) | 45 (37–53) | -31 (-39 to -23) | 60–75 |
| Roxanne · neutral types · partial advice · at ace level | 90 (84–94) | 61 (54–68) | -29 (-36 to -22) | 78–88 |
| Roxanne · strong types · partial advice · at ace level | 96 (90–99) | 76 (66–84) | -20 (-30 to -11) | 88–95 |
| Wally Mauville · strong types · no advice · 1-2 below | 91 (85–94) | 71 (64–77) | -20 (-27 to -14) | 80–90 |
| Wattson · neutral types · partial advice · at ace level | 89 (82–94) | 69 (60–77) | -20 (-29 to -12) | 78–88 |
| Roxanne · weak types · full advice · 1-2 below | 78 (69–84) | 58 (49–67) | -19 (-27 to -12) | 60–75 |
| Roxanne · strong types · no advice · at ace level | 91 (83–96) | 74 (63–82) | -18 (-28 to -8) | 75–85 |
| Juan · neutral types · no advice · 1-2 below | 83 (78–88) | 67 (61–73) | -16 (-23 to -9) | 68–80 |
| Norman · neutral types · no advice · at ace level | 91 (87–94) | 76 (70–81) | -15 (-21 to -10) | 78–88 |
| Wally Victory Road · neutral types · partial advice · 1-2 below | 81 (72–87) | 66 (56–75) | -15 (-25 to -6) | 68–80 |
| Wally Mauville · strong types · no advice · at ace level | 97 (93–98) | 84 (78–89) | -13 (-19 to -8) | 88–95 |
| Roxanne · strong types · full advice · 1-2 below | 98 (91–99) | 86 (77–92) | -11 (-20 to -6) | 90–97 |
| Rival Rustboro · neutral types · partial advice · at ace level | 89 (80–94) | 78 (67–85) | -11 (-21 to -4) | 78–88 |
| Wally Mauville · strong types · partial advice · at ace level | 96 (91–98) | 84 (78–89) | -11 (-17 to -7) | 88–95 |
| Sidney · neutral types · no advice · at ace level | 88 (83–92) | 78 (71–83) | -11 (-18 to -4) | 78–88 |

### In-band cells thrown out

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Roxanne · strong types · partial advice · 1-2 below | 84 (74–90) | 51 (40–62) | -32 (-43 to -23) | 80–90 |
| Brawly · weak types · full advice · at ace level | 76 (67–83) | 50 (40–60) | -26 (-36 to -17) | 75–85 |
| Roxanne · strong types · no advice · 1-2 below | 75 (65–83) | 50 (39–61) | -25 (-37 to -14) | 60–75 |
| Roxanne · strong types · no advice · 3-4 below | 44 (33–55) | 20 (13–30) | -24 (-35 to -13) | 35–50 |
| Rival Lilycove · strong types · full advice · 3-4 below | 68 (56–79) | 45 (33–58) | -23 (-37 to -10) | 65–80 |
| Brawly · strong types · no advice · 1-2 below | 66 (56–75) | 44 (35–54) | -22 (-32 to -13) | 60–75 |
| Roxanne · weak types · no advice · at ace level | 40 (32–49) | 18 (12–26) | -22 (-30 to -15) | 40–55 |
| Norman · neutral types · full advice · 3-4 below | 61 (55–68) | 40 (34–47) | -21 (-28 to -15) | 50–65 |
| Norman · weak types · no advice · 1-2 below | 52 (39–64) | 32 (21–44) | -20 (-33 to -8) | 45–60 |
| Roxanne · neutral types · full advice · at ace level | 92 (87–95) | 72 (65–79) | -19 (-26 to -14) | 88–95 |
| Wally Victory Road · weak types · full advice · 1-2 below | 56 (47–64) | 37 (29–46) | -19 (-28 to -10) | 45–60 |
| Wally Mauville · strong types · partial advice · 1-2 below | 88 (83–92) | 69 (62–76) | -19 (-25 to -14) | 80–90 |
| Wally Mauville · neutral types · no advice · 1-2 below | 79 (69–86) | 60 (49–70) | -19 (-29 to -10) | 68–80 |
| Juan · weak types · no advice · at ace level | 72 (59–81) | 53 (41–65) | -18 (-32 to -5) | 60–75 |
| Brawly · strong types · no advice · at ace level | 80 (71–87) | 62 (52–71) | -18 (-27 to -12) | 75–85 |
| Roxanne · weak types · partial advice · 1-2 below | 52 (43–60) | 35 (27–44) | -17 (-25 to -9) | 45–60 |
| Norman · weak types · no advice · 3-4 below | 28 (19–41) | 12 (6–22) | -17 (-29 to -6) | 25–40 |
| Sidney · weak types · partial advice · at ace level | 65 (52–76) | 48 (36–61) | -17 (-30 to -4) | 60–75 |
| Phoebe · weak types · partial advice · 1-2 below | 45 (35–56) | 29 (20–39) | -16 (-28 to -4) | 45–60 |
| Roxanne · weak types · full advice · 3-4 below | 45 (36–54) | 29 (22–38) | -16 (-24 to -8) | 40–60 |
| Wattson · neutral types · partial advice · 1-2 below | 71 (62–78) | 55 (46–64) | -16 (-26 to -6) | 68–80 |
| Norman · neutral types · partial advice · 1-2 below | 77 (71–82) | 62 (55–68) | -15 (-22 to -9) | 68–80 |
| Roxanne · weak types · no advice · 1-2 below | 25 (18–33) | 10 (6–17) | -15 (-23 to -8) | 25–40 |
| Rival Rustboro · strong types · partial advice · 1-2 below | 80 (74–85) | 65 (58–72) | -15 (-22 to -8) | 80–90 |
| Norman · strong types · no advice · 1-2 below | 89 (80–94) | 74 (63–82) | -15 (-25 to -7) | 80–90 |
| Roxanne · weak types · partial advice · at ace level | 72 (63–79) | 58 (49–66) | -14 (-23 to -6) | 60–75 |
| Flannery · strong types · no advice · 3-4 below | 73 (64–81) | 59 (49–68) | -14 (-24 to -4) | 65–80 |
| Wally Victory Road · neutral types · no advice · 3-4 below | 58 (48–67) | 44 (35–54) | -14 (-25 to -3) | 50–65 |
| Wattson · neutral types · full advice · 1-2 below | 81 (73–87) | 68 (59–75) | -13 (-22 to -5) | 80–90 |
| Flannery · neutral types · partial advice · 3-4 below | 62 (55–69) | 49 (42–56) | -13 (-20 to -7) | 50–65 |
| Rival Rustboro · weak types · no advice · 1-2 below | 57 (47–66) | 44 (35–54) | -13 (-24 to -2) | 45–60 |
| Wally Victory Road · neutral types · no advice · 1-2 below | 73 (64–81) | 60 (50–69) | -13 (-24 to -3) | 68–80 |
| Winona · neutral types · no advice · 3-4 below | 59 (51–67) | 46 (38–55) | -13 (-22 to -4) | 50–65 |
| Rival Rustboro · strong types · no advice · 3-4 below | 66 (58–72) | 53 (46–60) | -13 (-19 to -7) | 65–80 |
| Roxanne · weak types · partial advice · 3-4 below | 25 (18–33) | 12 (8–20) | -12 (-20 to -8) | 25–40 |
| Norman · strong types · partial advice · 3-4 below | 71 (61–80) | 59 (48–69) | -12 (-23 to -2) | 65–80 |
| Wally Victory Road · weak types · no advice · 3-4 below | 36 (28–45) | 23 (17–32) | -12 (-22 to -3) | 25–40 |
| Rival Ever Grande · weak types · full advice · 1-2 below | 55 (46–64) | 42 (34–51) | -12 (-21 to -4) | 45–60 |
| Rival Rustboro · strong types · full advice · 1-2 below | 84 (78–89) | 72 (65–78) | -12 (-19 to -6) | 80–90 |
| Rival Rustboro · weak types · no advice · at ace level | 70 (60–78) | 58 (48–67) | -12 (-22 to -3) | 60–75 |

16 more in `levers.csv`.

## catch_earlier

Picture: [PNG](lever_catch_earlier.png), [SVG](lever_catch_earlier.svg)

### By boss

| boss | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| Rival Rustboro | 27 | 7 | -3 | -12 | Rival Rustboro · strong types · no advice · 1-2 below |
| Brawly | 27 | 2 | 0 | -12 | Brawly · strong types · no advice · 1-2 below |
| Rival Route 110 | 27 | 7 | -4 | -20 | Rival Route 110 · strong types · partial advice · 1-2 below |
| Wally Mauville | 27 | 8 | -3 | -19 | Wally Mauville · strong types · no advice · 1-2 below |
| Wattson | 27 | 3 | 0 | +12 | Wattson · weak types · no advice · 1-2 below |
| Flannery | 27 | 3 | 0 | +14 | Flannery · weak types · no advice · 1-2 below |
| Norman | 27 | 1 | -1 | +5 | Norman · weak types · no advice · 1-2 below |
| Rival Route 119 | 27 | 3 | -2 | -12 | Rival Route 119 · strong types · full advice · 1-2 below |
| Winona | 27 | 2 | 0 | +11 | Winona · neutral types · no advice · 3-4 below |
| Rival Lilycove | 27 | 3 | -2 | -15 | Rival Lilycove · strong types · full advice · 3-4 below |
| Tate and Liza | 27 | 0 | 0 | +3 | Tate and Liza · strong types · no advice · 1-2 below |
| Juan | 27 | 1 | 0 | -7 | Juan · weak types · full advice · 3-4 below |
| Wally Victory Road | 27 | 1 | 0 | +5 | Wally Victory Road · weak types · full advice · 3-4 below |
| Rival Ever Grande | 27 | 1 | -1 | -5 | Rival Ever Grande · strong types · no advice · at ace level |
| Sidney | 27 | 1 | -1 | -7 | Sidney · weak types · partial advice · at ace level |
| Phoebe | 27 | 0 | 0 | +4 | Phoebe · weak types · full advice · 1-2 below |
| Glacia | 27 | 1 | 0 | -3 | Glacia · neutral types · partial advice · at ace level |
| Drake | 27 | 1 | 0 | -4 | Drake · strong types · full advice · 3-4 below |
| Wallace | 27 | 1 | 0 | -9 | Wallace · neutral types · no advice · 1-2 below |

### By advice

| advice | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| full advice | 171 | 9 | -1 | -15 | Rival Lilycove · strong types · full advice · 3-4 below |
| partial advice | 171 | 14 | -1 | -20 | Rival Route 110 · strong types · partial advice · 1-2 below |
| no advice | 171 | 23 | -1 | -19 | Wally Mauville · strong types · no advice · 1-2 below |

### By level step

| level step | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| At ace level | 171 | 11 | -1 | -14 | Wally Mauville · strong types · no advice · at ace level |
| 1-2 below | 171 | 16 | -1 | -20 | Rival Route 110 · strong types · partial advice · 1-2 below |
| 3-4 below | 171 | 19 | -1 | -16 | Wally Mauville · strong types · no advice · 3-4 below |

### By matchup class

| matchup class | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| strong | 171 | 27 | -2 | -20 | Rival Route 110 · strong types · partial advice · 1-2 below |
| neutral | 171 | 13 | -1 | +11 | Winona · neutral types · no advice · 3-4 below |
| weak | 171 | 6 | 0 | +14 | Flannery · weak types · no advice · 1-2 below |

### Out-of-band cells brought into the band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Flannery · weak types · no advice · 1-2 below | 38 (28–48) | 51 (40–62) | +14 (+4 to +24) | 45–60 |
| Rival Rustboro · neutral types · no advice · 3-4 below | 42 (32–53) | 52 (42–63) | +10 (0 to +20) | 50–65 |
| Wallace · neutral types · no advice · 1-2 below | 86 (79–91) | 77 (70–83) | -9 (-15 to -4) | 68–80 |
| Rival Rustboro · neutral types · full advice · 1-2 below | 84 (74–90) | 76 (66–84) | -8 (-16 to -1) | 68–80 |
| Norman · neutral types · no advice · at ace level | 91 (87–94) | 87 (82–91) | -4 (-8 to -1) | 78–88 |

### Cells that jumped past their band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Wally Mauville · strong types · no advice · 1-2 below | 91 (85–94) | 72 (65–78) | -19 (-26 to -12) | 80–90 |
| Wally Mauville · strong types · no advice · at ace level | 97 (93–98) | 83 (77–88) | -14 (-20 to -8) | 88–95 |
| Wally Mauville · strong types · partial advice · at ace level | 96 (91–98) | 83 (77–88) | -13 (-19 to -8) | 88–95 |

### In-band cells thrown out

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Wally Mauville · strong types · partial advice · 1-2 below | 88 (83–92) | 70 (63–76) | -18 (-25 to -12) | 80–90 |
| Rival Lilycove · strong types · full advice · 3-4 below | 68 (56–79) | 53 (41–65) | -15 (-27 to -5) | 65–80 |
| Wattson · weak types · no advice · 3-4 below | 4 (1–10) | 16 (10–26) | +12 (+7 to +22) | 0–10 |
| Rival Rustboro · strong types · no advice · 1-2 below | 86 (80–90) | 73 (66–79) | -12 (-19 to -6) | 80–90 |
| Rival Rustboro · strong types · no advice · 3-4 below | 66 (58–72) | 53 (46–60) | -12 (-20 to -5) | 65–80 |
| Brawly · strong types · no advice · 1-2 below | 66 (56–75) | 54 (44–63) | -12 (-22 to -3) | 60–75 |
| Wally Mauville · strong types · full advice · 1-2 below | 82 (75–87) | 70 (63–76) | -12 (-18 to -7) | 80–90 |
| Winona · neutral types · no advice · 3-4 below | 59 (51–67) | 70 (62–77) | +11 (+3 to +19) | 50–65 |
| Wattson · strong types · partial advice · 1-2 below | 85 (79–90) | 94 (90–97) | +9 (+4 to +16) | 80–90 |
| Rival Rustboro · strong types · no advice · at ace level | 95 (91–97) | 86 (80–90) | -9 (-14 to -4) | 88–95 |
| Wally Mauville · strong types · full advice · at ace level | 94 (90–97) | 88 (82–92) | -7 (-12 to -2) | 88–95 |
| Rival Rustboro · strong types · partial advice · 1-2 below | 80 (74–85) | 75 (68–81) | -5 (-10 to 0) | 80–90 |

## catch_later

Picture: [PNG](lever_catch_later.png), [SVG](lever_catch_later.svg)

### By boss

| boss | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| Rival Route 103 | 2 | 0 | 0 | 0 | Rival Route 103 · strong types · no advice · at ace level |
| Roxanne | 27 | 2 | +1 | +9 | Roxanne · weak types · no advice · at ace level |
| Rival Rustboro | 27 | 5 | +3 | +14 | Rival Rustboro · neutral types · partial advice · 1-2 below |
| Brawly | 27 | 4 | +2 | +9 | Brawly · strong types · no advice · 3-4 below |
| Rival Route 110 | 27 | 3 | +1 | +8 | Rival Route 110 · weak types · no advice · at ace level |
| Wally Mauville | 27 | 3 | +1 | +9 | Wally Mauville · neutral types · partial advice · 3-4 below |
| Wattson | 27 | 3 | +4 | +16 | Wattson · weak types · no advice · 1-2 below |
| Flannery | 27 | 3 | +1 | +15 | Flannery · weak types · no advice · 1-2 below |
| Norman | 27 | 3 | +3 | +18 | Norman · weak types · partial advice · 1-2 below |
| Rival Route 119 | 27 | 2 | 0 | +8 | Rival Route 119 · weak types · full advice · 1-2 below |
| Winona | 27 | 1 | +1 | +10 | Winona · weak types · no advice · 3-4 below |
| Rival Lilycove | 27 | 2 | -1 | -8 | Rival Lilycove · strong types · full advice · 3-4 below |
| Tate and Liza | 27 | 2 | -2 | -10 | Tate and Liza · weak types · partial advice · 3-4 below |
| Juan | 27 | 1 | 0 | +10 | Juan · weak types · full advice · 1-2 below |

### By advice

| advice | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| full advice | 117 | 7 | +1 | +10 | Rival Rustboro · weak types · full advice · 3-4 below |
| partial advice | 117 | 10 | +1 | +18 | Norman · weak types · partial advice · 1-2 below |
| no advice | 119 | 17 | +2 | +16 | Wattson · weak types · no advice · 1-2 below |

### By level step

| level step | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| At ace level | 119 | 5 | +1 | +11 | Wattson · weak types · no advice · at ace level |
| 1-2 below | 117 | 13 | +2 | +18 | Norman · weak types · partial advice · 1-2 below |
| 3-4 below | 117 | 16 | +1 | +13 | Rival Rustboro · weak types · no advice · 3-4 below |

### By matchup class

| matchup class | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| strong | 118 | 9 | 0 | +9 | Brawly · strong types · no advice · 3-4 below |
| neutral | 118 | 8 | +1 | +14 | Rival Rustboro · neutral types · partial advice · 1-2 below |
| weak | 117 | 17 | +3 | +18 | Norman · weak types · partial advice · 1-2 below |

### Out-of-band cells brought into the band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Flannery · weak types · no advice · 1-2 below | 38 (28–48) | 52 (42–63) | +15 (+4 to +27) | 45–60 |
| Rival Rustboro · neutral types · partial advice · 1-2 below | 64 (53–73) | 78 (67–85) | +14 (+4 to +24) | 68–80 |
| Rival Rustboro · neutral types · partial advice · 3-4 below | 46 (36–57) | 58 (47–68) | +11 (+1 to +22) | 50–65 |
| Wally Mauville · neutral types · partial advice · 3-4 below | 45 (35–56) | 54 (43–64) | +9 (+2 to +18) | 50–65 |
| Norman · neutral types · no advice · 1-2 below | 67 (60–73) | 74 (68–79) | +7 (+1 to +14) | 68–80 |
| Wally Mauville · strong types · no advice · 1-2 below | 91 (85–94) | 83 (77–88) | -7 (-13 to -2) | 80–90 |
| Rival Rustboro · strong types · full advice · 3-4 below | 61 (53–67) | 67 (59–73) | +6 (0 to +12) | 65–80 |
| Roxanne · strong types · full advice · 1-2 below | 98 (91–99) | 92 (85–97) | -5 (-12 to 0) | 90–97 |

### Cells that jumped past their band

None.

### In-band cells thrown out

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Norman · weak types · partial advice · 1-2 below | 47 (35–59) | 65 (52–76) | +18 (+3 to +33) | 45–60 |
| Wattson · weak types · no advice · 1-2 below | 25 (17–35) | 41 (31–52) | +16 (+5 to +28) | 25–40 |
| Norman · weak types · no advice · 1-2 below | 52 (39–64) | 67 (54–77) | +15 (+2 to +29) | 45–60 |
| Wattson · weak types · no advice · 3-4 below | 4 (1–10) | 15 (9–24) | +11 (+6 to +20) | 0–10 |
| Winona · weak types · no advice · 3-4 below | 40 (30–51) | 50 (39–61) | +10 (+2 to +20) | 25–40 |

## combined_1

Picture: [PNG](lever_combined_1.png), [SVG](lever_combined_1.svg)

### By boss

| boss | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| Rival Route 103 | 2 | 0 | 0 | 0 | Rival Route 103 · strong types · no advice · at ace level |
| Roxanne | 27 | 9 | +4 | +20 | Roxanne · neutral types · full advice · 1-2 below |
| Rival Rustboro | 27 | 0 | 0 | 0 | Rival Rustboro · strong types · full advice · at ace level |
| Brawly | 27 | 27 | +16 | +29 | Brawly · neutral types · no advice · at ace level |
| Rival Route 110 | 27 | 27 | +20 | +31 | Rival Route 110 · weak types · no advice · at ace level |
| Wally Mauville | 27 | 0 | 0 | 0 | Wally Mauville · strong types · full advice · at ace level |
| Wattson | 27 | 0 | 0 | 0 | Wattson · strong types · full advice · at ace level |
| Flannery | 27 | 11 | -6 | -18 | Flannery · weak types · full advice · 3-4 below |
| Norman | 27 | 17 | -11 | -22 | Norman · neutral types · no advice · 3-4 below |
| Rival Route 119 | 27 | 27 | +27 | +42 | Rival Route 119 · weak types · full advice · 1-2 below |
| Winona | 27 | 19 | -14 | -38 | Winona · weak types · no advice · 1-2 below |
| Rival Lilycove | 27 | 21 | +15 | +25 | Rival Lilycove · strong types · partial advice · 3-4 below |
| Tate and Liza | 27 | 18 | -9 | -25 | Tate and Liza · weak types · no advice · 3-4 below |
| Juan | 27 | 19 | -18 | -37 | Juan · weak types · no advice · at ace level |
| Wally Victory Road | 27 | 10 | -7 | -19 | Wally Victory Road · weak types · full advice · 1-2 below |
| Rival Ever Grande | 27 | 27 | +22 | +36 | Rival Ever Grande · neutral types · no advice · 1-2 below |
| Sidney | 27 | 18 | -13 | -26 | Sidney · neutral types · no advice · 1-2 below |
| Phoebe | 27 | 15 | -6 | -12 | Phoebe · weak types · partial advice · 1-2 below |
| Glacia | 27 | 17 | -9 | -23 | Glacia · weak types · partial advice · 1-2 below |
| Drake | 27 | 27 | -24 | -41 | Drake · neutral types · partial advice · 3-4 below |
| Wallace | 27 | 26 | -21 | -45 | Wallace · neutral types · no advice · 1-2 below |

### By advice

| advice | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| full advice | 180 | 100 | 0 | +42 | Rival Route 119 · weak types · full advice · 1-2 below |
| partial advice | 180 | 110 | -2 | +41 | Rival Route 119 · weak types · partial advice · at ace level |
| no advice | 182 | 125 | -3 | -45 | Wallace · neutral types · no advice · 1-2 below |

### By level step

| level step | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| At ace level | 182 | 98 | -1 | +41 | Rival Route 119 · weak types · partial advice · at ace level |
| 1-2 below | 180 | 116 | -2 | -45 | Wallace · neutral types · no advice · 1-2 below |
| 3-4 below | 180 | 121 | -3 | -41 | Drake · neutral types · partial advice · 3-4 below |

### By matchup class

| matchup class | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| strong | 181 | 96 | 0 | +39 | Rival Route 119 · strong types · full advice · 3-4 below |
| neutral | 181 | 132 | -2 | -45 | Wallace · neutral types · no advice · 1-2 below |
| weak | 180 | 107 | -3 | +42 | Rival Route 119 · weak types · full advice · 1-2 below |

### Out-of-band cells brought into the band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Rival Route 119 · weak types · no advice · at ace level | 30 (21–41) | 70 (59–79) | +40 (+28 to +52) | 60–75 |
| Rival Route 119 · strong types · full advice · 3-4 below | 39 (29–50) | 78 (67–85) | +39 (+26 to +51) | 65–80 |
| Rival Route 119 · weak types · partial advice · 1-2 below | 20 (13–30) | 55 (44–65) | +35 (+23 to +47) | 45–60 |
| Juan · weak types · partial advice · 3-4 below | 60 (47–71) | 25 (16–37) | -35 (-50 to -19) | 25–40 |
| Rival Route 119 · weak types · no advice · 1-2 below | 15 (9–24) | 48 (37–58) | +32 (+23 to +43) | 45–60 |
| Rival Ever Grande · neutral types · full advice · at ace level | 51 (42–60) | 82 (75–88) | +32 (+23 to +41) | 78–88 |
| Rival Route 119 · strong types · partial advice · 3-4 below | 48 (37–58) | 79 (69–86) | +31 (+20 to +43) | 65–80 |
| Winona · weak types · full advice · at ace level | 98 (91–99) | 66 (55–76) | -31 (-42 to -22) | 60–75 |
| Rival Route 119 · neutral types · full advice · 3-4 below | 20 (15–27) | 50 (44–57) | +30 (+23 to +37) | 50–65 |
| Rival Route 119 · neutral types · no advice · at ace level | 58 (51–65) | 88 (82–91) | +30 (+23 to +36) | 78–88 |
| Winona · weak types · partial advice · 1-2 below | 75 (65–83) | 46 (36–57) | -29 (-40 to -18) | 45–60 |
| Drake · strong types · no advice · 3-4 below | 94 (88–97) | 65 (57–72) | -29 (-37 to -20) | 65–80 |
| Rival Route 110 · weak types · full advice · 1-2 below | 17 (11–26) | 45 (36–55) | +28 (+19 to +38) | 45–60 |
| Winona · weak types · full advice · 1-2 below | 81 (71–88) | 54 (43–64) | -28 (-39 to -17) | 45–60 |
| Rival Ever Grande · weak types · no advice · at ace level | 42 (34–51) | 70 (61–77) | +28 (+18 to +37) | 60–75 |
| Rival Route 119 · weak types · partial advice · 3-4 below | 12 (7–22) | 39 (29–50) | +26 (+17 to +37) | 25–40 |
| Brawly · weak types · partial advice · at ace level | 43 (34–53) | 69 (59–77) | +26 (+18 to +36) | 60–75 |
| Rival Ever Grande · neutral types · partial advice · 1-2 below | 50 (41–59) | 76 (67–83) | +26 (+16 to +36) | 68–80 |
| Sidney · strong types · no advice · 3-4 below | 92 (85–95) | 66 (57–74) | -26 (-35 to -17) | 65–80 |
| Winona · weak types · partial advice · 3-4 below | 55 (44–65) | 30 (21–41) | -25 (-36 to -15) | 25–40 |
| Tate and Liza · weak types · no advice · 3-4 below | 55 (42–67) | 30 (20–43) | -25 (-39 to -11) | 25–40 |
| Juan · neutral types · full advice · 3-4 below | 80 (74–84) | 55 (48–61) | -25 (-32 to -18) | 50–65 |
| Drake · weak types · full advice · 3-4 below | 64 (55–72) | 39 (31–48) | -25 (-35 to -15) | 25–40 |
| Drake · strong types · partial advice · 3-4 below | 91 (86–95) | 67 (59–74) | -24 (-33 to -15) | 65–80 |
| Rival Route 110 · weak types · full advice · at ace level | 45 (36–55) | 69 (59–77) | +24 (+14 to +34) | 60–75 |
| Wallace · weak types · partial advice · 1-2 below | 69 (59–77) | 45 (36–55) | -24 (-34 to -14) | 45–60 |
| Rival Route 110 · strong types · full advice · 1-2 below | 62 (52–72) | 86 (77–92) | +24 (+14 to +35) | 80–90 |
| Rival Route 119 · neutral types · full advice · at ace level | 58 (51–64) | 81 (75–86) | +24 (+17 to +30) | 78–88 |
| Juan · weak types · full advice · at ace level | 90 (80–95) | 67 (54–77) | -23 (-37 to -10) | 60–75 |
| Rival Ever Grande · neutral types · partial advice · at ace level | 55 (46–64) | 78 (70–85) | +23 (+14 to +33) | 78–88 |
| Glacia · weak types · partial advice · 1-2 below | 73 (61–83) | 50 (38–62) | -23 (-38 to -9) | 45–60 |
| Glacia · weak types · no advice · 3-4 below | 60 (47–71) | 37 (26–49) | -23 (-38 to -9) | 25–40 |
| Juan · neutral types · full advice · 1-2 below | 92 (88–95) | 69 (63–75) | -23 (-30 to -17) | 68–80 |
| Brawly · strong types · no advice · 3-4 below | 22 (15–31) | 45 (36–55) | +23 (+13 to +34) | 35–50 |
| Rival Route 119 · neutral types · partial advice · at ace level | 60 (53–67) | 83 (77–88) | +23 (+17 to +30) | 78–88 |
| Rival Route 119 · weak types · no advice · 3-4 below | 6 (3–14) | 29 (20–39) | +22 (+15 to +33) | 25–40 |
| Brawly · strong types · partial advice · 1-2 below | 63 (53–72) | 85 (77–91) | +22 (+13 to +32) | 80–90 |
| Rival Route 110 · neutral types · no advice · at ace level | 58 (50–65) | 79 (73–85) | +22 (+15 to +29) | 78–88 |
| Sidney · neutral types · full advice · 3-4 below | 76 (69–82) | 54 (47–62) | -22 (-30 to -13) | 50–65 |
| Brawly · neutral types · full advice · 1-2 below | 64 (57–71) | 86 (79–90) | +21 (+15 to +28) | 80–90 |

83 more in `levers.csv`.

### Cells that jumped past their band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Wallace · neutral types · no advice · 1-2 below | 86 (79–91) | 41 (33–49) | -45 (-53 to -37) | 68–80 |
| Rival Route 119 · weak types · full advice · 1-2 below | 28 (19–38) | 70 (59–79) | +42 (+32 to +53) | 45–60 |
| Rival Route 119 · weak types · partial advice · at ace level | 39 (29–50) | 80 (70–87) | +41 (+31 to +52) | 60–75 |
| Drake · neutral types · partial advice · 3-4 below | 76 (67–83) | 35 (26–45) | -41 (-52 to -29) | 50–65 |
| Drake · neutral types · full advice · 3-4 below | 67 (57–75) | 29 (21–39) | -38 (-49 to -26) | 50–65 |
| Drake · neutral types · no advice · 3-4 below | 77 (68–84) | 39 (30–49) | -38 (-49 to -26) | 50–65 |
| Winona · weak types · no advice · 1-2 below | 68 (57–77) | 30 (21–41) | -38 (-49 to -25) | 45–60 |
| Rival Ever Grande · neutral types · no advice · 1-2 below | 45 (36–54) | 81 (73–87) | +36 (+26 to +45) | 68–80 |
| Wallace · strong types · no advice · 3-4 below | 91 (84–95) | 57 (48–65) | -34 (-43 to -25) | 65–80 |
| Winona · weak types · partial advice · at ace level | 89 (80–94) | 55 (44–65) | -34 (-45 to -24) | 60–75 |
| Winona · weak types · no advice · at ace level | 76 (66–84) | 42 (32–53) | -34 (-46 to -22) | 60–75 |
| Drake · neutral types · no advice · at ace level | 91 (84–95) | 58 (48–67) | -33 (-43 to -23) | 78–88 |
| Juan · neutral types · no advice · 1-2 below | 83 (78–88) | 51 (44–57) | -32 (-40 to -25) | 68–80 |
| Juan · weak types · partial advice · at ace level | 83 (72–91) | 52 (39–64) | -32 (-46 to -16) | 60–75 |
| Juan · weak types · partial advice · 1-2 below | 67 (54–77) | 35 (24–48) | -32 (-46 to -17) | 45–60 |
| Juan · weak types · no advice · 3-4 below | 42 (30–54) | 10 (5–20) | -32 (-45 to -18) | 25–40 |
| Wallace · neutral types · partial advice · 1-2 below | 85 (78–90) | 54 (45–62) | -31 (-40 to -23) | 68–80 |
| Rival Route 119 · weak types · full advice · at ace level | 54 (43–64) | 85 (76–91) | +31 (+20 to +43) | 60–75 |
| Drake · weak types · no advice · 1-2 below | 63 (54–71) | 32 (25–41) | -31 (-41 to -21) | 45–60 |
| Rival Route 119 · strong types · no advice · 3-4 below | 52 (42–63) | 82 (73–89) | +30 (+21 to +41) | 65–80 |
| Rival Ever Grande · neutral types · no advice · 3-4 below | 37 (29–46) | 67 (58–74) | +30 (+19 to +40) | 50–65 |
| Drake · weak types · partial advice · 1-2 below | 73 (65–80) | 43 (35–52) | -30 (-40 to -21) | 45–60 |
| Drake · weak types · no advice · 3-4 below | 48 (39–56) | 18 (12–25) | -30 (-40 to -20) | 25–40 |
| Wallace · neutral types · no advice · at ace level | 89 (82–93) | 59 (50–66) | -30 (-38 to -22) | 78–88 |
| Wallace · weak types · no advice · at ace level | 76 (67–83) | 46 (37–56) | -30 (-41 to -18) | 60–75 |
| Brawly · neutral types · no advice · at ace level | 52 (44–59) | 81 (74–87) | +29 (+22 to +37) | 60–75 |
| Wallace · strong types · partial advice · 3-4 below | 92 (86–96) | 63 (54–71) | -29 (-38 to -20) | 65–80 |
| Wallace · weak types · partial advice · 3-4 below | 52 (42–62) | 23 (16–32) | -29 (-39 to -19) | 25–40 |
| Rival Route 119 · weak types · full advice · 3-4 below | 15 (9–24) | 44 (33–55) | +29 (+18 to +40) | 25–40 |
| Rival Ever Grande · strong types · partial advice · 3-4 below | 62 (53–70) | 89 (82–94) | +28 (+20 to +36) | 65–80 |
| Rival Ever Grande · weak types · no advice · 1-2 below | 36 (28–45) | 63 (54–71) | +28 (+18 to +37) | 45–60 |
| Juan · neutral types · partial advice · 3-4 below | 66 (60–72) | 39 (33–46) | -27 (-35 to -19) | 50–65 |
| Wallace · neutral types · partial advice · 3-4 below | 75 (67–81) | 48 (40–56) | -27 (-36 to -19) | 50–65 |
| Sidney · neutral types · no advice · 1-2 below | 87 (82–91) | 61 (54–68) | -26 (-34 to -18) | 68–80 |
| Rival Lilycove · strong types · partial advice · 3-4 below | 63 (51–74) | 88 (78–94) | +25 (+12 to +38) | 65–80 |
| Rival Ever Grande · strong types · no advice · 3-4 below | 62 (53–70) | 87 (79–92) | +25 (+16 to +34) | 65–80 |
| Wallace · weak types · no advice · 3-4 below | 44 (35–54) | 20 (13–29) | -24 (-35 to -13) | 25–40 |
| Rival Ever Grande · weak types · partial advice · 1-2 below | 42 (34–51) | 66 (57–74) | +23 (+15 to +32) | 45–60 |
| Drake · weak types · partial advice · at ace level | 77 (68–83) | 53 (44–62) | -23 (-33 to -15) | 60–75 |
| Wallace · neutral types · partial advice · at ace level | 89 (83–93) | 66 (58–74) | -23 (-32 to -14) | 78–88 |

26 more in `levers.csv`.

### In-band cells thrown out

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Juan · weak types · no advice · at ace level | 72 (59–81) | 35 (24–48) | -37 (-51 to -20) | 60–75 |
| Juan · weak types · no advice · 1-2 below | 57 (44–68) | 23 (14–35) | -33 (-47 to -18) | 45–60 |
| Wallace · neutral types · no advice · 3-4 below | 64 (55–71) | 34 (26–42) | -30 (-40 to -20) | 50–65 |
| Drake · neutral types · no advice · 1-2 below | 80 (71–87) | 51 (41–61) | -29 (-41 to -16) | 68–80 |
| Drake · neutral types · full advice · at ace level | 81 (72–87) | 54 (44–63) | -27 (-37 to -18) | 78–88 |
| Drake · neutral types · partial advice · 1-2 below | 80 (71–87) | 53 (43–62) | -27 (-39 to -15) | 68–80 |
| Drake · weak types · no advice · at ace level | 71 (62–78) | 44 (36–53) | -27 (-36 to -17) | 60–75 |
| Drake · neutral types · partial advice · at ace level | 83 (74–89) | 57 (47–66) | -26 (-37 to -15) | 78–88 |
| Rival Ever Grande · weak types · partial advice · 3-4 below | 28 (20–36) | 53 (44–62) | +26 (+18 to +35) | 25–40 |
| Drake · neutral types · full advice · 1-2 below | 68 (58–76) | 43 (34–53) | -25 (-36 to -14) | 68–80 |
| Rival Ever Grande · weak types · full advice · 3-4 below | 38 (29–46) | 62 (53–70) | +24 (+17 to +33) | 25–40 |
| Winona · weak types · no advice · 3-4 below | 40 (30–51) | 16 (10–26) | -24 (-36 to -12) | 25–40 |
| Juan · neutral types · no advice · 3-4 below | 58 (51–64) | 34 (28–41) | -24 (-31 to -16) | 50–65 |
| Rival Ever Grande · weak types · no advice · 3-4 below | 28 (20–36) | 50 (41–59) | +22 (+14 to +32) | 25–40 |
| Norman · neutral types · full advice · 3-4 below | 61 (55–68) | 40 (34–47) | -21 (-28 to -15) | 50–65 |
| Norman · weak types · no advice · 1-2 below | 52 (39–64) | 32 (21–44) | -20 (-33 to -8) | 45–60 |
| Wallace · weak types · no advice · 1-2 below | 60 (50–69) | 40 (31–50) | -20 (-31 to -9) | 45–60 |
| Wally Victory Road · weak types · full advice · 1-2 below | 56 (47–64) | 37 (29–46) | -19 (-28 to -10) | 45–60 |
| Juan · neutral types · no advice · at ace level | 85 (79–89) | 65 (59–71) | -19 (-27 to -12) | 78–88 |
| Rival Ever Grande · weak types · full advice · 1-2 below | 55 (46–64) | 73 (65–80) | +18 (+9 to +28) | 45–60 |
| Wallace · weak types · partial advice · at ace level | 75 (66–82) | 57 (47–66) | -18 (-29 to -7) | 60–75 |
| Roxanne · strong types · no advice · 3-4 below | 44 (33–55) | 61 (50–71) | +18 (+5 to +30) | 35–50 |
| Norman · weak types · no advice · 3-4 below | 28 (19–41) | 12 (6–22) | -17 (-29 to -6) | 25–40 |
| Tate and Liza · weak types · no advice · 1-2 below | 55 (42–67) | 38 (27–51) | -17 (-30 to -3) | 45–60 |
| Norman · neutral types · partial advice · 1-2 below | 77 (71–82) | 62 (55–68) | -15 (-22 to -9) | 68–80 |
| Brawly · strong types · no advice · 1-2 below | 66 (56–75) | 81 (72–87) | +15 (+7 to +24) | 60–75 |
| Brawly · weak types · full advice · at ace level | 76 (67–83) | 91 (84–95) | +15 (+9 to +23) | 75–85 |
| Norman · strong types · no advice · 1-2 below | 89 (80–94) | 74 (63–82) | -15 (-25 to -7) | 80–90 |
| Sidney · weak types · partial advice · 1-2 below | 57 (44–68) | 42 (30–54) | -15 (-29 to -2) | 45–60 |
| Sidney · strong types · partial advice · 1-2 below | 87 (79–92) | 72 (64–80) | -14 (-24 to -4) | 80–90 |
| Wallace · strong types · no advice · at ace level | 94 (88–97) | 80 (72–86) | -14 (-23 to -7) | 88–95 |
| Flannery · strong types · no advice · 3-4 below | 73 (64–81) | 59 (49–68) | -14 (-24 to -4) | 65–80 |
| Wally Victory Road · neutral types · no advice · 3-4 below | 58 (48–67) | 44 (35–54) | -14 (-25 to -3) | 50–65 |
| Flannery · neutral types · partial advice · 3-4 below | 62 (55–69) | 49 (42–56) | -13 (-20 to -7) | 50–65 |
| Rival Lilycove · strong types · partial advice · 1-2 below | 85 (74–92) | 98 (91–100) | +13 (+4 to +25) | 80–90 |
| Wally Victory Road · neutral types · no advice · 1-2 below | 73 (64–81) | 60 (50–69) | -13 (-24 to -3) | 68–80 |
| Wallace · neutral types · full advice · at ace level | 87 (81–92) | 74 (66–81) | -13 (-21 to -6) | 78–88 |
| Norman · strong types · partial advice · 3-4 below | 71 (61–80) | 59 (48–69) | -12 (-23 to -2) | 65–80 |
| Wally Victory Road · weak types · no advice · 3-4 below | 36 (28–45) | 23 (17–32) | -12 (-22 to -3) | 25–40 |
| Phoebe · weak types · partial advice · 1-2 below | 45 (35–56) | 32 (23–43) | -12 (-24 to -1) | 45–60 |

10 more in `levers.csv`.

## combined_2

Picture: [PNG](lever_combined_2.png), [SVG](lever_combined_2.svg)

### By boss

| boss | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| Rival Route 103 | 2 | 0 | 0 | 0 | Rival Route 103 · strong types · no advice · at ace level |
| Roxanne | 27 | 9 | +4 | +20 | Roxanne · neutral types · full advice · 1-2 below |
| Rival Rustboro | 27 | 0 | 0 | 0 | Rival Rustboro · strong types · full advice · at ace level |
| Brawly | 27 | 27 | +22 | +37 | Brawly · strong types · no advice · 3-4 below |
| Rival Route 110 | 27 | 27 | +29 | +46 | Rival Route 110 · weak types · no advice · at ace level |
| Wally Mauville | 27 | 0 | 0 | 0 | Wally Mauville · strong types · full advice · at ace level |
| Wattson | 27 | 0 | 0 | 0 | Wattson · strong types · full advice · at ace level |
| Flannery | 27 | 11 | -6 | -18 | Flannery · weak types · full advice · 3-4 below |
| Norman | 27 | 14 | -7 | -18 | Norman · strong types · full advice · 3-4 below |
| Rival Route 119 | 27 | 27 | +27 | +42 | Rival Route 119 · weak types · full advice · 1-2 below |
| Winona | 27 | 19 | -14 | -38 | Winona · weak types · no advice · 1-2 below |
| Rival Lilycove | 27 | 24 | +19 | +28 | Rival Lilycove · strong types · partial advice · 3-4 below |
| Tate and Liza | 27 | 16 | -11 | -27 | Tate and Liza · weak types · no advice · 3-4 below |
| Juan | 27 | 12 | -7 | -25 | Juan · weak types · partial advice · 3-4 below |
| Wally Victory Road | 27 | 2 | -3 | -11 | Wally Victory Road · neutral types · full advice · 1-2 below |
| Rival Ever Grande | 27 | 26 | +15 | +28 | Rival Ever Grande · neutral types · full advice · at ace level |
| Sidney | 27 | 5 | -3 | +13 | Sidney · weak types · full advice · at ace level |
| Phoebe | 27 | 15 | -6 | -12 | Phoebe · weak types · partial advice · 1-2 below |
| Glacia | 27 | 19 | -9 | -23 | Glacia · weak types · no advice · 3-4 below |
| Drake | 27 | 21 | -10 | -19 | Drake · neutral types · full advice · 3-4 below |
| Wallace | 27 | 15 | -7 | -15 | Wallace · weak types · no advice · 3-4 below |

### By advice

| advice | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| full advice | 180 | 89 | +2 | +42 | Rival Route 119 · weak types · full advice · 1-2 below |
| partial advice | 180 | 94 | +1 | +41 | Rival Route 119 · weak types · partial advice · at ace level |
| no advice | 182 | 106 | +1 | +46 | Rival Route 110 · weak types · no advice · at ace level |

### By level step

| level step | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| At ace level | 182 | 88 | +2 | +46 | Rival Route 110 · weak types · no advice · at ace level |
| 1-2 below | 180 | 95 | +2 | +42 | Rival Route 119 · weak types · full advice · 1-2 below |
| 3-4 below | 180 | 106 | +1 | +39 | Rival Route 110 · strong types · full advice · 3-4 below |

### By matchup class

| matchup class | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| strong | 181 | 85 | +2 | +39 | Rival Route 110 · strong types · full advice · 3-4 below |
| neutral | 181 | 117 | +2 | +39 | Rival Route 110 · neutral types · no advice · 1-2 below |
| weak | 180 | 87 | 0 | +46 | Rival Route 110 · weak types · no advice · at ace level |

### Out-of-band cells brought into the band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Rival Route 110 · weak types · no advice · at ace level | 23 (16–32) | 69 (59–77) | +46 (+37 to +56) | 60–75 |
| Rival Route 110 · weak types · full advice · 1-2 below | 17 (11–26) | 58 (48–67) | +41 (+32 to +51) | 45–60 |
| Rival Route 119 · weak types · no advice · at ace level | 30 (21–41) | 70 (59–79) | +40 (+28 to +52) | 60–75 |
| Rival Route 110 · neutral types · no advice · 1-2 below | 35 (28–42) | 74 (67–80) | +39 (+32 to +46) | 68–80 |
| Rival Route 110 · strong types · full advice · 3-4 below | 35 (25–46) | 74 (63–82) | +39 (+29 to +50) | 65–80 |
| Rival Route 119 · strong types · full advice · 3-4 below | 39 (29–50) | 78 (67–85) | +39 (+26 to +51) | 65–80 |
| Rival Route 110 · neutral types · full advice · 1-2 below | 37 (30–44) | 76 (69–81) | +38 (+31 to +46) | 68–80 |
| Rival Route 110 · weak types · partial advice · at ace level | 30 (22–40) | 68 (58–76) | +38 (+27 to +49) | 60–75 |
| Brawly · neutral types · no advice · 1-2 below | 21 (15–28) | 56 (49–64) | +36 (+28 to +44) | 45–60 |
| Brawly · neutral types · partial advice · 1-2 below | 35 (28–43) | 70 (62–77) | +35 (+27 to +43) | 68–80 |
| Rival Route 110 · weak types · partial advice · 1-2 below | 14 (9–22) | 49 (39–59) | +35 (+26 to +45) | 45–60 |
| Rival Route 119 · weak types · partial advice · 1-2 below | 20 (13–30) | 55 (44–65) | +35 (+23 to +47) | 45–60 |
| Brawly · strong types · partial advice · 3-4 below | 33 (25–43) | 67 (57–75) | +34 (+25 to +44) | 65–80 |
| Rival Route 110 · weak types · no advice · 1-2 below | 15 (9–23) | 49 (39–59) | +34 (+25 to +44) | 45–60 |
| Rival Route 110 · neutral types · partial advice · 1-2 below | 38 (31–45) | 72 (65–78) | +34 (+27 to +41) | 68–80 |
| Rival Route 119 · weak types · no advice · 1-2 below | 15 (9–24) | 48 (37–58) | +32 (+23 to +43) | 45–60 |
| Brawly · weak types · full advice · 3-4 below | 12 (7–20) | 44 (35–54) | +32 (+23 to +42) | 40–60 |
| Rival Route 119 · strong types · partial advice · 3-4 below | 48 (37–58) | 79 (69–86) | +31 (+20 to +43) | 65–80 |
| Winona · weak types · full advice · at ace level | 98 (91–99) | 66 (55–76) | -31 (-42 to -22) | 60–75 |
| Rival Route 110 · strong types · partial advice · 3-4 below | 35 (25–46) | 65 (54–75) | +30 (+21 to +41) | 65–80 |
| Rival Route 119 · neutral types · full advice · 3-4 below | 20 (15–27) | 50 (44–57) | +30 (+23 to +37) | 50–65 |
| Rival Route 119 · neutral types · no advice · at ace level | 58 (51–65) | 88 (82–91) | +30 (+23 to +36) | 78–88 |
| Winona · weak types · partial advice · 1-2 below | 75 (65–83) | 46 (36–57) | -29 (-40 to -18) | 45–60 |
| Rival Ever Grande · neutral types · full advice · at ace level | 51 (42–60) | 79 (71–85) | +28 (+21 to +37) | 78–88 |
| Rival Ever Grande · neutral types · no advice · 1-2 below | 45 (36–54) | 73 (65–80) | +28 (+18 to +38) | 68–80 |
| Winona · weak types · full advice · 1-2 below | 81 (71–88) | 54 (43–64) | -28 (-39 to -17) | 45–60 |
| Rival Route 110 · neutral types · full advice · at ace level | 61 (53–67) | 88 (82–92) | +27 (+21 to +34) | 78–88 |
| Tate and Liza · weak types · no advice · 3-4 below | 55 (42–67) | 28 (19–41) | -27 (-41 to -13) | 25–40 |
| Rival Route 119 · weak types · partial advice · 3-4 below | 12 (7–22) | 39 (29–50) | +26 (+17 to +37) | 25–40 |
| Winona · weak types · partial advice · 3-4 below | 55 (44–65) | 30 (21–41) | -25 (-36 to -15) | 25–40 |
| Rival Lilycove · neutral types · full advice · 1-2 below | 50 (43–56) | 75 (68–80) | +25 (+19 to +32) | 68–80 |
| Rival Lilycove · weak types · partial advice · 1-2 below | 21 (14–31) | 46 (36–57) | +25 (+15 to +36) | 45–60 |
| Juan · weak types · partial advice · 3-4 below | 60 (47–71) | 35 (24–48) | -25 (-39 to -11) | 25–40 |
| Rival Ever Grande · neutral types · partial advice · at ace level | 55 (46–64) | 80 (72–86) | +25 (+16 to +34) | 78–88 |
| Rival Route 110 · neutral types · partial advice · at ace level | 62 (55–69) | 87 (81–91) | +24 (+18 to +32) | 78–88 |
| Rival Ever Grande · neutral types · partial advice · 1-2 below | 50 (41–59) | 74 (66–81) | +24 (+15 to +34) | 68–80 |
| Rival Route 119 · neutral types · full advice · at ace level | 58 (51–64) | 81 (75–86) | +24 (+17 to +30) | 78–88 |
| Glacia · weak types · no advice · 3-4 below | 60 (47–71) | 37 (26–49) | -23 (-38 to -8) | 25–40 |
| Rival Lilycove · neutral types · full advice · 3-4 below | 30 (25–37) | 54 (47–60) | +23 (+17 to +30) | 50–65 |
| Rival Lilycove · neutral types · no advice · at ace level | 55 (49–62) | 79 (73–84) | +23 (+17 to +30) | 78–88 |

107 more in `levers.csv`.

### Cells that jumped past their band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Rival Route 119 · weak types · full advice · 1-2 below | 28 (19–38) | 70 (59–79) | +42 (+32 to +53) | 45–60 |
| Rival Route 119 · weak types · partial advice · at ace level | 39 (29–50) | 80 (70–87) | +41 (+31 to +52) | 60–75 |
| Winona · weak types · no advice · 1-2 below | 68 (57–77) | 30 (21–41) | -38 (-49 to -25) | 45–60 |
| Brawly · strong types · no advice · 3-4 below | 22 (15–31) | 59 (49–68) | +37 (+26 to +48) | 35–50 |
| Brawly · weak types · partial advice · at ace level | 43 (34–53) | 78 (69–85) | +35 (+26 to +45) | 60–75 |
| Winona · weak types · partial advice · at ace level | 89 (80–94) | 55 (44–65) | -34 (-45 to -24) | 60–75 |
| Winona · weak types · no advice · at ace level | 76 (66–84) | 42 (32–53) | -34 (-46 to -22) | 60–75 |
| Rival Route 110 · weak types · full advice · at ace level | 45 (36–55) | 77 (68–84) | +32 (+22 to +42) | 60–75 |
| Brawly · neutral types · no advice · at ace level | 52 (44–59) | 83 (77–88) | +31 (+25 to +39) | 60–75 |
| Rival Route 119 · weak types · full advice · at ace level | 54 (43–64) | 85 (76–91) | +31 (+20 to +43) | 60–75 |
| Rival Route 110 · neutral types · no advice · at ace level | 58 (50–65) | 89 (83–93) | +31 (+25 to +38) | 78–88 |
| Rival Route 119 · strong types · no advice · 3-4 below | 52 (42–63) | 82 (73–89) | +30 (+21 to +41) | 65–80 |
| Rival Route 119 · weak types · full advice · 3-4 below | 15 (9–24) | 44 (33–55) | +29 (+18 to +40) | 25–40 |
| Rival Lilycove · strong types · partial advice · 3-4 below | 63 (51–74) | 92 (82–96) | +28 (+16 to +41) | 65–80 |
| Rival Lilycove · strong types · no advice · 1-2 below | 73 (61–83) | 98 (91–100) | +25 (+16 to +37) | 80–90 |
| Rival Lilycove · strong types · no advice · 3-4 below | 60 (47–71) | 83 (72–91) | +23 (+12 to +36) | 65–80 |
| Brawly · neutral types · partial advice · at ace level | 68 (60–74) | 89 (83–93) | +21 (+14 to +29) | 78–88 |
| Rival Ever Grande · strong types · partial advice · 3-4 below | 62 (53–70) | 82 (75–88) | +21 (+14 to +29) | 65–80 |
| Drake · neutral types · full advice · 3-4 below | 67 (57–75) | 48 (38–58) | -19 (-29 to -10) | 50–65 |
| Rival Route 110 · strong types · full advice · at ace level | 80 (70–87) | 98 (91–99) | +18 (+11 to +27) | 88–95 |
| Drake · neutral types · no advice · at ace level | 91 (84–95) | 75 (66–82) | -16 (-25 to -8) | 78–88 |
| Juan · neutral types · no advice · 1-2 below | 83 (78–88) | 67 (61–73) | -16 (-23 to -9) | 68–80 |
| Rival Route 119 · strong types · no advice · 1-2 below | 79 (69–86) | 94 (86–97) | +15 (+7 to +25) | 80–90 |
| Brawly · neutral types · full advice · at ace level | 86 (80–91) | 98 (95–99) | +12 (+8 to +18) | 88–95 |
| Rival Lilycove · strong types · no advice · at ace level | 85 (74–92) | 97 (89–99) | +12 (+5 to +22) | 88–95 |

### In-band cells thrown out

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Winona · weak types · no advice · 3-4 below | 40 (30–51) | 16 (10–26) | -24 (-36 to -12) | 25–40 |
| Tate and Liza · weak types · no advice · 1-2 below | 55 (42–67) | 32 (21–44) | -23 (-38 to -9) | 45–60 |
| Juan · weak types · no advice · at ace level | 72 (59–81) | 53 (41–65) | -18 (-32 to -5) | 60–75 |
| Brawly · strong types · no advice · 1-2 below | 66 (56–75) | 84 (76–90) | +18 (+9 to +28) | 60–75 |
| Brawly · weak types · full advice · at ace level | 76 (67–83) | 94 (88–97) | +18 (+12 to +27) | 75–85 |
| Roxanne · strong types · no advice · 3-4 below | 44 (33–55) | 61 (50–71) | +18 (+5 to +30) | 35–50 |
| Tate and Liza · weak types · no advice · at ace level | 75 (63–84) | 58 (46–70) | -17 (-31 to -2) | 60–75 |
| Rival Ever Grande · weak types · full advice · 3-4 below | 38 (29–46) | 53 (44–62) | +16 (+7 to +25) | 25–40 |
| Rival Ever Grande · weak types · no advice · 3-4 below | 28 (20–36) | 43 (35–52) | +16 (+7 to +25) | 25–40 |
| Brawly · strong types · no advice · at ace level | 80 (71–87) | 95 (89–98) | +15 (+9 to +23) | 75–85 |
| Rival Lilycove · strong types · full advice · 1-2 below | 82 (70–89) | 97 (89–99) | +15 (+5 to +27) | 80–90 |
| Rival Lilycove · strong types · full advice · 3-4 below | 68 (56–79) | 83 (72–91) | +15 (+1 to +29) | 65–80 |
| Drake · neutral types · no advice · 1-2 below | 80 (71–87) | 65 (55–74) | -15 (-24 to -7) | 68–80 |
| Flannery · strong types · no advice · 3-4 below | 73 (64–81) | 59 (49–68) | -14 (-24 to -4) | 65–80 |
| Drake · neutral types · full advice · at ace level | 81 (72–87) | 67 (57–75) | -14 (-23 to -5) | 78–88 |
| Flannery · neutral types · partial advice · 3-4 below | 62 (55–69) | 49 (42–56) | -13 (-20 to -7) | 50–65 |
| Norman · weak types · no advice · 3-4 below | 28 (19–41) | 15 (8–26) | -13 (-26 to -1) | 25–40 |
| Rival Lilycove · strong types · partial advice · 1-2 below | 85 (74–92) | 98 (91–100) | +13 (+4 to +25) | 80–90 |
| Norman · neutral types · partial advice · 1-2 below | 77 (71–82) | 64 (58–70) | -13 (-19 to -7) | 68–80 |
| Drake · neutral types · partial advice · 1-2 below | 80 (71–87) | 67 (57–75) | -13 (-22 to -4) | 68–80 |
| Phoebe · weak types · partial advice · 1-2 below | 45 (35–56) | 32 (23–43) | -12 (-24 to -1) | 45–60 |
| Drake · neutral types · partial advice · at ace level | 83 (74–89) | 71 (61–79) | -12 (-21 to -4) | 78–88 |
| Drake · weak types · no advice · at ace level | 71 (62–78) | 59 (50–68) | -12 (-21 to -3) | 60–75 |
| Flannery · weak types · no advice · 3-4 below | 28 (19–38) | 16 (10–26) | -11 (-21 to -2) | 25–40 |
| Phoebe · weak types · no advice · 1-2 below | 52 (42–63) | 41 (31–52) | -11 (-22 to -1) | 45–60 |
| Drake · neutral types · full advice · 1-2 below | 68 (58–76) | 57 (47–66) | -11 (-21 to -2) | 68–80 |
| Winona · neutral types · no advice · 3-4 below | 59 (51–67) | 49 (41–57) | -10 (-20 to 0) | 50–65 |
| Rival Ever Grande · weak types · full advice · 1-2 below | 55 (46–64) | 65 (56–73) | +10 (+1 to +19) | 45–60 |
| Flannery · neutral types · no advice · 3-4 below | 54 (47–61) | 44 (37–52) | -9 (-17 to -2) | 50–65 |
| Juan · neutral types · no advice · at ace level | 85 (79–89) | 76 (70–81) | -9 (-15 to -3) | 78–88 |
| Roxanne · neutral types · full advice · at ace level | 92 (87–95) | 99 (96–100) | +7 (+4 to +12) | 88–95 |

## tm_move_more

Picture: [PNG](lever_tm_move_more.png), [SVG](lever_tm_move_more.svg)

### By boss

| boss | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| Rival Route 103 | 2 | 1 | +9 | +13 | Rival Route 103 · strong types · no advice · at ace level |
| Roxanne | 27 | 15 | +9 | +28 | Roxanne · weak types · no advice · at ace level |
| Rival Rustboro | 27 | 14 | +8 | +20 | Rival Rustboro · neutral types · no advice · 3-4 below |
| Brawly | 27 | 15 | +7 | +18 | Brawly · weak types · partial advice · at ace level |
| Rival Route 110 | 27 | 14 | +7 | +19 | Rival Route 110 · weak types · no advice · at ace level |
| Wally Mauville | 27 | 6 | +4 | +14 | Wally Mauville · neutral types · partial advice · 3-4 below |
| Wattson | 27 | 6 | +5 | +16 | Wattson · weak types · no advice · at ace level |
| Flannery | 27 | 7 | +4 | +22 | Flannery · weak types · no advice · 1-2 below |
| Norman | 27 | 6 | +4 | +22 | Norman · weak types · partial advice · 1-2 below |
| Rival Route 119 | 27 | 10 | +6 | +12 | Rival Route 119 · neutral types · partial advice · 1-2 below |
| Winona | 27 | 4 | +3 | +10 | Winona · weak types · no advice · at ace level |
| Rival Lilycove | 27 | 14 | +7 | +17 | Rival Lilycove · strong types · no advice · 1-2 below |
| Tate and Liza | 27 | 2 | +2 | +15 | Tate and Liza · weak types · no advice · at ace level |
| Juan | 27 | 2 | +1 | +15 | Juan · weak types · full advice · 1-2 below |
| Wally Victory Road | 27 | 2 | +3 | +11 | Wally Victory Road · neutral types · no advice · 3-4 below |
| Rival Ever Grande | 27 | 4 | +4 | +17 | Rival Ever Grande · neutral types · full advice · at ace level |
| Sidney | 27 | 4 | 0 | +10 | Sidney · weak types · no advice · at ace level |
| Phoebe | 27 | 2 | +2 | +15 | Phoebe · weak types · full advice · 1-2 below |
| Glacia | 27 | 2 | 0 | +10 | Glacia · weak types · no advice · 1-2 below |
| Drake | 27 | 5 | 0 | -14 | Drake · neutral types · no advice · 3-4 below |
| Wallace | 27 | 1 | 0 | -9 | Wallace · weak types · full advice · 1-2 below |

### By advice

| advice | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| full advice | 180 | 29 | +3 | +20 | Roxanne · neutral types · full advice · 1-2 below |
| partial advice | 180 | 49 | +4 | +22 | Norman · weak types · partial advice · 1-2 below |
| no advice | 182 | 58 | +5 | +28 | Roxanne · weak types · no advice · at ace level |

### By level step

| level step | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| At ace level | 182 | 33 | +3 | +28 | Roxanne · weak types · no advice · at ace level |
| 1-2 below | 180 | 53 | +4 | +22 | Flannery · weak types · no advice · 1-2 below |
| 3-4 below | 180 | 50 | +4 | +20 | Rival Rustboro · neutral types · no advice · 3-4 below |

### By matchup class

| matchup class | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| strong | 181 | 29 | +2 | +17 | Rival Lilycove · strong types · no advice · 1-2 below |
| neutral | 181 | 57 | +4 | +20 | Roxanne · neutral types · full advice · 1-2 below |
| weak | 180 | 50 | +6 | +28 | Roxanne · weak types · no advice · at ace level |

### Out-of-band cells brought into the band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Flannery · weak types · no advice · 1-2 below | 38 (28–48) | 60 (49–70) | +22 (+13 to +33) | 45–60 |
| Roxanne · neutral types · full advice · 1-2 below | 66 (58–73) | 86 (79–90) | +20 (+14 to +27) | 80–90 |
| Rival Rustboro · neutral types · no advice · 3-4 below | 42 (32–53) | 62 (52–72) | +20 (+10 to +31) | 50–65 |
| Roxanne · neutral types · no advice · 1-2 below | 39 (32–47) | 59 (51–66) | +19 (+12 to +27) | 45–60 |
| Brawly · weak types · partial advice · at ace level | 43 (34–53) | 61 (51–70) | +18 (+9 to +28) | 60–75 |
| Rival Rustboro · neutral types · partial advice · 3-4 below | 46 (36–57) | 64 (53–73) | +18 (+7 to +29) | 50–65 |
| Rival Lilycove · strong types · no advice · 1-2 below | 73 (61–83) | 90 (80–95) | +17 (+4 to +30) | 80–90 |
| Rival Rustboro · neutral types · partial advice · 1-2 below | 64 (53–73) | 80 (70–87) | +16 (+5 to +28) | 68–80 |
| Rival Rustboro · strong types · partial advice · 3-4 below | 61 (53–67) | 77 (70–82) | +16 (+9 to +23) | 65–80 |
| Rival Rustboro · neutral types · no advice · 1-2 below | 62 (52–72) | 78 (67–85) | +15 (+4 to +27) | 68–80 |
| Phoebe · weak types · full advice · 1-2 below | 36 (27–47) | 51 (40–62) | +15 (+4 to +26) | 45–60 |
| Roxanne · neutral types · partial advice · 1-2 below | 60 (52–67) | 74 (67–81) | +14 (+6 to +23) | 68–80 |
| Drake · neutral types · no advice · 3-4 below | 77 (68–84) | 63 (53–72) | -14 (-25 to -3) | 50–65 |
| Brawly · neutral types · no advice · at ace level | 52 (44–59) | 66 (58–73) | +14 (+6 to +22) | 60–75 |
| Wally Mauville · neutral types · partial advice · 3-4 below | 45 (35–56) | 59 (48–69) | +14 (+3 to +25) | 50–65 |
| Drake · neutral types · partial advice · 3-4 below | 76 (67–83) | 63 (53–72) | -13 (-24 to -2) | 50–65 |
| Wattson · neutral types · partial advice · 3-4 below | 40 (32–49) | 51 (42–60) | +11 (+2 to +20) | 50–65 |
| Rival Rustboro · strong types · full advice · 3-4 below | 61 (53–67) | 71 (64–77) | +11 (+3 to +18) | 65–80 |
| Brawly · strong types · partial advice · at ace level | 81 (72–87) | 91 (84–95) | +10 (+2 to +19) | 88–95 |
| Rival Route 119 · strong types · full advice · 1-2 below | 72 (62–81) | 82 (73–89) | +10 (+3 to +19) | 80–90 |
| Sidney · strong types · full advice · 3-4 below | 83 (76–89) | 74 (66–81) | -9 (-17 to -1) | 65–80 |
| Brawly · weak types · no advice · at ace level | 33 (25–43) | 42 (33–52) | +9 (0 to +18) | 40–55 |
| Wally Mauville · strong types · partial advice · 3-4 below | 58 (50–65) | 67 (59–73) | +9 (+1 to +17) | 65–80 |
| Roxanne · neutral types · no advice · 3-4 below | 12 (8–18) | 21 (15–28) | +9 (+2 to +16) | 20–35 |
| Norman · neutral types · no advice · 1-2 below | 67 (60–73) | 75 (69–80) | +8 (+1 to +15) | 68–80 |
| Wally Mauville · strong types · no advice · 3-4 below | 63 (56–70) | 71 (64–77) | +7 (0 to +14) | 65–80 |
| Rival Ever Grande · strong types · partial advice · 1-2 below | 75 (67–82) | 82 (74–88) | +7 (0 to +14) | 80–90 |
| Sidney · strong types · partial advice · 3-4 below | 87 (79–92) | 80 (72–86) | -7 (-14 to -1) | 65–80 |
| Sidney · strong types · no advice · 1-2 below | 96 (91–98) | 90 (83–94) | -6 (-12 to 0) | 80–90 |

### Cells that jumped past their band

None.

### In-band cells thrown out

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Roxanne · weak types · no advice · at ace level | 40 (32–49) | 68 (60–76) | +28 (+19 to +38) | 40–55 |
| Norman · weak types · partial advice · 1-2 below | 47 (35–59) | 68 (56–79) | +22 (+9 to +35) | 45–60 |
| Roxanne · weak types · no advice · 1-2 below | 25 (18–33) | 46 (37–55) | +21 (+12 to +30) | 25–40 |
| Roxanne · weak types · partial advice · 1-2 below | 52 (43–60) | 69 (60–77) | +18 (+8 to +27) | 45–60 |
| Wattson · weak types · no advice · at ace level | 54 (43–64) | 70 (59–79) | +16 (+5 to +28) | 40–55 |
| Rival Rustboro · weak types · partial advice · 1-2 below | 60 (50–69) | 75 (66–82) | +15 (+5 to +25) | 45–60 |
| Rival Rustboro · weak types · no advice · at ace level | 70 (60–78) | 85 (77–91) | +15 (+6 to +25) | 60–75 |
| Flannery · weak types · no advice · at ace level | 65 (54–75) | 80 (70–87) | +15 (+6 to +25) | 60–75 |
| Tate and Liza · weak types · no advice · at ace level | 75 (63–84) | 90 (80–95) | +15 (+5 to +27) | 60–75 |
| Roxanne · weak types · partial advice · at ace level | 72 (63–79) | 86 (78–91) | +14 (+7 to +22) | 60–75 |
| Wattson · weak types · no advice · 3-4 below | 4 (1–10) | 18 (11–27) | +14 (+5 to +24) | 0–10 |
| Flannery · weak types · partial advice · 3-4 below | 38 (28–48) | 50 (39–61) | +12 (+2 to +24) | 25–40 |
| Flannery · neutral types · no advice · 3-4 below | 54 (47–61) | 66 (58–72) | +12 (+4 to +19) | 50–65 |
| Norman · weak types · no advice · at ace level | 75 (63–84) | 87 (76–93) | +12 (+2 to +23) | 60–75 |
| Roxanne · strong types · no advice · 1-2 below | 75 (65–83) | 86 (77–92) | +11 (+1 to +22) | 60–75 |
| Brawly · strong types · no advice · at ace level | 80 (71–87) | 91 (84–95) | +11 (+4 to +19) | 75–85 |
| Wally Victory Road · neutral types · no advice · 3-4 below | 58 (48–67) | 69 (59–77) | +11 (+1 to +21) | 50–65 |
| Rival Rustboro · neutral types · no advice · at ace level | 84 (74–90) | 94 (86–97) | +10 (+2 to +20) | 78–88 |
| Rival Ever Grande · weak types · full advice · 3-4 below | 38 (29–46) | 48 (39–56) | +10 (+3 to +18) | 25–40 |
| Roxanne · strong types · partial advice · 1-2 below | 84 (74–90) | 92 (85–97) | +9 (+1 to +18) | 80–90 |
| Flannery · neutral types · partial advice · 3-4 below | 62 (55–69) | 71 (64–77) | +8 (+1 to +16) | 50–65 |
| Roxanne · weak types · no advice · 3-4 below | 5 (2–10) | 12 (8–20) | +8 (+2 to +14) | 0–10 |
| Wally Mauville · neutral types · no advice · at ace level | 86 (77–92) | 94 (86–97) | +8 (+1 to +16) | 78–88 |
| Roxanne · neutral types · full advice · at ace level | 92 (87–95) | 98 (94–99) | +6 (+1 to +11) | 88–95 |
| Rival Rustboro · strong types · no advice · 1-2 below | 86 (80–90) | 91 (86–94) | +6 (0 to +11) | 80–90 |

## tms_later

Picture: [PNG](lever_tms_later.png), [SVG](lever_tms_later.svg)

### By boss

| boss | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| Rival Route 103 | 2 | 0 | 0 | 0 | Rival Route 103 · strong types · no advice · at ace level |
| Roxanne | 27 | 0 | 0 | +2 | Roxanne · neutral types · no advice · at ace level |
| Rival Rustboro | 27 | 0 | 0 | -2 | Rival Rustboro · neutral types · partial advice · 1-2 below |
| Brawly | 27 | 0 | 0 | -2 | Brawly · strong types · partial advice · at ace level |
| Rival Route 110 | 27 | 4 | -1 | -9 | Rival Route 110 · strong types · no advice · 1-2 below |
| Wally Mauville | 27 | 1 | 0 | +5 | Wally Mauville · neutral types · partial advice · 3-4 below |
| Wattson | 27 | 0 | 0 | -4 | Wattson · weak types · full advice · at ace level |
| Flannery | 27 | 2 | +1 | +6 | Flannery · weak types · no advice · 1-2 below |
| Norman | 27 | 4 | +1 | +10 | Norman · strong types · partial advice · 3-4 below |
| Rival Route 119 | 27 | 2 | +1 | +8 | Rival Route 119 · strong types · no advice · 1-2 below |
| Winona | 27 | 2 | 0 | -8 | Winona · weak types · no advice · 3-4 below |
| Rival Lilycove | 27 | 1 | 0 | -4 | Rival Lilycove · weak types · partial advice · 3-4 below |
| Tate and Liza | 27 | 0 | 0 | +2 | Tate and Liza · strong types · full advice · 3-4 below |
| Juan | 27 | 0 | 0 | 0 | Juan · strong types · full advice · at ace level |

### By advice

| advice | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| full advice | 117 | 0 | 0 | -4 | Wattson · weak types · full advice · at ace level |
| partial advice | 117 | 6 | 0 | +10 | Norman · strong types · partial advice · 3-4 below |
| no advice | 119 | 10 | 0 | -9 | Rival Route 110 · strong types · no advice · 1-2 below |

### By level step

| level step | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| At ace level | 119 | 4 | 0 | +6 | Rival Route 119 · strong types · no advice · at ace level |
| 1-2 below | 117 | 5 | 0 | -9 | Rival Route 110 · strong types · no advice · 1-2 below |
| 3-4 below | 117 | 7 | 0 | +10 | Norman · strong types · partial advice · 3-4 below |

### By matchup class

| matchup class | cells | can be told | mean change (calculated) | most | where |
|---|---|---|---|---|---|
| strong | 118 | 7 | 0 | +10 | Norman · strong types · partial advice · 3-4 below |
| neutral | 118 | 3 | 0 | +5 | Wally Mauville · neutral types · partial advice · 3-4 below |
| weak | 117 | 6 | 0 | +8 | Norman · weak types · partial advice · 1-2 below |

### Out-of-band cells brought into the band

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Rival Route 119 · strong types · no advice · 1-2 below | 79 (69–86) | 86 (77–92) | +8 (+1 to +16) | 80–90 |
| Wally Mauville · neutral types · partial advice · 3-4 below | 45 (35–56) | 50 (39–61) | +5 (0 to +12) | 50–65 |

### Cells that jumped past their band

None.

### In-band cells thrown out

| cell | before | after | change (95%) | band |
|---|---|---|---|---|
| Norman · strong types · partial advice · 3-4 below | 71 (61–80) | 81 (71–88) | +10 (+5 to +19) | 65–80 |
| Norman · weak types · no advice · 3-4 below | 28 (19–41) | 22 (13–34) | -7 (-16 to 0) | 25–40 |

## For each boss, by the share of its distance to the bands closed (calculated)

### Rival Route 103

| switch | cells | distance (calculated) | closed (calculated) |
|---|---|---|---|
| boss_plain | 2 | 28 → 18 | 37% |
| tm_move_more | 2 | 28 → 18 | 34% |
| boss_no_items | 2 | 28 → 28 | 0% |
| boss_own_first_two | 2 | 28 → 28 | 0% |
| boss_sharp | 2 | 28 → 28 | 0% |
| catch_later | 2 | 28 → 28 | 0% |
| combined_1 | 2 | 28 → 28 | 0% |
| combined_2 | 2 | 28 → 28 | 0% |
| tms_later | 2 | 28 → 28 | 0% |
| boss_no_relief | 2 | 28 → 65 | -133% |

### Roxanne

| switch | cells | distance (calculated) | closed (calculated) |
|---|---|---|---|
| boss_own_first_two | 27 | 139 → 100 | 28% |
| combined_1 | 27 | 139 → 100 | 28% |
| combined_2 | 27 | 139 → 100 | 28% |
| catch_later | 27 | 139 → 124 | 11% |
| boss_no_relief | 27 | 139 → 134 | 4% |
| boss_no_items | 27 | 139 → 139 | 0% |
| tms_later | 27 | 139 → 141 | -1% |
| boss_sharp | 27 | 139 → 141 | -1% |
| tm_move_more | 27 | 139 → 160 | -15% |
| boss_spread_far | 27 | 139 → 165 | -18% |
| advice_one | 18 | 118 → 154 | -31% |
| boss_one_fewer | 27 | 139 → 205 | -47% |
| boss_plain | 27 | 139 → 215 | -54% |
| boss_soft_pair | 27 | 139 → 247 | -77% |
| advice_no_tm | 18 | 118 → 263 | -123% |
| boss_spread_near | 27 | 139 → 457 | -228% |

### Rival Rustboro

| switch | cells | distance (calculated) | closed (calculated) |
|---|---|---|---|
| advice_one | 18 | 68 → 39 | 44% |
| advice_no_tm | 18 | 68 → 43 | 37% |
| catch_later | 27 | 81 → 81 | 1% |
| boss_no_items | 27 | 81 → 81 | 0% |
| boss_own_first_two | 27 | 81 → 81 | 0% |
| boss_plain | 27 | 81 → 81 | 0% |
| combined_1 | 27 | 81 → 81 | 0% |
| combined_2 | 27 | 81 → 81 | 0% |
| tms_later | 27 | 81 → 86 | -6% |
| boss_no_relief | 27 | 81 → 87 | -6% |
| catch_earlier | 27 | 81 → 96 | -17% |
| tm_move_more | 27 | 81 → 128 | -57% |
| boss_spread_far | 27 | 81 → 128 | -57% |
| boss_spread_near | 27 | 81 → 146 | -79% |
| boss_one_fewer | 27 | 81 → 251 | -208% |
| boss_sharp | 27 | 81 → 341 | -320% |

### Brawly

| switch | cells | distance (calculated) | closed (calculated) |
|---|---|---|---|
| boss_plain | 27 | 443 → 102 | 77% |
| combined_2 | 27 | 443 → 102 | 77% |
| boss_soft_pair | 27 | 443 → 129 | 71% |
| boss_spread_far | 27 | 443 → 166 | 63% |
| combined_1 | 27 | 443 → 166 | 63% |
| boss_one_fewer | 27 | 443 → 234 | 47% |
| boss_own_first_two | 27 | 443 → 275 | 38% |
| tm_move_more | 27 | 443 → 290 | 35% |
| catch_later | 27 | 443 → 395 | 11% |
| boss_no_items | 27 | 443 → 403 | 9% |
| boss_no_relief | 27 | 443 → 421 | 5% |
| tms_later | 27 | 443 → 440 | 1% |
| catch_earlier | 27 | 443 → 454 | -2% |
| boss_sharp | 27 | 443 → 456 | -3% |
| advice_one | 18 | 361 → 464 | -28% |
| advice_no_tm | 18 | 361 → 538 | -49% |
| boss_spread_near | 27 | 443 → 887 | -100% |

### Rival Route 110

| switch | cells | distance (calculated) | closed (calculated) |
|---|---|---|---|
| boss_plain | 27 | 673 → 43 | 94% |
| combined_2 | 27 | 673 → 43 | 94% |
| combined_1 | 27 | 673 → 152 | 77% |
| boss_one_fewer | 27 | 673 → 309 | 54% |
| boss_spread_far | 27 | 673 → 395 | 41% |
| tm_move_more | 27 | 673 → 479 | 29% |
| boss_no_items | 27 | 673 → 539 | 20% |
| catch_later | 27 | 673 → 633 | 6% |
| boss_own_first_two | 27 | 673 → 673 | 0% |
| tms_later | 27 | 673 → 698 | -4% |
| boss_sharp | 27 | 673 → 703 | -5% |
| advice_one | 18 | 426 → 446 | -5% |
| advice_no_tm | 18 | 426 → 485 | -14% |
| catch_earlier | 27 | 673 → 787 | -17% |
| boss_no_relief | 27 | 673 → 809 | -20% |
| boss_spread_near | 27 | 673 → 992 | -47% |

### Wally Mauville

| switch | cells | distance (calculated) | closed (calculated) |
|---|---|---|---|
| tm_move_more | 27 | 118 → 82 | 31% |
| catch_later | 27 | 118 → 104 | 12% |
| boss_no_items | 27 | 118 → 106 | 10% |
| boss_no_relief | 27 | 118 → 110 | 7% |
| tms_later | 27 | 118 → 111 | 6% |
| boss_own_first_two | 27 | 118 → 118 | 0% |
| combined_1 | 27 | 118 → 118 | 0% |
| combined_2 | 27 | 118 → 118 | 0% |
| boss_spread_far | 27 | 118 → 122 | -4% |
| boss_one_fewer | 27 | 118 → 123 | -4% |
| advice_one | 18 | 77 → 81 | -5% |
| boss_sharp | 27 | 118 → 128 | -9% |
| advice_no_tm | 18 | 77 → 103 | -34% |
| catch_earlier | 27 | 118 → 187 | -59% |
| boss_plain | 27 | 118 → 210 | -78% |
| boss_spread_near | 27 | 118 → 324 | -175% |

### Wattson

| switch | cells | distance (calculated) | closed (calculated) |
|---|---|---|---|
| boss_own_first_two | 27 | 61 → 53 | 13% |
| combined_1 | 27 | 61 → 61 | 0% |
| combined_2 | 27 | 61 → 61 | 0% |
| tms_later | 27 | 61 → 64 | -5% |
| boss_one_fewer | 27 | 61 → 78 | -28% |
| catch_earlier | 27 | 61 → 81 | -32% |
| boss_no_items | 27 | 61 → 88 | -45% |
| catch_later | 27 | 61 → 96 | -57% |
| boss_sharp | 27 | 61 → 106 | -74% |
| advice_one | 18 | 38 → 68 | -77% |
| boss_spread_far | 27 | 61 → 118 | -93% |
| tm_move_more | 27 | 61 → 119 | -95% |
| boss_no_relief | 27 | 61 → 137 | -124% |
| boss_spread_near | 27 | 61 → 140 | -129% |
| advice_no_tm | 18 | 38 → 96 | -152% |
| boss_soft_pair | 27 | 61 → 271 | -344% |
| boss_plain | 27 | 61 → 316 | -418% |

### Flannery

| switch | cells | distance (calculated) | closed (calculated) |
|---|---|---|---|
| advice_one | 18 | 146 → 84 | 42% |
| boss_spread_near | 27 | 168 → 107 | 36% |
| combined_1 | 27 | 168 → 107 | 36% |
| combined_2 | 27 | 168 → 107 | 36% |
| boss_sharp | 27 | 168 → 122 | 27% |
| boss_own_first_two | 27 | 168 → 127 | 24% |
| advice_no_tm | 18 | 146 → 113 | 23% |
| catch_later | 27 | 168 → 140 | 16% |
| catch_earlier | 27 | 168 → 153 | 9% |
| boss_no_relief | 27 | 168 → 158 | 6% |
| tms_later | 27 | 168 → 168 | -0% |
| boss_one_fewer | 27 | 168 → 194 | -15% |
| tm_move_more | 27 | 168 → 217 | -29% |
| boss_no_items | 27 | 168 → 236 | -41% |
| boss_spread_far | 27 | 168 → 279 | -66% |
| boss_soft_pair | 27 | 168 → 428 | -155% |
| boss_plain | 27 | 168 → 563 | -235% |

### Norman

| switch | cells | distance (calculated) | closed (calculated) |
|---|---|---|---|
| advice_no_tm | 18 | 88 → 41 | 53% |
| advice_one | 18 | 88 → 56 | 36% |
| combined_2 | 27 | 104 → 99 | 6% |
| catch_earlier | 27 | 104 → 101 | 3% |
| boss_no_relief | 27 | 104 → 103 | 1% |
| boss_sharp | 27 | 104 → 109 | -4% |
| boss_no_items | 27 | 104 → 112 | -7% |
| tms_later | 27 | 104 → 114 | -9% |
| boss_own_first_two | 27 | 104 → 120 | -14% |
| tm_move_more | 27 | 104 → 132 | -26% |
| catch_later | 27 | 104 → 137 | -31% |
| boss_one_fewer | 27 | 104 → 164 | -57% |
| boss_spread_near | 27 | 104 → 165 | -58% |
| combined_1 | 27 | 104 → 165 | -58% |
| boss_soft_pair | 27 | 104 → 174 | -67% |
| boss_spread_far | 27 | 104 → 183 | -75% |
| boss_plain | 27 | 104 → 426 | -308% |

### Rival Route 119

| switch | cells | distance (calculated) | closed (calculated) |
|---|---|---|---|
| combined_1 | 27 | 502 → 44 | 91% |
| combined_2 | 27 | 502 → 44 | 91% |
| boss_one_fewer | 27 | 502 → 92 | 82% |
| boss_plain | 27 | 502 → 123 | 75% |
| boss_spread_far | 27 | 502 → 174 | 65% |
| boss_no_items | 27 | 502 → 278 | 45% |
| tm_move_more | 27 | 502 → 344 | 31% |
| tms_later | 27 | 502 → 485 | 3% |
| catch_later | 27 | 502 → 490 | 2% |
| boss_own_first_two | 27 | 502 → 502 | 0% |
| boss_no_relief | 27 | 502 → 538 | -7% |
| boss_sharp | 27 | 502 → 540 | -8% |
| catch_earlier | 27 | 502 → 546 | -9% |
| advice_one | 18 | 318 → 346 | -9% |
| advice_no_tm | 18 | 318 → 374 | -18% |
| boss_spread_near | 27 | 502 → 932 | -86% |

### Winona

| switch | cells | distance (calculated) | closed (calculated) |
|---|---|---|---|
| combined_1 | 27 | 311 → 148 | 53% |
| combined_2 | 27 | 311 → 148 | 53% |
| advice_no_tm | 18 | 269 → 170 | 37% |
| boss_spread_near | 27 | 311 → 210 | 33% |
| boss_own_first_two | 27 | 311 → 211 | 32% |
| advice_one | 18 | 269 → 220 | 18% |
| boss_no_relief | 27 | 311 → 307 | 1% |
| tms_later | 27 | 311 → 311 | 0% |
| boss_sharp | 27 | 311 → 319 | -3% |
| catch_earlier | 27 | 311 → 324 | -4% |
| catch_later | 27 | 311 → 338 | -9% |
| boss_no_items | 27 | 311 → 339 | -9% |
| tm_move_more | 27 | 311 → 387 | -24% |
| boss_soft_pair | 27 | 311 → 425 | -37% |
| boss_spread_far | 27 | 311 → 463 | -49% |
| boss_one_fewer | 27 | 311 → 482 | -55% |
| boss_plain | 27 | 311 → 606 | -95% |

### Rival Lilycove

| switch | cells | distance (calculated) | closed (calculated) |
|---|---|---|---|
| combined_2 | 27 | 375 → 67 | 82% |
| boss_one_fewer | 27 | 375 → 101 | 73% |
| combined_1 | 27 | 375 → 101 | 73% |
| boss_spread_far | 27 | 375 → 116 | 69% |
| boss_no_items | 27 | 375 → 199 | 47% |
| tm_move_more | 27 | 375 → 204 | 45% |
| boss_plain | 27 | 375 → 219 | 42% |
| boss_no_relief | 27 | 375 → 373 | 0% |
| boss_own_first_two | 27 | 375 → 375 | 0% |
| tms_later | 27 | 375 → 375 | -0% |
| catch_later | 27 | 375 → 393 | -5% |
| catch_earlier | 27 | 375 → 428 | -14% |
| advice_no_tm | 18 | 214 → 250 | -17% |
| boss_sharp | 27 | 375 → 450 | -20% |
| advice_one | 18 | 214 → 264 | -23% |
| boss_spread_near | 27 | 375 → 573 | -53% |

### Tate and Liza

| switch | cells | distance (calculated) | closed (calculated) |
|---|---|---|---|
| combined_2 | 27 | 367 → 164 | 55% |
| combined_1 | 27 | 367 → 185 | 50% |
| boss_spread_near | 27 | 367 → 262 | 29% |
| advice_no_tm | 18 | 306 → 255 | 17% |
| catch_later | 27 | 367 → 322 | 12% |
| advice_one | 18 | 306 → 270 | 12% |
| boss_own_first_two | 27 | 367 → 340 | 7% |
| boss_sharp | 27 | 367 → 366 | 0% |
| tms_later | 27 | 367 → 370 | -1% |
| catch_earlier | 27 | 367 → 377 | -3% |
| boss_no_relief | 27 | 367 → 386 | -5% |
| boss_no_items | 27 | 367 → 387 | -5% |
| tm_move_more | 27 | 367 → 424 | -15% |
| boss_one_fewer | 27 | 367 → 478 | -30% |
| boss_soft_pair | 27 | 367 → 488 | -33% |
| boss_spread_far | 27 | 367 → 489 | -33% |
| boss_plain | 27 | 367 → 564 | -54% |

### Juan

| switch | cells | distance (calculated) | closed (calculated) |
|---|---|---|---|
| advice_one | 18 | 156 → 68 | 57% |
| boss_spread_near | 27 | 161 → 78 | 51% |
| combined_2 | 27 | 161 → 78 | 51% |
| boss_own_first_two | 27 | 161 → 85 | 47% |
| advice_no_tm | 18 | 156 → 85 | 46% |
| boss_sharp | 27 | 161 → 128 | 21% |
| catch_earlier | 27 | 161 → 157 | 3% |
| tms_later | 27 | 161 → 161 | 0% |
| boss_no_relief | 27 | 161 → 184 | -14% |
| combined_1 | 27 | 161 → 185 | -15% |
| catch_later | 27 | 161 → 186 | -15% |
| tm_move_more | 27 | 161 → 196 | -21% |
| boss_spread_far | 27 | 161 → 317 | -96% |
| boss_no_items | 27 | 161 → 349 | -117% |
| boss_one_fewer | 27 | 161 → 389 | -142% |
| boss_soft_pair | 27 | 161 → 468 | -190% |
| boss_plain | 27 | 161 → 611 | -279% |

### Wally Victory Road

| switch | cells | distance (calculated) | closed (calculated) |
|---|---|---|---|
| boss_sharp | 27 | 60 → 34 | 44% |
| combined_2 | 27 | 60 → 34 | 44% |
| boss_spread_near | 27 | 60 → 50 | 17% |
| combined_1 | 27 | 60 → 50 | 17% |
| advice_no_tm | 18 | 42 → 36 | 13% |
| catch_earlier | 27 | 60 → 59 | 1% |
| boss_own_first_two | 27 | 60 → 60 | 0% |
| advice_one | 18 | 42 → 51 | -22% |
| tm_move_more | 27 | 60 → 83 | -39% |
| boss_no_relief | 27 | 60 → 85 | -42% |
| boss_spread_far | 27 | 60 → 148 | -147% |
| boss_no_items | 27 | 60 → 245 | -308% |
| boss_one_fewer | 27 | 60 → 260 | -333% |
| boss_plain | 27 | 60 → 521 | -768% |

### Rival Ever Grande

| switch | cells | distance (calculated) | closed (calculated) |
|---|---|---|---|
| boss_no_items | 27 | 237 → 33 | 86% |
| combined_2 | 27 | 237 → 33 | 86% |
| boss_one_fewer | 27 | 237 → 34 | 86% |
| combined_1 | 27 | 237 → 105 | 56% |
| boss_spread_far | 27 | 237 → 130 | 45% |
| tm_move_more | 27 | 237 → 177 | 25% |
| boss_own_first_two | 27 | 237 → 237 | 0% |
| advice_no_tm | 18 | 140 → 144 | -3% |
| advice_one | 18 | 140 → 145 | -4% |
| boss_no_relief | 27 | 237 → 247 | -4% |
| catch_earlier | 27 | 237 → 252 | -6% |
| boss_sharp | 27 | 237 → 318 | -34% |
| boss_plain | 27 | 237 → 365 | -54% |
| boss_spread_near | 27 | 237 → 445 | -88% |

### Sidney

| switch | cells | distance (calculated) | closed (calculated) |
|---|---|---|---|
| boss_sharp | 27 | 98 → 23 | 77% |
| combined_2 | 27 | 98 → 23 | 77% |
| boss_spread_near | 27 | 98 → 47 | 52% |
| combined_1 | 27 | 98 → 59 | 39% |
| advice_one | 18 | 49 → 36 | 26% |
| boss_no_relief | 27 | 98 → 89 | 9% |
| tm_move_more | 27 | 98 → 91 | 7% |
| catch_earlier | 27 | 98 → 104 | -6% |
| advice_no_tm | 18 | 49 → 53 | -8% |
| boss_own_first_two | 27 | 98 → 135 | -38% |
| boss_spread_far | 27 | 98 → 175 | -79% |
| boss_soft_pair | 27 | 98 → 187 | -92% |
| boss_one_fewer | 27 | 98 → 232 | -138% |
| boss_no_items | 27 | 98 → 292 | -199% |
| boss_plain | 27 | 98 → 612 | -526% |

### Phoebe

| switch | cells | distance (calculated) | closed (calculated) |
|---|---|---|---|
| combined_1 | 27 | 232 → 157 | 32% |
| combined_2 | 27 | 232 → 157 | 32% |
| boss_spread_near | 27 | 232 → 177 | 24% |
| boss_soft_pair | 27 | 232 → 190 | 18% |
| advice_one | 18 | 160 → 139 | 13% |
| boss_own_first_two | 27 | 232 → 215 | 7% |
| boss_sharp | 27 | 232 → 218 | 6% |
| tm_move_more | 27 | 232 → 219 | 6% |
| catch_earlier | 27 | 232 → 225 | 3% |
| boss_no_relief | 27 | 232 → 228 | 2% |
| advice_no_tm | 18 | 160 → 167 | -5% |
| boss_spread_far | 27 | 232 → 259 | -12% |
| boss_one_fewer | 27 | 232 → 264 | -14% |
| boss_no_items | 27 | 232 → 380 | -64% |
| boss_plain | 27 | 232 → 431 | -86% |

### Glacia

| switch | cells | distance (calculated) | closed (calculated) |
|---|---|---|---|
| combined_2 | 27 | 330 → 104 | 69% |
| combined_1 | 27 | 330 → 134 | 60% |
| boss_spread_near | 27 | 330 → 221 | 33% |
| advice_no_tm | 18 | 241 → 191 | 21% |
| advice_one | 18 | 241 → 215 | 11% |
| boss_sharp | 27 | 330 → 310 | 6% |
| tm_move_more | 27 | 330 → 326 | 1% |
| catch_earlier | 27 | 330 → 329 | 0% |
| boss_no_relief | 27 | 330 → 330 | 0% |
| boss_own_first_two | 27 | 330 → 373 | -13% |
| boss_soft_pair | 27 | 330 → 375 | -14% |
| boss_spread_far | 27 | 330 → 400 | -21% |
| boss_one_fewer | 27 | 330 → 462 | -40% |
| boss_no_items | 27 | 330 → 516 | -56% |
| boss_plain | 27 | 330 → 636 | -92% |

### Drake

| switch | cells | distance (calculated) | closed (calculated) |
|---|---|---|---|
| boss_no_relief | 27 | 177 → 75 | 57% |
| combined_2 | 27 | 177 → 75 | 57% |
| boss_spread_near | 27 | 178 → 116 | 35% |
| advice_one | 18 | 127 → 110 | 14% |
| tm_move_more | 27 | 177 → 159 | 10% |
| boss_sharp | 27 | 177 → 165 | 7% |
| boss_own_first_two | 27 | 177 → 165 | 7% |
| boss_soft_pair | 27 | 177 → 174 | 2% |
| catch_earlier | 27 | 177 → 176 | 1% |
| advice_no_tm | 18 | 127 → 149 | -17% |
| combined_1 | 27 | 177 → 222 | -25% |
| boss_spread_far | 27 | 177 → 253 | -43% |
| boss_one_fewer | 27 | 177 → 291 | -64% |
| boss_no_items | 27 | 177 → 416 | -135% |
| boss_plain | 27 | 177 → 574 | -224% |

### Wallace

| switch | cells | distance (calculated) | closed (calculated) |
|---|---|---|---|
| boss_spread_near | 27 | 182 → 67 | 63% |
| combined_2 | 27 | 182 → 67 | 63% |
| boss_no_relief | 27 | 182 → 87 | 52% |
| advice_no_tm | 18 | 157 → 81 | 49% |
| boss_own_first_two | 27 | 182 → 139 | 24% |
| advice_one | 18 | 157 → 125 | 20% |
| combined_1 | 27 | 182 → 173 | 5% |
| tm_move_more | 27 | 182 → 182 | 0% |
| boss_sharp | 27 | 182 → 182 | 0% |
| catch_earlier | 27 | 182 → 182 | -0% |
| boss_soft_pair | 27 | 182 → 297 | -63% |
| boss_spread_far | 27 | 182 → 351 | -93% |
| boss_one_fewer | 27 | 182 → 357 | -96% |
| boss_no_items | 27 | 182 → 412 | -126% |
| boss_plain | 27 | 182 → 607 | -234% |
