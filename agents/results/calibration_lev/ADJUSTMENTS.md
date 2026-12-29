# Each boss: what is outside the bands, and what was measured against it

Made by `agents/sim/calibration/levers.py`. The game as it is: configuration `12abda0099dc`, measured, first-try wins in percent with the 95% interval. A pooled cell is outside its band when the whole interval is. Switches are listed by the share of the boss's distance to the bands each closed (**calculated** from the measured rates of the cells counted; under 0: it ended farther out), best first; that is an order, not advice.

Under a switch a cell reads "without → with, change", in points; bold where the change can be told. "Without" is of the same fights the switch is read against, so it may differ a little from the rate beside the cell. Blank: not fought.

## Rival Route 103

Measured pooled cells: 2. Outside the band: 2. Too few fights to say: 0. Boss × type cells outside: 2.

| cell | rate | band | points |
|---|---|---|---|
| strong · none · at ace level | 63 (51–74) | 75–85 | -12 |
| neutral · none · at ace level | 91 (83–96) | 60–75 | +16 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: boss_one_fewer, boss_soft_pair, boss_spread_far, boss_spread_near, catch_earlier.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| tm_move_more | 2 | 1 | 28 → 20 | 28% | 1 | 0 | 0 |
| boss_plain | 2 | 1 | 28 → 22 | 19% | 1 | 0 | 0 |
| boss_no_items | 2 | 0 | 28 → 28 | 0% | 0 | 0 | 0 |
| boss_own_first_two | 2 | 0 | 28 → 28 | 0% | 0 | 0 | 0 |
| boss_sharp | 2 | 0 | 28 → 28 | 0% | 0 | 0 | 0 |
| catch_later | 2 | 0 | 28 → 28 | 0% | 0 | 0 | 0 |
| tms_later | 2 | 0 | 28 → 28 | 0% | 0 | 0 | 0 |
| boss_no_relief | 2 | 2 | 28 → 42 | -49% | 1 | 0 | 0 |

| cell | tm_move_more | boss_plain | boss_no_items | boss_own_first_two |
|---|---|---|---|---|
| strong · none · at ace level | **63 → 77, +13** | **63 → 80, +17** | 63 → 63, 0 | 63 → 63, 0 |
| neutral · none · at ace level | 91 → 95, +4 | 91 → 98, +6 | 91 → 91, 0 | 91 → 91, 0 |

| cell | boss_sharp | catch_later | tms_later | boss_no_relief |
|---|---|---|---|---|
| strong · none · at ace level | 63 → 63, 0 | 63 → 63, 0 | 63 → 63, 0 | **63 → 33, -30** |
| neutral · none · at ace level | 91 → 91, 0 | 91 → 91, 0 | 91 → 91, 0 | **91 → 68, -24** |

## Roxanne

Measured pooled cells: 27. Outside the band: 8. Too few fights to say: 18. Boss × type cells outside: 29.

| cell | rate | band | points |
|---|---|---|---|
| strong · full · 3-4 below | 70 (59–79) | 80–90 | -10 |
| strong · partial · 3-4 below | 44 (33–55) | 65–80 | -21 |
| neutral · full · 1-2 below | 66 (58–73) | 80–90 | -14 |
| neutral · full · 3-4 below | 43 (36–51) | 65–80 | -22 |
| neutral · partial · 1-2 below | 60 (52–67) | 68–80 | -8 |
| neutral · partial · 3-4 below | 21 (16–28) | 50–65 | -29 |
| neutral · none · 3-4 below | 12 (8–18) | 20–35 | -8 |
| weak · full · at ace level | 92 (86–96) | 75–85 | +8 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: catch_earlier.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| boss_own_first_two | 27 | 9 | 139 → 100 | 28% | 6 | 0 | 2 |
| catch_later | 27 | 2 | 139 → 124 | 11% | 1 | 0 | 0 |
| boss_no_relief | 27 | 0 | 139 → 134 | 4% | 0 | 0 | 0 |
| boss_no_items | 27 | 0 | 139 → 139 | 0% | 0 | 0 | 0 |
| tms_later | 27 | 0 | 139 → 141 | -1% | 0 | 0 | 0 |
| boss_sharp | 27 | 3 | 139 → 141 | -1% | 1 | 0 | 1 |
| tm_move_more | 27 | 15 | 139 → 160 | -15% | 4 | 0 | 8 |
| boss_spread_far | 27 | 23 | 139 → 165 | -18% | 4 | 2 | 8 |
| advice_one | 18 | 9 | 118 → 154 | -31% | 3 | 1 | 1 |
| boss_one_fewer | 27 | 21 | 139 → 205 | -47% | 2 | 2 | 10 |
| boss_plain | 27 | 23 | 139 → 215 | -54% | 3 | 3 | 11 |
| boss_soft_pair | 27 | 23 | 139 → 247 | -77% | 3 | 4 | 11 |
| advice_no_tm | 18 | 16 | 118 → 263 | -123% | 1 | 3 | 6 |
| boss_spread_near | 27 | 26 | 139 → 457 | -228% | 1 | 6 | 10 |

| cell | boss_own_first_two | catch_later | boss_no_relief | boss_no_items |
|---|---|---|---|---|
| strong · full · 3-4 below | **70 → 81, +11** | 70 → 78, +8 | 70 → 70, 0 | 70 → 70, 0 |
| strong · partial · 3-4 below | **44 → 62, +19** | 44 → 48, +4 | 44 → 44, 0 | 44 → 44, 0 |
| neutral · full · 1-2 below | **66 → 86, +20** | 66 → 68, +2 | 66 → 67, +1 | 66 → 66, 0 |
| neutral · full · 3-4 below | 43 → 48, +4 | 43 → 44, +1 | 43 → 44, +1 | 43 → 43, 0 |
| neutral · partial · 1-2 below | 60 → 60, 0 | 60 → 62, +2 | 60 → 58, -2 | 60 → 60, 0 |
| neutral · partial · 3-4 below | 21 → 24, +2 | 21 → 24, +3 | 21 → 22, +1 | 21 → 21, 0 |
| neutral · none · 3-4 below | **12 → 24, +12** | 12 → 11, -1 | 12 → 12, +1 | 12 → 12, 0 |
| weak · full · at ace level | 92 → 92, 0 | 92 → 92, 0 | 92 → 92, 0 | 92 → 92, 0 |

| cell | tms_later | boss_sharp | tm_move_more | boss_spread_far |
|---|---|---|---|---|
| strong · full · 3-4 below | 70 → 70, 0 | 70 → 71, +1 | 70 → 72, +2 | **70 → 90, +20** |
| strong · partial · 3-4 below | 44 → 42, -1 | 44 → 39, -5 | 44 → 52, +9 | **44 → 66, +22** |
| neutral · full · 1-2 below | 66 → 66, 0 | 66 → 68, +2 | **66 → 86, +20** | **66 → 87, +21** |
| neutral · full · 3-4 below | 43 → 44, +1 | 43 → 43, 0 | 43 → 42, -1 | **43 → 61, +18** |
| neutral · partial · 1-2 below | 60 → 60, 0 | 60 → 59, -1 | **60 → 74, +14** | **60 → 82, +22** |
| neutral · partial · 3-4 below | 21 → 22, +1 | 21 → 23, +2 | **21 → 33, +12** | **21 → 42, +21** |
| neutral · none · 3-4 below | 12 → 12, +1 | 12 → 12, 0 | **12 → 21, +9** | **12 → 32, +20** |
| weak · full · at ace level | 92 → 92, 0 | 92 → 92, 0 | 92 → 92, -1 | **92 → 98, +5** |

| cell | advice_one | boss_one_fewer | boss_plain | boss_soft_pair |
|---|---|---|---|---|
| strong · full · 3-4 below | **70 → 50, -20** | 70 → 75, +5 | **70 → 86, +16** | **70 → 96, +26** |
| strong · partial · 3-4 below | 44 → 49, +5 | **44 → 60, +16** | **44 → 69, +25** | **44 → 84, +40** |
| neutral · full · 1-2 below | 66 → 67, +1 | **66 → 89, +24** | **66 → 89, +24** | **66 → 93, +28** |
| neutral · full · 3-4 below | **43 → 28, -15** | **43 → 62, +19** | **43 → 62, +19** | **43 → 65, +22** |
| neutral · partial · 1-2 below | **60 → 54, -6** | **60 → 78, +18** | **60 → 84, +24** | **60 → 80, +20** |
| neutral · partial · 3-4 below | 21 → 18, -4 | **21 → 49, +28** | **21 → 46, +25** | **21 → 46, +25** |
| neutral · none · 3-4 below |  | **12 → 40, +28** | **12 → 41, +29** | **12 → 31, +19** |
| weak · full · at ace level | **92 → 85, -8** | **92 → 99, +7** | 92 → 96, +3 | 92 → 97, +4 |

| cell | advice_no_tm | boss_spread_near |
|---|---|---|
| strong · full · 3-4 below | **70 → 39, -31** | **70 → 40, -30** |
| strong · partial · 3-4 below | **44 → 32, -11** | **44 → 28, -16** |
| neutral · full · 1-2 below | **66 → 56, -9** | **66 → 44, -21** |
| neutral · full · 3-4 below | **43 → 22, -21** | **43 → 26, -18** |
| neutral · partial · 1-2 below | **60 → 48, -12** | **60 → 29, -31** |
| neutral · partial · 3-4 below | 21 → 19, -2 | **21 → 14, -7** |
| neutral · none · 3-4 below |  | **12 → 4, -8** |
| weak · full · at ace level | **92 → 74, -18** | **92 → 78, -14** |

## Rival Rustboro

Measured pooled cells: 27. Outside the band: 9. Too few fights to say: 18. Boss × type cells outside: 30.

| cell | rate | band | points |
|---|---|---|---|
| strong · full · at ace level | 88 (83–92) | 95–100 | -7 |
| strong · full · 1-2 below | 84 (78–89) | 90–97 | -6 |
| strong · full · 3-4 below | 61 (53–67) | 80–90 | -19 |
| strong · none · at ace level | 95 (91–97) | 75–85 | +10 |
| strong · none · 1-2 below | 86 (80–90) | 60–75 | +11 |
| strong · none · 3-4 below | 66 (58–72) | 35–50 | +16 |
| weak · none · at ace level | 70 (60–78) | 40–55 | +15 |
| weak · none · 1-2 below | 57 (47–66) | 25–40 | +17 |
| weak · none · 3-4 below | 25 (18–34) | 0–10 | +15 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: boss_soft_pair.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| boss_no_relief | 27 | 0 | 155 → 145 | 6% | 0 | 0 | 0 |
| catch_earlier | 27 | 7 | 155 → 155 | 0% | 1 | 0 | 2 |
| boss_no_items | 27 | 0 | 155 → 155 | 0% | 0 | 0 | 0 |
| boss_own_first_two | 27 | 0 | 155 → 155 | 0% | 0 | 0 | 0 |
| boss_plain | 27 | 0 | 155 → 155 | 0% | 0 | 0 | 0 |
| tms_later | 27 | 0 | 155 → 159 | -2% | 0 | 0 | 0 |
| boss_spread_near | 27 | 18 | 155 → 171 | -10% | 3 | 1 | 5 |
| catch_later | 27 | 5 | 155 → 191 | -23% | 2 | 0 | 1 |
| advice_one | 18 | 4 | 53 → 76 | -43% | 0 | 0 | 2 |
| boss_spread_far | 27 | 14 | 155 → 241 | -55% | 3 | 0 | 4 |
| tm_move_more | 27 | 14 | 155 → 271 | -75% | 3 | 0 | 2 |
| boss_sharp | 27 | 27 | 155 → 288 | -85% | 8 | 2 | 10 |
| advice_no_tm | 18 | 8 | 53 → 116 | -116% | 0 | 0 | 5 |
| boss_one_fewer | 27 | 24 | 155 → 355 | -129% | 3 | 3 | 9 |

| cell | boss_no_relief | catch_earlier | boss_no_items | boss_own_first_two |
|---|---|---|---|---|
| strong · full · at ace level | 88 → 90, +2 | 88 → 91, +2 | 88 → 88, 0 | 88 → 88, 0 |
| strong · full · 1-2 below | 84 → 87, +3 | 84 → 82, -2 | 84 → 84, 0 | 84 → 84, 0 |
| strong · full · 3-4 below | 61 → 61, +1 | 61 → 58, -2 | 61 → 61, 0 | 61 → 61, 0 |
| strong · none · at ace level | 95 → 94, -1 | **95 → 86, -9** | 95 → 95, 0 | 95 → 95, 0 |
| strong · none · 1-2 below | 86 → 83, -2 | **86 → 73, -12** | 86 → 86, 0 | 86 → 86, 0 |
| strong · none · 3-4 below | 66 → 68, +2 | **66 → 53, -12** | 66 → 66, 0 | 66 → 66, 0 |
| weak · none · at ace level | 70 → 67, -3 | 70 → 74, +4 | 70 → 70, 0 | 70 → 70, 0 |
| weak · none · 1-2 below | 57 → 54, -3 | 57 → 55, -2 | 57 → 57, 0 | 57 → 57, 0 |
| weak · none · 3-4 below | 25 → 23, -2 | 25 → 26, +1 | 25 → 25, 0 | 25 → 25, 0 |

| cell | boss_plain | tms_later | boss_spread_near | catch_later |
|---|---|---|---|---|
| strong · full · at ace level | 88 → 88, 0 | 88 → 89, +1 | 88 → 89, +1 | 88 → 91, +2 |
| strong · full · 1-2 below | 84 → 84, 0 | 84 → 84, +1 | **84 → 72, -12** | 84 → 82, -2 |
| strong · full · 3-4 below | 61 → 61, 0 | 61 → 61, +1 | **61 → 50, -11** | **61 → 67, +6** |
| strong · none · at ace level | 95 → 95, 0 | 95 → 95, 0 | **95 → 87, -8** | 95 → 93, -2 |
| strong · none · 1-2 below | 86 → 86, 0 | 86 → 85, -1 | **86 → 74, -12** | 86 → 82, -3 |
| strong · none · 3-4 below | 66 → 66, 0 | 66 → 65, -1 | **66 → 53, -13** | 66 → 68, +3 |
| weak · none · at ace level | 70 → 70, 0 | 70 → 71, +1 | **70 → 58, -12** | 70 → 73, +3 |
| weak · none · 1-2 below | 57 → 57, 0 | 57 → 56, -1 | **57 → 44, -13** | 57 → 61, +4 |
| weak · none · 3-4 below | 25 → 25, 0 | 25 → 26, +1 | 25 → 20, -5 | **25 → 38, +13** |

| cell | advice_one | boss_spread_far | tm_move_more | boss_sharp |
|---|---|---|---|---|
| strong · full · at ace level | 88 → 91, +2 | **88 → 95, +7** | 88 → 92, +4 | **88 → 78, -11** |
| strong · full · 1-2 below | 84 → 86, +2 | **84 → 89, +6** | 84 → 84, 0 | **84 → 63, -21** |
| strong · full · 3-4 below | **61 → 67, +6** | **61 → 75, +14** | **61 → 71, +11** | **61 → 29, -32** |
| strong · none · at ace level |  | 95 → 94, -1 | 95 → 95, 0 | **95 → 77, -18** |
| strong · none · 1-2 below |  | 86 → 90, +4 | **86 → 91, +6** | **86 → 67, -19** |
| strong · none · 3-4 below |  | **66 → 74, +8** | **66 → 74, +9** | **66 → 43, -22** |
| weak · none · at ace level |  | 70 → 74, +4 | **70 → 85, +15** | **70 → 47, -23** |
| weak · none · 1-2 below |  | 57 → 64, +7 | 57 → 66, +9 | **57 → 34, -23** |
| weak · none · 3-4 below |  | **25 → 37, +12** | **25 → 40, +15** | **25 → 14, -11** |

| cell | advice_no_tm | boss_one_fewer |
|---|---|---|
| strong · full · at ace level | **88 → 92, +4** | **88 → 97, +9** |
| strong · full · 1-2 below | **84 → 75, -9** | **84 → 94, +10** |
| strong · full · 3-4 below | 61 → 56, -5 | **61 → 81, +20** |
| strong · none · at ace level |  | 95 → 97, +2 |
| strong · none · 1-2 below |  | **86 → 94, +9** |
| strong · none · 3-4 below |  | **66 → 91, +26** |
| weak · none · at ace level |  | **70 → 80, +10** |
| weak · none · 1-2 below |  | **57 → 71, +14** |
| weak · none · 3-4 below |  | **25 → 49, +24** |

## Brawly

Measured pooled cells: 27. Outside the band: 19. Too few fights to say: 7. Boss × type cells outside: 77.

| cell | rate | band | points |
|---|---|---|---|
| strong · full · 1-2 below | 76 (67–83) | 90–97 | -14 |
| strong · full · 3-4 below | 39 (30–49) | 80–90 | -41 |
| strong · partial · at ace level | 81 (72–87) | 88–95 | -7 |
| strong · partial · 1-2 below | 63 (53–72) | 80–90 | -17 |
| strong · partial · 3-4 below | 33 (25–43) | 65–80 | -32 |
| strong · none · 3-4 below | 22 (15–31) | 35–50 | -13 |
| neutral · full · 1-2 below | 64 (57–71) | 80–90 | -16 |
| neutral · full · 3-4 below | 21 (15–28) | 65–80 | -44 |
| neutral · partial · at ace level | 68 (60–74) | 78–88 | -10 |
| neutral · partial · 1-2 below | 35 (28–43) | 68–80 | -33 |
| neutral · partial · 3-4 below | 7 (4–12) | 50–65 | -43 |
| neutral · none · at ace level | 52 (44–59) | 60–75 | -8 |
| neutral · none · 1-2 below | 21 (15–28) | 45–60 | -24 |
| neutral · none · 3-4 below | 2 (1–6) | 20–35 | -18 |
| weak · full · 3-4 below | 12 (7–20) | 40–60 | -28 |
| weak · partial · at ace level | 43 (34–53) | 60–75 | -17 |
| weak · partial · 1-2 below | 19 (13–28) | 45–60 | -26 |
| weak · partial · 3-4 below | 4 (2–10) | 25–40 | -21 |
| weak · none · 1-2 below | 13 (8–21) | 25–40 | -12 |

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| boss_plain | 27 | 27 | 443 → 102 | 77% | 13 | 5 | 3 |
| boss_soft_pair | 27 | 27 | 443 → 129 | 71% | 8 | 10 | 4 |
| boss_spread_far | 27 | 27 | 443 → 166 | 63% | 9 | 3 | 3 |
| boss_one_fewer | 27 | 19 | 443 → 234 | 47% | 5 | 0 | 1 |
| boss_own_first_two | 27 | 18 | 443 → 275 | 38% | 5 | 0 | 2 |
| tm_move_more | 27 | 15 | 443 → 290 | 35% | 4 | 0 | 1 |
| catch_later | 27 | 4 | 443 → 395 | 11% | 0 | 0 | 0 |
| boss_no_items | 27 | 1 | 443 → 403 | 9% | 0 | 0 | 0 |
| boss_no_relief | 27 | 3 | 443 → 421 | 5% | 0 | 0 | 1 |
| tms_later | 27 | 0 | 443 → 440 | 1% | 0 | 0 | 0 |
| catch_earlier | 27 | 2 | 443 → 454 | -2% | 0 | 0 | 1 |
| boss_sharp | 27 | 1 | 443 → 456 | -3% | 0 | 0 | 0 |
| advice_one | 18 | 6 | 361 → 464 | -28% | 0 | 0 | 1 |
| advice_no_tm | 18 | 13 | 361 → 538 | -49% | 0 | 0 | 1 |
| boss_spread_near | 27 | 24 | 443 → 887 | -100% | 0 | 0 | 3 |

| cell | boss_plain | boss_soft_pair | boss_spread_far | boss_one_fewer |
|---|---|---|---|---|
| strong · full · 1-2 below | **76 → 96, +20** | **76 → 97, +21** | **76 → 90, +14** | **76 → 90, +14** |
| strong · full · 3-4 below | **39 → 72, +33** | **39 → 79, +40** | **39 → 63, +24** | **39 → 60, +21** |
| strong · partial · at ace level | **81 → 93, +12** | **81 → 97, +16** | **81 → 97, +16** | **81 → 93, +12** |
| strong · partial · 1-2 below | **63 → 81, +18** | **63 → 94, +31** | **63 → 85, +22** | **63 → 76, +13** |
| strong · partial · 3-4 below | **33 → 67, +34** | **33 → 77, +44** | **33 → 57, +24** | 33 → 41, +8 |
| strong · none · 3-4 below | **22 → 59, +37** | **22 → 66, +44** | **22 → 45, +23** | **22 → 33, +11** |
| neutral · full · 1-2 below | **64 → 84, +19** | **64 → 91, +26** | **64 → 86, +21** | **64 → 78, +13** |
| neutral · full · 3-4 below | **21 → 51, +31** | **21 → 56, +35** | **21 → 44, +24** | **21 → 41, +20** |
| neutral · partial · at ace level | **68 → 89, +21** | **68 → 87, +19** | **68 → 86, +19** | **68 → 76, +8** |
| neutral · partial · 1-2 below | **35 → 70, +35** | **35 → 66, +31** | **35 → 60, +25** | **35 → 47, +12** |
| neutral · partial · 3-4 below | **7 → 29, +22** | **7 → 30, +23** | **7 → 17, +10** | **7 → 16, +9** |
| neutral · none · at ace level | **52 → 83, +31** | **52 → 78, +26** | **52 → 81, +29** | **52 → 69, +17** |
| neutral · none · 1-2 below | **21 → 56, +36** | **21 → 51, +31** | **21 → 39, +19** | **21 → 28, +8** |
| neutral · none · 3-4 below | **2 → 21, +19** | **2 → 19, +17** | **2 → 10, +8** | **2 → 11, +8** |
| weak · full · 3-4 below | **12 → 44, +32** | **12 → 50, +38** | **12 → 25, +13** | **12 → 20, +8** |
| weak · partial · at ace level | **43 → 78, +35** | **43 → 82, +39** | **43 → 69, +26** | **43 → 62, +19** |
| weak · partial · 1-2 below | **19 → 44, +25** | **19 → 63, +44** | **19 → 41, +22** | **19 → 27, +8** |
| weak · partial · 3-4 below | **4 → 19, +15** | **4 → 33, +29** | **4 → 11, +7** | 4 → 4, 0 |
| weak · none · 1-2 below | **13 → 28, +15** | **13 → 37, +24** | **13 → 21, +8** | **13 → 22, +9** |

| cell | boss_own_first_two | tm_move_more | catch_later | boss_no_items |
|---|---|---|---|---|
| strong · full · 1-2 below | **76 → 87, +11** | 76 → 78, +2 | 76 → 76, 0 | 76 → 77, +1 |
| strong · full · 3-4 below | **39 → 62, +23** | **39 → 52, +13** | 39 → 41, +2 | 39 → 41, +2 |
| strong · partial · at ace level | **81 → 90, +9** | **81 → 91, +10** | **81 → 86, +5** | 81 → 84, +3 |
| strong · partial · 1-2 below | **63 → 78, +15** | 63 → 70, +7 | **63 → 71, +8** | 63 → 64, +1 |
| strong · partial · 3-4 below | **33 → 52, +19** | 33 → 40, +7 | 33 → 36, +3 | 33 → 35, +2 |
| strong · none · 3-4 below | **22 → 48, +26** | **22 → 33, +11** | **22 → 31, +9** | 22 → 25, +3 |
| neutral · full · 1-2 below | 64 → 62, -2 | **64 → 74, +10** | 64 → 68, +3 | 64 → 68, +4 |
| neutral · full · 3-4 below | 21 → 22, +1 | **21 → 29, +8** | 21 → 23, +2 | 21 → 24, +4 |
| neutral · partial · at ace level | 68 → 68, 0 | **68 → 75, +8** | 68 → 74, +6 | 68 → 71, +4 |
| neutral · partial · 1-2 below | **35 → 42, +7** | **35 → 49, +14** | 35 → 38, +2 | 35 → 39, +4 |
| neutral · partial · 3-4 below | 7 → 9, +2 | **7 → 14, +8** | 7 → 9, +2 | 7 → 7, 0 |
| neutral · none · at ace level | 52 → 52, 0 | **52 → 66, +14** | 52 → 59, +7 | 52 → 57, +5 |
| neutral · none · 1-2 below | **21 → 29, +9** | **21 → 31, +10** | 21 → 25, +4 | 21 → 21, 0 |
| neutral · none · 3-4 below | 2 → 5, +2 | **2 → 8, +6** | 2 → 6, +3 | 2 → 2, 0 |
| weak · full · 3-4 below | **12 → 26, +14** | 12 → 10, -2 | **12 → 6, -6** | 12 → 10, -2 |
| weak · partial · at ace level | **43 → 62, +19** | **43 → 61, +18** | 43 → 44, +1 | **43 → 49, +6** |
| weak · partial · 1-2 below | **19 → 33, +14** | **19 → 32, +13** | 19 → 21, +2 | 19 → 22, +3 |
| weak · partial · 3-4 below | **4 → 8, +4** | 4 → 5, +1 | 4 → 2, -2 | 4 → 4, 0 |
| weak · none · 1-2 below | **13 → 20, +7** | 13 → 18, +5 | 13 → 12, -1 | 13 → 14, +1 |

| cell | boss_no_relief | tms_later | catch_earlier | boss_sharp |
|---|---|---|---|---|
| strong · full · 1-2 below | 76 → 76, 0 | 76 → 76, 0 | 76 → 76, 0 | 76 → 74, -2 |
| strong · full · 3-4 below | 39 → 39, 0 | 39 → 39, 0 | 39 → 38, -1 | 39 → 35, -4 |
| strong · partial · at ace level | 81 → 81, 0 | 81 → 79, -2 | 81 → 81, 0 | 81 → 84, +3 |
| strong · partial · 1-2 below | 63 → 63, 0 | 63 → 63, 0 | 63 → 62, -1 | 63 → 65, +2 |
| strong · partial · 3-4 below | 33 → 33, 0 | 33 → 34, +1 | 33 → 37, +4 | 33 → 32, -1 |
| strong · none · 3-4 below | 22 → 22, 0 | 22 → 22, 0 | 22 → 22, 0 | 22 → 21, -1 |
| neutral · full · 1-2 below | 64 → 64, 0 | 64 → 65, +1 | 64 → 67, +2 | 64 → 68, +4 |
| neutral · full · 3-4 below | 21 → 20, -1 | 21 → 21, 0 | 21 → 20, -1 | 21 → 22, +2 |
| neutral · partial · at ace level | **68 → 72, +5** | 68 → 68, +1 | 68 → 69, +1 | 68 → 67, -1 |
| neutral · partial · 1-2 below | 35 → 33, -2 | 35 → 35, 0 | 35 → 38, +3 | 35 → 37, +2 |
| neutral · partial · 3-4 below | 7 → 8, +1 | 7 → 8, +1 | 7 → 9, +2 | 7 → 6, -1 |
| neutral · none · at ace level | 52 → 52, 0 | 52 → 52, +1 | 52 → 53, +1 | 52 → 51, -1 |
| neutral · none · 1-2 below | 21 → 21, +1 | 21 → 21, 0 | **21 → 28, +8** | 21 → 24, +4 |
| neutral · none · 3-4 below | 2 → 4, +1 | 2 → 2, 0 | 2 → 1, -1 | 2 → 2, -1 |
| weak · full · 3-4 below | 12 → 15, +3 | 12 → 13, +1 | 12 → 11, -1 | 12 → 9, -3 |
| weak · partial · at ace level | **43 → 50, +7** | 43 → 45, +2 | 43 → 40, -3 | 43 → 46, +3 |
| weak · partial · 1-2 below | 19 → 22, +3 | 19 → 19, 0 | 19 → 15, -4 | 19 → 17, -2 |
| weak · partial · 3-4 below | 4 → 4, 0 | 4 → 3, -1 | 4 → 2, -2 | 4 → 4, 0 |
| weak · none · 1-2 below | 13 → 13, 0 | 13 → 13, 0 | 13 → 7, -6 | 13 → 15, +2 |

| cell | advice_one | advice_no_tm | boss_spread_near |
|---|---|---|---|
| strong · full · 1-2 below | **76 → 64, -12** | **76 → 59, -17** | **76 → 55, -21** |
| strong · full · 3-4 below | 39 → 28, -11 | **39 → 25, -14** | **39 → 25, -14** |
| strong · partial · at ace level | 81 → 86, +5 | 81 → 79, -2 | **81 → 68, -13** |
| strong · partial · 1-2 below | 63 → 59, -4 | 63 → 62, -1 | **63 → 51, -12** |
| strong · partial · 3-4 below | 33 → 26, -7 | 33 → 28, -5 | **33 → 15, -18** |
| strong · none · 3-4 below |  |  | **22 → 6, -16** |
| neutral · full · 1-2 below | 64 → 59, -6 | **64 → 39, -26** | **64 → 37, -28** |
| neutral · full · 3-4 below | **21 → 14, -6** | **21 → 8, -12** | **21 → 3, -18** |
| neutral · partial · at ace level | 68 → 64, -3 | **68 → 57, -11** | **68 → 38, -29** |
| neutral · partial · 1-2 below | 35 → 34, -1 | **35 → 29, -6** | **35 → 13, -22** |
| neutral · partial · 3-4 below | **7 → 3, -4** | **7 → 4, -3** | **7 → 1, -6** |
| neutral · none · at ace level |  |  | **52 → 24, -28** |
| neutral · none · 1-2 below |  |  | **21 → 8, -13** |
| neutral · none · 3-4 below |  |  | 2 → 1, -1 |
| weak · full · 3-4 below | 12 → 7, -5 | **12 → 3, -9** | **12 → 1, -11** |
| weak · partial · at ace level | 43 → 40, -3 | 43 → 43, 0 | **43 → 17, -26** |
| weak · partial · 1-2 below | 19 → 21, +2 | **19 → 15, -4** | **19 → 3, -16** |
| weak · partial · 3-4 below | 4 → 2, -2 | 4 → 3, -1 | 4 → 1, -3 |
| weak · none · 1-2 below |  |  | **13 → 1, -12** |

## Rival Route 110

Measured pooled cells: 27. Outside the band: 22. Too few fights to say: 4. Boss × type cells outside: 86.

| cell | rate | band | points |
|---|---|---|---|
| strong · full · at ace level | 80 (70–87) | 95–100 | -15 |
| strong · full · 1-2 below | 62 (52–72) | 90–97 | -28 |
| strong · full · 3-4 below | 35 (25–46) | 80–90 | -45 |
| strong · partial · at ace level | 80 (70–87) | 88–95 | -8 |
| strong · partial · 1-2 below | 65 (54–75) | 80–90 | -15 |
| strong · partial · 3-4 below | 35 (25–46) | 65–80 | -30 |
| neutral · full · at ace level | 61 (53–67) | 88–95 | -27 |
| neutral · full · 1-2 below | 37 (30–44) | 80–90 | -43 |
| neutral · full · 3-4 below | 14 (10–20) | 65–80 | -51 |
| neutral · partial · at ace level | 62 (55–69) | 78–88 | -16 |
| neutral · partial · 1-2 below | 38 (31–45) | 68–80 | -30 |
| neutral · partial · 3-4 below | 13 (9–18) | 50–65 | -37 |
| neutral · none · 1-2 below | 35 (28–42) | 45–60 | -10 |
| neutral · none · 3-4 below | 12 (8–17) | 20–35 | -8 |
| weak · full · at ace level | 45 (36–55) | 75–85 | -30 |
| weak · full · 1-2 below | 17 (11–26) | 60–75 | -43 |
| weak · full · 3-4 below | 3 (1–8) | 40–60 | -37 |
| weak · partial · at ace level | 30 (22–40) | 60–75 | -30 |
| weak · partial · 1-2 below | 14 (9–22) | 45–60 | -31 |
| weak · partial · 3-4 below | 1 (0–5) | 25–40 | -24 |
| weak · none · at ace level | 23 (16–32) | 40–55 | -17 |
| weak · none · 1-2 below | 15 (9–23) | 25–40 | -10 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: boss_soft_pair.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| boss_plain | 27 | 27 | 591 → 148 | 75% | 9 | 7 | 2 |
| boss_one_fewer | 27 | 23 | 591 → 296 | 50% | 7 | 0 | 0 |
| boss_spread_far | 27 | 24 | 591 → 357 | 40% | 5 | 0 | 0 |
| tm_move_more | 27 | 14 | 591 → 433 | 27% | 4 | 0 | 0 |
| boss_no_items | 27 | 12 | 591 → 477 | 19% | 1 | 0 | 0 |
| catch_later | 27 | 3 | 591 → 564 | 5% | 0 | 0 | 0 |
| boss_own_first_two | 27 | 0 | 591 → 591 | 0% | 0 | 0 | 0 |
| advice_one | 18 | 3 | 540 → 560 | -4% | 0 | 0 | 0 |
| tms_later | 27 | 4 | 591 → 614 | -4% | 0 | 0 | 0 |
| boss_sharp | 27 | 0 | 591 → 623 | -5% | 0 | 0 | 0 |
| advice_no_tm | 18 | 2 | 540 → 599 | -11% | 0 | 0 | 0 |
| catch_earlier | 27 | 7 | 591 → 705 | -19% | 0 | 0 | 1 |
| boss_no_relief | 27 | 9 | 591 → 726 | -23% | 0 | 0 | 0 |
| boss_spread_near | 27 | 22 | 591 → 910 | -54% | 0 | 0 | 1 |

| cell | boss_plain | boss_one_fewer | boss_spread_far | tm_move_more |
|---|---|---|---|---|
| strong · full · at ace level | **80 → 98, +18** | **80 → 89, +9** | **80 → 90, +10** | 80 → 88, +8 |
| strong · full · 1-2 below | **62 → 85, +22** | **62 → 78, +15** | **62 → 72, +10** | 62 → 69, +6 |
| strong · full · 3-4 below | **35 → 74, +39** | **35 → 59, +24** | **35 → 51, +16** | **35 → 51, +16** |
| strong · partial · at ace level | **80 → 94, +14** | 80 → 81, +1 | **80 → 85, +5** | 80 → 84, +4 |
| strong · partial · 1-2 below | **65 → 82, +18** | 65 → 70, +5 | 65 → 71, +6 | 65 → 68, +2 |
| strong · partial · 3-4 below | **35 → 65, +30** | **35 → 55, +20** | **35 → 48, +12** | 35 → 42, +8 |
| neutral · full · at ace level | **61 → 88, +27** | **61 → 74, +14** | **61 → 73, +12** | 61 → 67, +6 |
| neutral · full · 1-2 below | **37 → 76, +38** | **37 → 54, +17** | **37 → 50, +13** | 37 → 42, +4 |
| neutral · full · 3-4 below | **14 → 47, +33** | **14 → 28, +14** | **14 → 25, +11** | 14 → 17, +3 |
| neutral · partial · at ace level | **62 → 87, +24** | **62 → 74, +12** | **62 → 68, +6** | 62 → 64, +2 |
| neutral · partial · 1-2 below | **38 → 72, +34** | **38 → 52, +14** | **38 → 49, +11** | **38 → 45, +7** |
| neutral · partial · 3-4 below | **13 → 42, +29** | **13 → 26, +13** | **13 → 24, +11** | **13 → 18, +5** |
| neutral · none · 1-2 below | **35 → 74, +39** | **35 → 47, +12** | **35 → 48, +13** | **35 → 41, +6** |
| neutral · none · 3-4 below | **12 → 41, +29** | **12 → 23, +11** | **12 → 19, +7** | **12 → 16, +4** |
| weak · full · at ace level | **45 → 77, +32** | **45 → 62, +17** | **45 → 58, +13** | 45 → 51, +6 |
| weak · full · 1-2 below | **17 → 58, +41** | **17 → 38, +21** | **17 → 28, +11** | **17 → 26, +9** |
| weak · full · 3-4 below | **3 → 26, +23** | **3 → 11, +8** | **3 → 12, +9** | 3 → 8, +5 |
| weak · partial · at ace level | **30 → 68, +38** | **30 → 51, +21** | **30 → 45, +15** | **30 → 40, +10** |
| weak · partial · 1-2 below | **14 → 49, +35** | **14 → 31, +17** | **14 → 23, +9** | **14 → 22, +8** |
| weak · partial · 3-4 below | **1 → 20, +19** | 1 → 5, +4 | **1 → 5, +4** | **1 → 6, +5** |
| weak · none · at ace level | **23 → 69, +46** | **23 → 47, +24** | **23 → 40, +17** | **23 → 42, +19** |
| weak · none · 1-2 below | **15 → 49, +34** | **15 → 29, +14** | **15 → 24, +9** | **15 → 28, +13** |

| cell | boss_no_items | catch_later | boss_own_first_two | advice_one |
|---|---|---|---|---|
| strong · full · at ace level | 80 → 82, +2 | 80 → 84, +4 | 80 → 80, 0 | 80 → 81, +1 |
| strong · full · 1-2 below | 62 → 65, +2 | 62 → 61, -1 | 62 → 62, 0 | 62 → 68, +5 |
| strong · full · 3-4 below | **35 → 50, +15** | 35 → 38, +2 | 35 → 35, 0 | **35 → 45, +10** |
| strong · partial · at ace level | 80 → 79, -1 | 80 → 81, +1 | 80 → 80, 0 | 80 → 84, +4 |
| strong · partial · 1-2 below | 65 → 66, +1 | 65 → 58, -8 | 65 → 65, 0 | 65 → 64, -1 |
| strong · partial · 3-4 below | 35 → 39, +4 | 35 → 34, -1 | 35 → 35, 0 | 35 → 34, -1 |
| neutral · full · at ace level | **61 → 68, +8** | 61 → 61, +1 | 61 → 61, 0 | 61 → 62, +2 |
| neutral · full · 1-2 below | **37 → 45, +8** | 37 → 39, +2 | 37 → 37, 0 | 37 → 37, -1 |
| neutral · full · 3-4 below | **14 → 23, +9** | 14 → 17, +3 | 14 → 14, 0 | 14 → 13, -1 |
| neutral · partial · at ace level | **62 → 71, +9** | 62 → 60, -2 | 62 → 62, 0 | 62 → 61, -1 |
| neutral · partial · 1-2 below | **38 → 48, +10** | 38 → 38, 0 | 38 → 38, 0 | 38 → 36, -2 |
| neutral · partial · 3-4 below | **13 → 19, +6** | 13 → 14, +2 | 13 → 13, 0 | 13 → 11, -2 |
| neutral · none · 1-2 below | **35 → 42, +7** | 35 → 37, +2 | 35 → 35, 0 |  |
| neutral · none · 3-4 below | **12 → 18, +6** | 12 → 14, +2 | 12 → 12, 0 |  |
| weak · full · at ace level | 45 → 49, +4 | 45 → 50, +5 | 45 → 45, 0 | **45 → 27, -18** |
| weak · full · 1-2 below | 17 → 22, +5 | 17 → 20, +3 | 17 → 17, 0 | 17 → 10, -7 |
| weak · full · 3-4 below | 3 → 5, +2 | 3 → 2, -1 | 3 → 3, 0 | 3 → 1, -2 |
| weak · partial · at ace level | 30 → 33, +3 | 30 → 29, -1 | 30 → 30, 0 | **30 → 25, -5** |
| weak · partial · 1-2 below | 14 → 14, 0 | 14 → 15, +1 | 14 → 14, 0 | 14 → 14, 0 |
| weak · partial · 3-4 below | 1 → 3, +2 | **1 → 5, +4** | 1 → 1, 0 | 1 → 0, -1 |
| weak · none · at ace level | **23 → 34, +11** | **23 → 31, +8** | 23 → 23, 0 |  |
| weak · none · 1-2 below | 15 → 13, -2 | 15 → 15, 0 | 15 → 15, 0 |  |

| cell | tms_later | boss_sharp | advice_no_tm | catch_earlier |
|---|---|---|---|---|
| strong · full · at ace level | 80 → 80, 0 | 80 → 79, -1 | 80 → 75, -5 | 80 → 72, -8 |
| strong · full · 1-2 below | 62 → 60, -2 | 62 → 58, -5 | 62 → 59, -4 | 62 → 56, -6 |
| strong · full · 3-4 below | 35 → 36, +1 | 35 → 40, +5 | **35 → 25, -10** | 35 → 31, -4 |
| strong · partial · at ace level | 80 → 76, -4 | 80 → 74, -6 | 80 → 80, 0 | **80 → 70, -10** |
| strong · partial · 1-2 below | **65 → 59, -6** | 65 → 60, -5 | 65 → 62, -2 | **65 → 45, -20** |
| strong · partial · 3-4 below | 35 → 34, -1 | 35 → 35, 0 | 35 → 32, -2 | **35 → 21, -14** |
| neutral · full · at ace level | 61 → 64, +3 | 61 → 60, -1 | 61 → 61, +1 | 61 → 54, -6 |
| neutral · full · 1-2 below | 37 → 39, +2 | 37 → 41, +3 | 37 → 36, -1 | 37 → 38, +1 |
| neutral · full · 3-4 below | 14 → 14, 0 | 14 → 12, -2 | 14 → 11, -3 | 14 → 16, +2 |
| neutral · partial · at ace level | 62 → 62, 0 | 62 → 58, -4 | 62 → 59, -3 | 62 → 57, -6 |
| neutral · partial · 1-2 below | 38 → 40, +2 | 38 → 37, -1 | 38 → 38, 0 | 38 → 34, -3 |
| neutral · partial · 3-4 below | 13 → 14, +2 | 13 → 11, -2 | 13 → 12, -1 | 13 → 13, 0 |
| neutral · none · 1-2 below | 35 → 34, -1 | 35 → 35, 0 |  | 35 → 33, -2 |
| neutral · none · 3-4 below | 12 → 12, 0 | 12 → 8, -3 |  | **12 → 8, -4** |
| weak · full · at ace level | 45 → 42, -3 | 45 → 39, -6 | **45 → 30, -15** | 45 → 44, -1 |
| weak · full · 1-2 below | 17 → 17, 0 | 17 → 16, -1 | 17 → 11, -6 | 17 → 16, -1 |
| weak · full · 3-4 below | 3 → 3, 0 | 3 → 6, +3 | 3 → 1, -2 | 3 → 6, +3 |
| weak · partial · at ace level | **30 → 24, -6** | 30 → 28, -2 | 30 → 26, -4 | 30 → 31, +1 |
| weak · partial · 1-2 below | 14 → 13, -1 | 14 → 12, -2 | 14 → 14, 0 | 14 → 14, 0 |
| weak · partial · 3-4 below | 1 → 2, +1 | 1 → 2, +1 | 1 → 0, -1 | 1 → 3, +2 |
| weak · none · at ace level | 23 → 23, 0 | 23 → 29, +6 |  | 23 → 28, +5 |
| weak · none · 1-2 below | 15 → 16, +1 | 15 → 12, -3 |  | 15 → 12, -3 |

| cell | boss_no_relief | boss_spread_near |
|---|---|---|
| strong · full · at ace level | 80 → 74, -6 | 80 → 75, -5 |
| strong · full · 1-2 below | **62 → 52, -10** | **62 → 50, -12** |
| strong · full · 3-4 below | 35 → 32, -2 | **35 → 21, -14** |
| strong · partial · at ace level | 80 → 72, -8 | **80 → 65, -15** |
| strong · partial · 1-2 below | 65 → 61, -4 | **65 → 50, -15** |
| strong · partial · 3-4 below | 35 → 34, -1 | **35 → 19, -16** |
| neutral · full · at ace level | **61 → 44, -17** | **61 → 43, -17** |
| neutral · full · 1-2 below | **37 → 29, -8** | **37 → 21, -16** |
| neutral · full · 3-4 below | **14 → 7, -7** | **14 → 4, -9** |
| neutral · partial · at ace level | **62 → 46, -16** | **62 → 47, -16** |
| neutral · partial · 1-2 below | **38 → 27, -11** | **38 → 21, -17** |
| neutral · partial · 3-4 below | **13 → 8, -4** | **13 → 3, -9** |
| neutral · none · 1-2 below | **35 → 21, -14** | **35 → 20, -15** |
| neutral · none · 3-4 below | 12 → 8, -3 | **12 → 3, -9** |
| weak · full · at ace level | 45 → 48, +3 | **45 → 23, -22** |
| weak · full · 1-2 below | 17 → 13, -4 | **17 → 6, -11** |
| weak · full · 3-4 below | 3 → 2, -1 | 3 → 1, -2 |
| weak · partial · at ace level | 30 → 33, +3 | **30 → 17, -13** |
| weak · partial · 1-2 below | 14 → 14, 0 | **14 → 5, -9** |
| weak · partial · 3-4 below | 1 → 3, +2 | 1 → 3, +2 |
| weak · none · at ace level | 23 → 27, +4 | 23 → 17, -6 |
| weak · none · 1-2 below | 15 → 11, -4 | **15 → 7, -8** |

## Wally Mauville

Measured pooled cells: 27. Outside the band: 15. Too few fights to say: 12. Boss × type cells outside: 43.

| cell | rate | band | points |
|---|---|---|---|
| strong · full · 1-2 below | 82 (75–87) | 90–97 | -8 |
| strong · full · 3-4 below | 57 (49–64) | 80–90 | -23 |
| strong · partial · 3-4 below | 58 (50–65) | 65–80 | -7 |
| strong · none · at ace level | 97 (93–98) | 75–85 | +12 |
| strong · none · 1-2 below | 91 (85–94) | 60–75 | +16 |
| strong · none · 3-4 below | 63 (56–70) | 35–50 | +13 |
| neutral · full · 3-4 below | 48 (38–58) | 65–80 | -17 |
| neutral · none · at ace level | 85 (77–91) | 60–75 | +10 |
| neutral · none · 1-2 below | 76 (67–83) | 45–60 | +16 |
| weak · full · at ace level | 46 (36–57) | 75–85 | -29 |
| weak · full · 1-2 below | 36 (27–47) | 60–75 | -24 |
| weak · full · 3-4 below | 11 (6–20) | 40–60 | -29 |
| weak · partial · at ace level | 45 (35–56) | 60–75 | -15 |
| weak · partial · 1-2 below | 28 (19–38) | 45–60 | -18 |
| weak · partial · 3-4 below | 9 (4–17) | 25–40 | -16 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: boss_soft_pair.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| catch_later | 27 | 4 | 276 → 246 | 11% | 1 | 0 | 1 |
| boss_one_fewer | 27 | 25 | 276 → 256 | 7% | 6 | 0 | 4 |
| tm_move_more | 27 | 7 | 276 → 257 | 7% | 3 | 0 | 1 |
| advice_one | 18 | 2 | 202 → 190 | 6% | 1 | 0 | 0 |
| boss_no_items | 27 | 4 | 276 → 263 | 4% | 0 | 0 | 1 |
| catch_earlier | 27 | 11 | 276 → 266 | 3% | 4 | 1 | 2 |
| boss_sharp | 27 | 2 | 276 → 270 | 2% | 0 | 0 | 0 |
| boss_spread_far | 27 | 19 | 276 → 270 | 2% | 4 | 1 | 2 |
| boss_no_relief | 27 | 1 | 276 → 270 | 2% | 0 | 0 | 0 |
| tms_later | 27 | 1 | 276 → 275 | 0% | 0 | 0 | 0 |
| boss_own_first_two | 27 | 0 | 276 → 276 | 0% | 0 | 0 | 0 |
| boss_plain | 27 | 27 | 276 → 315 | -14% | 8 | 3 | 5 |
| advice_no_tm | 18 | 2 | 202 → 237 | -18% | 0 | 0 | 0 |
| boss_spread_near | 27 | 22 | 276 → 362 | -31% | 8 | 1 | 3 |

| cell | catch_later | boss_one_fewer | tm_move_more | advice_one |
|---|---|---|---|---|
| strong · full · 1-2 below | 82 → 82, +1 | **82 → 94, +13** | **82 → 87, +6** | **82 → 87, +5** |
| strong · full · 3-4 below | 57 → 58, +2 | **57 → 79, +22** | 57 → 63, +6 | 57 → 62, +5 |
| strong · partial · 3-4 below | 58 → 54, -4 | **58 → 80, +22** | **58 → 67, +9** | 58 → 59, +2 |
| strong · none · at ace level | 97 → 94, -2 | **97 → 99, +2** | 97 → 98, +1 |  |
| strong · none · 1-2 below | **91 → 83, -7** | **91 → 96, +6** | 91 → 91, +1 |  |
| strong · none · 3-4 below | 63 → 58, -6 | **63 → 83, +20** | **63 → 71, +7** |  |
| neutral · full · 3-4 below | 48 → 54, +6 | **48 → 66, +18** | 48 → 54, +6 | 48 → 53, +5 |
| neutral · none · at ace level | 85 → 87, +2 | **85 → 95, +10** | 85 → 90, +5 |  |
| neutral · none · 1-2 below | 76 → 76, 0 | **76 → 85, +9** | 76 → 74, -2 |  |
| weak · full · at ace level | 46 → 52, +6 | **46 → 62, +16** | 46 → 55, +9 | 46 → 41, -5 |
| weak · full · 1-2 below | 36 → 32, -4 | 36 → 39, +2 | 36 → 31, -5 | 36 → 29, -8 |
| weak · full · 3-4 below | 11 → 14, +2 | **11 → 20, +9** | 11 → 15, +4 | 11 → 9, -2 |
| weak · partial · at ace level | 45 → 42, -2 | **45 → 58, +12** | 45 → 48, +2 | 45 → 49, +4 |
| weak · partial · 1-2 below | 28 → 32, +5 | 28 → 32, +5 | 28 → 30, +2 | 28 → 28, 0 |
| weak · partial · 3-4 below | 9 → 10, +1 | **9 → 18, +9** | 9 → 11, +2 | 9 → 8, -1 |

| cell | boss_no_items | catch_earlier | boss_sharp | boss_spread_far |
|---|---|---|---|---|
| strong · full · 1-2 below | **82 → 87, +6** | **82 → 70, -12** | 82 → 82, 0 | **82 → 93, +11** |
| strong · full · 3-4 below | **57 → 66, +9** | 57 → 53, -4 | 57 → 57, +1 | **57 → 79, +22** |
| strong · partial · 3-4 below | 58 → 58, +1 | **58 → 50, -8** | 58 → 57, -1 | **58 → 79, +22** |
| strong · none · at ace level | **97 → 99, +3** | **97 → 83, -14** | **97 → 94, -2** | **97 → 100, +3** |
| strong · none · 1-2 below | 91 → 93, +2 | **91 → 72, -19** | 91 → 87, -3 | **91 → 96, +6** |
| strong · none · 3-4 below | 63 → 66, +3 | **63 → 47, -16** | 63 → 62, -1 | **63 → 82, +18** |
| neutral · full · 3-4 below | 48 → 54, +6 | 48 → 46, -2 | 48 → 48, 0 | **48 → 64, +16** |
| neutral · none · at ace level | 85 → 90, +5 | 85 → 89, +4 | 85 → 84, -1 | **85 → 96, +11** |
| neutral · none · 1-2 below | 76 → 73, -3 | 76 → 77, +1 | 76 → 69, -7 | **76 → 89, +13** |
| weak · full · at ace level | 46 → 49, +2 | 46 → 54, +8 | 46 → 46, 0 | **46 → 59, +12** |
| weak · full · 1-2 below | 36 → 35, -1 | **36 → 31, -5** | 36 → 31, -5 | 36 → 39, +2 |
| weak · full · 3-4 below | 11 → 12, +1 | 11 → 9, -2 | 11 → 10, -1 | 11 → 14, +2 |
| weak · partial · at ace level | 45 → 42, -2 | 45 → 49, +4 | 45 → 41, -4 | 45 → 51, +6 |
| weak · partial · 1-2 below | 28 → 29, +1 | 28 → 32, +5 | 28 → 24, -4 | 28 → 34, +6 |
| weak · partial · 3-4 below | 9 → 10, +1 | 9 → 12, +4 | 9 → 10, +1 | 9 → 14, +5 |

| cell | boss_no_relief | tms_later | boss_own_first_two | boss_plain |
|---|---|---|---|---|
| strong · full · 1-2 below | 82 → 82, +1 | 82 → 83, +1 | 82 → 82, 0 | **82 → 93, +12** |
| strong · full · 3-4 below | 57 → 58, +1 | 57 → 57, +1 | 57 → 57, 0 | **57 → 83, +26** |
| strong · partial · 3-4 below | 58 → 59, +2 | 58 → 59, +1 | 58 → 58, 0 | **58 → 86, +28** |
| strong · none · at ace level | 97 → 97, 0 | 97 → 95, -2 | 97 → 97, 0 | **97 → 100, +3** |
| strong · none · 1-2 below | 91 → 91, 0 | 91 → 90, -1 | 91 → 91, 0 | **91 → 98, +7** |
| strong · none · 3-4 below | 63 → 63, -1 | 63 → 62, -2 | 63 → 63, 0 | **63 → 90, +27** |
| neutral · full · 3-4 below | 48 → 48, 0 | 48 → 48, 0 | 48 → 48, 0 | **48 → 75, +27** |
| neutral · none · at ace level | 85 → 85, 0 | 85 → 86, +1 | 85 → 85, 0 | **85 → 98, +13** |
| neutral · none · 1-2 below | 76 → 76, 0 | 76 → 75, -1 | 76 → 76, 0 | **76 → 91, +15** |
| weak · full · at ace level | 46 → 44, -2 | 46 → 48, +1 | 46 → 46, 0 | **46 → 84, +38** |
| weak · full · 1-2 below | 36 → 36, 0 | 36 → 34, -2 | 36 → 36, 0 | **36 → 58, +21** |
| weak · full · 3-4 below | 11 → 11, 0 | 11 → 10, -1 | 11 → 11, 0 | **11 → 30, +19** |
| weak · partial · at ace level | 45 → 48, +2 | 45 → 44, -1 | 45 → 45, 0 | **45 → 75, +30** |
| weak · partial · 1-2 below | 28 → 29, +1 | 28 → 26, -1 | 28 → 28, 0 | **28 → 58, +30** |
| weak · partial · 3-4 below | 9 → 9, 0 | 9 → 10, +1 | 9 → 9, 0 | **9 → 36, +28** |

| cell | advice_no_tm | boss_spread_near |
|---|---|---|
| strong · full · 1-2 below | 82 → 83, +1 | **82 → 70, -12** |
| strong · full · 3-4 below | 57 → 59, +2 | **57 → 43, -13** |
| strong · partial · 3-4 below | 58 → 59, +1 | **58 → 38, -19** |
| strong · none · at ace level |  | **97 → 84, -13** |
| strong · none · 1-2 below |  | **91 → 71, -20** |
| strong · none · 3-4 below |  | **63 → 44, -19** |
| neutral · full · 3-4 below | 48 → 45, -3 | **48 → 32, -16** |
| neutral · none · at ace level |  | **85 → 73, -12** |
| neutral · none · 1-2 below |  | **76 → 59, -17** |
| weak · full · at ace level | **46 → 36, -10** | **46 → 31, -15** |
| weak · full · 1-2 below | **36 → 22, -14** | **36 → 25, -11** |
| weak · full · 3-4 below | 11 → 11, 0 | 11 → 8, -4 |
| weak · partial · at ace level | 45 → 38, -8 | **45 → 32, -12** |
| weak · partial · 1-2 below | 28 → 24, -4 | 28 → 24, -4 |
| weak · partial · 3-4 below | 9 → 8, -1 | 9 → 8, -1 |

## Wattson

Measured pooled cells: 27. Outside the band: 3. Too few fights to say: 24. Boss × type cells outside: 25.

| cell | rate | band | points |
|---|---|---|---|
| strong · full · 3-4 below | 69 (61–75) | 80–90 | -11 |
| strong · none · at ace level | 95 (90–97) | 75–85 | +10 |
| neutral · partial · 3-4 below | 40 (32–49) | 50–65 | -10 |

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| boss_own_first_two | 27 | 6 | 61 → 53 | 13% | 2 | 0 | 2 |
| tms_later | 27 | 0 | 61 → 64 | -5% | 0 | 0 | 0 |
| boss_one_fewer | 27 | 4 | 61 → 78 | -28% | 0 | 0 | 2 |
| catch_earlier | 27 | 3 | 61 → 81 | -32% | 0 | 0 | 2 |
| boss_no_items | 27 | 3 | 61 → 88 | -45% | 0 | 0 | 0 |
| catch_later | 27 | 3 | 61 → 96 | -57% | 0 | 0 | 2 |
| boss_sharp | 27 | 3 | 61 → 106 | -74% | 0 | 0 | 1 |
| advice_one | 18 | 2 | 38 → 68 | -77% | 1 | 0 | 0 |
| boss_spread_far | 27 | 11 | 61 → 118 | -93% | 1 | 0 | 4 |
| tm_move_more | 27 | 6 | 61 → 119 | -95% | 1 | 0 | 2 |
| boss_no_relief | 27 | 11 | 61 → 137 | -124% | 1 | 0 | 5 |
| boss_spread_near | 27 | 13 | 61 → 140 | -129% | 2 | 1 | 2 |
| advice_no_tm | 18 | 5 | 38 → 96 | -152% | 0 | 0 | 2 |
| boss_soft_pair | 27 | 21 | 61 → 271 | -344% | 2 | 3 | 10 |
| boss_plain | 27 | 24 | 61 → 316 | -418% | 2 | 3 | 13 |

| cell | boss_own_first_two | tms_later | boss_one_fewer | catch_earlier |
|---|---|---|---|---|
| strong · full · 3-4 below | **69 → 76, +7** | 69 → 68, -1 | 69 → 76, +7 | 69 → 70, +1 |
| strong · none · at ace level | 95 → 92, -3 | 95 → 94, -1 | 95 → 98, +3 | 95 → 92, -3 |
| neutral · partial · 3-4 below | **40 → 49, +9** | 40 → 39, -1 | 40 → 47, +7 | 40 → 31, -9 |

| cell | boss_no_items | catch_later | boss_sharp | advice_one |
|---|---|---|---|---|
| strong · full · 3-4 below | **69 → 76, +7** | 69 → 70, +1 | 69 → 73, +4 | 69 → 64, -5 |
| strong · none · at ace level | 95 → 96, +1 | 95 → 96, +1 | 95 → 96, +1 |  |
| neutral · partial · 3-4 below | 40 → 40, 0 | 40 → 44, +4 | 40 → 35, -5 | 40 → 40, 0 |

| cell | boss_spread_far | tm_move_more | boss_no_relief | boss_spread_near |
|---|---|---|---|---|
| strong · full · 3-4 below | **69 → 78, +9** | 69 → 69, +1 | **69 → 72, +4** | **69 → 61, -8** |
| strong · none · at ace level | 95 → 96, +1 | 95 → 96, +1 | 95 → 96, +1 | 95 → 91, -4 |
| neutral · partial · 3-4 below | 40 → 48, +8 | **40 → 51, +11** | 40 → 38, -2 | **40 → 30, -10** |

| cell | advice_no_tm | boss_soft_pair | boss_plain |
|---|---|---|---|
| strong · full · 3-4 below | **69 → 56, -13** | **69 → 86, +18** | **69 → 91, +22** |
| strong · none · at ace level |  | **95 → 98, +2** | 95 → 99, +4 |
| neutral · partial · 3-4 below | 40 → 38, -2 | **40 → 71, +31** | **40 → 68, +28** |

## Flannery

Measured pooled cells: 27. Outside the band: 12. Too few fights to say: 14. Boss × type cells outside: 36.

| cell | rate | band | points |
|---|---|---|---|
| strong · partial · 1-2 below | 96 (90–98) | 80–90 | +6 |
| strong · none · at ace level | 98 (93–99) | 75–85 | +13 |
| strong · none · 1-2 below | 94 (88–97) | 60–75 | +19 |
| strong · none · 3-4 below | 73 (64–81) | 35–50 | +23 |
| neutral · partial · at ace level | 94 (89–97) | 78–88 | +6 |
| neutral · partial · 1-2 below | 88 (82–92) | 68–80 | +8 |
| neutral · none · at ace level | 94 (90–97) | 60–75 | +19 |
| neutral · none · 1-2 below | 81 (75–86) | 45–60 | +21 |
| neutral · none · 3-4 below | 54 (47–61) | 20–35 | +19 |
| weak · full · at ace level | 96 (90–99) | 75–85 | +11 |
| weak · full · 1-2 below | 85 (76–91) | 60–75 | +10 |
| weak · none · 3-4 below | 28 (19–38) | 0–10 | +18 |

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| advice_one | 18 | 3 | 62 → 25 | 59% | 3 | 0 | 0 |
| boss_spread_near | 27 | 11 | 204 → 112 | 45% | 1 | 0 | 1 |
| advice_no_tm | 18 | 2 | 62 → 39 | 37% | 1 | 0 | 1 |
| boss_own_first_two | 27 | 8 | 204 → 169 | 17% | 0 | 0 | 1 |
| boss_sharp | 27 | 4 | 204 → 192 | 6% | 1 | 0 | 1 |
| boss_no_relief | 27 | 1 | 204 → 212 | -4% | 0 | 0 | 1 |
| catch_earlier | 27 | 3 | 204 → 217 | -6% | 0 | 0 | 1 |
| tms_later | 27 | 2 | 204 → 224 | -10% | 0 | 0 | 1 |
| catch_later | 27 | 3 | 204 → 224 | -10% | 0 | 0 | 1 |
| boss_one_fewer | 27 | 5 | 204 → 274 | -34% | 0 | 0 | 1 |
| tm_move_more | 27 | 7 | 204 → 306 | -50% | 0 | 0 | 3 |
| boss_no_items | 27 | 11 | 204 → 308 | -51% | 0 | 0 | 3 |
| boss_spread_far | 27 | 11 | 204 → 369 | -81% | 0 | 0 | 3 |
| boss_soft_pair | 27 | 19 | 204 → 518 | -154% | 0 | 0 | 7 |
| boss_plain | 27 | 21 | 204 → 652 | -219% | 0 | 0 | 7 |

| cell | advice_one | boss_spread_near | advice_no_tm | boss_own_first_two |
|---|---|---|---|---|
| strong · partial · 1-2 below | 96 → 94, -2 | 96 → 94, -2 | 96 → 94, -2 | 96 → 92, -4 |
| strong · none · at ace level |  | **98 → 94, -4** |  | **98 → 88, -10** |
| strong · none · 1-2 below |  | 94 → 87, -7 |  | **94 → 79, -15** |
| strong · none · 3-4 below |  | **73 → 59, -14** |  | **73 → 66, -7** |
| neutral · partial · at ace level | 94 → 94, +1 | 94 → 91, -3 | 94 → 96, +2 | 94 → 90, -4 |
| neutral · partial · 1-2 below | 88 → 84, -4 | **88 → 81, -7** | 88 → 86, -2 | **88 → 81, -7** |
| neutral · none · at ace level |  | **94 → 89, -6** |  | **94 → 88, -6** |
| neutral · none · 1-2 below |  | **81 → 72, -9** |  | **81 → 76, -5** |
| neutral · none · 3-4 below |  | **54 → 44, -9** |  | 54 → 54, +1 |
| weak · full · at ace level | **96 → 85, -11** | 96 → 95, -1 | 96 → 91, -5 | **96 → 91, -5** |
| weak · full · 1-2 below | **85 → 64, -21** | 85 → 79, -6 | **85 → 71, -14** | 85 → 86, +1 |
| weak · none · 3-4 below |  | **28 → 16, -11** |  | 28 → 36, +9 |

| cell | boss_sharp | boss_no_relief | catch_earlier | tms_later |
|---|---|---|---|---|
| strong · partial · 1-2 below | 96 → 98, +2 | 96 → 96, 0 | 96 → 95, -1 | 96 → 96, 0 |
| strong · none · at ace level | 98 → 95, -3 | 98 → 98, 0 | 98 → 97, -1 | 98 → 99, +1 |
| strong · none · 1-2 below | 94 → 92, -2 | 94 → 94, 0 | 94 → 97, +3 | 94 → 94, 0 |
| strong · none · 3-4 below | 73 → 71, -2 | 73 → 73, 0 | 73 → 78, +5 | 73 → 72, -1 |
| neutral · partial · at ace level | 94 → 95, +1 | 94 → 94, 0 | 94 → 94, +1 | 94 → 94, +1 |
| neutral · partial · 1-2 below | **88 → 77, -11** | 88 → 88, 0 | 88 → 82, -6 | 88 → 88, +1 |
| neutral · none · at ace level | **94 → 89, -5** | 94 → 94, 0 | 94 → 91, -4 | 94 → 94, -1 |
| neutral · none · 1-2 below | 81 → 75, -6 | 81 → 81, 0 | 81 → 76, -6 | 81 → 81, 0 |
| neutral · none · 3-4 below | 54 → 58, +4 | 54 → 54, 0 | 54 → 60, +6 | 54 → 55, +1 |
| weak · full · at ace level | 96 → 91, -5 | 96 → 95, -1 | **96 → 89, -8** | 96 → 96, 0 |
| weak · full · 1-2 below | 85 → 85, 0 | 85 → 84, -1 | 85 → 81, -4 | 85 → 88, +2 |
| weak · none · 3-4 below | 28 → 29, +1 | 28 → 25, -2 | 28 → 24, -4 | 28 → 31, +4 |

| cell | catch_later | boss_one_fewer | tm_move_more | boss_no_items |
|---|---|---|---|---|
| strong · partial · 1-2 below | 96 → 95, -1 | 96 → 95, -1 | 96 → 99, +3 | 96 → 98, +2 |
| strong · none · at ace level | 98 → 99, +1 | 98 → 98, 0 | 98 → 98, 0 | 98 → 99, +1 |
| strong · none · 1-2 below | 94 → 95, +1 | 94 → 96, +2 | 94 → 96, +2 | 94 → 95, +1 |
| strong · none · 3-4 below | 73 → 73, 0 | 73 → 77, +4 | 73 → 73, 0 | **73 → 82, +9** |
| neutral · partial · at ace level | 94 → 91, -3 | 94 → 94, 0 | 94 → 96, +2 | **94 → 96, +2** |
| neutral · partial · 1-2 below | 88 → 84, -4 | 88 → 87, -1 | 88 → 90, +2 | 88 → 91, +3 |
| neutral · none · at ace level | **94 → 88, -6** | 94 → 95, +1 | 94 → 96, +1 | 94 → 96, +2 |
| neutral · none · 1-2 below | 81 → 81, 0 | **81 → 87, +6** | 81 → 86, +4 | **81 → 85, +4** |
| neutral · none · 3-4 below | 54 → 56, +2 | **54 → 63, +9** | **54 → 66, +12** | **54 → 59, +5** |
| weak · full · at ace level | 96 → 94, -2 | 96 → 95, -1 | 96 → 92, -4 | 96 → 99, +2 |
| weak · full · 1-2 below | 85 → 84, -1 | 85 → 88, +2 | 85 → 85, 0 | **85 → 92, +8** |
| weak · none · 3-4 below | 28 → 36, +9 | 28 → 25, -2 | 28 → 35, +8 | 28 → 26, -1 |

| cell | boss_spread_far | boss_soft_pair | boss_plain |
|---|---|---|---|
| strong · partial · 1-2 below | 96 → 98, +2 | 96 → 99, +3 | **96 → 100, +4** |
| strong · none · at ace level | 98 → 99, +1 | 98 → 100, +2 | 98 → 100, +2 |
| strong · none · 1-2 below | **94 → 98, +4** | **94 → 100, +6** | 94 → 97, +3 |
| strong · none · 3-4 below | 73 → 82, +9 | **73 → 89, +16** | **73 → 97, +24** |
| neutral · partial · at ace level | 94 → 97, +3 | **94 → 97, +3** | **94 → 99, +6** |
| neutral · partial · 1-2 below | 88 → 91, +3 | **88 → 96, +8** | **88 → 97, +9** |
| neutral · none · at ace level | 94 → 95, +1 | **94 → 97, +2** | **94 → 99, +5** |
| neutral · none · 1-2 below | **81 → 88, +7** | **81 → 92, +11** | **81 → 96, +15** |
| neutral · none · 3-4 below | **54 → 72, +18** | **54 → 87, +33** | **54 → 90, +36** |
| weak · full · at ace level | 96 → 98, +1 | 96 → 100, +4 | 96 → 99, +2 |
| weak · full · 1-2 below | 85 → 89, +4 | 85 → 90, +5 | **85 → 98, +12** |
| weak · none · 3-4 below | **28 → 41, +14** | **28 → 61, +34** | **28 → 79, +51** |

## Norman

Measured pooled cells: 27. Outside the band: 9. Too few fights to say: 17. Boss × type cells outside: 22.

| cell | rate | band | points |
|---|---|---|---|
| strong · partial · 1-2 below | 98 (91–99) | 80–90 | +8 |
| strong · none · at ace level | 96 (90–99) | 75–85 | +11 |
| strong · none · 1-2 below | 89 (80–94) | 60–75 | +14 |
| strong · none · 3-4 below | 65 (54–75) | 35–50 | +15 |
| neutral · partial · 3-4 below | 40 (34–47) | 50–65 | -10 |
| neutral · none · at ace level | 91 (87–94) | 60–75 | +16 |
| neutral · none · 1-2 below | 67 (60–73) | 45–60 | +7 |
| weak · none · at ace level | 75 (63–84) | 40–55 | +20 |
| weak · none · 3-4 below | 28 (19–41) | 0–10 | +18 |

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| boss_spread_near | 27 | 17 | 160 → 140 | 13% | 7 | 1 | 5 |
| catch_earlier | 27 | 1 | 160 → 149 | 7% | 0 | 0 | 0 |
| boss_sharp | 27 | 1 | 160 → 151 | 6% | 0 | 0 | 0 |
| boss_no_relief | 27 | 1 | 160 → 161 | -1% | 0 | 0 | 0 |
| boss_own_first_two | 27 | 4 | 160 → 172 | -8% | 1 | 0 | 1 |
| tms_later | 27 | 4 | 160 → 175 | -9% | 0 | 0 | 1 |
| boss_no_items | 27 | 4 | 160 → 199 | -24% | 1 | 0 | 0 |
| catch_later | 27 | 3 | 160 → 213 | -33% | 0 | 0 | 1 |
| tm_move_more | 27 | 6 | 160 → 224 | -40% | 0 | 0 | 2 |
| advice_one | 18 | 3 | 42 → 62 | -47% | 2 | 0 | 0 |
| boss_one_fewer | 27 | 10 | 160 → 237 | -48% | 2 | 0 | 4 |
| advice_no_tm | 18 | 8 | 42 → 65 | -54% | 1 | 1 | 2 |
| boss_spread_far | 27 | 13 | 160 → 254 | -59% | 2 | 0 | 5 |
| boss_soft_pair | 27 | 11 | 160 → 276 | -72% | 1 | 0 | 4 |
| boss_plain | 27 | 22 | 160 → 515 | -222% | 0 | 2 | 8 |

| cell | boss_spread_near | catch_earlier | boss_sharp | boss_no_relief |
|---|---|---|---|---|
| strong · partial · 1-2 below | **98 → 84, -14** | 98 → 100, +2 | 98 → 92, -5 | 98 → 98, 0 |
| strong · none · at ace level | 96 → 90, -6 | 96 → 96, 0 | 96 → 99, +2 | 96 → 96, 0 |
| strong · none · 1-2 below | **89 → 74, -15** | 89 → 86, -2 | 89 → 86, -2 | 89 → 89, 0 |
| strong · none · 3-4 below | 65 → 58, -8 | 65 → 64, -1 | 65 → 66, +1 | 65 → 65, 0 |
| neutral · partial · 3-4 below | **40 → 30, -10** | 40 → 41, +1 | **40 → 47, +7** | 40 → 42, +2 |
| neutral · none · at ace level | **91 → 76, -15** | **91 → 87, -4** | 91 → 91, 0 | 91 → 92, +1 |
| neutral · none · 1-2 below | **67 → 48, -19** | 67 → 65, -2 | 67 → 71, +4 | 67 → 67, 0 |
| weak · none · at ace level | 75 → 73, -2 | 75 → 77, +2 | 75 → 82, +7 | 75 → 75, 0 |
| weak · none · 3-4 below | **28 → 12, -17** | 28 → 27, -2 | 28 → 20, -8 | 28 → 28, 0 |

| cell | boss_own_first_two | tms_later | boss_no_items | catch_later |
|---|---|---|---|---|
| strong · partial · 1-2 below | 98 → 98, 0 | 98 → 98, 0 | 98 → 96, -1 | 98 → 99, +1 |
| strong · none · at ace level | 96 → 99, +2 | 96 → 95, -1 | 96 → 96, 0 | 96 → 98, +1 |
| strong · none · 1-2 below | 89 → 94, +5 | 89 → 89, 0 | 89 → 89, 0 | 89 → 92, +4 |
| strong · none · 3-4 below | 65 → 71, +6 | **65 → 71, +6** | 65 → 71, +6 | 65 → 72, +8 |
| neutral · partial · 3-4 below | **40 → 37, -3** | 40 → 40, 0 | **40 → 52, +12** | 40 → 44, +4 |
| neutral · none · at ace level | 91 → 91, 0 | 91 → 91, 0 | 91 → 92, +1 | 91 → 90, -1 |
| neutral · none · 1-2 below | 67 → 65, -1 | 67 → 68, +1 | **67 → 76, +9** | **67 → 74, +7** |
| weak · none · at ace level | 75 → 75, 0 | 75 → 75, 0 | 75 → 83, +8 | 75 → 80, +5 |
| weak · none · 3-4 below | 28 → 28, 0 | **28 → 22, -7** | 28 → 35, +7 | 28 → 28, 0 |

| cell | tm_move_more | advice_one | boss_one_fewer | advice_no_tm |
|---|---|---|---|---|
| strong · partial · 1-2 below | 98 → 96, -1 | 98 → 96, -1 | 98 → 95, -2 | **98 → 92, -5** |
| strong · none · at ace level | 96 → 100, +4 |  | 96 → 98, +1 |  |
| strong · none · 1-2 below | 89 → 90, +1 |  | 89 → 89, 0 |  |
| strong · none · 3-4 below | 65 → 71, +6 |  | 65 → 70, +5 |  |
| neutral · partial · 3-4 below | 40 → 47, +7 | 40 → 37, -3 | **40 → 59, +19** | 40 → 39, -1 |
| neutral · none · at ace level | 91 → 92, 0 |  | 91 → 92, 0 |  |
| neutral · none · 1-2 below | **67 → 75, +8** |  | **67 → 75, +8** |  |
| weak · none · at ace level | **75 → 87, +12** |  | 75 → 83, +8 |  |
| weak · none · 3-4 below | 28 → 32, +3 |  | **28 → 43, +15** |  |

| cell | boss_spread_far | boss_soft_pair | boss_plain |
|---|---|---|---|
| strong · partial · 1-2 below | 98 → 100, +2 | 98 → 99, +1 | 98 → 100, +2 |
| strong · none · at ace level | 96 → 96, 0 | 96 → 98, +1 | 96 → 100, +4 |
| strong · none · 1-2 below | **89 → 95, +6** | **89 → 96, +8** | **89 → 98, +9** |
| strong · none · 3-4 below | 65 → 71, +6 | **65 → 78, +12** | **65 → 94, +29** |
| neutral · partial · 3-4 below | **40 → 62, +22** | **40 → 54, +14** | **40 → 79, +39** |
| neutral · none · at ace level | **91 → 96, +5** | 91 → 94, +2 | **91 → 98, +6** |
| neutral · none · 1-2 below | **67 → 83, +16** | **67 → 76, +10** | **67 → 92, +25** |
| weak · none · at ace level | 75 → 83, +8 | 75 → 83, +8 | **75 → 93, +18** |
| weak · none · 3-4 below | 28 → 32, +3 | **28 → 52, +23** | **28 → 62, +33** |

## Rival Route 119

Measured pooled cells: 27. Outside the band: 19. Too few fights to say: 8. Boss × type cells outside: 69.

| cell | rate | band | points |
|---|---|---|---|
| strong · full · at ace level | 78 (67–85) | 95–100 | -18 |
| strong · full · 1-2 below | 72 (62–81) | 90–97 | -18 |
| strong · full · 3-4 below | 39 (29–50) | 80–90 | -41 |
| strong · partial · at ace level | 80 (70–87) | 88–95 | -8 |
| strong · partial · 3-4 below | 48 (37–58) | 65–80 | -18 |
| neutral · full · at ace level | 58 (51–64) | 88–95 | -30 |
| neutral · full · 1-2 below | 46 (39–53) | 80–90 | -34 |
| neutral · full · 3-4 below | 20 (15–27) | 65–80 | -44 |
| neutral · partial · at ace level | 60 (53–67) | 78–88 | -18 |
| neutral · partial · 1-2 below | 38 (32–45) | 68–80 | -30 |
| neutral · partial · 3-4 below | 18 (14–24) | 50–65 | -32 |
| neutral · none · 1-2 below | 37 (31–44) | 45–60 | -8 |
| weak · full · at ace level | 54 (43–64) | 75–85 | -21 |
| weak · full · 1-2 below | 28 (19–38) | 60–75 | -32 |
| weak · full · 3-4 below | 15 (9–24) | 40–60 | -25 |
| weak · partial · at ace level | 39 (29–50) | 60–75 | -21 |
| weak · partial · 1-2 below | 20 (13–30) | 45–60 | -25 |
| weak · partial · 3-4 below | 12 (7–22) | 25–40 | -12 |
| weak · none · 1-2 below | 15 (9–24) | 25–40 | -10 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: boss_soft_pair.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| boss_one_fewer | 27 | 26 | 468 → 180 | 62% | 7 | 2 | 2 |
| boss_spread_far | 27 | 20 | 468 → 213 | 55% | 6 | 1 | 1 |
| boss_plain | 27 | 27 | 468 → 248 | 47% | 9 | 12 | 3 |
| boss_no_items | 27 | 15 | 468 → 316 | 32% | 3 | 0 | 1 |
| tm_move_more | 27 | 10 | 468 → 346 | 26% | 2 | 0 | 1 |
| catch_later | 27 | 2 | 468 → 447 | 4% | 0 | 0 | 0 |
| boss_own_first_two | 27 | 0 | 468 → 468 | 0% | 0 | 0 | 0 |
| tms_later | 27 | 2 | 468 → 469 | -0% | 0 | 0 | 0 |
| boss_no_relief | 27 | 4 | 468 → 480 | -3% | 0 | 0 | 1 |
| catch_earlier | 27 | 3 | 468 → 486 | -4% | 1 | 0 | 1 |
| boss_sharp | 27 | 2 | 468 → 498 | -6% | 0 | 0 | 0 |
| advice_one | 18 | 4 | 432 → 460 | -7% | 1 | 0 | 0 |
| advice_no_tm | 18 | 3 | 432 → 488 | -13% | 0 | 0 | 0 |
| boss_spread_near | 27 | 24 | 468 → 851 | -82% | 0 | 2 | 2 |

| cell | boss_one_fewer | boss_spread_far | boss_plain | boss_no_items |
|---|---|---|---|---|
| strong · full · at ace level | **78 → 86, +9** | 78 → 82, +5 | **78 → 96, +19** | 78 → 85, +8 |
| strong · full · 1-2 below | **72 → 85, +12** | **72 → 82, +10** | **72 → 96, +24** | 72 → 76, +4 |
| strong · full · 3-4 below | **39 → 71, +32** | **39 → 62, +24** | **39 → 91, +52** | **39 → 55, +16** |
| strong · partial · at ace level | **80 → 91, +11** | 80 → 88, +8 | **80 → 98, +18** | 80 → 84, +4 |
| strong · partial · 3-4 below | **48 → 74, +26** | **48 → 66, +19** | **48 → 84, +36** | 48 → 49, +1 |
| neutral · full · at ace level | **58 → 73, +16** | **58 → 70, +12** | **58 → 92, +35** | **58 → 68, +10** |
| neutral · full · 1-2 below | **46 → 60, +14** | **46 → 58, +12** | **46 → 82, +36** | **46 → 54, +8** |
| neutral · full · 3-4 below | **20 → 38, +18** | **20 → 36, +15** | **20 → 64, +44** | **20 → 28, +7** |
| neutral · partial · at ace level | **60 → 74, +14** | **60 → 72, +12** | **60 → 86, +26** | **60 → 72, +12** |
| neutral · partial · 1-2 below | **38 → 62, +24** | **38 → 54, +16** | **38 → 82, +44** | **38 → 56, +18** |
| neutral · partial · 3-4 below | **18 → 40, +21** | **18 → 29, +10** | **18 → 66, +48** | **18 → 28, +9** |
| neutral · none · 1-2 below | **37 → 62, +25** | **37 → 56, +18** | **37 → 80, +43** | **37 → 54, +16** |
| weak · full · at ace level | **54 → 74, +20** | **54 → 75, +21** | **54 → 85, +31** | 54 → 50, -4 |
| weak · full · 1-2 below | **28 → 54, +26** | **28 → 51, +24** | **28 → 72, +45** | **28 → 40, +12** |
| weak · full · 3-4 below | **15 → 26, +11** | **15 → 29, +14** | **15 → 48, +32** | 15 → 18, +2 |
| weak · partial · at ace level | **39 → 68, +29** | **39 → 69, +30** | **39 → 85, +46** | **39 → 51, +12** |
| weak · partial · 1-2 below | **20 → 50, +30** | **20 → 42, +22** | **20 → 69, +49** | **20 → 34, +14** |
| weak · partial · 3-4 below | **12 → 30, +18** | 12 → 14, +1 | **12 → 40, +28** | 12 → 18, +5 |
| weak · none · 1-2 below | **15 → 40, +25** | **15 → 29, +14** | **15 → 70, +55** | **15 → 24, +9** |

| cell | tm_move_more | catch_later | boss_own_first_two | tms_later |
|---|---|---|---|---|
| strong · full · at ace level | 78 → 85, +8 | 78 → 76, -1 | 78 → 78, 0 | 78 → 80, +2 |
| strong · full · 1-2 below | **72 → 82, +10** | 72 → 68, -5 | 72 → 72, 0 | 72 → 75, +2 |
| strong · full · 3-4 below | 39 → 39, 0 | 39 → 39, 0 | 39 → 39, 0 | 39 → 35, -4 |
| strong · partial · at ace level | 80 → 85, +5 | 80 → 79, -1 | 80 → 80, 0 | 80 → 82, +2 |
| strong · partial · 3-4 below | 48 → 58, +10 | 48 → 51, +4 | 48 → 48, 0 | 48 → 48, 0 |
| neutral · full · at ace level | **58 → 64, +6** | 58 → 61, +4 | 58 → 58, 0 | 58 → 57, 0 |
| neutral · full · 1-2 below | 46 → 50, +4 | **46 → 40, -6** | 46 → 46, 0 | 46 → 46, 0 |
| neutral · full · 3-4 below | **20 → 29, +8** | 20 → 22, +1 | 20 → 20, 0 | 20 → 20, 0 |
| neutral · partial · at ace level | **60 → 66, +6** | 60 → 62, +2 | 60 → 60, 0 | 60 → 62, +2 |
| neutral · partial · 1-2 below | **38 → 50, +12** | 38 → 36, -2 | 38 → 38, 0 | 38 → 38, 0 |
| neutral · partial · 3-4 below | **18 → 26, +7** | 18 → 16, -2 | 18 → 18, 0 | 18 → 18, 0 |
| neutral · none · 1-2 below | **37 → 47, +10** | 37 → 38, 0 | 37 → 37, 0 | 37 → 38, 0 |
| weak · full · at ace level | 54 → 59, +5 | 54 → 54, 0 | 54 → 54, 0 | 54 → 52, -1 |
| weak · full · 1-2 below | 28 → 34, +6 | 28 → 35, +8 | 28 → 28, 0 | 28 → 28, 0 |
| weak · full · 3-4 below | 15 → 16, +1 | 15 → 14, -1 | 15 → 15, 0 | 15 → 15, 0 |
| weak · partial · at ace level | 39 → 44, +5 | 39 → 38, -1 | 39 → 39, 0 | 39 → 40, +1 |
| weak · partial · 1-2 below | **20 → 30, +10** | 20 → 25, +5 | 20 → 20, 0 | 20 → 21, +1 |
| weak · partial · 3-4 below | 12 → 15, +2 | **12 → 19, +6** | 12 → 12, 0 | 12 → 14, +1 |
| weak · none · 1-2 below | 15 → 18, +2 | 15 → 21, +6 | 15 → 15, 0 | 15 → 11, -4 |

| cell | boss_no_relief | catch_earlier | boss_sharp | advice_one |
|---|---|---|---|---|
| strong · full · at ace level | **78 → 69, -9** | 78 → 80, +2 | 78 → 75, -2 | 78 → 82, +5 |
| strong · full · 1-2 below | 72 → 68, -5 | **72 → 60, -12** | 72 → 70, -2 | 72 → 75, +2 |
| strong · full · 3-4 below | 39 → 35, -4 | 39 → 40, +1 | 39 → 42, +4 | 39 → 48, +9 |
| strong · partial · at ace level | 80 → 78, -2 | 80 → 81, +1 | 80 → 78, -2 | 80 → 81, +1 |
| strong · partial · 3-4 below | 48 → 46, -1 | 48 → 41, -6 | 48 → 41, -6 | 48 → 44, -4 |
| neutral · full · at ace level | 58 → 56, -2 | 58 → 57, 0 | 58 → 56, -1 | 58 → 64, +6 |
| neutral · full · 1-2 below | 46 → 44, -2 | 46 → 42, -4 | **46 → 37, -9** | **46 → 40, -6** |
| neutral · full · 3-4 below | 20 → 20, 0 | 20 → 18, -3 | **20 → 15, -6** | 20 → 22, +1 |
| neutral · partial · at ace level | 60 → 60, 0 | 60 → 60, 0 | 60 → 58, -2 | 60 → 62, +2 |
| neutral · partial · 1-2 below | 38 → 36, -2 | 38 → 36, -2 | 38 → 38, 0 | 38 → 40, +2 |
| neutral · partial · 3-4 below | 18 → 17, -2 | 18 → 14, -4 | 18 → 20, +1 | 18 → 19, 0 |
| neutral · none · 1-2 below | 37 → 36, -2 | 37 → 37, 0 | 37 → 38, +2 |  |
| weak · full · at ace level | 54 → 52, -1 | 54 → 52, -1 | 54 → 45, -9 | **54 → 31, -22** |
| weak · full · 1-2 below | 28 → 34, +6 | 28 → 30, +2 | 28 → 29, +1 | **28 → 15, -12** |
| weak · full · 3-4 below | 15 → 16, +1 | 15 → 16, +1 | 15 → 11, -4 | 15 → 12, -2 |
| weak · partial · at ace level | 39 → 40, +1 | 39 → 40, +1 | 39 → 38, -1 | 39 → 32, -6 |
| weak · partial · 1-2 below | 20 → 26, +6 | 20 → 24, +4 | 20 → 26, +6 | 20 → 18, -2 |
| weak · partial · 3-4 below | **12 → 6, -6** | 12 → 14, +1 | 12 → 11, -1 | 12 → 9, -4 |
| weak · none · 1-2 below | 15 → 20, +5 | 15 → 18, +2 | 15 → 12, -2 |  |

| cell | advice_no_tm | boss_spread_near |
|---|---|---|
| strong · full · at ace level | 78 → 74, -4 | **78 → 56, -21** |
| strong · full · 1-2 below | **72 → 61, -11** | **72 → 38, -35** |
| strong · full · 3-4 below | 39 → 36, -2 | **39 → 24, -15** |
| strong · partial · at ace level | 80 → 79, -1 | **80 → 61, -19** |
| strong · partial · 3-4 below | 48 → 50, +2 | **48 → 22, -25** |
| neutral · full · at ace level | 58 → 52, -5 | **58 → 42, -16** |
| neutral · full · 1-2 below | **46 → 39, -7** | **46 → 23, -23** |
| neutral · full · 3-4 below | 20 → 20, -1 | **20 → 8, -12** |
| neutral · partial · at ace level | 60 → 60, 0 | **60 → 42, -18** |
| neutral · partial · 1-2 below | 38 → 36, -2 | **38 → 20, -18** |
| neutral · partial · 3-4 below | 18 → 20, +1 | **18 → 8, -10** |
| neutral · none · 1-2 below |  | **37 → 25, -12** |
| weak · full · at ace level | **54 → 44, -10** | **54 → 34, -20** |
| weak · full · 1-2 below | 28 → 24, -4 | 28 → 24, -4 |
| weak · full · 3-4 below | 15 → 10, -5 | **15 → 8, -8** |
| weak · partial · at ace level | 39 → 34, -5 | **39 → 24, -15** |
| weak · partial · 1-2 below | 20 → 20, 0 | **20 → 11, -9** |
| weak · partial · 3-4 below | 12 → 11, -1 | 12 → 10, -2 |
| weak · none · 1-2 below |  | **15 → 5, -10** |

## Winona

Measured pooled cells: 27. Outside the band: 24. Too few fights to say: 2. Boss × type cells outside: 51.

| cell | rate | band | points |
|---|---|---|---|
| strong · full · 1-2 below | 100 (97–100) | 90–97 | +3 |
| strong · full · 3-4 below | 100 (97–100) | 80–90 | +10 |
| strong · partial · at ace level | 99 (96–100) | 88–95 | +4 |
| strong · partial · 1-2 below | 98 (94–99) | 80–90 | +8 |
| strong · partial · 3-4 below | 96 (91–98) | 65–80 | +16 |
| strong · none · at ace level | 100 (97–100) | 75–85 | +15 |
| strong · none · 1-2 below | 98 (94–99) | 60–75 | +23 |
| strong · none · 3-4 below | 93 (87–96) | 35–50 | +43 |
| neutral · full · at ace level | 99 (96–100) | 88–95 | +4 |
| neutral · full · 1-2 below | 99 (96–100) | 80–90 | +9 |
| neutral · full · 3-4 below | 92 (86–96) | 65–80 | +12 |
| neutral · partial · at ace level | 95 (90–98) | 78–88 | +7 |
| neutral · partial · 3-4 below | 80 (73–86) | 50–65 | +15 |
| neutral · none · at ace level | 93 (87–96) | 60–75 | +18 |
| neutral · none · 1-2 below | 83 (76–88) | 45–60 | +23 |
| neutral · none · 3-4 below | 59 (51–67) | 20–35 | +24 |
| weak · full · at ace level | 98 (91–99) | 75–85 | +12 |
| weak · full · 3-4 below | 74 (63–82) | 40–60 | +14 |
| weak · partial · at ace level | 89 (80–94) | 60–75 | +14 |
| weak · partial · 1-2 below | 75 (65–83) | 45–60 | +15 |
| weak · partial · 3-4 below | 55 (44–65) | 25–40 | +15 |
| weak · none · at ace level | 76 (66–84) | 40–55 | +21 |
| weak · none · 1-2 below | 68 (57–77) | 25–40 | +28 |
| weak · none · 3-4 below | 40 (30–51) | 0–10 | +30 |

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| advice_no_tm | 18 | 8 | 170 → 85 | 50% | 2 | 0 | 0 |
| boss_spread_near | 27 | 13 | 394 → 250 | 37% | 1 | 0 | 0 |
| boss_own_first_two | 27 | 12 | 394 → 276 | 30% | 4 | 0 | 0 |
| advice_one | 18 | 4 | 170 → 122 | 28% | 1 | 0 | 0 |
| tms_later | 27 | 2 | 394 → 384 | 3% | 0 | 0 | 0 |
| boss_no_relief | 27 | 0 | 394 → 389 | 1% | 0 | 0 | 0 |
| boss_sharp | 27 | 0 | 394 → 399 | -1% | 0 | 0 | 0 |
| catch_earlier | 27 | 2 | 394 → 406 | -3% | 0 | 0 | 0 |
| catch_later | 27 | 1 | 394 → 426 | -8% | 0 | 0 | 0 |
| boss_no_items | 27 | 1 | 394 → 426 | -8% | 0 | 0 | 0 |
| tm_move_more | 27 | 4 | 394 → 476 | -21% | 0 | 0 | 0 |
| boss_soft_pair | 27 | 10 | 394 → 514 | -30% | 0 | 0 | 0 |
| boss_spread_far | 27 | 12 | 394 → 552 | -40% | 0 | 0 | 0 |
| boss_one_fewer | 27 | 10 | 394 → 571 | -45% | 0 | 0 | 0 |
| boss_plain | 27 | 17 | 394 → 695 | -76% | 0 | 0 | 0 |

| cell | advice_no_tm | boss_spread_near | boss_own_first_two | advice_one |
|---|---|---|---|---|
| strong · full · 1-2 below | 100 → 99, -1 | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 |
| strong · full · 3-4 below | **100 → 96, -4** | **100 → 97, -3** | 100 → 100, 0 | 100 → 99, -1 |
| strong · partial · at ace level | 99 → 100, +1 | 99 → 99, 0 | 99 → 98, -1 | 99 → 99, 0 |
| strong · partial · 1-2 below | 98 → 98, 0 | 98 → 98, 0 | 98 → 99, +1 | 98 → 99, +1 |
| strong · partial · 3-4 below | 96 → 96, +1 | **96 → 89, -6** | 96 → 94, -2 | 96 → 96, +1 |
| strong · none · at ace level |  | **100 → 97, -3** | 100 → 98, -2 |  |
| strong · none · 1-2 below |  | 98 → 97, -1 | 98 → 98, 0 |  |
| strong · none · 3-4 below |  | **93 → 83, -10** | **93 → 84, -9** |  |
| neutral · full · at ace level | 99 → 96, -4 | 99 → 99, -1 | 99 → 99, 0 | 99 → 96, -4 |
| neutral · full · 1-2 below | **99 → 93, -6** | 99 → 97, -2 | 99 → 98, -1 | **99 → 91, -9** |
| neutral · full · 3-4 below | 92 → 89, -4 | 92 → 91, -1 | 92 → 91, -1 | **92 → 79, -14** |
| neutral · partial · at ace level | 95 → 94, -1 | 95 → 91, -4 | 95 → 97, +2 | **95 → 91, -4** |
| neutral · partial · 3-4 below | **80 → 74, -6** | **80 → 63, -17** | 80 → 84, +4 | **80 → 70, -10** |
| neutral · none · at ace level |  | **93 → 86, -7** | 93 → 92, -1 |  |
| neutral · none · 1-2 below |  | **83 → 72, -11** | 83 → 83, 0 |  |
| neutral · none · 3-4 below |  | **59 → 46, -13** | **59 → 66, +7** |  |
| weak · full · at ace level | **98 → 86, -11** | **98 → 89, -9** | **98 → 86, -11** | 98 → 95, -2 |
| weak · full · 3-4 below | **74 → 55, -19** | 74 → 71, -2 | **74 → 54, -20** | 74 → 72, -1 |
| weak · partial · at ace level | **89 → 80, -9** | **89 → 76, -12** | **89 → 70, -19** | 89 → 82, -6 |
| weak · partial · 1-2 below | **75 → 68, -8** | **75 → 64, -11** | **75 → 59, -16** | 75 → 74, -1 |
| weak · partial · 3-4 below | 55 → 45, -10 | 55 → 50, -5 | **55 → 45, -10** | 55 → 52, -2 |
| weak · none · at ace level |  | **76 → 66, -10** | **76 → 61, -15** |  |
| weak · none · 1-2 below |  | **68 → 54, -14** | **68 → 46, -21** |  |
| weak · none · 3-4 below |  | 40 → 38, -2 | **40 → 26, -14** |  |

| cell | tms_later | boss_no_relief | boss_sharp | catch_earlier |
|---|---|---|---|---|
| strong · full · 1-2 below | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 |
| strong · full · 3-4 below | 100 → 99, -1 | 100 → 100, 0 | 100 → 99, -1 | 100 → 99, -1 |
| strong · partial · at ace level | 99 → 99, 0 | 99 → 99, 0 | 99 → 100, +1 | 99 → 99, 0 |
| strong · partial · 1-2 below | 98 → 99, +1 | 98 → 98, 0 | 98 → 99, +1 | 98 → 99, +1 |
| strong · partial · 3-4 below | 96 → 96, +1 | 96 → 96, 0 | 96 → 96, 0 | 96 → 94, -1 |
| strong · none · at ace level | 100 → 100, 0 | 100 → 100, 0 | 100 → 99, -1 | 100 → 100, 0 |
| strong · none · 1-2 below | 98 → 98, 0 | 98 → 98, 0 | 98 → 96, -1 | 98 → 99, +1 |
| strong · none · 3-4 below | 93 → 93, 0 | 93 → 93, 0 | 93 → 93, 0 | 93 → 91, -1 |
| neutral · full · at ace level | 99 → 99, -1 | 99 → 99, 0 | 99 → 99, 0 | 99 → 99, 0 |
| neutral · full · 1-2 below | 99 → 99, -1 | 99 → 99, 0 | 99 → 99, -1 | 99 → 100, +1 |
| neutral · full · 3-4 below | 92 → 96, +4 | 92 → 92, 0 | 92 → 97, +5 | **92 → 97, +5** |
| neutral · partial · at ace level | 95 → 94, -1 | 95 → 95, 0 | 95 → 96, +1 | 95 → 96, +1 |
| neutral · partial · 3-4 below | 80 → 79, -1 | 80 → 80, 0 | 80 → 82, +2 | 80 → 79, -1 |
| neutral · none · at ace level | **93 → 90, -3** | 93 → 93, 0 | 93 → 91, -2 | 93 → 91, -2 |
| neutral · none · 1-2 below | 83 → 83, 0 | 83 → 83, 0 | 83 → 78, -5 | 83 → 84, +1 |
| neutral · none · 3-4 below | 59 → 56, -3 | 59 → 59, 0 | 59 → 59, -1 | **59 → 70, +11** |
| weak · full · at ace level | 98 → 96, -1 | 98 → 98, 0 | 98 → 95, -2 | 98 → 96, -1 |
| weak · full · 3-4 below | 74 → 75, +1 | 74 → 74, 0 | 74 → 74, 0 | 74 → 75, +1 |
| weak · partial · at ace level | 89 → 88, -1 | 89 → 88, -1 | 89 → 89, 0 | 89 → 86, -2 |
| weak · partial · 1-2 below | 75 → 75, 0 | 75 → 74, -1 | 75 → 78, +2 | 75 → 79, +4 |
| weak · partial · 3-4 below | 55 → 55, 0 | 55 → 55, 0 | 55 → 59, +4 | 55 → 62, +8 |
| weak · none · at ace level | 76 → 78, +1 | 76 → 78, +1 | 76 → 78, +1 | 76 → 70, -6 |
| weak · none · 1-2 below | 68 → 68, 0 | 68 → 65, -2 | 68 → 65, -2 | 68 → 60, -8 |
| weak · none · 3-4 below | **40 → 32, -8** | 40 → 39, -1 | 40 → 40, 0 | 40 → 39, -1 |

| cell | catch_later | boss_no_items | tm_move_more | boss_soft_pair |
|---|---|---|---|---|
| strong · full · 1-2 below | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 |
| strong · full · 3-4 below | 100 → 100, 0 | 100 → 100, 0 | 100 → 99, -1 | 100 → 100, 0 |
| strong · partial · at ace level | 99 → 99, 0 | 99 → 100, +1 | 99 → 100, +1 | 99 → 99, 0 |
| strong · partial · 1-2 below | 98 → 98, 0 | 98 → 99, +1 | 98 → 100, +2 | 98 → 99, +1 |
| strong · partial · 3-4 below | 96 → 98, +2 | 96 → 96, +1 | 96 → 98, +2 | **96 → 99, +4** |
| strong · none · at ace level | 100 → 100, 0 | 100 → 100, 0 | 100 → 99, -1 | 100 → 100, 0 |
| strong · none · 1-2 below | 98 → 99, +1 | 98 → 98, 0 | 98 → 96, -1 | 98 → 99, +1 |
| strong · none · 3-4 below | 93 → 95, +2 | 93 → 94, +1 | 93 → 96, +4 | 93 → 94, +1 |
| neutral · full · at ace level | 99 → 100, +1 | 99 → 99, 0 | 99 → 99, 0 | 99 → 99, 0 |
| neutral · full · 1-2 below | 99 → 99, 0 | 99 → 99, 0 | 99 → 99, -1 | 99 → 100, +1 |
| neutral · full · 3-4 below | 92 → 93, +1 | 92 → 94, +2 | 92 → 94, +1 | 92 → 96, +4 |
| neutral · partial · at ace level | 95 → 97, +2 | 95 → 96, +1 | 95 → 97, +2 | **95 → 99, +4** |
| neutral · partial · 3-4 below | 80 → 79, -1 | 80 → 81, +1 | 80 → 82, +2 | **80 → 87, +7** |
| neutral · none · at ace level | 93 → 91, -1 | 93 → 91, -1 | **93 → 98, +5** | **93 → 98, +5** |
| neutral · none · 1-2 below | 83 → 86, +3 | 83 → 84, +1 | 83 → 80, -3 | **83 → 89, +6** |
| neutral · none · 3-4 below | 59 → 64, +4 | 59 → 63, +4 | 59 → 68, +9 | **59 → 79, +20** |
| weak · full · at ace level | 98 → 99, +1 | 98 → 99, +1 | 98 → 95, -2 | 98 → 96, -1 |
| weak · full · 3-4 below | 74 → 76, +2 | 74 → 81, +8 | 74 → 81, +8 | **74 → 88, +14** |
| weak · partial · at ace level | 89 → 90, +1 | 89 → 90, +1 | 89 → 91, +2 | 89 → 90, +1 |
| weak · partial · 1-2 below | 75 → 75, 0 | 75 → 76, +1 | 75 → 79, +4 | 75 → 84, +9 |
| weak · partial · 3-4 below | 55 → 55, 0 | 55 → 50, -5 | 55 → 61, +6 | 55 → 64, +9 |
| weak · none · at ace level | 76 → 75, -1 | 76 → 76, 0 | **76 → 86, +10** | 76 → 78, +1 |
| weak · none · 1-2 below | 68 → 66, -1 | **68 → 76, +9** | 68 → 74, +6 | 68 → 65, -2 |
| weak · none · 3-4 below | **40 → 50, +10** | 40 → 41, +1 | 40 → 49, +9 | **40 → 54, +14** |

| cell | boss_spread_far | boss_one_fewer | boss_plain |
|---|---|---|---|
| strong · full · 1-2 below | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 |
| strong · full · 3-4 below | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 |
| strong · partial · at ace level | 99 → 100, +1 | 99 → 100, +1 | 99 → 100, +1 |
| strong · partial · 1-2 below | 98 → 97, -1 | 98 → 100, +2 | 98 → 100, +2 |
| strong · partial · 3-4 below | 96 → 99, +3 | 96 → 97, +1 | **96 → 100, +4** |
| strong · none · at ace level | 100 → 99, -1 | 100 → 99, -1 | 100 → 100, 0 |
| strong · none · 1-2 below | 98 → 100, +2 | 98 → 100, +2 | 98 → 100, +2 |
| strong · none · 3-4 below | 93 → 97, +4 | 93 → 96, +3 | **93 → 100, +7** |
| neutral · full · at ace level | 99 → 100, +1 | 99 → 100, +1 | 99 → 100, +1 |
| neutral · full · 1-2 below | 99 → 99, 0 | 99 → 100, +1 | 99 → 100, +1 |
| neutral · full · 3-4 below | **92 → 98, +6** | **92 → 100, +8** | **92 → 99, +7** |
| neutral · partial · at ace level | **95 → 99, +4** | **95 → 98, +3** | **95 → 100, +5** |
| neutral · partial · 3-4 below | **80 → 87, +7** | **80 → 95, +15** | **80 → 96, +16** |
| neutral · none · at ace level | 93 → 96, +3 | 93 → 96, +4 | **93 → 99, +6** |
| neutral · none · 1-2 below | **83 → 89, +6** | **83 → 94, +11** | **83 → 98, +15** |
| neutral · none · 3-4 below | **59 → 76, +16** | **59 → 84, +25** | **59 → 90, +31** |
| weak · full · at ace level | 98 → 100, +2 | 98 → 99, +1 | 98 → 100, +2 |
| weak · full · 3-4 below | **74 → 86, +12** | **74 → 94, +20** | **74 → 100, +26** |
| weak · partial · at ace level | **89 → 96, +8** | 89 → 89, 0 | **89 → 98, +9** |
| weak · partial · 1-2 below | 75 → 82, +8 | 75 → 80, +5 | **75 → 94, +19** |
| weak · partial · 3-4 below | **55 → 74, +19** | **55 → 70, +15** | **55 → 91, +36** |
| weak · none · at ace level | **76 → 89, +12** | **76 → 91, +15** | **76 → 98, +21** |
| weak · none · 1-2 below | 68 → 76, +9 | 68 → 76, +9 | **68 → 91, +24** |
| weak · none · 3-4 below | **40 → 59, +19** | 40 → 50, +10 | **40 → 75, +35** |

## Rival Lilycove

Measured pooled cells: 27. Outside the band: 13. Too few fights to say: 14. Boss × type cells outside: 61.

| cell | rate | band | points |
|---|---|---|---|
| strong · full · 1-2 below | 82 (70–89) | 90–97 | -8 |
| strong · full · 3-4 below | 68 (56–79) | 80–90 | -12 |
| neutral · full · at ace level | 64 (58–70) | 88–95 | -24 |
| neutral · full · 1-2 below | 50 (43–56) | 80–90 | -30 |
| neutral · full · 3-4 below | 30 (25–37) | 65–80 | -35 |
| neutral · partial · at ace level | 60 (54–67) | 78–88 | -18 |
| neutral · partial · 1-2 below | 47 (41–54) | 68–80 | -21 |
| neutral · partial · 3-4 below | 28 (22–34) | 50–65 | -22 |
| weak · full · at ace level | 46 (36–57) | 75–85 | -29 |
| weak · full · 1-2 below | 29 (20–39) | 60–75 | -31 |
| weak · full · 3-4 below | 9 (4–17) | 40–60 | -31 |
| weak · partial · at ace level | 36 (27–47) | 60–75 | -24 |
| weak · partial · 1-2 below | 21 (14–31) | 45–60 | -24 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: boss_soft_pair.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| boss_spread_far | 27 | 17 | 350 → 191 | 45% | 4 | 1 | 2 |
| boss_one_fewer | 27 | 21 | 350 → 205 | 42% | 4 | 1 | 4 |
| boss_no_items | 27 | 17 | 350 → 256 | 27% | 4 | 0 | 3 |
| tm_move_more | 27 | 14 | 350 → 266 | 24% | 3 | 0 | 2 |
| boss_plain | 27 | 27 | 350 → 329 | 6% | 7 | 13 | 6 |
| boss_no_relief | 27 | 0 | 350 → 349 | 0% | 0 | 0 | 0 |
| boss_own_first_two | 27 | 0 | 350 → 350 | 0% | 0 | 0 | 0 |
| tms_later | 27 | 1 | 350 → 353 | -1% | 0 | 0 | 0 |
| catch_later | 27 | 2 | 350 → 356 | -2% | 0 | 0 | 1 |
| catch_earlier | 27 | 3 | 350 → 391 | -12% | 0 | 0 | 0 |
| advice_no_tm | 18 | 5 | 321 → 361 | -12% | 0 | 0 | 0 |
| advice_one | 18 | 2 | 321 → 376 | -17% | 0 | 0 | 0 |
| boss_sharp | 27 | 5 | 350 → 436 | -25% | 0 | 0 | 0 |
| boss_spread_near | 27 | 11 | 350 → 518 | -48% | 0 | 0 | 0 |

| cell | boss_spread_far | boss_one_fewer | boss_no_items | tm_move_more |
|---|---|---|---|---|
| strong · full · 1-2 below | 82 → 83, +2 | 82 → 88, +7 | 82 → 90, +8 | 82 → 88, +7 |
| strong · full · 3-4 below | 68 → 75, +7 | 68 → 75, +7 | 68 → 73, +5 | 68 → 63, -5 |
| neutral · full · at ace level | **64 → 80, +15** | **64 → 79, +15** | **64 → 75, +10** | **64 → 72, +8** |
| neutral · full · 1-2 below | **50 → 63, +13** | **50 → 69, +19** | **50 → 65, +15** | **50 → 58, +8** |
| neutral · full · 3-4 below | **30 → 47, +16** | **30 → 49, +19** | **30 → 41, +11** | 30 → 34, +3 |
| neutral · partial · at ace level | **60 → 75, +15** | **60 → 77, +16** | **60 → 70, +10** | 60 → 65, +5 |
| neutral · partial · 1-2 below | **47 → 60, +13** | **47 → 65, +18** | **47 → 54, +7** | **47 → 55, +8** |
| neutral · partial · 3-4 below | **28 → 44, +16** | **28 → 42, +15** | 28 → 31, +4 | **28 → 35, +7** |
| weak · full · at ace level | 46 → 56, +10 | **46 → 62, +16** | 46 → 49, +2 | 46 → 52, +6 |
| weak · full · 1-2 below | **29 → 45, +16** | **29 → 44, +15** | **29 → 41, +12** | **29 → 39, +10** |
| weak · full · 3-4 below | **9 → 22, +14** | **9 → 21, +12** | **9 → 21, +12** | **9 → 21, +12** |
| weak · partial · at ace level | **36 → 65, +29** | **36 → 56, +20** | 36 → 44, +8 | **36 → 49, +12** |
| weak · partial · 1-2 below | **21 → 35, +14** | **21 → 38, +16** | **21 → 38, +16** | **21 → 34, +12** |

| cell | boss_plain | boss_no_relief | boss_own_first_two | tms_later |
|---|---|---|---|---|
| strong · full · 1-2 below | **82 → 100, +18** | 82 → 82, 0 | 82 → 82, 0 | 82 → 80, -2 |
| strong · full · 3-4 below | **68 → 98, +30** | 68 → 68, 0 | 68 → 68, 0 | 68 → 67, -2 |
| neutral · full · at ace level | **64 → 97, +33** | 64 → 64, 0 | 64 → 64, 0 | 64 → 65, +1 |
| neutral · full · 1-2 below | **50 → 90, +40** | 50 → 50, 0 | 50 → 50, 0 | 50 → 47, -2 |
| neutral · full · 3-4 below | **30 → 75, +45** | 30 → 30, 0 | 30 → 30, 0 | 30 → 30, 0 |
| neutral · partial · at ace level | **60 → 90, +30** | 60 → 60, 0 | 60 → 60, 0 | 60 → 60, 0 |
| neutral · partial · 1-2 below | **47 → 80, +33** | 47 → 47, 0 | 47 → 47, 0 | 47 → 48, 0 |
| neutral · partial · 3-4 below | **28 → 68, +40** | 28 → 28, 0 | 28 → 28, 0 | **28 → 26, -2** |
| weak · full · at ace level | **46 → 85, +39** | 46 → 45, -1 | 46 → 46, 0 | 46 → 46, 0 |
| weak · full · 1-2 below | **29 → 70, +41** | 29 → 30, +1 | 29 → 29, 0 | 29 → 31, +2 |
| weak · full · 3-4 below | **9 → 49, +40** | 9 → 9, 0 | 9 → 9, 0 | 9 → 9, 0 |
| weak · partial · at ace level | **36 → 85, +49** | 36 → 38, +1 | 36 → 36, 0 | 36 → 38, +1 |
| weak · partial · 1-2 below | **21 → 71, +50** | 21 → 24, +2 | 21 → 21, 0 | 21 → 24, +2 |

| cell | catch_later | catch_earlier | advice_no_tm | advice_one |
|---|---|---|---|---|
| strong · full · 1-2 below | 82 → 80, -2 | 82 → 78, -3 | 82 → 82, 0 | 82 → 82, 0 |
| strong · full · 3-4 below | 68 → 60, -8 | **68 → 53, -15** | 68 → 63, -5 | 68 → 62, -7 |
| neutral · full · at ace level | 64 → 62, -2 | 64 → 62, -2 | 64 → 61, -3 | **64 → 55, -9** |
| neutral · full · 1-2 below | 50 → 48, -1 | 50 → 49, 0 | 50 → 50, 0 | 50 → 44, -6 |
| neutral · full · 3-4 below | 30 → 31, 0 | 30 → 31, 0 | 30 → 28, -2 | 30 → 27, -4 |
| neutral · partial · at ace level | 60 → 57, -3 | 60 → 57, -4 | **60 → 56, -5** | 60 → 60, -1 |
| neutral · partial · 1-2 below | 47 → 45, -2 | 47 → 46, -1 | **47 → 42, -5** | 47 → 45, -2 |
| neutral · partial · 3-4 below | 28 → 26, -2 | 28 → 25, -2 | **28 → 24, -4** | 28 → 25, -3 |
| weak · full · at ace level | 46 → 50, +4 | 46 → 48, +1 | **46 → 30, -16** | 46 → 44, -2 |
| weak · full · 1-2 below | 29 → 30, +1 | 29 → 28, -1 | 29 → 31, +2 | 29 → 31, +2 |
| weak · full · 3-4 below | **9 → 14, +5** | **9 → 14, +5** | 9 → 16, +8 | 9 → 10, +1 |
| weak · partial · at ace level | 36 → 39, +2 | 36 → 39, +2 | 36 → 36, 0 | 36 → 36, 0 |
| weak · partial · 1-2 below | 21 → 24, +2 | 21 → 22, +1 | 21 → 18, -4 | 21 → 22, +1 |

| cell | boss_sharp | boss_spread_near |
|---|---|---|
| strong · full · 1-2 below | 82 → 78, -3 | 82 → 70, -12 |
| strong · full · 3-4 below | 68 → 68, 0 | **68 → 45, -23** |
| neutral · full · at ace level | 64 → 59, -5 | **64 → 53, -11** |
| neutral · full · 1-2 below | **50 → 41, -8** | **50 → 40, -9** |
| neutral · full · 3-4 below | 30 → 27, -4 | **30 → 23, -8** |
| neutral · partial · at ace level | **60 → 52, -8** | **60 → 48, -12** |
| neutral · partial · 1-2 below | **47 → 37, -10** | **47 → 38, -9** |
| neutral · partial · 3-4 below | 28 → 24, -4 | **28 → 17, -10** |
| weak · full · at ace level | 46 → 39, -8 | 46 → 40, -6 |
| weak · full · 1-2 below | 29 → 30, +1 | 29 → 25, -4 |
| weak · full · 3-4 below | 9 → 12, +4 | 9 → 9, 0 |
| weak · partial · at ace level | 36 → 31, -5 | 36 → 39, +2 |
| weak · partial · 1-2 below | 21 → 26, +5 | 21 → 21, 0 |

## Tate and Liza

Measured pooled cells: 27. Outside the band: 20. Too few fights to say: 7. Boss × type cells outside: 61.

| cell | rate | band | points |
|---|---|---|---|
| strong · partial · 3-4 below | 95 (86–98) | 65–80 | +15 |
| strong · none · at ace level | 98 (91–100) | 75–85 | +13 |
| strong · none · 1-2 below | 93 (84–97) | 60–75 | +18 |
| strong · none · 3-4 below | 92 (82–96) | 35–50 | +42 |
| neutral · full · 1-2 below | 96 (93–98) | 80–90 | +6 |
| neutral · full · 3-4 below | 90 (86–93) | 65–80 | +10 |
| neutral · partial · at ace level | 96 (93–98) | 78–88 | +8 |
| neutral · partial · 1-2 below | 90 (86–94) | 68–80 | +10 |
| neutral · partial · 3-4 below | 81 (76–86) | 50–65 | +16 |
| neutral · none · at ace level | 94 (90–96) | 60–75 | +19 |
| neutral · none · 1-2 below | 88 (83–91) | 45–60 | +28 |
| neutral · none · 3-4 below | 79 (73–83) | 20–35 | +44 |
| weak · full · 1-2 below | 95 (86–98) | 60–75 | +20 |
| weak · full · 3-4 below | 77 (65–86) | 40–60 | +17 |
| weak · partial · at ace level | 90 (80–95) | 60–75 | +15 |
| weak · partial · 1-2 below | 87 (76–93) | 45–60 | +27 |
| weak · partial · 3-4 below | 77 (65–86) | 25–40 | +37 |
| weak · none · at ace level | 75 (63–84) | 40–55 | +20 |
| weak · none · 1-2 below | 55 (42–67) | 25–40 | +15 |
| weak · none · 3-4 below | 55 (42–67) | 0–10 | +45 |

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| boss_spread_near | 27 | 9 | 451 → 330 | 27% | 0 | 0 | 0 |
| advice_no_tm | 18 | 2 | 207 → 159 | 23% | 0 | 0 | 0 |
| advice_one | 18 | 3 | 207 → 171 | 17% | 0 | 0 | 0 |
| catch_later | 27 | 2 | 451 → 404 | 10% | 0 | 0 | 0 |
| boss_own_first_two | 27 | 0 | 451 → 421 | 7% | 0 | 0 | 0 |
| boss_sharp | 27 | 0 | 451 → 450 | 0% | 0 | 0 | 0 |
| tms_later | 27 | 0 | 451 → 454 | -1% | 0 | 0 | 0 |
| catch_earlier | 27 | 0 | 451 → 464 | -3% | 0 | 0 | 0 |
| boss_no_relief | 27 | 1 | 451 → 475 | -5% | 0 | 0 | 0 |
| boss_no_items | 27 | 1 | 451 → 476 | -6% | 0 | 0 | 0 |
| tm_move_more | 27 | 2 | 451 → 512 | -14% | 0 | 0 | 0 |
| boss_one_fewer | 27 | 8 | 451 → 569 | -26% | 0 | 0 | 0 |
| boss_soft_pair | 27 | 5 | 451 → 577 | -28% | 0 | 0 | 0 |
| boss_spread_far | 27 | 8 | 451 → 578 | -28% | 0 | 0 | 0 |
| boss_plain | 27 | 14 | 451 → 652 | -45% | 0 | 0 | 0 |

| cell | boss_spread_near | advice_no_tm | advice_one | catch_later |
|---|---|---|---|---|
| strong · partial · 3-4 below | **95 → 87, -8** | 95 → 92, -3 | 95 → 97, +2 | 95 → 90, -5 |
| strong · none · at ace level | 98 → 98, 0 |  |  | 98 → 98, 0 |
| strong · none · 1-2 below | 93 → 90, -3 |  |  | 93 → 93, 0 |
| strong · none · 3-4 below | 92 → 87, -5 |  |  | 92 → 88, -3 |
| neutral · full · 1-2 below | 96 → 93, -2 | **96 → 92, -4** | **96 → 92, -4** | 96 → 94, -2 |
| neutral · full · 3-4 below | 90 → 86, -4 | **90 → 81, -9** | 90 → 86, -4 | 90 → 88, -2 |
| neutral · partial · at ace level | **96 → 92, -4** | 96 → 95, -1 | 96 → 95, -1 | 96 → 96, 0 |
| neutral · partial · 1-2 below | 90 → 86, -4 | 90 → 90, 0 | 90 → 89, -2 | 90 → 90, -1 |
| neutral · partial · 3-4 below | **81 → 75, -7** | 81 → 79, -2 | 81 → 85, +4 | 81 → 79, -2 |
| neutral · none · at ace level | **94 → 89, -5** |  |  | 94 → 93, -1 |
| neutral · none · 1-2 below | **88 → 82, -6** |  |  | 88 → 86, -2 |
| neutral · none · 3-4 below | **79 → 69, -10** |  |  | **79 → 73, -6** |
| weak · full · 1-2 below | **95 → 87, -8** | 95 → 92, -3 | **95 → 82, -13** | 95 → 92, -3 |
| weak · full · 3-4 below | 77 → 73, -3 | 77 → 72, -5 | 77 → 77, 0 | 77 → 82, +5 |
| weak · partial · at ace level | 90 → 87, -3 | 90 → 85, -5 | 90 → 83, -7 | 90 → 88, -2 |
| weak · partial · 1-2 below | **87 → 75, -12** | 87 → 80, -7 | **87 → 80, -7** | 87 → 82, -5 |
| weak · partial · 3-4 below | 77 → 73, -3 | 77 → 75, -2 | 77 → 73, -3 | **77 → 67, -10** |
| weak · none · at ace level | 75 → 63, -12 |  |  | 75 → 73, -2 |
| weak · none · 1-2 below | 55 → 55, 0 |  |  | 55 → 55, 0 |
| weak · none · 3-4 below | **55 → 33, -22** |  |  | 55 → 48, -7 |

| cell | boss_own_first_two | boss_sharp | tms_later | catch_earlier |
|---|---|---|---|---|
| strong · partial · 3-4 below | 95 → 93, -2 | 95 → 95, 0 | 95 → 97, +2 | 95 → 97, +2 |
| strong · none · at ace level | 98 → 98, 0 | 98 → 98, 0 | 98 → 100, +2 | 98 → 98, 0 |
| strong · none · 1-2 below | 93 → 95, +2 | 93 → 93, 0 | 93 → 93, 0 | 93 → 97, +3 |
| strong · none · 3-4 below | 92 → 88, -3 | 92 → 92, 0 | 92 → 92, 0 | 92 → 92, 0 |
| neutral · full · 1-2 below | 96 → 94, -2 | 96 → 96, 0 | 96 → 96, 0 | 96 → 95, 0 |
| neutral · full · 3-4 below | 90 → 89, -1 | 90 → 90, 0 | 90 → 90, 0 | 90 → 89, -1 |
| neutral · partial · at ace level | 96 → 97, +1 | 96 → 96, 0 | 96 → 96, 0 | 96 → 95, -1 |
| neutral · partial · 1-2 below | 90 → 91, +1 | 90 → 91, 0 | 90 → 90, 0 | 90 → 90, -1 |
| neutral · partial · 3-4 below | 81 → 82, +1 | 81 → 80, -1 | 81 → 80, -1 | 81 → 83, +2 |
| neutral · none · at ace level | 94 → 94, 0 | 94 → 94, 0 | 94 → 94, 0 | 94 → 95, +1 |
| neutral · none · 1-2 below | 88 → 85, -2 | 88 → 88, 0 | 88 → 88, 0 | 88 → 88, 0 |
| neutral · none · 3-4 below | 79 → 78, -1 | 79 → 79, 0 | 79 → 78, 0 | 79 → 78, 0 |
| weak · full · 1-2 below | 95 → 95, 0 | 95 → 95, 0 | 95 → 95, 0 | 95 → 95, 0 |
| weak · full · 3-4 below | 77 → 75, -2 | 77 → 77, 0 | 77 → 77, 0 | 77 → 78, +2 |
| weak · partial · at ace level | 90 → 88, -2 | 90 → 90, 0 | 90 → 90, 0 | 90 → 87, -3 |
| weak · partial · 1-2 below | 87 → 82, -5 | 87 → 87, 0 | 87 → 87, 0 | 87 → 90, +3 |
| weak · partial · 3-4 below | 77 → 73, -3 | 77 → 77, 0 | 77 → 77, 0 | 77 → 75, -2 |
| weak · none · at ace level | 75 → 72, -3 | 75 → 75, 0 | 75 → 77, +2 | 75 → 77, +2 |
| weak · none · 1-2 below | 55 → 55, 0 | 55 → 55, 0 | 55 → 55, 0 | 55 → 58, +3 |
| weak · none · 3-4 below | 55 → 52, -3 | 55 → 55, 0 | 55 → 53, -2 | 55 → 57, +2 |

| cell | boss_no_relief | boss_no_items | tm_move_more | boss_one_fewer |
|---|---|---|---|---|
| strong · partial · 3-4 below | 95 → 95, 0 | 95 → 92, -3 | 95 → 92, -3 | 95 → 93, -2 |
| strong · none · at ace level | 98 → 98, 0 | 98 → 98, 0 | 98 → 100, +2 | 98 → 100, +2 |
| strong · none · 1-2 below | 93 → 93, 0 | 93 → 95, +2 | 93 → 98, +5 | 93 → 95, +2 |
| strong · none · 3-4 below | 92 → 92, 0 | 92 → 90, -2 | 92 → 93, +2 | **92 → 100, +8** |
| neutral · full · 1-2 below | 96 → 96, 0 | 96 → 96, 0 | 96 → 95, -1 | 96 → 98, +2 |
| neutral · full · 3-4 below | 90 → 90, 0 | 90 → 91, +1 | 90 → 90, 0 | 90 → 92, +2 |
| neutral · partial · at ace level | 96 → 96, 0 | 96 → 97, 0 | 96 → 96, 0 | 96 → 96, 0 |
| neutral · partial · 1-2 below | 90 → 91, 0 | 90 → 92, +2 | 90 → 93, +2 | **90 → 95, +5** |
| neutral · partial · 3-4 below | 81 → 80, -1 | 81 → 84, +2 | 81 → 80, -2 | **81 → 90, +8** |
| neutral · none · at ace level | 94 → 94, 0 | 94 → 95, +1 | 94 → 90, -4 | 94 → 95, 0 |
| neutral · none · 1-2 below | 88 → 88, 0 | 88 → 88, 0 | 88 → 92, +4 | **88 → 94, +6** |
| neutral · none · 3-4 below | 79 → 78, -1 | 79 → 78, 0 | 79 → 80, +1 | **79 → 87, +8** |
| weak · full · 1-2 below | 95 → 93, -2 | 95 → 92, -3 | 95 → 97, +2 | 95 → 95, 0 |
| weak · full · 3-4 below | 77 → 82, +5 | 77 → 82, +5 | **77 → 88, +12** | **77 → 90, +13** |
| weak · partial · at ace level | 90 → 90, 0 | 90 → 87, -3 | 90 → 90, 0 | 90 → 88, -2 |
| weak · partial · 1-2 below | 87 → 88, +2 | **87 → 93, +7** | 87 → 92, +5 | 87 → 90, +3 |
| weak · partial · 3-4 below | 77 → 82, +5 | 77 → 83, +7 | 77 → 80, +3 | 77 → 80, +3 |
| weak · none · at ace level | 75 → 75, 0 | 75 → 78, +3 | **75 → 90, +15** | **75 → 87, +12** |
| weak · none · 1-2 below | **55 → 67, +12** | 55 → 62, +7 | 55 → 63, +8 | **55 → 78, +23** |
| weak · none · 3-4 below | 55 → 58, +3 | 55 → 53, -2 | 55 → 62, +7 | 55 → 65, +10 |

| cell | boss_soft_pair | boss_spread_far | boss_plain |
|---|---|---|---|
| strong · partial · 3-4 below | 95 → 95, 0 | 95 → 93, -2 | 95 → 97, +2 |
| strong · none · at ace level | 98 → 98, 0 | 98 → 98, 0 | 98 → 100, +2 |
| strong · none · 1-2 below | 93 → 98, +5 | 93 → 98, +5 | 93 → 95, +2 |
| strong · none · 3-4 below | 92 → 97, +5 | 92 → 92, 0 | 92 → 97, +5 |
| neutral · full · 1-2 below | 96 → 98, +2 | 96 → 97, +1 | **96 → 99, +3** |
| neutral · full · 3-4 below | 90 → 92, +2 | **90 → 95, +5** | **90 → 98, +8** |
| neutral · partial · at ace level | 96 → 96, 0 | 96 → 98, +2 | **96 → 99, +3** |
| neutral · partial · 1-2 below | 90 → 93, +2 | **90 → 96, +5** | **90 → 99, +9** |
| neutral · partial · 3-4 below | 81 → 85, +4 | **81 → 90, +9** | **81 → 96, +15** |
| neutral · none · at ace level | 94 → 93, -1 | 94 → 96, +2 | 94 → 97, +3 |
| neutral · none · 1-2 below | 88 → 90, +2 | **88 → 94, +6** | **88 → 98, +10** |
| neutral · none · 3-4 below | **79 → 85, +7** | **79 → 86, +8** | **79 → 93, +15** |
| weak · full · 1-2 below | 95 → 98, +3 | 95 → 92, -3 | 95 → 97, +2 |
| weak · full · 3-4 below | **77 → 97, +20** | **77 → 93, +17** | **77 → 95, +18** |
| weak · partial · at ace level | 90 → 95, +5 | 90 → 95, +5 | 90 → 97, +7 |
| weak · partial · 1-2 below | 87 → 93, +7 | 87 → 87, 0 | 87 → 90, +3 |
| weak · partial · 3-4 below | **77 → 87, +10** | 77 → 88, +12 | **77 → 90, +13** |
| weak · none · at ace level | 75 → 85, +10 | **75 → 87, +12** | **75 → 93, +18** |
| weak · none · 1-2 below | **55 → 77, +22** | **55 → 77, +22** | **55 → 87, +32** |
| weak · none · 3-4 below | 55 → 67, +12 | 55 → 63, +8 | **55 → 70, +15** |

## Juan

Measured pooled cells: 27. Outside the band: 11. Too few fights to say: 15. Boss × type cells outside: 23.

| cell | rate | band | points |
|---|---|---|---|
| strong · partial · at ace level | 100 (95–100) | 88–95 | +5 |
| strong · none · at ace level | 94 (86–97) | 75–85 | +9 |
| strong · none · 1-2 below | 90 (81–95) | 60–75 | +15 |
| strong · none · 3-4 below | 79 (69–86) | 35–50 | +29 |
| neutral · none · at ace level | 85 (79–89) | 60–75 | +10 |
| neutral · none · 1-2 below | 83 (78–88) | 45–60 | +23 |
| neutral · none · 3-4 below | 58 (51–64) | 20–35 | +23 |
| weak · partial · 3-4 below | 60 (47–71) | 25–40 | +20 |
| weak · none · at ace level | 72 (59–81) | 40–55 | +17 |
| weak · none · 1-2 below | 57 (44–68) | 25–40 | +17 |
| weak · none · 3-4 below | 42 (30–54) | 0–10 | +32 |

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| advice_one | 18 | 5 | 66 → 16 | 77% | 3 | 0 | 0 |
| advice_no_tm | 18 | 3 | 66 → 26 | 61% | 2 | 0 | 0 |
| boss_spread_near | 27 | 12 | 239 → 113 | 53% | 9 | 0 | 0 |
| boss_own_first_two | 27 | 15 | 239 → 151 | 37% | 8 | 0 | 1 |
| boss_sharp | 27 | 6 | 239 → 152 | 37% | 3 | 0 | 0 |
| catch_later | 27 | 1 | 239 → 237 | 1% | 0 | 0 | 0 |
| catch_earlier | 27 | 1 | 239 → 238 | 1% | 0 | 0 | 0 |
| tms_later | 27 | 0 | 239 → 239 | 0% | 0 | 0 | 0 |
| boss_no_relief | 27 | 3 | 239 → 259 | -8% | 0 | 0 | 1 |
| tm_move_more | 27 | 2 | 239 → 277 | -16% | 0 | 0 | 1 |
| boss_spread_far | 27 | 8 | 239 → 400 | -67% | 0 | 0 | 3 |
| boss_no_items | 27 | 12 | 239 → 438 | -83% | 0 | 0 | 3 |
| boss_one_fewer | 27 | 14 | 239 → 480 | -100% | 0 | 0 | 4 |
| boss_soft_pair | 27 | 23 | 239 → 557 | -133% | 0 | 0 | 5 |
| boss_plain | 27 | 23 | 239 → 700 | -193% | 0 | 0 | 5 |

| cell | advice_one | advice_no_tm | boss_spread_near | boss_own_first_two |
|---|---|---|---|---|
| strong · partial · at ace level | 100 → 98, -2 | 100 → 100, 0 | 100 → 98, -2 | 100 → 100, 0 |
| strong · none · at ace level |  |  | 94 → 96, +2 | 94 → 96, +2 |
| strong · none · 1-2 below |  |  | 90 → 84, -6 | 90 → 92, +2 |
| strong · none · 3-4 below |  |  | 79 → 70, -9 | 79 → 82, +4 |
| neutral · none · at ace level |  |  | **85 → 76, -9** | **85 → 78, -6** |
| neutral · none · 1-2 below |  |  | **83 → 67, -16** | **83 → 75, -8** |
| neutral · none · 3-4 below |  |  | 58 → 51, -7 | 58 → 59, +1 |
| weak · partial · 3-4 below | **60 → 48, -12** | 60 → 50, -10 | **60 → 35, -25** | **60 → 43, -17** |
| weak · none · at ace level |  |  | **72 → 53, -18** | **72 → 53, -18** |
| weak · none · 1-2 below |  |  | 57 → 60, +3 | **57 → 42, -15** |
| weak · none · 3-4 below |  |  | 42 → 33, -8 | **42 → 32, -10** |

| cell | boss_sharp | catch_later | catch_earlier | tms_later |
|---|---|---|---|---|
| strong · partial · at ace level | 100 → 98, -2 | 100 → 98, -2 | 100 → 100, 0 | 100 → 100, 0 |
| strong · none · at ace level | 94 → 95, +1 | 94 → 90, -4 | 94 → 95, +1 | 94 → 94, 0 |
| strong · none · 1-2 below | 90 → 82, -8 | **90 → 82, -8** | 90 → 90, 0 | 90 → 90, 0 |
| strong · none · 3-4 below | **79 → 64, -15** | 79 → 72, -6 | 79 → 78, -1 | 79 → 79, 0 |
| neutral · none · at ace level | 85 → 82, -3 | 85 → 85, 0 | 85 → 85, 0 | 85 → 85, 0 |
| neutral · none · 1-2 below | **83 → 71, -12** | 83 → 81, -2 | 83 → 80, -3 | 83 → 83, 0 |
| neutral · none · 3-4 below | **58 → 49, -9** | 58 → 57, 0 | **58 → 64, +6** | 58 → 58, 0 |
| weak · partial · 3-4 below | 60 → 47, -13 | 60 → 53, -7 | 60 → 57, -3 | 60 → 60, 0 |
| weak · none · at ace level | 72 → 78, +7 | 72 → 77, +5 | 72 → 70, -2 | 72 → 72, 0 |
| weak · none · 1-2 below | 57 → 50, -7 | 57 → 57, 0 | 57 → 60, +3 | 57 → 57, 0 |
| weak · none · 3-4 below | 42 → 32, -10 | 42 → 35, -7 | 42 → 38, -3 | 42 → 42, 0 |

| cell | boss_no_relief | tm_move_more | boss_spread_far | boss_no_items |
|---|---|---|---|---|
| strong · partial · at ace level | 100 → 100, 0 | 100 → 96, -4 | 100 → 99, -1 | 100 → 99, -1 |
| strong · none · at ace level | 94 → 94, 0 | 94 → 92, -1 | 94 → 94, 0 | **94 → 100, +6** |
| strong · none · 1-2 below | 90 → 91, +1 | 90 → 88, -2 | 90 → 86, -4 | 90 → 92, +2 |
| strong · none · 3-4 below | 79 → 79, 0 | 79 → 70, -9 | 79 → 76, -2 | 79 → 80, +1 |
| neutral · none · at ace level | 85 → 87, +2 | 85 → 87, +3 | **85 → 91, +6** | **85 → 92, +8** |
| neutral · none · 1-2 below | 83 → 80, -4 | 83 → 81, -2 | 83 → 85, +2 | 83 → 88, +5 |
| neutral · none · 3-4 below | 58 → 62, +5 | 58 → 65, +7 | **58 → 75, +17** | **58 → 70, +12** |
| weak · partial · 3-4 below | 60 → 58, -2 | 60 → 55, -5 | 60 → 63, +3 | 60 → 70, +10 |
| weak · none · at ace level | **72 → 62, -10** | 72 → 77, +5 | 72 → 83, +12 | **72 → 85, +13** |
| weak · none · 1-2 below | 57 → 62, +5 | 57 → 63, +7 | **57 → 73, +17** | **57 → 80, +23** |
| weak · none · 3-4 below | **42 → 53, +12** | 42 → 42, 0 | 42 → 57, +15 | 42 → 53, +12 |

| cell | boss_one_fewer | boss_soft_pair | boss_plain |
|---|---|---|---|
| strong · partial · at ace level | 100 → 100, 0 | 100 → 100, 0 | 100 → 99, -1 |
| strong · none · at ace level | **94 → 100, +6** | **94 → 100, +6** | **94 → 99, +5** |
| strong · none · 1-2 below | 90 → 95, +5 | **90 → 99, +9** | 90 → 96, +6 |
| strong · none · 3-4 below | **79 → 96, +18** | **79 → 98, +19** | **79 → 96, +18** |
| neutral · none · at ace level | **85 → 93, +8** | **85 → 94, +9** | **85 → 99, +15** |
| neutral · none · 1-2 below | **83 → 90, +6** | **83 → 95, +11** | **83 → 97, +14** |
| neutral · none · 3-4 below | **58 → 75, +17** | **58 → 81, +24** | **58 → 94, +36** |
| weak · partial · 3-4 below | 60 → 62, +2 | **60 → 73, +13** | **60 → 95, +35** |
| weak · none · at ace level | 72 → 83, +12 | **72 → 88, +17** | **72 → 92, +20** |
| weak · none · 1-2 below | **57 → 78, +22** | **57 → 83, +27** | **57 → 100, +43** |
| weak · none · 3-4 below | **42 → 68, +27** | **42 → 55, +13** | **42 → 82, +40** |

## Wally Victory Road

Measured pooled cells: 27. Outside the band: 11. Too few fights to say: 16. Boss × type cells outside: 33.

| cell | rate | band | points |
|---|---|---|---|
| strong · partial · 3-4 below | 91 (85–94) | 65–80 | +11 |
| strong · none · at ace level | 96 (91–98) | 75–85 | +11 |
| strong · none · 1-2 below | 94 (88–97) | 60–75 | +19 |
| strong · none · 3-4 below | 92 (86–96) | 35–50 | +42 |
| neutral · none · 1-2 below | 73 (64–81) | 45–60 | +13 |
| neutral · none · 3-4 below | 58 (48–67) | 20–35 | +23 |
| weak · full · at ace level | 63 (54–71) | 75–85 | -12 |
| weak · full · 3-4 below | 31 (23–40) | 40–60 | -9 |
| weak · none · at ace level | 65 (56–73) | 40–55 | +10 |
| weak · none · 1-2 below | 50 (41–59) | 25–40 | +10 |
| weak · none · 3-4 below | 36 (28–45) | 0–10 | +26 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: boss_soft_pair, catch_later, tms_later.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| boss_spread_near | 27 | 10 | 196 → 141 | 28% | 1 | 1 | 0 |
| advice_no_tm | 18 | 0 | 42 → 33 | 22% | 0 | 0 | 0 |
| advice_one | 18 | 2 | 42 → 38 | 10% | 1 | 0 | 1 |
| boss_own_first_two | 27 | 0 | 196 → 196 | 0% | 0 | 0 | 0 |
| boss_sharp | 27 | 2 | 196 → 196 | -0% | 0 | 0 | 1 |
| boss_no_relief | 27 | 2 | 196 → 199 | -1% | 1 | 0 | 0 |
| catch_earlier | 27 | 1 | 196 → 206 | -5% | 0 | 0 | 0 |
| tm_move_more | 27 | 2 | 196 → 219 | -12% | 0 | 0 | 0 |
| boss_spread_far | 27 | 12 | 196 → 278 | -42% | 2 | 0 | 5 |
| boss_no_items | 27 | 16 | 196 → 352 | -79% | 2 | 1 | 6 |
| boss_one_fewer | 27 | 14 | 196 → 363 | -85% | 2 | 1 | 4 |
| boss_plain | 27 | 25 | 196 → 610 | -211% | 0 | 3 | 10 |

| cell | boss_spread_near | advice_no_tm | advice_one | boss_own_first_two |
|---|---|---|---|---|
| strong · partial · 3-4 below | **91 → 84, -7** | 91 → 89, -1 | 91 → 90, -1 | 91 → 91, 0 |
| strong · none · at ace level | 96 → 91, -4 |  |  | 96 → 96, 0 |
| strong · none · 1-2 below | 94 → 91, -2 |  |  | 94 → 94, 0 |
| strong · none · 3-4 below | **92 → 78, -14** |  |  | 92 → 92, 0 |
| neutral · none · 1-2 below | **73 → 60, -13** |  |  | 73 → 73, 0 |
| neutral · none · 3-4 below | **58 → 44, -14** |  |  | 58 → 58, 0 |
| weak · full · at ace level | 63 → 56, -8 | 63 → 66, +2 | 63 → 71, +8 | 63 → 63, 0 |
| weak · full · 3-4 below | 31 → 32, +1 | 31 → 38, +7 | **31 → 42, +11** | 31 → 31, 0 |
| weak · none · at ace level | **65 → 56, -9** |  |  | 65 → 65, 0 |
| weak · none · 1-2 below | **50 → 42, -8** |  |  | 50 → 50, 0 |
| weak · none · 3-4 below | **36 → 23, -12** |  |  | 36 → 36, 0 |

| cell | boss_sharp | boss_no_relief | catch_earlier | tm_move_more |
|---|---|---|---|---|
| strong · partial · 3-4 below | 91 → 86, -4 | 91 → 93, +2 | 91 → 92, +1 | 91 → 88, -3 |
| strong · none · at ace level | 96 → 95, -1 | 96 → 96, +1 | 96 → 94, -2 | 96 → 94, -2 |
| strong · none · 1-2 below | 94 → 89, -4 | 94 → 93, -1 | 94 → 94, +1 | 94 → 94, 0 |
| strong · none · 3-4 below | **92 → 84, -8** | 92 → 91, -1 | 92 → 91, -1 | 92 → 91, -1 |
| neutral · none · 1-2 below | 73 → 67, -6 | 73 → 66, -7 | 73 → 77, +4 | 73 → 75, +2 |
| neutral · none · 3-4 below | 58 → 54, -4 | 58 → 61, +3 | 58 → 58, 0 | **58 → 69, +11** |
| weak · full · at ace level | 63 → 58, -5 | 63 → 64, +1 | 63 → 60, -3 | 63 → 72, +8 |
| weak · full · 3-4 below | 31 → 31, 0 | **31 → 47, +16** | 31 → 36, +5 | 31 → 38, +8 |
| weak · none · at ace level | 65 → 59, -6 | 65 → 62, -3 | 65 → 64, -1 | 65 → 64, -1 |
| weak · none · 1-2 below | 50 → 48, -2 | 50 → 51, +1 | 50 → 53, +3 | 50 → 58, +8 |
| weak · none · 3-4 below | 36 → 42, +7 | 36 → 37, +1 | 36 → 35, -1 | 36 → 44, +8 |

| cell | boss_spread_far | boss_no_items | boss_one_fewer | boss_plain |
|---|---|---|---|---|
| strong · partial · 3-4 below | 91 → 92, +1 | 91 → 91, +1 | **91 → 96, +6** | **91 → 97, +6** |
| strong · none · at ace level | 96 → 99, +3 | 96 → 97, +1 | 96 → 99, +4 | 96 → 99, +4 |
| strong · none · 1-2 below | 94 → 96, +3 | **94 → 98, +4** | 94 → 97, +4 | **94 → 99, +6** |
| strong · none · 3-4 below | 92 → 91, -1 | 92 → 89, -4 | 92 → 91, -1 | **92 → 100, +8** |
| neutral · none · 1-2 below | 73 → 80, +7 | **73 → 86, +13** | 73 → 80, +7 | **73 → 97, +24** |
| neutral · none · 3-4 below | 58 → 63, +5 | **58 → 77, +19** | **58 → 71, +13** | **58 → 91, +33** |
| weak · full · at ace level | 63 → 69, +6 | **63 → 82, +18** | **63 → 78, +14** | **63 → 94, +31** |
| weak · full · 3-4 below | **31 → 48, +17** | **31 → 61, +30** | **31 → 61, +30** | **31 → 80, +49** |
| weak · none · at ace level | **65 → 74, +9** | **65 → 80, +15** | **65 → 80, +15** | **65 → 92, +27** |
| weak · none · 1-2 below | **50 → 62, +12** | **50 → 72, +22** | **50 → 71, +21** | **50 → 88, +38** |
| weak · none · 3-4 below | 36 → 41, +5 | **36 → 53, +18** | **36 → 62, +27** | **36 → 82, +47** |

## Rival Ever Grande

Measured pooled cells: 27. Outside the band: 13. Too few fights to say: 14. Boss × type cells outside: 40.

| cell | rate | band | points |
|---|---|---|---|
| strong · full · at ace level | 82 (74–88) | 95–100 | -13 |
| strong · full · 1-2 below | 76 (67–83) | 90–97 | -14 |
| strong · full · 3-4 below | 64 (55–72) | 80–90 | -16 |
| strong · partial · at ace level | 78 (70–85) | 88–95 | -10 |
| strong · none · 3-4 below | 62 (53–70) | 35–50 | +12 |
| neutral · full · at ace level | 51 (42–60) | 88–95 | -37 |
| neutral · full · 1-2 below | 51 (42–60) | 80–90 | -29 |
| neutral · full · 3-4 below | 42 (33–51) | 65–80 | -23 |
| neutral · partial · at ace level | 55 (46–64) | 78–88 | -23 |
| neutral · partial · 1-2 below | 50 (41–59) | 68–80 | -18 |
| weak · full · at ace level | 59 (50–68) | 75–85 | -16 |
| weak · partial · at ace level | 50 (41–59) | 60–75 | -10 |
| weak · none · 3-4 below | 28 (20–36) | 0–10 | +18 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: boss_soft_pair, catch_later, tms_later.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| boss_no_items | 27 | 26 | 262 → 175 | 33% | 9 | 1 | 6 |
| boss_spread_far | 27 | 13 | 262 → 197 | 25% | 3 | 0 | 3 |
| boss_one_fewer | 27 | 25 | 262 → 210 | 20% | 6 | 3 | 7 |
| tm_move_more | 27 | 4 | 262 → 233 | 11% | 2 | 0 | 0 |
| advice_no_tm | 18 | 0 | 231 → 230 | 0% | 0 | 0 | 0 |
| boss_own_first_two | 27 | 0 | 262 → 262 | 0% | 0 | 0 | 0 |
| catch_earlier | 27 | 1 | 262 → 270 | -3% | 0 | 0 | 1 |
| boss_no_relief | 27 | 4 | 262 → 274 | -5% | 0 | 0 | 1 |
| advice_one | 18 | 2 | 231 → 254 | -10% | 0 | 0 | 0 |
| boss_sharp | 27 | 3 | 262 → 365 | -39% | 0 | 0 | 1 |
| boss_spread_near | 27 | 15 | 262 → 443 | -69% | 1 | 0 | 2 |
| boss_plain | 27 | 27 | 262 → 459 | -75% | 3 | 14 | 7 |

| cell | boss_no_items | boss_spread_far | boss_one_fewer | tm_move_more |
|---|---|---|---|---|
| strong · full · at ace level | 82 → 85, +3 | 82 → 88, +6 | 82 → 86, +4 | 82 → 85, +3 |
| strong · full · 1-2 below | **76 → 88, +12** | **76 → 84, +8** | **76 → 87, +11** | 76 → 79, +3 |
| strong · full · 3-4 below | **64 → 79, +15** | **64 → 76, +12** | **64 → 77, +12** | 64 → 68, +3 |
| strong · partial · at ace level | **78 → 88, +10** | **78 → 90, +12** | **78 → 91, +12** | 78 → 82, +3 |
| strong · none · 3-4 below | **62 → 79, +18** | **62 → 78, +17** | **62 → 78, +16** | 62 → 68, +6 |
| neutral · full · at ace level | **51 → 79, +28** | **51 → 60, +9** | **51 → 76, +25** | **51 → 68, +17** |
| neutral · full · 1-2 below | **51 → 72, +21** | 51 → 56, +5 | **51 → 69, +18** | 51 → 47, -4 |
| neutral · full · 3-4 below | **42 → 55, +13** | 42 → 43, +2 | **42 → 55, +13** | 42 → 38, -3 |
| neutral · partial · at ace level | **55 → 80, +25** | 55 → 62, +7 | **55 → 78, +23** | 55 → 56, +1 |
| neutral · partial · 1-2 below | **50 → 74, +24** | **50 → 59, +9** | **50 → 69, +19** | 50 → 53, +3 |
| weak · full · at ace level | **59 → 68, +9** | **59 → 68, +9** | **59 → 71, +12** | 59 → 62, +2 |
| weak · partial · at ace level | **50 → 64, +14** | 50 → 54, +4 | **50 → 67, +17** | 50 → 55, +5 |
| weak · none · 3-4 below | **28 → 43, +16** | 28 → 32, +4 | **28 → 41, +13** | 28 → 30, +2 |

| cell | advice_no_tm | boss_own_first_two | catch_earlier | boss_no_relief |
|---|---|---|---|---|
| strong · full · at ace level | 82 → 76, -6 | 82 → 82, 0 | 82 → 78, -3 | 82 → 81, -1 |
| strong · full · 1-2 below | 76 → 78, +2 | 76 → 76, 0 | 76 → 78, +2 | 76 → 79, +3 |
| strong · full · 3-4 below | 64 → 62, -2 | 64 → 64, 0 | 64 → 63, -1 | **64 → 68, +3** |
| strong · partial · at ace level | 78 → 79, +1 | 78 → 78, 0 | 78 → 75, -3 | 78 → 79, +1 |
| strong · none · 3-4 below |  | 62 → 62, 0 | 62 → 58, -3 | 62 → 61, -1 |
| neutral · full · at ace level | 51 → 53, +2 | 51 → 51, 0 | 51 → 53, +2 | **51 → 59, +8** |
| neutral · full · 1-2 below | 51 → 48, -2 | 51 → 51, 0 | 51 → 52, +1 | 51 → 54, +3 |
| neutral · full · 3-4 below | 42 → 35, -7 | 42 → 42, 0 | 42 → 42, +1 | 42 → 36, -6 |
| neutral · partial · at ace level | 55 → 57, +2 | 55 → 55, 0 | 55 → 53, -2 | 55 → 53, -2 |
| neutral · partial · 1-2 below | 50 → 52, +2 | 50 → 50, 0 | 50 → 51, +1 | 50 → 57, +7 |
| weak · full · at ace level | 59 → 60, +1 | 59 → 59, 0 | 59 → 60, +1 | 59 → 58, -2 |
| weak · partial · at ace level | 50 → 50, 0 | 50 → 50, 0 | 50 → 49, -1 | 50 → 46, -4 |
| weak · none · 3-4 below |  | 28 → 28, 0 | 28 → 25, -2 | 28 → 31, +3 |

| cell | advice_one | boss_sharp | boss_spread_near | boss_plain |
|---|---|---|---|---|
| strong · full · at ace level | 82 → 85, +3 | **82 → 73, -8** | **82 → 72, -10** | **82 → 99, +18** |
| strong · full · 1-2 below | 76 → 72, -3 | 76 → 69, -7 | **76 → 66, -10** | **76 → 95, +19** |
| strong · full · 3-4 below | 64 → 66, +2 | 64 → 60, -4 | **64 → 52, -12** | **64 → 94, +30** |
| strong · partial · at ace level | 78 → 82, +3 | 78 → 80, +2 | 78 → 72, -7 | **78 → 98, +20** |
| strong · none · 3-4 below |  | 62 → 62, +1 | 62 → 55, -7 | **62 → 92, +30** |
| neutral · full · at ace level | 51 → 56, +5 | 51 → 59, +8 | 51 → 48, -3 | **51 → 92, +42** |
| neutral · full · 1-2 below | 51 → 49, -2 | 51 → 42, -8 | **51 → 38, -13** | **51 → 91, +40** |
| neutral · full · 3-4 below | 42 → 41, -1 | **42 → 30, -12** | **42 → 22, -19** | **42 → 83, +42** |
| neutral · partial · at ace level | 55 → 60, +5 | 55 → 52, -3 | 55 → 52, -3 | **55 → 92, +37** |
| neutral · partial · 1-2 below | 50 → 51, +1 | 50 → 48, -2 | 50 → 43, -7 | **50 → 87, +37** |
| weak · full · at ace level | 59 → 52, -8 | 59 → 52, -8 | 59 → 52, -8 | **59 → 90, +31** |
| weak · partial · at ace level | 50 → 49, -1 | 50 → 43, -7 | **50 → 39, -11** | **50 → 82, +32** |
| weak · none · 3-4 below |  | 28 → 28, +1 | 28 → 26, -2 | **28 → 70, +42** |

## Sidney

Measured pooled cells: 27. Outside the band: 10. Too few fights to say: 17. Boss × type cells outside: 40.

| cell | rate | band | points |
|---|---|---|---|
| strong · full · at ace level | 90 (83–94) | 95–100 | -5 |
| strong · none · at ace level | 98 (93–99) | 75–85 | +12 |
| strong · none · 1-2 below | 96 (91–98) | 60–75 | +21 |
| strong · none · 3-4 below | 92 (85–95) | 35–50 | +42 |
| neutral · none · at ace level | 88 (83–92) | 60–75 | +13 |
| neutral · none · 1-2 below | 87 (82–91) | 45–60 | +27 |
| neutral · none · 3-4 below | 69 (62–76) | 20–35 | +34 |
| weak · full · at ace level | 53 (41–65) | 75–85 | -22 |
| weak · none · 1-2 below | 65 (52–76) | 25–40 | +25 |
| weak · none · 3-4 below | 48 (36–61) | 0–10 | +38 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: catch_later, tms_later.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| boss_spread_near | 27 | 12 | 266 → 181 | 32% | 3 | 0 | 2 |
| boss_sharp | 27 | 5 | 266 → 219 | 18% | 1 | 0 | 0 |
| advice_one | 18 | 1 | 51 → 46 | 11% | 1 | 0 | 0 |
| boss_no_relief | 27 | 1 | 266 → 256 | 4% | 0 | 0 | 0 |
| catch_earlier | 27 | 1 | 266 → 258 | 3% | 0 | 0 | 0 |
| tm_move_more | 27 | 4 | 266 → 285 | -7% | 1 | 0 | 1 |
| boss_own_first_two | 27 | 2 | 266 → 298 | -12% | 0 | 0 | 1 |
| boss_spread_far | 27 | 6 | 266 → 304 | -14% | 1 | 0 | 2 |
| boss_soft_pair | 27 | 7 | 266 → 340 | -28% | 0 | 0 | 2 |
| boss_one_fewer | 27 | 10 | 266 → 357 | -34% | 2 | 0 | 3 |
| advice_no_tm | 18 | 2 | 51 → 73 | -42% | 0 | 0 | 1 |
| boss_no_items | 27 | 19 | 266 → 402 | -51% | 3 | 0 | 4 |
| boss_plain | 27 | 26 | 266 → 701 | -163% | 1 | 3 | 9 |

| cell | boss_spread_near | boss_sharp | advice_one | boss_no_relief |
|---|---|---|---|---|
| strong · full · at ace level | 90 → 91, +1 | 90 → 92, +2 | **90 → 98, +8** | 90 → 90, 0 |
| strong · none · at ace level | 98 → 94, -3 | **98 → 92, -6** |  | 98 → 98, 0 |
| strong · none · 1-2 below | **96 → 88, -8** | 96 → 90, -6 |  | 96 → 96, 0 |
| strong · none · 3-4 below | **92 → 75, -17** | 92 → 85, -7 |  | 92 → 92, 0 |
| neutral · none · at ace level | **88 → 78, -11** | 88 → 88, -1 |  | 88 → 88, 0 |
| neutral · none · 1-2 below | **87 → 74, -13** | **87 → 78, -9** |  | 87 → 87, 0 |
| neutral · none · 3-4 below | **69 → 57, -13** | 69 → 67, -2 |  | 69 → 69, 0 |
| weak · full · at ace level | 53 → 53, 0 | **53 → 67, +13** | 53 → 60, +7 | 53 → 55, +2 |
| weak · none · 1-2 below | **65 → 45, -20** | 65 → 60, -5 |  | **65 → 58, -7** |
| weak · none · 3-4 below | 48 → 45, -3 | 48 → 48, 0 |  | 48 → 43, -5 |

| cell | catch_earlier | tm_move_more | boss_own_first_two | boss_spread_far |
|---|---|---|---|---|
| strong · full · at ace level | 90 → 90, 0 | 90 → 91, +1 | 90 → 91, +1 | 90 → 95, +5 |
| strong · none · at ace level | 98 → 98, 0 | 98 → 97, -1 | 98 → 98, +1 | 98 → 99, +2 |
| strong · none · 1-2 below | 96 → 95, -1 | **96 → 90, -6** | 96 → 97, +1 | 96 → 99, +3 |
| strong · none · 3-4 below | 92 → 91, -1 | 92 → 88, -4 | 92 → 93, +2 | 92 → 94, +2 |
| neutral · none · at ace level | 88 → 88, -1 | 88 → 88, -1 | 88 → 88, -1 | 88 → 88, 0 |
| neutral · none · 1-2 below | 87 → 86, -1 | 87 → 83, -4 | 87 → 89, +2 | 87 → 87, -1 |
| neutral · none · 3-4 below | 69 → 68, -1 | 69 → 77, +7 | 69 → 74, +5 | 69 → 76, +7 |
| weak · full · at ace level | 53 → 50, -3 | 53 → 55, +2 | 53 → 47, -7 | **53 → 67, +13** |
| weak · none · 1-2 below | 65 → 63, -2 | 65 → 57, -8 | 65 → 55, -10 | 65 → 70, +5 |
| weak · none · 3-4 below | 48 → 48, 0 | 48 → 55, +7 | 48 → 45, -3 | 48 → 58, +10 |

| cell | boss_soft_pair | boss_one_fewer | advice_no_tm | boss_no_items |
|---|---|---|---|---|
| strong · full · at ace level | 90 → 92, +2 | **90 → 96, +6** | 90 → 87, -3 | **90 → 96, +6** |
| strong · none · at ace level | 98 → 98, +1 | 98 → 98, 0 |  | 98 → 99, +2 |
| strong · none · 1-2 below | 96 → 96, 0 | 96 → 93, -2 |  | 96 → 98, +2 |
| strong · none · 3-4 below | 92 → 94, +2 | 92 → 91, -1 |  | 92 → 92, 0 |
| neutral · none · at ace level | 88 → 92, +3 | 88 → 93, +5 |  | **88 → 94, +6** |
| neutral · none · 1-2 below | 87 → 89, +2 | 87 → 93, +6 |  | 87 → 89, +2 |
| neutral · none · 3-4 below | **69 → 82, +12** | **69 → 82, +13** |  | **69 → 82, +12** |
| weak · full · at ace level | 53 → 57, +3 | **53 → 72, +18** | 53 → 53, 0 | **53 → 73, +20** |
| weak · none · 1-2 below | 65 → 67, +2 | 65 → 72, +7 |  | **65 → 78, +13** |
| weak · none · 3-4 below | 48 → 52, +3 | **48 → 63, +15** |  | **48 → 68, +20** |

| cell | boss_plain |
|---|---|
| strong · full · at ace level | **90 → 100, +10** |
| strong · none · at ace level | 98 → 100, +2 |
| strong · none · 1-2 below | **96 → 100, +4** |
| strong · none · 3-4 below | **92 → 98, +7** |
| neutral · none · at ace level | **88 → 99, +11** |
| neutral · none · 1-2 below | **87 → 97, +10** |
| neutral · none · 3-4 below | **69 → 97, +27** |
| weak · full · at ace level | **53 → 97, +43** |
| weak · none · 1-2 below | **65 → 95, +30** |
| weak · none · 3-4 below | **48 → 95, +47** |

## Phoebe

Measured pooled cells: 27. Outside the band: 17. Too few fights to say: 10. Boss × type cells outside: 58.

| cell | rate | band | points |
|---|---|---|---|
| strong · partial · at ace level | 100 (97–100) | 88–95 | +5 |
| strong · partial · 1-2 below | 97 (93–99) | 80–90 | +7 |
| strong · partial · 3-4 below | 94 (88–97) | 65–80 | +14 |
| strong · none · at ace level | 100 (97–100) | 75–85 | +15 |
| strong · none · 1-2 below | 99 (95–100) | 60–75 | +24 |
| strong · none · 3-4 below | 92 (86–96) | 35–50 | +42 |
| neutral · full · 3-4 below | 92 (86–96) | 65–80 | +12 |
| neutral · partial · at ace level | 95 (90–98) | 78–88 | +7 |
| neutral · partial · 1-2 below | 95 (90–98) | 68–80 | +15 |
| neutral · partial · 3-4 below | 89 (82–93) | 50–65 | +24 |
| neutral · none · at ace level | 94 (89–97) | 60–75 | +19 |
| neutral · none · 1-2 below | 95 (90–98) | 45–60 | +35 |
| neutral · none · 3-4 below | 86 (80–91) | 20–35 | +51 |
| weak · full · at ace level | 51 (40–62) | 75–85 | -24 |
| weak · full · 1-2 below | 36 (27–47) | 60–75 | -24 |
| weak · none · 1-2 below | 52 (42–63) | 25–40 | +12 |
| weak · none · 3-4 below | 39 (29–50) | 0–10 | +29 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: catch_later, tms_later.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| advice_one | 18 | 2 | 147 → 103 | 30% | 0 | 0 | 0 |
| boss_soft_pair | 27 | 3 | 376 → 331 | 12% | 0 | 0 | 0 |
| boss_spread_near | 27 | 8 | 376 → 335 | 11% | 1 | 0 | 2 |
| boss_sharp | 27 | 1 | 376 → 337 | 10% | 0 | 0 | 0 |
| tm_move_more | 27 | 2 | 376 → 358 | 5% | 0 | 0 | 0 |
| boss_own_first_two | 27 | 3 | 376 → 367 | 2% | 0 | 0 | 0 |
| catch_earlier | 27 | 0 | 376 → 370 | 2% | 0 | 0 | 0 |
| boss_no_relief | 27 | 1 | 376 → 376 | 0% | 0 | 0 | 0 |
| boss_one_fewer | 27 | 10 | 376 → 389 | -4% | 2 | 0 | 2 |
| boss_spread_far | 27 | 9 | 376 → 414 | -10% | 1 | 0 | 1 |
| advice_no_tm | 18 | 2 | 147 → 165 | -12% | 0 | 0 | 1 |
| boss_no_items | 27 | 14 | 376 → 478 | -27% | 2 | 2 | 3 |
| boss_plain | 27 | 15 | 376 → 521 | -39% | 0 | 4 | 3 |

| cell | advice_one | boss_soft_pair | boss_spread_near | boss_sharp |
|---|---|---|---|---|
| strong · partial · at ace level | 100 → 99, -1 | 100 → 99, -1 | **100 → 96, -4** | 100 → 99, -1 |
| strong · partial · 1-2 below | 97 → 95, -2 | 97 → 96, -1 | 97 → 96, -1 | 97 → 96, -1 |
| strong · partial · 3-4 below | 94 → 91, -3 | **94 → 84, -9** | **94 → 86, -7** | 94 → 93, -1 |
| strong · none · at ace level |  | 100 → 99, -1 | 100 → 98, -2 | 100 → 99, -1 |
| strong · none · 1-2 below |  | 99 → 94, -4 | 99 → 95, -4 | 99 → 100, +1 |
| strong · none · 3-4 below |  | 92 → 88, -4 | 92 → 87, -5 | 92 → 90, -2 |
| neutral · full · 3-4 below | 92 → 91, -1 | 92 → 89, -4 | **92 → 84, -9** | 92 → 91, -1 |
| neutral · partial · at ace level | 95 → 96, +1 | 95 → 94, -1 | 95 → 92, -3 | 95 → 94, -1 |
| neutral · partial · 1-2 below | 95 → 94, -1 | **95 → 89, -6** | 95 → 91, -4 | 95 → 93, -2 |
| neutral · partial · 3-4 below | 89 → 88, -1 | **89 → 80, -9** | 89 → 84, -4 | 89 → 86, -2 |
| neutral · none · at ace level |  | 94 → 91, -3 | 94 → 93, -1 | 94 → 93, -1 |
| neutral · none · 1-2 below |  | 95 → 92, -3 | **95 → 89, -6** | 95 → 91, -4 |
| neutral · none · 3-4 below |  | 86 → 87, +1 | 86 → 85, -1 | 86 → 87, +1 |
| weak · full · at ace level | **51 → 65, +14** | 51 → 50, -1 | 51 → 54, +2 | 51 → 54, +2 |
| weak · full · 1-2 below | **36 → 52, +16** | 36 → 36, 0 | 36 → 36, 0 | **36 → 50, +14** |
| weak · none · 1-2 below |  | 52 → 54, +1 | **52 → 44, -9** | 52 → 50, -2 |
| weak · none · 3-4 below |  | 39 → 40, +1 | 39 → 38, -1 | 39 → 32, -6 |

| cell | tm_move_more | boss_own_first_two | catch_earlier | boss_no_relief |
|---|---|---|---|---|
| strong · partial · at ace level | 100 → 98, -2 | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 |
| strong · partial · 1-2 below | 97 → 98, +1 | 97 → 97, 0 | 97 → 97, 0 | 97 → 97, 0 |
| strong · partial · 3-4 below | 94 → 94, +1 | 94 → 94, 0 | 94 → 94, +1 | 94 → 94, 0 |
| strong · none · at ace level | 100 → 99, -1 | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 |
| strong · none · 1-2 below | 99 → 98, -1 | 99 → 99, 0 | 99 → 97, -1 | 99 → 99, 0 |
| strong · none · 3-4 below | 92 → 91, -1 | 92 → 92, 0 | 92 → 93, +1 | 92 → 92, 0 |
| neutral · full · 3-4 below | 92 → 89, -3 | 92 → 92, 0 | 92 → 92, 0 | 92 → 92, 0 |
| neutral · partial · at ace level | 95 → 96, +1 | 95 → 95, 0 | 95 → 96, +1 | 95 → 95, 0 |
| neutral · partial · 1-2 below | 95 → 96, +1 | 95 → 95, 0 | 95 → 96, +1 | 95 → 95, 0 |
| neutral · partial · 3-4 below | **89 → 94, +6** | 89 → 89, 0 | 89 → 87, -1 | 89 → 89, 0 |
| neutral · none · at ace level | 94 → 94, 0 | 94 → 94, 0 | 94 → 95, +1 | 94 → 94, 0 |
| neutral · none · 1-2 below | 95 → 94, -1 | 95 → 95, 0 | 95 → 95, 0 | 95 → 95, 0 |
| neutral · none · 3-4 below | 86 → 90, +4 | 86 → 86, 0 | 86 → 85, -1 | 86 → 86, 0 |
| weak · full · at ace level | 51 → 62, +11 | **51 → 64, +12** | 51 → 52, +1 | **51 → 56, +5** |
| weak · full · 1-2 below | **36 → 51, +15** | **36 → 48, +11** | 36 → 40, +4 | 36 → 38, +1 |
| weak · none · 1-2 below | 52 → 52, 0 | 52 → 51, -1 | 52 → 51, -1 | 52 → 51, -1 |
| weak · none · 3-4 below | 39 → 42, +4 | 39 → 44, +5 | 39 → 36, -2 | 39 → 39, 0 |

| cell | boss_one_fewer | boss_spread_far | advice_no_tm | boss_no_items |
|---|---|---|---|---|
| strong · partial · at ace level | 100 → 98, -2 | 100 → 100, 0 | 100 → 100, 0 | 100 → 99, -1 |
| strong · partial · 1-2 below | 97 → 99, +1 | 97 → 99, +1 | 97 → 96, -1 | 97 → 99, +1 |
| strong · partial · 3-4 below | **94 → 98, +4** | 94 → 95, +1 | 94 → 95, +1 | 94 → 97, +4 |
| strong · none · at ace level | 100 → 99, -1 | 100 → 99, -1 |  | 100 → 100, 0 |
| strong · none · 1-2 below | 99 → 100, +1 | 99 → 99, +1 |  | 99 → 100, +1 |
| strong · none · 3-4 below | **92 → 97, +5** | **92 → 97, +5** |  | **92 → 99, +6** |
| neutral · full · 3-4 below | 92 → 91, -1 | 92 → 94, +1 | 92 → 89, -3 | **92 → 98, +6** |
| neutral · partial · at ace level | 95 → 96, +1 | 95 → 96, +1 | 95 → 94, -1 | 95 → 97, +2 |
| neutral · partial · 1-2 below | 95 → 94, -1 | 95 → 95, 0 | **95 → 92, -3** | 95 → 94, -1 |
| neutral · partial · 3-4 below | 89 → 92, +4 | 89 → 94, +5 | 89 → 86, -3 | 89 → 91, +2 |
| neutral · none · at ace level | 94 → 98, +4 | 94 → 98, +4 |  | 94 → 97, +3 |
| neutral · none · 1-2 below | 95 → 97, +2 | 95 → 98, +3 |  | 95 → 98, +3 |
| neutral · none · 3-4 below | **86 → 93, +6** | **86 → 96, +9** |  | **86 → 96, +9** |
| weak · full · at ace level | **51 → 74, +22** | **51 → 62, +11** | 51 → 44, -8 | **51 → 82, +31** |
| weak · full · 1-2 below | **36 → 60, +24** | **36 → 51, +15** | 36 → 34, -2 | **36 → 69, +32** |
| weak · none · 1-2 below | 52 → 60, +8 | 52 → 60, +8 |  | **52 → 79, +26** |
| weak · none · 3-4 below | **39 → 56, +18** | 39 → 45, +6 |  | **39 → 64, +25** |

| cell | boss_plain |
|---|---|
| strong · partial · at ace level | 100 → 100, 0 |
| strong · partial · 1-2 below | 97 → 98, +1 |
| strong · partial · 3-4 below | 94 → 98, +4 |
| strong · none · at ace level | 100 → 100, 0 |
| strong · none · 1-2 below | 99 → 99, +1 |
| strong · none · 3-4 below | **92 → 98, +6** |
| neutral · full · 3-4 below | **92 → 99, +6** |
| neutral · partial · at ace level | 95 → 99, +4 |
| neutral · partial · 1-2 below | 95 → 96, +1 |
| neutral · partial · 3-4 below | 89 → 91, +3 |
| neutral · none · at ace level | 94 → 98, +4 |
| neutral · none · 1-2 below | **95 → 99, +4** |
| neutral · none · 3-4 below | **86 → 98, +11** |
| weak · full · at ace level | **51 → 89, +38** |
| weak · full · 1-2 below | **36 → 85, +49** |
| weak · none · 1-2 below | **52 → 74, +21** |
| weak · none · 3-4 below | **39 → 66, +28** |

## Glacia

Measured pooled cells: 27. Outside the band: 18. Too few fights to say: 9. Boss × type cells outside: 62.

| cell | rate | band | points |
|---|---|---|---|
| strong · full · 3-4 below | 98 (91–99) | 80–90 | +8 |
| strong · partial · at ace level | 100 (95–100) | 88–95 | +5 |
| strong · partial · 1-2 below | 100 (95–100) | 80–90 | +10 |
| strong · partial · 3-4 below | 100 (95–100) | 65–80 | +20 |
| strong · none · at ace level | 100 (95–100) | 75–85 | +15 |
| strong · none · 1-2 below | 100 (95–100) | 60–75 | +25 |
| strong · none · 3-4 below | 100 (95–100) | 35–50 | +50 |
| neutral · partial · at ace level | 98 (95–99) | 78–88 | +10 |
| neutral · partial · 1-2 below | 95 (91–97) | 68–80 | +15 |
| neutral · partial · 3-4 below | 89 (84–93) | 50–65 | +24 |
| neutral · none · at ace level | 95 (91–97) | 60–75 | +20 |
| neutral · none · 1-2 below | 89 (84–92) | 45–60 | +29 |
| neutral · none · 3-4 below | 79 (73–84) | 20–35 | +44 |
| weak · partial · 1-2 below | 73 (61–83) | 45–60 | +13 |
| weak · partial · 3-4 below | 57 (44–68) | 25–40 | +17 |
| weak · none · at ace level | 80 (68–88) | 40–55 | +25 |
| weak · none · 1-2 below | 57 (44–68) | 25–40 | +17 |
| weak · none · 3-4 below | 60 (47–71) | 0–10 | +50 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: catch_later, tms_later.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| boss_spread_near | 27 | 6 | 419 → 314 | 25% | 1 | 0 | 0 |
| advice_no_tm | 18 | 3 | 146 → 111 | 24% | 1 | 0 | 0 |
| advice_one | 18 | 2 | 146 → 121 | 17% | 0 | 0 | 0 |
| boss_sharp | 27 | 6 | 419 → 395 | 6% | 0 | 0 | 0 |
| catch_earlier | 27 | 1 | 419 → 414 | 1% | 0 | 0 | 0 |
| tm_move_more | 27 | 2 | 419 → 415 | 1% | 0 | 0 | 0 |
| boss_no_relief | 27 | 0 | 419 → 423 | -1% | 0 | 0 | 0 |
| boss_own_first_two | 27 | 1 | 419 → 463 | -10% | 0 | 0 | 0 |
| boss_soft_pair | 27 | 4 | 419 → 464 | -11% | 0 | 0 | 0 |
| boss_spread_far | 27 | 2 | 419 → 489 | -17% | 0 | 0 | 0 |
| boss_one_fewer | 27 | 7 | 419 → 551 | -32% | 0 | 0 | 1 |
| boss_no_items | 27 | 17 | 419 → 606 | -45% | 0 | 0 | 1 |
| boss_plain | 27 | 18 | 419 → 725 | -73% | 0 | 0 | 1 |

| cell | boss_spread_near | advice_no_tm | advice_one | boss_sharp |
|---|---|---|---|---|
| strong · full · 3-4 below | 98 → 95, -2 | 98 → 95, -2 | 98 → 99, +1 | 98 → 99, +1 |
| strong · partial · at ace level | 100 → 98, -2 | 100 → 100, 0 | 100 → 100, 0 | 100 → 96, -4 |
| strong · partial · 1-2 below | 100 → 98, -2 | 100 → 100, 0 | 100 → 99, -1 | **100 → 94, -6** |
| strong · partial · 3-4 below | **100 → 95, -5** | 100 → 100, 0 | 100 → 100, 0 | **100 → 95, -5** |
| strong · none · at ace level | 100 → 100, 0 |  |  | 100 → 98, -2 |
| strong · none · 1-2 below | 100 → 100, 0 |  |  | 100 → 98, -2 |
| strong · none · 3-4 below | **100 → 92, -8** |  |  | **100 → 95, -5** |
| neutral · partial · at ace level | **98 → 94, -4** | 98 → 96, -2 | **98 → 95, -3** | **98 → 93, -5** |
| neutral · partial · 1-2 below | 95 → 92, -3 | **95 → 91, -4** | 95 → 93, -2 | 95 → 92, -3 |
| neutral · partial · 3-4 below | **89 → 79, -10** | **89 → 82, -7** | **89 → 84, -5** | **89 → 81, -8** |
| neutral · none · at ace level | 95 → 90, -4 |  |  | 95 → 93, -2 |
| neutral · none · 1-2 below | 89 → 85, -3 |  |  | 89 → 86, -3 |
| neutral · none · 3-4 below | 79 → 75, -3 |  |  | 79 → 80, +1 |
| weak · partial · 1-2 below | **73 → 55, -18** | 73 → 72, -2 | 73 → 62, -12 | 73 → 73, 0 |
| weak · partial · 3-4 below | 57 → 52, -5 | 57 → 55, -2 | 57 → 57, 0 | 57 → 65, +8 |
| weak · none · at ace level | 80 → 70, -10 |  |  | 80 → 72, -8 |
| weak · none · 1-2 below | 57 → 57, 0 |  |  | **57 → 72, +15** |
| weak · none · 3-4 below | **60 → 40, -20** |  |  | 60 → 62, +2 |

| cell | catch_earlier | tm_move_more | boss_no_relief | boss_own_first_two |
|---|---|---|---|---|
| strong · full · 3-4 below | 98 → 96, -1 | 98 → 96, -1 | 98 → 98, 0 | 98 → 100, +2 |
| strong · partial · at ace level | 100 → 99, -1 | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 |
| strong · partial · 1-2 below | 100 → 100, 0 | 100 → 96, -4 | 100 → 100, 0 | 100 → 100, 0 |
| strong · partial · 3-4 below | 100 → 99, -1 | **100 → 94, -6** | 100 → 100, 0 | 100 → 99, -1 |
| strong · none · at ace level | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 |
| strong · none · 1-2 below | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 |
| strong · none · 3-4 below | 100 → 100, 0 | **100 → 94, -6** | 100 → 100, 0 | 100 → 100, 0 |
| neutral · partial · at ace level | **98 → 95, -3** | 98 → 95, -3 | 98 → 98, 0 | 98 → 97, -1 |
| neutral · partial · 1-2 below | 95 → 94, -1 | 95 → 91, -4 | 95 → 94, -1 | 95 → 92, -3 |
| neutral · partial · 3-4 below | 89 → 90, 0 | 89 → 89, 0 | 89 → 92, +3 | 89 → 88, -1 |
| neutral · none · at ace level | 95 → 94, -1 | 95 → 94, 0 | 95 → 95, 0 | 95 → 96, +1 |
| neutral · none · 1-2 below | 89 → 90, +1 | 89 → 91, +2 | 89 → 90, +1 | 89 → 90, +1 |
| neutral · none · 3-4 below | 79 → 79, 0 | 79 → 82, +3 | 79 → 81, +3 | 79 → 77, -1 |
| weak · partial · 1-2 below | 73 → 73, 0 | 73 → 72, -2 | 73 → 72, -2 | 73 → 78, +5 |
| weak · partial · 3-4 below | 57 → 57, 0 | 57 → 65, +8 | 57 → 60, +3 | 57 → 65, +8 |
| weak · none · at ace level | 80 → 80, 0 | 80 → 80, 0 | 80 → 80, 0 | 80 → 77, -3 |
| weak · none · 1-2 below | 57 → 55, -2 | 57 → 67, +10 | 57 → 58, +2 | **57 → 75, +18** |
| weak · none · 3-4 below | 60 → 60, 0 | 60 → 50, -10 | 60 → 55, -5 | 60 → 68, +8 |

| cell | boss_soft_pair | boss_spread_far | boss_one_fewer | boss_no_items |
|---|---|---|---|---|
| strong · full · 3-4 below | 98 → 98, 0 | 98 → 99, +1 | 98 → 99, +1 | 98 → 98, 0 |
| strong · partial · at ace level | 100 → 100, 0 | 100 → 100, 0 | 100 → 99, -1 | 100 → 100, 0 |
| strong · partial · 1-2 below | 100 → 100, 0 | 100 → 100, 0 | 100 → 99, -1 | 100 → 100, 0 |
| strong · partial · 3-4 below | 100 → 100, 0 | 100 → 100, 0 | 100 → 98, -2 | 100 → 100, 0 |
| strong · none · at ace level | 100 → 100, 0 | 100 → 100, 0 | 100 → 99, -1 | 100 → 100, 0 |
| strong · none · 1-2 below | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 |
| strong · none · 3-4 below | 100 → 100, 0 | 100 → 100, 0 | 100 → 98, -2 | 100 → 100, 0 |
| neutral · partial · at ace level | **98 → 95, -3** | 98 → 99, 0 | 98 → 99, 0 | **98 → 100, +2** |
| neutral · partial · 1-2 below | 95 → 96, +1 | 95 → 97, +2 | 95 → 96, +1 | **95 → 99, +4** |
| neutral · partial · 3-4 below | 89 → 91, +2 | 89 → 90, +1 | **89 → 95, +5** | **89 → 98, +9** |
| neutral · none · at ace level | 95 → 95, 0 | 95 → 97, +2 | 95 → 97, +2 | **95 → 98, +4** |
| neutral · none · 1-2 below | 89 → 91, +2 | 89 → 93, +4 | **89 → 94, +5** | **89 → 94, +5** |
| neutral · none · 3-4 below | 79 → 82, +3 | **79 → 86, +8** | **79 → 87, +9** | **79 → 90, +11** |
| weak · partial · 1-2 below | 73 → 75, +2 | 73 → 73, 0 | **73 → 87, +13** | 73 → 82, +8 |
| weak · partial · 3-4 below | **57 → 63, +7** | 57 → 65, +8 | 57 → 70, +13 | **57 → 77, +20** |
| weak · none · at ace level | 80 → 82, +2 | 80 → 80, 0 | 80 → 82, +2 | **80 → 88, +8** |
| weak · none · 1-2 below | **57 → 63, +7** | **57 → 75, +18** | **57 → 80, +23** | **57 → 77, +20** |
| weak · none · 3-4 below | 60 → 65, +5 | 60 → 67, +7 | 60 → 68, +8 | **60 → 77, +17** |

| cell | boss_plain |
|---|---|
| strong · full · 3-4 below | 98 → 99, +1 |
| strong · partial · at ace level | 100 → 100, 0 |
| strong · partial · 1-2 below | 100 → 100, 0 |
| strong · partial · 3-4 below | 100 → 100, 0 |
| strong · none · at ace level | 100 → 100, 0 |
| strong · none · 1-2 below | 100 → 100, 0 |
| strong · none · 3-4 below | 100 → 100, 0 |
| neutral · partial · at ace level | **98 → 100, +2** |
| neutral · partial · 1-2 below | **95 → 100, +5** |
| neutral · partial · 3-4 below | **89 → 97, +8** |
| neutral · none · at ace level | **95 → 100, +5** |
| neutral · none · 1-2 below | **89 → 99, +10** |
| neutral · none · 3-4 below | **79 → 96, +17** |
| weak · partial · 1-2 below | **73 → 98, +25** |
| weak · partial · 3-4 below | **57 → 93, +37** |
| weak · none · at ace level | **80 → 93, +13** |
| weak · none · 1-2 below | **57 → 95, +38** |
| weak · none · 3-4 below | **60 → 90, +30** |

## Drake

Measured pooled cells: 27. Outside the band: 17. Too few fights to say: 10. Boss × type cells outside: 47.

| cell | rate | band | points |
|---|---|---|---|
| strong · partial · at ace level | 99 (96–100) | 88–95 | +4 |
| strong · partial · 1-2 below | 98 (94–99) | 80–90 | +8 |
| strong · partial · 3-4 below | 91 (86–95) | 65–80 | +11 |
| strong · none · at ace level | 99 (95–100) | 75–85 | +14 |
| strong · none · 1-2 below | 97 (93–99) | 60–75 | +22 |
| strong · none · 3-4 below | 94 (88–97) | 35–50 | +44 |
| neutral · full · at ace level | 81 (72–87) | 88–95 | -7 |
| neutral · full · 1-2 below | 68 (58–76) | 80–90 | -12 |
| neutral · partial · 3-4 below | 76 (67–83) | 50–65 | +11 |
| neutral · none · at ace level | 91 (84–95) | 60–75 | +16 |
| neutral · none · 1-2 below | 80 (71–87) | 45–60 | +20 |
| neutral · none · 3-4 below | 77 (68–84) | 20–35 | +42 |
| weak · partial · 1-2 below | 73 (65–80) | 45–60 | +13 |
| weak · partial · 3-4 below | 54 (45–63) | 25–40 | +14 |
| weak · none · at ace level | 71 (62–78) | 40–55 | +16 |
| weak · none · 1-2 below | 63 (54–71) | 25–40 | +23 |
| weak · none · 3-4 below | 48 (39–56) | 0–10 | +38 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: catch_later, tms_later.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| advice_one | 18 | 4 | 90 → 53 | 41% | 2 | 0 | 1 |
| boss_no_relief | 27 | 21 | 324 → 230 | 29% | 5 | 1 | 4 |
| boss_spread_near | 27 | 9 | 326 → 257 | 21% | 2 | 0 | 2 |
| tm_move_more | 27 | 5 | 324 → 283 | 13% | 1 | 0 | 0 |
| boss_own_first_two | 27 | 4 | 324 → 292 | 10% | 0 | 0 | 1 |
| boss_soft_pair | 27 | 5 | 324 → 302 | 7% | 0 | 0 | 0 |
| boss_sharp | 27 | 2 | 324 → 306 | 6% | 0 | 0 | 0 |
| catch_earlier | 27 | 1 | 324 → 318 | 2% | 0 | 0 | 0 |
| advice_no_tm | 18 | 1 | 90 → 90 | 0% | 0 | 0 | 1 |
| boss_spread_far | 27 | 5 | 324 → 384 | -19% | 0 | 0 | 0 |
| boss_one_fewer | 27 | 9 | 324 → 400 | -24% | 1 | 0 | 3 |
| boss_no_items | 27 | 17 | 324 → 514 | -59% | 2 | 0 | 5 |
| boss_plain | 27 | 21 | 324 → 663 | -105% | 0 | 2 | 5 |

| cell | advice_one | boss_no_relief | boss_spread_near | tm_move_more |
|---|---|---|---|---|
| strong · partial · at ace level | 99 → 98, -1 | **99 → 93, -6** | 99 → 97, -2 | 99 → 99, -1 |
| strong · partial · 1-2 below | 98 → 99, +1 | **98 → 93, -5** | 98 → 96, -2 | **98 → 95, -3** |
| strong · partial · 3-4 below | 91 → 91, 0 | **91 → 78, -14** | 91 → 91, -1 | 91 → 92, +1 |
| strong · none · at ace level |  | **99 → 94, -4** | 99 → 96, -2 | 99 → 97, -1 |
| strong · none · 1-2 below |  | **97 → 91, -6** | 97 → 97, 0 | 97 → 95, -2 |
| strong · none · 3-4 below |  | **94 → 81, -13** | 94 → 94, 0 | 94 → 91, -2 |
| neutral · full · at ace level | 81 → 87, +6 | **81 → 67, -14** | **81 → 70, -11** | 81 → 85, +4 |
| neutral · full · 1-2 below | **68 → 88, +20** | **68 → 57, -11** | 68 → 68, 0 | **68 → 79, +11** |
| neutral · partial · 3-4 below | 76 → 70, -6 | **76 → 58, -18** | **76 → 57, -19** | **76 → 63, -13** |
| neutral · none · at ace level |  | **91 → 75, -16** | 91 → 85, -6 | 91 → 92, +1 |
| neutral · none · 1-2 below |  | **80 → 65, -15** | 80 → 80, 0 | 80 → 79, -1 |
| neutral · none · 3-4 below |  | **77 → 61, -16** | **77 → 58, -19** | **77 → 63, -14** |
| weak · partial · 1-2 below | 73 → 67, -7 | 73 → 68, -6 | **73 → 56, -18** | 73 → 72, -1 |
| weak · partial · 3-4 below | **54 → 46, -8** | **54 → 42, -12** | 54 → 48, -7 | 54 → 53, -1 |
| weak · none · at ace level |  | **71 → 59, -12** | **73 → 63, -10** | 71 → 72, +2 |
| weak · none · 1-2 below |  | 63 → 59, -4 | **63 → 52, -11** | 63 → 62, -1 |
| weak · none · 3-4 below |  | 48 → 39, -8 | **48 → 38, -10** | 48 → 52, +4 |

| cell | boss_own_first_two | boss_soft_pair | boss_sharp | catch_earlier |
|---|---|---|---|---|
| strong · partial · at ace level | 99 → 99, 0 | 99 → 98, -1 | 99 → 99, 0 | 99 → 99, 0 |
| strong · partial · 1-2 below | 98 → 99, +1 | 98 → 96, -2 | 98 → 97, -1 | 98 → 98, 0 |
| strong · partial · 3-4 below | 91 → 93, +1 | 91 → 89, -3 | 91 → 89, -3 | 91 → 93, +1 |
| strong · none · at ace level | 99 → 98, -1 | 99 → 99, +1 | 99 → 99, 0 | 99 → 98, -1 |
| strong · none · 1-2 below | 97 → 98, +1 | 97 → 96, -1 | 97 → 96, -1 | 97 → 97, 0 |
| strong · none · 3-4 below | 94 → 94, +1 | 94 → 90, -4 | 94 → 94, +1 | 94 → 93, -1 |
| neutral · full · at ace level | 81 → 82, +1 | 81 → 79, -2 | 81 → 81, 0 | 81 → 81, 0 |
| neutral · full · 1-2 below | 68 → 67, -1 | 68 → 72, +4 | **68 → 77, +9** | 68 → 70, +2 |
| neutral · partial · 3-4 below | 76 → 71, -5 | **76 → 67, -9** | 76 → 71, -5 | 76 → 77, +1 |
| neutral · none · at ace level | **91 → 85, -6** | **91 → 84, -7** | 91 → 91, 0 | 91 → 91, 0 |
| neutral · none · 1-2 below | **80 → 70, -10** | 80 → 74, -6 | 80 → 81, +1 | 80 → 82, +2 |
| neutral · none · 3-4 below | 77 → 71, -6 | **77 → 62, -15** | 77 → 74, -3 | 77 → 79, +2 |
| weak · partial · 1-2 below | 73 → 71, -2 | 73 → 70, -3 | 73 → 71, -2 | 73 → 72, -2 |
| weak · partial · 3-4 below | 54 → 54, 0 | 54 → 57, +2 | 54 → 57, +2 | **54 → 51, -3** |
| weak · none · at ace level | 71 → 70, -1 | 71 → 70, -1 | 71 → 68, -2 | 71 → 70, -1 |
| weak · none · 1-2 below | 63 → 61, -2 | 63 → 67, +3 | **63 → 72, +9** | 63 → 62, -1 |
| weak · none · 3-4 below | **48 → 42, -5** | **48 → 58, +11** | 48 → 45, -2 | 48 → 50, +2 |

| cell | advice_no_tm | boss_spread_far | boss_one_fewer | boss_no_items |
|---|---|---|---|---|
| strong · partial · at ace level | 99 → 97, -2 | 99 → 99, -1 | 99 → 100, +1 | 99 → 99, 0 |
| strong · partial · 1-2 below | 98 → 98, 0 | 98 → 98, 0 | 98 → 99, +1 | 98 → 99, +1 |
| strong · partial · 3-4 below | 91 → 91, 0 | 91 → 94, +3 | 91 → 94, +2 | **91 → 97, +6** |
| strong · none · at ace level |  | 99 → 99, 0 | 99 → 99, +1 | 99 → 99, +1 |
| strong · none · 1-2 below |  | 97 → 99, +2 | 97 → 96, -1 | 97 → 99, +2 |
| strong · none · 3-4 below |  | 94 → 96, +3 | 94 → 96, +2 | 94 → 97, +4 |
| neutral · full · at ace level | 81 → 82, +1 | 81 → 87, +6 | 81 → 87, +6 | **81 → 91, +10** |
| neutral · full · 1-2 below | 68 → 75, +7 | **68 → 79, +11** | **68 → 86, +18** | **68 → 85, +17** |
| neutral · partial · 3-4 below | 76 → 76, 0 | 76 → 72, -4 | 76 → 73, -3 | 76 → 83, +7 |
| neutral · none · at ace level |  | 91 → 90, -1 | 91 → 89, -2 | 91 → 94, +3 |
| neutral · none · 1-2 below |  | **80 → 89, +9** | 80 → 83, +3 | **80 → 96, +16** |
| neutral · none · 3-4 below |  | 77 → 76, -1 | 77 → 76, -1 | **77 → 88, +11** |
| weak · partial · 1-2 below | 73 → 78, +5 | 73 → 77, +3 | 73 → 73, 0 | 73 → 78, +5 |
| weak · partial · 3-4 below | 54 → 53, -1 | 54 → 60, +6 | **54 → 72, +18** | **54 → 79, +25** |
| weak · none · at ace level |  | 71 → 78, +7 | 71 → 79, +8 | **71 → 83, +12** |
| weak · none · 1-2 below |  | **63 → 77, +13** | 63 → 67, +3 | **63 → 80, +17** |
| weak · none · 3-4 below |  | **48 → 62, +15** | **48 → 58, +10** | **48 → 67, +19** |

| cell | boss_plain |
|---|---|
| strong · partial · at ace level | 99 → 99, 0 |
| strong · partial · 1-2 below | 98 → 99, +1 |
| strong · partial · 3-4 below | **91 → 99, +7** |
| strong · none · at ace level | 99 → 99, +1 |
| strong · none · 1-2 below | 97 → 98, +1 |
| strong · none · 3-4 below | 94 → 96, +2 |
| neutral · full · at ace level | **81 → 97, +16** |
| neutral · full · 1-2 below | **68 → 97, +29** |
| neutral · partial · 3-4 below | **76 → 92, +16** |
| neutral · none · at ace level | **91 → 99, +8** |
| neutral · none · 1-2 below | **80 → 99, +19** |
| neutral · none · 3-4 below | **77 → 95, +18** |
| weak · partial · 1-2 below | **73 → 95, +22** |
| weak · partial · 3-4 below | **54 → 92, +38** |
| weak · none · at ace level | **71 → 92, +21** |
| weak · none · 1-2 below | **63 → 95, +32** |
| weak · none · 3-4 below | **48 → 87, +39** |

## Wallace

Measured pooled cells: 27. Outside the band: 12. Too few fights to say: 14. Boss × type cells outside: 42.

| cell | rate | band | points |
|---|---|---|---|
| strong · partial · 3-4 below | 92 (86–96) | 65–80 | +12 |
| strong · none · at ace level | 94 (88–97) | 75–85 | +9 |
| strong · none · 1-2 below | 92 (86–96) | 60–75 | +18 |
| strong · none · 3-4 below | 91 (84–95) | 35–50 | +41 |
| neutral · partial · 3-4 below | 75 (67–81) | 50–65 | +10 |
| neutral · none · at ace level | 89 (82–93) | 60–75 | +14 |
| neutral · none · 1-2 below | 86 (79–91) | 45–60 | +26 |
| neutral · none · 3-4 below | 64 (55–71) | 20–35 | +29 |
| weak · partial · 3-4 below | 52 (42–62) | 25–40 | +12 |
| weak · none · at ace level | 76 (67–83) | 40–55 | +21 |
| weak · none · 1-2 below | 60 (50–69) | 25–40 | +20 |
| weak · none · 3-4 below | 44 (35–54) | 0–10 | +34 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: catch_later, tms_later.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| boss_no_relief | 27 | 14 | 282 → 114 | 59% | 6 | 1 | 0 |
| boss_spread_near | 27 | 15 | 282 → 133 | 53% | 7 | 0 | 0 |
| advice_no_tm | 18 | 5 | 71 → 36 | 49% | 3 | 0 | 0 |
| advice_one | 18 | 0 | 71 → 51 | 28% | 0 | 0 | 0 |
| boss_own_first_two | 27 | 7 | 282 → 223 | 21% | 2 | 0 | 0 |
| tm_move_more | 27 | 1 | 282 → 267 | 5% | 1 | 0 | 0 |
| catch_earlier | 27 | 1 | 282 → 275 | 3% | 0 | 0 | 0 |
| boss_sharp | 27 | 0 | 282 → 282 | 0% | 0 | 0 | 0 |
| boss_soft_pair | 27 | 4 | 282 → 399 | -42% | 0 | 0 | 1 |
| boss_spread_far | 27 | 11 | 282 → 440 | -56% | 0 | 1 | 4 |
| boss_one_fewer | 27 | 13 | 282 → 450 | -59% | 1 | 0 | 4 |
| boss_no_items | 27 | 19 | 282 → 502 | -78% | 0 | 1 | 5 |
| boss_plain | 27 | 26 | 282 → 696 | -147% | 0 | 1 | 5 |

| cell | boss_no_relief | boss_spread_near | advice_no_tm | advice_one |
|---|---|---|---|---|
| strong · partial · 3-4 below | **92 → 77, -16** | **92 → 84, -8** | 92 → 89, -3 | 92 → 89, -3 |
| strong · none · at ace level | 94 → 92, -2 | 94 → 90, -4 |  |  |
| strong · none · 1-2 below | **92 → 86, -7** | 92 → 88, -4 |  |  |
| strong · none · 3-4 below | **91 → 76, -15** | **91 → 80, -11** |  |  |
| neutral · partial · 3-4 below | **75 → 60, -15** | **75 → 65, -10** | 75 → 74, -1 | 75 → 70, -5 |
| neutral · none · at ace level | **89 → 71, -18** | **89 → 79, -9** |  |  |
| neutral · none · 1-2 below | **86 → 64, -22** | **86 → 76, -10** |  |  |
| neutral · none · 3-4 below | **64 → 47, -16** | 64 → 57, -6 |  |  |
| weak · partial · 3-4 below | 52 → 45, -7 | **52 → 38, -14** | **52 → 46, -6** | 52 → 51, -1 |
| weak · none · at ace level | **76 → 64, -12** | **76 → 64, -12** |  |  |
| weak · none · 1-2 below | **60 → 49, -11** | **60 → 46, -14** |  |  |
| weak · none · 3-4 below | 44 → 35, -9 | **44 → 29, -15** |  |  |

| cell | boss_own_first_two | tm_move_more | catch_earlier | boss_sharp |
|---|---|---|---|---|
| strong · partial · 3-4 below | 92 → 92, 0 | 92 → 92, -1 | 92 → 92, 0 | 92 → 92, 0 |
| strong · none · at ace level | 94 → 94, 0 | 94 → 97, +2 | 94 → 96, +2 | 94 → 94, 0 |
| strong · none · 1-2 below | 92 → 92, 0 | 92 → 98, +5 | 92 → 92, -1 | 92 → 92, 0 |
| strong · none · 3-4 below | 91 → 91, 0 | 91 → 91, 0 | 91 → 92, +1 | 91 → 91, 0 |
| neutral · partial · 3-4 below | **75 → 67, -8** | 75 → 73, -2 | 75 → 74, -1 | 75 → 75, 0 |
| neutral · none · at ace level | **89 → 81, -8** | 89 → 90, +1 | 89 → 84, -4 | 89 → 89, 0 |
| neutral · none · 1-2 below | **86 → 76, -9** | 86 → 80, -6 | **86 → 77, -9** | 86 → 86, 0 |
| neutral · none · 3-4 below | **64 → 49, -15** | 64 → 68, +5 | 64 → 61, -3 | 64 → 64, 0 |
| weak · partial · 3-4 below | 52 → 49, -3 | 52 → 48, -4 | 52 → 51, -1 | 52 → 52, 0 |
| weak · none · at ace level | 76 → 75, -1 | 76 → 67, -9 | 76 → 78, +2 | 76 → 76, 0 |
| weak · none · 1-2 below | 60 → 61, +1 | 60 → 58, -2 | 60 → 62, +2 | 60 → 60, 0 |
| weak · none · 3-4 below | 44 → 44, 0 | 44 → 47, +3 | 44 → 46, +2 | 44 → 44, 0 |

| cell | boss_soft_pair | boss_spread_far | boss_one_fewer | boss_no_items |
|---|---|---|---|---|
| strong · partial · 3-4 below | 92 → 92, 0 | 92 → 89, -3 | 92 → 97, +4 | 92 → 97, +4 |
| strong · none · at ace level | 94 → 98, +4 | 94 → 97, +2 | **94 → 99, +5** | 94 → 98, +4 |
| strong · none · 1-2 below | 92 → 96, +3 | 92 → 97, +4 | 92 → 96, +3 | **92 → 98, +6** |
| strong · none · 3-4 below | 91 → 95, +4 | 91 → 95, +4 | 91 → 93, +2 | 91 → 95, +4 |
| neutral · partial · 3-4 below | 75 → 75, 0 | **75 → 89, +14** | **75 → 84, +9** | **75 → 90, +15** |
| neutral · none · at ace level | 89 → 86, -3 | 89 → 91, +2 | 89 → 91, +3 | 89 → 91, +3 |
| neutral · none · 1-2 below | 86 → 81, -4 | 86 → 87, +1 | 86 → 90, +4 | 86 → 86, 0 |
| neutral · none · 3-4 below | 64 → 69, +6 | **64 → 78, +14** | **64 → 77, +14** | **64 → 84, +21** |
| weak · partial · 3-4 below | 52 → 60, +8 | 52 → 62, +10 | **52 → 65, +13** | **52 → 69, +17** |
| weak · none · at ace level | 76 → 84, +8 | 76 → 84, +8 | 76 → 78, +2 | **76 → 86, +10** |
| weak · none · 1-2 below | **60 → 76, +16** | 60 → 65, +5 | 60 → 71, +11 | **60 → 75, +15** |
| weak · none · 3-4 below | **44 → 57, +13** | **44 → 58, +14** | 44 → 49, +5 | 44 → 52, +8 |

| cell | boss_plain |
|---|---|
| strong · partial · 3-4 below | **92 → 100, +8** |
| strong · none · at ace level | **94 → 100, +6** |
| strong · none · 1-2 below | **92 → 100, +8** |
| strong · none · 3-4 below | **91 → 99, +8** |
| neutral · partial · 3-4 below | **75 → 98, +23** |
| neutral · none · at ace level | **89 → 97, +9** |
| neutral · none · 1-2 below | **86 → 97, +11** |
| neutral · none · 3-4 below | **64 → 94, +30** |
| weak · partial · 3-4 below | **52 → 90, +38** |
| weak · none · at ace level | **76 → 99, +23** |
| weak · none · 1-2 below | **60 → 90, +30** |
| weak · none · 3-4 below | **44 → 86, +42** |
