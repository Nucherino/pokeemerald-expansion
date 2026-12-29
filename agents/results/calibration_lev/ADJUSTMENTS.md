# Each boss: what is outside the bands, and what was measured against it

Made by `agents/sim/calibration/levers.py`. The game as it is: configuration `12abda0099dc`, measured, first-try wins in percent with the 95% interval. A pooled cell is outside its band when the whole interval is. Switches are listed by the share of the boss's distance to the bands each closed (**calculated** from the measured rates of the cells counted; under 0: it ended farther out), best first; that is an order, not advice.

Under a switch a cell reads "without → with, change", in points; bold where the change can be told. "Without" is of the same fights the switch is read against, so it may differ a little from the rate beside the cell. Blank: not fought.

## Rival Route 103

Measured pooled cells: 2. Outside the band: 1. Too few fights to say: 1. Boss × type cells outside: 4.

| cell | rate | band | points |
|---|---|---|---|
| strong · none · at ace level | 63 (51–74) | 88–95 | -25 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: boss_one_fewer, boss_soft_pair, boss_spread_far, boss_spread_near, catch_earlier.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| boss_plain | 2 | 1 | 28 → 18 | 37% | 0 | 0 | 0 |
| tm_move_more | 2 | 1 | 28 → 18 | 34% | 0 | 0 | 0 |
| boss_no_items | 2 | 0 | 28 → 28 | 0% | 0 | 0 | 0 |
| boss_own_first_two | 2 | 0 | 28 → 28 | 0% | 0 | 0 | 0 |
| boss_sharp | 2 | 0 | 28 → 28 | 0% | 0 | 0 | 0 |
| catch_later | 2 | 0 | 28 → 28 | 0% | 0 | 0 | 0 |
| combined_1 | 2 | 0 | 28 → 28 | 0% | 0 | 0 | 0 |
| tms_later | 2 | 0 | 28 → 28 | 0% | 0 | 0 | 0 |
| boss_no_relief | 2 | 2 | 28 → 65 | -133% | 0 | 1 | 0 |

| cell | boss_plain | tm_move_more | boss_no_items | boss_own_first_two |
|---|---|---|---|---|
| strong · none · at ace level | **63 → 80, +17** | **63 → 77, +13** | 63 → 63, 0 | 63 → 63, 0 |

| cell | boss_sharp | catch_later | combined_1 | tms_later |
|---|---|---|---|---|
| strong · none · at ace level | 63 → 63, 0 | 63 → 63, 0 | 63 → 63, 0 | 63 → 63, 0 |

| cell | boss_no_relief |
|---|---|
| strong · none · at ace level | **63 → 33, -30** |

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
| combined_1 | 27 | 9 | 139 → 100 | 28% | 6 | 0 | 2 |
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

| cell | boss_own_first_two | combined_1 | catch_later | boss_no_relief |
|---|---|---|---|---|
| strong · full · 3-4 below | **70 → 81, +11** | **70 → 81, +11** | 70 → 78, +8 | 70 → 70, 0 |
| strong · partial · 3-4 below | **44 → 62, +19** | **44 → 62, +19** | 44 → 48, +4 | 44 → 44, 0 |
| neutral · full · 1-2 below | **66 → 86, +20** | **66 → 86, +20** | 66 → 68, +2 | 66 → 67, +1 |
| neutral · full · 3-4 below | 43 → 48, +4 | 43 → 48, +4 | 43 → 44, +1 | 43 → 44, +1 |
| neutral · partial · 1-2 below | 60 → 60, 0 | 60 → 60, 0 | 60 → 62, +2 | 60 → 58, -2 |
| neutral · partial · 3-4 below | 21 → 24, +2 | 21 → 24, +2 | 21 → 24, +3 | 21 → 22, +1 |
| neutral · none · 3-4 below | **12 → 24, +12** | **12 → 24, +12** | 12 → 11, -1 | 12 → 12, +1 |
| weak · full · at ace level | 92 → 92, 0 | 92 → 92, 0 | 92 → 92, 0 | 92 → 92, 0 |

| cell | boss_no_items | tms_later | boss_sharp | tm_move_more |
|---|---|---|---|---|
| strong · full · 3-4 below | 70 → 70, 0 | 70 → 70, 0 | 70 → 71, +1 | 70 → 72, +2 |
| strong · partial · 3-4 below | 44 → 44, 0 | 44 → 42, -1 | 44 → 39, -5 | 44 → 52, +9 |
| neutral · full · 1-2 below | 66 → 66, 0 | 66 → 66, 0 | 66 → 68, +2 | **66 → 86, +20** |
| neutral · full · 3-4 below | 43 → 43, 0 | 43 → 44, +1 | 43 → 43, 0 | 43 → 42, -1 |
| neutral · partial · 1-2 below | 60 → 60, 0 | 60 → 60, 0 | 60 → 59, -1 | **60 → 74, +14** |
| neutral · partial · 3-4 below | 21 → 21, 0 | 21 → 22, +1 | 21 → 23, +2 | **21 → 33, +12** |
| neutral · none · 3-4 below | 12 → 12, 0 | 12 → 12, +1 | 12 → 12, 0 | **12 → 21, +9** |
| weak · full · at ace level | 92 → 92, 0 | 92 → 92, 0 | 92 → 92, 0 | 92 → 92, -1 |

| cell | boss_spread_far | advice_one | boss_one_fewer | boss_plain |
|---|---|---|---|---|
| strong · full · 3-4 below | **70 → 90, +20** | **70 → 50, -20** | 70 → 75, +5 | **70 → 86, +16** |
| strong · partial · 3-4 below | **44 → 66, +22** | 44 → 49, +5 | **44 → 60, +16** | **44 → 69, +25** |
| neutral · full · 1-2 below | **66 → 87, +21** | 66 → 67, +1 | **66 → 89, +24** | **66 → 89, +24** |
| neutral · full · 3-4 below | **43 → 61, +18** | **43 → 28, -15** | **43 → 62, +19** | **43 → 62, +19** |
| neutral · partial · 1-2 below | **60 → 82, +22** | **60 → 54, -6** | **60 → 78, +18** | **60 → 84, +24** |
| neutral · partial · 3-4 below | **21 → 42, +21** | 21 → 18, -4 | **21 → 49, +28** | **21 → 46, +25** |
| neutral · none · 3-4 below | **12 → 32, +20** |  | **12 → 40, +28** | **12 → 41, +29** |
| weak · full · at ace level | **92 → 98, +5** | **92 → 85, -8** | **92 → 99, +7** | 92 → 96, +3 |

| cell | boss_soft_pair | advice_no_tm | boss_spread_near |
|---|---|---|---|
| strong · full · 3-4 below | **70 → 96, +26** | **70 → 39, -31** | **70 → 40, -30** |
| strong · partial · 3-4 below | **44 → 84, +40** | **44 → 32, -11** | **44 → 28, -16** |
| neutral · full · 1-2 below | **66 → 93, +28** | **66 → 56, -9** | **66 → 44, -21** |
| neutral · full · 3-4 below | **43 → 65, +22** | **43 → 22, -21** | **43 → 26, -18** |
| neutral · partial · 1-2 below | **60 → 80, +20** | **60 → 48, -12** | **60 → 29, -31** |
| neutral · partial · 3-4 below | **21 → 46, +25** | 21 → 19, -2 | **21 → 14, -7** |
| neutral · none · 3-4 below | **12 → 31, +19** |  | **12 → 4, -8** |
| weak · full · at ace level | 92 → 97, +4 | **92 → 74, -18** | **92 → 78, -14** |

## Rival Rustboro

Measured pooled cells: 27. Outside the band: 3. Too few fights to say: 24. Boss × type cells outside: 19.

| cell | rate | band | points |
|---|---|---|---|
| weak · full · at ace level | 85 (77–91) | 60–75 | +10 |
| weak · full · 1-2 below | 75 (66–82) | 45–60 | +15 |
| weak · full · 3-4 below | 52 (42–62) | 25–40 | +12 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: boss_soft_pair.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| advice_one | 18 | 4 | 68 → 39 | 44% | 3 | 0 | 0 |
| advice_no_tm | 18 | 8 | 68 → 43 | 37% | 4 | 1 | 1 |
| catch_later | 27 | 5 | 81 → 81 | 1% | 3 | 0 | 0 |
| boss_no_items | 27 | 0 | 81 → 81 | 0% | 0 | 0 | 0 |
| boss_own_first_two | 27 | 0 | 81 → 81 | 0% | 0 | 0 | 0 |
| boss_plain | 27 | 0 | 81 → 81 | 0% | 0 | 0 | 0 |
| combined_1 | 27 | 0 | 81 → 81 | 0% | 0 | 0 | 0 |
| tms_later | 27 | 0 | 81 → 86 | -6% | 0 | 0 | 0 |
| boss_no_relief | 27 | 0 | 81 → 87 | -6% | 0 | 0 | 0 |
| catch_earlier | 27 | 7 | 81 → 96 | -17% | 2 | 0 | 4 |
| tm_move_more | 27 | 14 | 81 → 128 | -57% | 6 | 0 | 4 |
| boss_spread_far | 27 | 14 | 81 → 128 | -57% | 5 | 0 | 1 |
| boss_spread_near | 27 | 18 | 81 → 146 | -79% | 4 | 1 | 9 |
| boss_one_fewer | 27 | 24 | 81 → 251 | -208% | 0 | 6 | 11 |
| boss_sharp | 27 | 27 | 81 → 341 | -320% | 3 | 5 | 13 |

| cell | advice_one | advice_no_tm | catch_later | boss_no_items |
|---|---|---|---|---|
| weak · full · at ace level | 85 → 85, 0 | **85 → 74, -11** | 85 → 88, +3 | 85 → 85, 0 |
| weak · full · 1-2 below | **75 → 62, -13** | **75 → 59, -16** | 75 → 77, +2 | 75 → 75, 0 |
| weak · full · 3-4 below | **52 → 30, -22** | **52 → 31, -21** | **52 → 62, +10** | 52 → 52, 0 |

| cell | boss_own_first_two | boss_plain | combined_1 | tms_later |
|---|---|---|---|---|
| weak · full · at ace level | 85 → 85, 0 | 85 → 85, 0 | 85 → 85, 0 | 85 → 85, 0 |
| weak · full · 1-2 below | 75 → 75, 0 | 75 → 75, 0 | 75 → 75, 0 | 75 → 75, 0 |
| weak · full · 3-4 below | 52 → 52, 0 | 52 → 52, 0 | 52 → 52, 0 | 52 → 51, -1 |

| cell | boss_no_relief | catch_earlier | tm_move_more | boss_spread_far |
|---|---|---|---|---|
| weak · full · at ace level | 85 → 88, +3 | 85 → 86, +1 | 85 → 90, +5 | **85 → 95, +10** |
| weak · full · 1-2 below | 75 → 75, 0 | 75 → 77, +2 | **75 → 85, +10** | **75 → 89, +14** |
| weak · full · 3-4 below | 52 → 51, -1 | 52 → 52, 0 | 52 → 56, +4 | **52 → 66, +14** |

| cell | boss_spread_near | boss_one_fewer | boss_sharp |
|---|---|---|---|
| weak · full · at ace level | 85 → 79, -6 | **85 → 98, +13** | **85 → 67, -18** |
| weak · full · 1-2 below | 75 → 69, -6 | **75 → 90, +15** | **75 → 55, -20** |
| weak · full · 3-4 below | **52 → 34, -18** | **52 → 72, +20** | **52 → 33, -19** |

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
| combined_1 | 27 | 27 | 443 → 166 | 63% | 9 | 3 | 3 |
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

| cell | boss_plain | boss_soft_pair | boss_spread_far | combined_1 |
|---|---|---|---|---|
| strong · full · 1-2 below | **76 → 96, +20** | **76 → 97, +21** | **76 → 90, +14** | **76 → 90, +14** |
| strong · full · 3-4 below | **39 → 72, +33** | **39 → 79, +40** | **39 → 63, +24** | **39 → 63, +24** |
| strong · partial · at ace level | **81 → 93, +12** | **81 → 97, +16** | **81 → 97, +16** | **81 → 97, +16** |
| strong · partial · 1-2 below | **63 → 81, +18** | **63 → 94, +31** | **63 → 85, +22** | **63 → 85, +22** |
| strong · partial · 3-4 below | **33 → 67, +34** | **33 → 77, +44** | **33 → 57, +24** | **33 → 57, +24** |
| strong · none · 3-4 below | **22 → 59, +37** | **22 → 66, +44** | **22 → 45, +23** | **22 → 45, +23** |
| neutral · full · 1-2 below | **64 → 84, +19** | **64 → 91, +26** | **64 → 86, +21** | **64 → 86, +21** |
| neutral · full · 3-4 below | **21 → 51, +31** | **21 → 56, +35** | **21 → 44, +24** | **21 → 44, +24** |
| neutral · partial · at ace level | **68 → 89, +21** | **68 → 87, +19** | **68 → 86, +19** | **68 → 86, +19** |
| neutral · partial · 1-2 below | **35 → 70, +35** | **35 → 66, +31** | **35 → 60, +25** | **35 → 60, +25** |
| neutral · partial · 3-4 below | **7 → 29, +22** | **7 → 30, +23** | **7 → 17, +10** | **7 → 17, +10** |
| neutral · none · at ace level | **52 → 83, +31** | **52 → 78, +26** | **52 → 81, +29** | **52 → 81, +29** |
| neutral · none · 1-2 below | **21 → 56, +36** | **21 → 51, +31** | **21 → 39, +19** | **21 → 39, +19** |
| neutral · none · 3-4 below | **2 → 21, +19** | **2 → 19, +17** | **2 → 10, +8** | **2 → 10, +8** |
| weak · full · 3-4 below | **12 → 44, +32** | **12 → 50, +38** | **12 → 25, +13** | **12 → 25, +13** |
| weak · partial · at ace level | **43 → 78, +35** | **43 → 82, +39** | **43 → 69, +26** | **43 → 69, +26** |
| weak · partial · 1-2 below | **19 → 44, +25** | **19 → 63, +44** | **19 → 41, +22** | **19 → 41, +22** |
| weak · partial · 3-4 below | **4 → 19, +15** | **4 → 33, +29** | **4 → 11, +7** | **4 → 11, +7** |
| weak · none · 1-2 below | **13 → 28, +15** | **13 → 37, +24** | **13 → 21, +8** | **13 → 21, +8** |

| cell | boss_one_fewer | boss_own_first_two | tm_move_more | catch_later |
|---|---|---|---|---|
| strong · full · 1-2 below | **76 → 90, +14** | **76 → 87, +11** | 76 → 78, +2 | 76 → 76, 0 |
| strong · full · 3-4 below | **39 → 60, +21** | **39 → 62, +23** | **39 → 52, +13** | 39 → 41, +2 |
| strong · partial · at ace level | **81 → 93, +12** | **81 → 90, +9** | **81 → 91, +10** | **81 → 86, +5** |
| strong · partial · 1-2 below | **63 → 76, +13** | **63 → 78, +15** | 63 → 70, +7 | **63 → 71, +8** |
| strong · partial · 3-4 below | 33 → 41, +8 | **33 → 52, +19** | 33 → 40, +7 | 33 → 36, +3 |
| strong · none · 3-4 below | **22 → 33, +11** | **22 → 48, +26** | **22 → 33, +11** | **22 → 31, +9** |
| neutral · full · 1-2 below | **64 → 78, +13** | 64 → 62, -2 | **64 → 74, +10** | 64 → 68, +3 |
| neutral · full · 3-4 below | **21 → 41, +20** | 21 → 22, +1 | **21 → 29, +8** | 21 → 23, +2 |
| neutral · partial · at ace level | **68 → 76, +8** | 68 → 68, 0 | **68 → 75, +8** | 68 → 74, +6 |
| neutral · partial · 1-2 below | **35 → 47, +12** | **35 → 42, +7** | **35 → 49, +14** | 35 → 38, +2 |
| neutral · partial · 3-4 below | **7 → 16, +9** | 7 → 9, +2 | **7 → 14, +8** | 7 → 9, +2 |
| neutral · none · at ace level | **52 → 69, +17** | 52 → 52, 0 | **52 → 66, +14** | 52 → 59, +7 |
| neutral · none · 1-2 below | **21 → 28, +8** | **21 → 29, +9** | **21 → 31, +10** | 21 → 25, +4 |
| neutral · none · 3-4 below | **2 → 11, +8** | 2 → 5, +2 | **2 → 8, +6** | 2 → 6, +3 |
| weak · full · 3-4 below | **12 → 20, +8** | **12 → 26, +14** | 12 → 10, -2 | **12 → 6, -6** |
| weak · partial · at ace level | **43 → 62, +19** | **43 → 62, +19** | **43 → 61, +18** | 43 → 44, +1 |
| weak · partial · 1-2 below | **19 → 27, +8** | **19 → 33, +14** | **19 → 32, +13** | 19 → 21, +2 |
| weak · partial · 3-4 below | 4 → 4, 0 | **4 → 8, +4** | 4 → 5, +1 | 4 → 2, -2 |
| weak · none · 1-2 below | **13 → 22, +9** | **13 → 20, +7** | 13 → 18, +5 | 13 → 12, -1 |

| cell | boss_no_items | boss_no_relief | tms_later | catch_earlier |
|---|---|---|---|---|
| strong · full · 1-2 below | 76 → 77, +1 | 76 → 76, 0 | 76 → 76, 0 | 76 → 76, 0 |
| strong · full · 3-4 below | 39 → 41, +2 | 39 → 39, 0 | 39 → 39, 0 | 39 → 38, -1 |
| strong · partial · at ace level | 81 → 84, +3 | 81 → 81, 0 | 81 → 79, -2 | 81 → 81, 0 |
| strong · partial · 1-2 below | 63 → 64, +1 | 63 → 63, 0 | 63 → 63, 0 | 63 → 62, -1 |
| strong · partial · 3-4 below | 33 → 35, +2 | 33 → 33, 0 | 33 → 34, +1 | 33 → 37, +4 |
| strong · none · 3-4 below | 22 → 25, +3 | 22 → 22, 0 | 22 → 22, 0 | 22 → 22, 0 |
| neutral · full · 1-2 below | 64 → 68, +4 | 64 → 64, 0 | 64 → 65, +1 | 64 → 67, +2 |
| neutral · full · 3-4 below | 21 → 24, +4 | 21 → 20, -1 | 21 → 21, 0 | 21 → 20, -1 |
| neutral · partial · at ace level | 68 → 71, +4 | **68 → 72, +5** | 68 → 68, +1 | 68 → 69, +1 |
| neutral · partial · 1-2 below | 35 → 39, +4 | 35 → 33, -2 | 35 → 35, 0 | 35 → 38, +3 |
| neutral · partial · 3-4 below | 7 → 7, 0 | 7 → 8, +1 | 7 → 8, +1 | 7 → 9, +2 |
| neutral · none · at ace level | 52 → 57, +5 | 52 → 52, 0 | 52 → 52, +1 | 52 → 53, +1 |
| neutral · none · 1-2 below | 21 → 21, 0 | 21 → 21, +1 | 21 → 21, 0 | **21 → 28, +8** |
| neutral · none · 3-4 below | 2 → 2, 0 | 2 → 4, +1 | 2 → 2, 0 | 2 → 1, -1 |
| weak · full · 3-4 below | 12 → 10, -2 | 12 → 15, +3 | 12 → 13, +1 | 12 → 11, -1 |
| weak · partial · at ace level | **43 → 49, +6** | **43 → 50, +7** | 43 → 45, +2 | 43 → 40, -3 |
| weak · partial · 1-2 below | 19 → 22, +3 | 19 → 22, +3 | 19 → 19, 0 | 19 → 15, -4 |
| weak · partial · 3-4 below | 4 → 4, 0 | 4 → 4, 0 | 4 → 3, -1 | 4 → 2, -2 |
| weak · none · 1-2 below | 13 → 14, +1 | 13 → 13, 0 | 13 → 13, 0 | 13 → 7, -6 |

| cell | boss_sharp | advice_one | advice_no_tm | boss_spread_near |
|---|---|---|---|---|
| strong · full · 1-2 below | 76 → 74, -2 | **76 → 64, -12** | **76 → 59, -17** | **76 → 55, -21** |
| strong · full · 3-4 below | 39 → 35, -4 | 39 → 28, -11 | **39 → 25, -14** | **39 → 25, -14** |
| strong · partial · at ace level | 81 → 84, +3 | 81 → 86, +5 | 81 → 79, -2 | **81 → 68, -13** |
| strong · partial · 1-2 below | 63 → 65, +2 | 63 → 59, -4 | 63 → 62, -1 | **63 → 51, -12** |
| strong · partial · 3-4 below | 33 → 32, -1 | 33 → 26, -7 | 33 → 28, -5 | **33 → 15, -18** |
| strong · none · 3-4 below | 22 → 21, -1 |  |  | **22 → 6, -16** |
| neutral · full · 1-2 below | 64 → 68, +4 | 64 → 59, -6 | **64 → 39, -26** | **64 → 37, -28** |
| neutral · full · 3-4 below | 21 → 22, +2 | **21 → 14, -6** | **21 → 8, -12** | **21 → 3, -18** |
| neutral · partial · at ace level | 68 → 67, -1 | 68 → 64, -3 | **68 → 57, -11** | **68 → 38, -29** |
| neutral · partial · 1-2 below | 35 → 37, +2 | 35 → 34, -1 | **35 → 29, -6** | **35 → 13, -22** |
| neutral · partial · 3-4 below | 7 → 6, -1 | **7 → 3, -4** | **7 → 4, -3** | **7 → 1, -6** |
| neutral · none · at ace level | 52 → 51, -1 |  |  | **52 → 24, -28** |
| neutral · none · 1-2 below | 21 → 24, +4 |  |  | **21 → 8, -13** |
| neutral · none · 3-4 below | 2 → 2, -1 |  |  | 2 → 1, -1 |
| weak · full · 3-4 below | 12 → 9, -3 | 12 → 7, -5 | **12 → 3, -9** | **12 → 1, -11** |
| weak · partial · at ace level | 43 → 46, +3 | 43 → 40, -3 | 43 → 43, 0 | **43 → 17, -26** |
| weak · partial · 1-2 below | 19 → 17, -2 | 19 → 21, +2 | **19 → 15, -4** | **19 → 3, -16** |
| weak · partial · 3-4 below | 4 → 4, 0 | 4 → 2, -2 | 4 → 3, -1 | 4 → 1, -3 |
| weak · none · 1-2 below | 13 → 15, +2 |  |  | **13 → 1, -12** |

## Rival Route 110

Measured pooled cells: 27. Outside the band: 27. Too few fights to say: 0. Boss × type cells outside: 105.

| cell | rate | band | points |
|---|---|---|---|
| strong · full · at ace level | 80 (70–87) | 88–95 | -8 |
| strong · full · 1-2 below | 62 (52–72) | 80–90 | -18 |
| strong · full · 3-4 below | 35 (25–46) | 65–80 | -30 |
| strong · partial · at ace level | 80 (70–87) | 88–95 | -8 |
| strong · partial · 1-2 below | 65 (54–75) | 80–90 | -15 |
| strong · partial · 3-4 below | 35 (25–46) | 65–80 | -30 |
| strong · none · at ace level | 79 (69–86) | 88–95 | -9 |
| strong · none · 1-2 below | 59 (48–69) | 80–90 | -21 |
| strong · none · 3-4 below | 32 (23–43) | 65–80 | -32 |
| neutral · full · at ace level | 61 (53–67) | 78–88 | -17 |
| neutral · full · 1-2 below | 37 (30–44) | 68–80 | -31 |
| neutral · full · 3-4 below | 14 (10–20) | 50–65 | -36 |
| neutral · partial · at ace level | 62 (55–69) | 78–88 | -16 |
| neutral · partial · 1-2 below | 38 (31–45) | 68–80 | -30 |
| neutral · partial · 3-4 below | 13 (9–18) | 50–65 | -37 |
| neutral · none · at ace level | 58 (50–65) | 78–88 | -20 |
| neutral · none · 1-2 below | 35 (28–42) | 68–80 | -33 |
| neutral · none · 3-4 below | 12 (8–17) | 50–65 | -38 |
| weak · full · at ace level | 45 (36–55) | 60–75 | -15 |
| weak · full · 1-2 below | 17 (11–26) | 45–60 | -28 |
| weak · full · 3-4 below | 3 (1–8) | 25–40 | -22 |
| weak · partial · at ace level | 30 (22–40) | 60–75 | -30 |
| weak · partial · 1-2 below | 14 (9–22) | 45–60 | -31 |
| weak · partial · 3-4 below | 1 (0–5) | 25–40 | -24 |
| weak · none · at ace level | 23 (16–32) | 60–75 | -37 |
| weak · none · 1-2 below | 15 (9–23) | 45–60 | -30 |
| weak · none · 3-4 below | 0 (0–4) | 25–40 | -25 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: boss_soft_pair.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| boss_plain | 27 | 27 | 673 → 43 | 94% | 18 | 3 | 0 |
| combined_1 | 27 | 27 | 673 → 152 | 77% | 9 | 0 | 0 |
| boss_one_fewer | 27 | 23 | 673 → 309 | 54% | 2 | 0 | 0 |
| boss_spread_far | 27 | 24 | 673 → 395 | 41% | 1 | 0 | 0 |
| tm_move_more | 27 | 14 | 673 → 479 | 29% | 0 | 0 | 0 |
| boss_no_items | 27 | 12 | 673 → 539 | 20% | 0 | 0 | 0 |
| catch_later | 27 | 3 | 673 → 633 | 6% | 0 | 0 | 0 |
| boss_own_first_two | 27 | 0 | 673 → 673 | 0% | 0 | 0 | 0 |
| tms_later | 27 | 4 | 673 → 698 | -4% | 0 | 0 | 0 |
| boss_sharp | 27 | 0 | 673 → 703 | -5% | 0 | 0 | 0 |
| advice_one | 18 | 3 | 426 → 446 | -5% | 0 | 0 | 0 |
| advice_no_tm | 18 | 2 | 426 → 485 | -14% | 0 | 0 | 0 |
| catch_earlier | 27 | 7 | 673 → 787 | -17% | 0 | 0 | 0 |
| boss_no_relief | 27 | 9 | 673 → 809 | -20% | 0 | 0 | 0 |
| boss_spread_near | 27 | 22 | 673 → 992 | -47% | 0 | 0 | 0 |

| cell | boss_plain | combined_1 | boss_one_fewer | boss_spread_far |
|---|---|---|---|---|
| strong · full · at ace level | **80 → 98, +18** | **80 → 92, +12** | **80 → 89, +9** | **80 → 90, +10** |
| strong · full · 1-2 below | **62 → 85, +22** | **62 → 86, +24** | **62 → 78, +15** | **62 → 72, +10** |
| strong · full · 3-4 below | **35 → 74, +39** | **35 → 61, +26** | **35 → 59, +24** | **35 → 51, +16** |
| strong · partial · at ace level | **80 → 94, +14** | **80 → 90, +10** | 80 → 81, +1 | **80 → 85, +5** |
| strong · partial · 1-2 below | **65 → 82, +18** | **65 → 74, +9** | 65 → 70, +5 | 65 → 71, +6 |
| strong · partial · 3-4 below | **35 → 65, +30** | **35 → 64, +29** | **35 → 55, +20** | **35 → 48, +12** |
| strong · none · at ace level | **79 → 91, +12** | **79 → 92, +14** | 79 → 86, +8 | 79 → 84, +5 |
| strong · none · 1-2 below | **59 → 80, +21** | **59 → 75, +16** | **59 → 72, +14** | **59 → 71, +12** |
| strong · none · 3-4 below | **32 → 59, +26** | **32 → 56, +24** | **32 → 48, +15** | **32 → 46, +14** |
| neutral · full · at ace level | **61 → 88, +27** | **61 → 81, +20** | **61 → 74, +14** | **61 → 73, +12** |
| neutral · full · 1-2 below | **37 → 76, +38** | **37 → 66, +29** | **37 → 54, +17** | **37 → 50, +13** |
| neutral · full · 3-4 below | **14 → 47, +33** | **14 → 38, +24** | **14 → 28, +14** | **14 → 25, +11** |
| neutral · partial · at ace level | **62 → 87, +24** | **62 → 78, +16** | **62 → 74, +12** | **62 → 68, +6** |
| neutral · partial · 1-2 below | **38 → 72, +34** | **38 → 59, +22** | **38 → 52, +14** | **38 → 49, +11** |
| neutral · partial · 3-4 below | **13 → 42, +29** | **13 → 32, +19** | **13 → 26, +13** | **13 → 24, +11** |
| neutral · none · at ace level | **58 → 89, +31** | **58 → 79, +22** | **58 → 74, +16** | **58 → 73, +15** |
| neutral · none · 1-2 below | **35 → 74, +39** | **35 → 59, +24** | **35 → 47, +12** | **35 → 48, +13** |
| neutral · none · 3-4 below | **12 → 41, +29** | **12 → 31, +19** | **12 → 23, +11** | **12 → 19, +7** |
| weak · full · at ace level | **45 → 77, +32** | **45 → 69, +24** | **45 → 62, +17** | **45 → 58, +13** |
| weak · full · 1-2 below | **17 → 58, +41** | **17 → 45, +28** | **17 → 38, +21** | **17 → 28, +11** |
| weak · full · 3-4 below | **3 → 26, +23** | **3 → 19, +16** | **3 → 11, +8** | **3 → 12, +9** |
| weak · partial · at ace level | **30 → 68, +38** | **30 → 57, +27** | **30 → 51, +21** | **30 → 45, +15** |
| weak · partial · 1-2 below | **14 → 49, +35** | **14 → 36, +22** | **14 → 31, +17** | **14 → 23, +9** |
| weak · partial · 3-4 below | **1 → 20, +19** | **1 → 8, +7** | 1 → 5, +4 | **1 → 5, +4** |
| weak · none · at ace level | **23 → 69, +46** | **23 → 54, +31** | **23 → 47, +24** | **23 → 40, +17** |
| weak · none · 1-2 below | **15 → 49, +34** | **15 → 39, +24** | **15 → 29, +14** | **15 → 24, +9** |
| weak · none · 3-4 below | **0 → 19, +19** | **0 → 14, +14** | **0 → 7, +7** | 0 → 2, +2 |

| cell | tm_move_more | boss_no_items | catch_later | boss_own_first_two |
|---|---|---|---|---|
| strong · full · at ace level | 80 → 88, +8 | 80 → 82, +2 | 80 → 84, +4 | 80 → 80, 0 |
| strong · full · 1-2 below | 62 → 69, +6 | 62 → 65, +2 | 62 → 61, -1 | 62 → 62, 0 |
| strong · full · 3-4 below | **35 → 51, +16** | **35 → 50, +15** | 35 → 38, +2 | 35 → 35, 0 |
| strong · partial · at ace level | 80 → 84, +4 | 80 → 79, -1 | 80 → 81, +1 | 80 → 80, 0 |
| strong · partial · 1-2 below | 65 → 68, +2 | 65 → 66, +1 | 65 → 58, -8 | 65 → 65, 0 |
| strong · partial · 3-4 below | 35 → 42, +8 | 35 → 39, +4 | 35 → 34, -1 | 35 → 35, 0 |
| strong · none · at ace level | 79 → 82, +4 | 79 → 80, +1 | 79 → 84, +5 | 79 → 79, 0 |
| strong · none · 1-2 below | **59 → 70, +11** | 59 → 58, -1 | 59 → 56, -2 | 59 → 59, 0 |
| strong · none · 3-4 below | 32 → 41, +9 | 32 → 39, +6 | 32 → 39, +6 | 32 → 32, 0 |
| neutral · full · at ace level | 61 → 67, +6 | **61 → 68, +8** | 61 → 61, +1 | 61 → 61, 0 |
| neutral · full · 1-2 below | 37 → 42, +4 | **37 → 45, +8** | 37 → 39, +2 | 37 → 37, 0 |
| neutral · full · 3-4 below | 14 → 17, +3 | **14 → 23, +9** | 14 → 17, +3 | 14 → 14, 0 |
| neutral · partial · at ace level | 62 → 64, +2 | **62 → 71, +9** | 62 → 60, -2 | 62 → 62, 0 |
| neutral · partial · 1-2 below | **38 → 45, +7** | **38 → 48, +10** | 38 → 38, 0 | 38 → 38, 0 |
| neutral · partial · 3-4 below | **13 → 18, +5** | **13 → 19, +6** | 13 → 14, +2 | 13 → 13, 0 |
| neutral · none · at ace level | **58 → 64, +6** | **58 → 70, +12** | 58 → 58, +1 | 58 → 58, 0 |
| neutral · none · 1-2 below | **35 → 41, +6** | **35 → 42, +7** | 35 → 37, +2 | 35 → 35, 0 |
| neutral · none · 3-4 below | **12 → 16, +4** | **12 → 18, +6** | 12 → 14, +2 | 12 → 12, 0 |
| weak · full · at ace level | 45 → 51, +6 | 45 → 49, +4 | 45 → 50, +5 | 45 → 45, 0 |
| weak · full · 1-2 below | **17 → 26, +9** | 17 → 22, +5 | 17 → 20, +3 | 17 → 17, 0 |
| weak · full · 3-4 below | 3 → 8, +5 | 3 → 5, +2 | 3 → 2, -1 | 3 → 3, 0 |
| weak · partial · at ace level | **30 → 40, +10** | 30 → 33, +3 | 30 → 29, -1 | 30 → 30, 0 |
| weak · partial · 1-2 below | **14 → 22, +8** | 14 → 14, 0 | 14 → 15, +1 | 14 → 14, 0 |
| weak · partial · 3-4 below | **1 → 6, +5** | 1 → 3, +2 | **1 → 5, +4** | 1 → 1, 0 |
| weak · none · at ace level | **23 → 42, +19** | **23 → 34, +11** | **23 → 31, +8** | 23 → 23, 0 |
| weak · none · 1-2 below | **15 → 28, +13** | 15 → 13, -2 | 15 → 15, 0 | 15 → 15, 0 |
| weak · none · 3-4 below | **0 → 7, +7** | **0 → 4, +4** | **0 → 4, +4** | 0 → 0, 0 |

| cell | tms_later | boss_sharp | advice_one | advice_no_tm |
|---|---|---|---|---|
| strong · full · at ace level | 80 → 80, 0 | 80 → 79, -1 | 80 → 81, +1 | 80 → 75, -5 |
| strong · full · 1-2 below | 62 → 60, -2 | 62 → 58, -5 | 62 → 68, +5 | 62 → 59, -4 |
| strong · full · 3-4 below | 35 → 36, +1 | 35 → 40, +5 | **35 → 45, +10** | **35 → 25, -10** |
| strong · partial · at ace level | 80 → 76, -4 | 80 → 74, -6 | 80 → 84, +4 | 80 → 80, 0 |
| strong · partial · 1-2 below | **65 → 59, -6** | 65 → 60, -5 | 65 → 64, -1 | 65 → 62, -2 |
| strong · partial · 3-4 below | 35 → 34, -1 | 35 → 35, 0 | 35 → 34, -1 | 35 → 32, -2 |
| strong · none · at ace level | 79 → 75, -4 | 79 → 79, 0 |  |  |
| strong · none · 1-2 below | **59 → 50, -9** | 59 → 58, -1 |  |  |
| strong · none · 3-4 below | **32 → 28, -5** | 32 → 28, -5 |  |  |
| neutral · full · at ace level | 61 → 64, +3 | 61 → 60, -1 | 61 → 62, +2 | 61 → 61, +1 |
| neutral · full · 1-2 below | 37 → 39, +2 | 37 → 41, +3 | 37 → 37, -1 | 37 → 36, -1 |
| neutral · full · 3-4 below | 14 → 14, 0 | 14 → 12, -2 | 14 → 13, -1 | 14 → 11, -3 |
| neutral · partial · at ace level | 62 → 62, 0 | 62 → 58, -4 | 62 → 61, -1 | 62 → 59, -3 |
| neutral · partial · 1-2 below | 38 → 40, +2 | 38 → 37, -1 | 38 → 36, -2 | 38 → 38, 0 |
| neutral · partial · 3-4 below | 13 → 14, +2 | 13 → 11, -2 | 13 → 11, -2 | 13 → 12, -1 |
| neutral · none · at ace level | 58 → 61, +3 | 58 → 58, 0 |  |  |
| neutral · none · 1-2 below | 35 → 34, -1 | 35 → 35, 0 |  |  |
| neutral · none · 3-4 below | 12 → 12, 0 | 12 → 8, -3 |  |  |
| weak · full · at ace level | 45 → 42, -3 | 45 → 39, -6 | **45 → 27, -18** | **45 → 30, -15** |
| weak · full · 1-2 below | 17 → 17, 0 | 17 → 16, -1 | 17 → 10, -7 | 17 → 11, -6 |
| weak · full · 3-4 below | 3 → 3, 0 | 3 → 6, +3 | 3 → 1, -2 | 3 → 1, -2 |
| weak · partial · at ace level | **30 → 24, -6** | 30 → 28, -2 | **30 → 25, -5** | 30 → 26, -4 |
| weak · partial · 1-2 below | 14 → 13, -1 | 14 → 12, -2 | 14 → 14, 0 | 14 → 14, 0 |
| weak · partial · 3-4 below | 1 → 2, +1 | 1 → 2, +1 | 1 → 0, -1 | 1 → 0, -1 |
| weak · none · at ace level | 23 → 23, 0 | 23 → 29, +6 |  |  |
| weak · none · 1-2 below | 15 → 16, +1 | 15 → 12, -3 |  |  |
| weak · none · 3-4 below | 0 → 1, +1 | 0 → 1, +1 |  |  |

| cell | catch_earlier | boss_no_relief | boss_spread_near |
|---|---|---|---|
| strong · full · at ace level | 80 → 72, -8 | 80 → 74, -6 | 80 → 75, -5 |
| strong · full · 1-2 below | 62 → 56, -6 | **62 → 52, -10** | **62 → 50, -12** |
| strong · full · 3-4 below | 35 → 31, -4 | 35 → 32, -2 | **35 → 21, -14** |
| strong · partial · at ace level | **80 → 70, -10** | 80 → 72, -8 | **80 → 65, -15** |
| strong · partial · 1-2 below | **65 → 45, -20** | 65 → 61, -4 | **65 → 50, -15** |
| strong · partial · 3-4 below | **35 → 21, -14** | 35 → 34, -1 | **35 → 19, -16** |
| strong · none · at ace level | **79 → 66, -12** | 79 → 71, -8 | **79 → 62, -16** |
| strong · none · 1-2 below | **59 → 44, -15** | 59 → 56, -2 | **59 → 42, -16** |
| strong · none · 3-4 below | **32 → 19, -14** | 32 → 29, -4 | **32 → 16, -16** |
| neutral · full · at ace level | 61 → 54, -6 | **61 → 44, -17** | **61 → 43, -17** |
| neutral · full · 1-2 below | 37 → 38, +1 | **37 → 29, -8** | **37 → 21, -16** |
| neutral · full · 3-4 below | 14 → 16, +2 | **14 → 7, -7** | **14 → 4, -9** |
| neutral · partial · at ace level | 62 → 57, -6 | **62 → 46, -16** | **62 → 47, -16** |
| neutral · partial · 1-2 below | 38 → 34, -3 | **38 → 27, -11** | **38 → 21, -17** |
| neutral · partial · 3-4 below | 13 → 13, 0 | **13 → 8, -4** | **13 → 3, -9** |
| neutral · none · at ace level | 58 → 54, -3 | **58 → 42, -16** | **58 → 39, -18** |
| neutral · none · 1-2 below | 35 → 33, -2 | **35 → 21, -14** | **35 → 20, -15** |
| neutral · none · 3-4 below | **12 → 8, -4** | 12 → 8, -3 | **12 → 3, -9** |
| weak · full · at ace level | 45 → 44, -1 | 45 → 48, +3 | **45 → 23, -22** |
| weak · full · 1-2 below | 17 → 16, -1 | 17 → 13, -4 | **17 → 6, -11** |
| weak · full · 3-4 below | 3 → 6, +3 | 3 → 2, -1 | 3 → 1, -2 |
| weak · partial · at ace level | 30 → 31, +1 | 30 → 33, +3 | **30 → 17, -13** |
| weak · partial · 1-2 below | 14 → 14, 0 | 14 → 14, 0 | **14 → 5, -9** |
| weak · partial · 3-4 below | 1 → 3, +2 | 1 → 3, +2 | 1 → 3, +2 |
| weak · none · at ace level | 23 → 28, +5 | 23 → 27, +4 | 23 → 17, -6 |
| weak · none · 1-2 below | 15 → 12, -3 | 15 → 11, -4 | **15 → 7, -8** |
| weak · none · 3-4 below | 0 → 3, +3 | 0 → 2, +2 | 0 → 3, +3 |

## Wally Mauville

Measured pooled cells: 27. Outside the band: 5. Too few fights to say: 22. Boss × type cells outside: 25.

| cell | rate | band | points |
|---|---|---|---|
| strong · full · 3-4 below | 57 (49–64) | 65–80 | -8 |
| strong · partial · 3-4 below | 58 (50–65) | 65–80 | -7 |
| weak · partial · 3-4 below | 16 (10–24) | 25–40 | -9 |
| weak · none · 1-2 below | 34 (25–44) | 45–60 | -11 |
| weak · none · 3-4 below | 11 (6–19) | 25–40 | -14 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: boss_soft_pair.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| tm_move_more | 27 | 6 | 118 → 82 | 31% | 3 | 0 | 1 |
| catch_later | 27 | 3 | 118 → 104 | 12% | 2 | 0 | 0 |
| boss_no_items | 27 | 4 | 118 → 106 | 10% | 2 | 0 | 0 |
| boss_no_relief | 27 | 1 | 118 → 110 | 7% | 0 | 0 | 0 |
| tms_later | 27 | 1 | 118 → 111 | 6% | 1 | 0 | 0 |
| boss_own_first_two | 27 | 0 | 118 → 118 | 0% | 0 | 0 | 0 |
| combined_1 | 27 | 0 | 118 → 118 | 0% | 0 | 0 | 0 |
| boss_spread_far | 27 | 20 | 118 → 122 | -4% | 5 | 3 | 6 |
| boss_one_fewer | 27 | 24 | 118 → 123 | -4% | 9 | 2 | 6 |
| advice_one | 18 | 2 | 77 → 81 | -5% | 0 | 0 | 1 |
| boss_sharp | 27 | 2 | 118 → 128 | -9% | 1 | 0 | 0 |
| advice_no_tm | 18 | 2 | 77 → 103 | -34% | 0 | 0 | 0 |
| catch_earlier | 27 | 8 | 118 → 187 | -59% | 0 | 3 | 3 |
| boss_plain | 27 | 27 | 118 → 210 | -78% | 1 | 14 | 6 |
| boss_spread_near | 27 | 22 | 118 → 324 | -175% | 2 | 3 | 5 |

| cell | tm_move_more | catch_later | boss_no_items | boss_no_relief |
|---|---|---|---|---|
| strong · full · 3-4 below | 57 → 63, +6 | 57 → 58, +2 | **57 → 66, +9** | 57 → 58, +1 |
| strong · partial · 3-4 below | **58 → 67, +9** | 58 → 54, -4 | 58 → 58, +1 | 58 → 59, +2 |
| weak · partial · 3-4 below | 16 → 18, +2 | 16 → 17, +1 | 16 → 16, 0 | 16 → 16, 0 |
| weak · none · 1-2 below | **34 → 43, +9** | 34 → 37, +3 | 34 → 37, +3 | 34 → 35, +1 |
| weak · none · 3-4 below | 11 → 16, +5 | 11 → 16, +5 | 11 → 15, +4 | 11 → 11, 0 |

| cell | tms_later | boss_own_first_two | combined_1 | boss_spread_far |
|---|---|---|---|---|
| strong · full · 3-4 below | 57 → 57, +1 | 57 → 57, 0 | 57 → 57, 0 | **57 → 79, +22** |
| strong · partial · 3-4 below | 58 → 59, +1 | 58 → 58, 0 | 58 → 58, 0 | **58 → 79, +22** |
| weak · partial · 3-4 below | 16 → 17, +1 | 16 → 16, 0 | 16 → 16, 0 | 16 → 20, +4 |
| weak · none · 1-2 below | 34 → 35, +1 | 34 → 34, 0 | 34 → 34, 0 | **34 → 43, +9** |
| weak · none · 3-4 below | 11 → 11, 0 | 11 → 11, 0 | 11 → 11, 0 | **11 → 18, +7** |

| cell | boss_one_fewer | advice_one | boss_sharp | advice_no_tm |
|---|---|---|---|---|
| strong · full · 3-4 below | **57 → 79, +22** | 57 → 62, +5 | 57 → 57, +1 | 57 → 59, +2 |
| strong · partial · 3-4 below | **58 → 80, +22** | 58 → 59, +2 | 58 → 57, -1 | 58 → 59, +1 |
| weak · partial · 3-4 below | 16 → 22, +6 | 16 → 15, -1 | 16 → 13, -3 | 16 → 15, -1 |
| weak · none · 1-2 below | **34 → 45, +11** |  | 34 → 34, 0 |  |
| weak · none · 3-4 below | **11 → 19, +8** |  | 11 → 14, +3 |  |

| cell | catch_earlier | boss_plain | boss_spread_near |
|---|---|---|---|
| strong · full · 3-4 below | 57 → 53, -4 | **57 → 83, +26** | **57 → 43, -13** |
| strong · partial · 3-4 below | **58 → 50, -8** | **58 → 86, +28** | **58 → 38, -19** |
| weak · partial · 3-4 below | 16 → 17, +1 | **16 → 45, +29** | 16 → 11, -5 |
| weak · none · 1-2 below | 34 → 37, +3 | **34 → 69, +35** | **34 → 28, -6** |
| weak · none · 3-4 below | 11 → 12, +1 | **11 → 32, +21** | 11 → 10, -1 |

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
| combined_1 | 27 | 0 | 61 → 61 | 0% | 0 | 0 | 0 |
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

| cell | boss_own_first_two | combined_1 | tms_later | boss_one_fewer |
|---|---|---|---|---|
| strong · full · 3-4 below | **69 → 76, +7** | 69 → 69, 0 | 69 → 68, -1 | 69 → 76, +7 |
| strong · none · at ace level | 95 → 92, -3 | 95 → 95, 0 | 95 → 94, -1 | 95 → 98, +3 |
| neutral · partial · 3-4 below | **40 → 49, +9** | 40 → 40, 0 | 40 → 39, -1 | 40 → 47, +7 |

| cell | catch_earlier | boss_no_items | catch_later | boss_sharp |
|---|---|---|---|---|
| strong · full · 3-4 below | 69 → 70, +1 | **69 → 76, +7** | 69 → 70, +1 | 69 → 73, +4 |
| strong · none · at ace level | 95 → 92, -3 | 95 → 96, +1 | 95 → 96, +1 | 95 → 96, +1 |
| neutral · partial · 3-4 below | 40 → 31, -9 | 40 → 40, 0 | 40 → 44, +4 | 40 → 35, -5 |

| cell | advice_one | boss_spread_far | tm_move_more | boss_no_relief |
|---|---|---|---|---|
| strong · full · 3-4 below | 69 → 64, -5 | **69 → 78, +9** | 69 → 69, +1 | **69 → 72, +4** |
| strong · none · at ace level |  | 95 → 96, +1 | 95 → 96, +1 | 95 → 96, +1 |
| neutral · partial · 3-4 below | 40 → 40, 0 | 40 → 48, +8 | **40 → 51, +11** | 40 → 38, -2 |

| cell | boss_spread_near | advice_no_tm | boss_soft_pair | boss_plain |
|---|---|---|---|---|
| strong · full · 3-4 below | **69 → 61, -8** | **69 → 56, -13** | **69 → 86, +18** | **69 → 91, +22** |
| strong · none · at ace level | 95 → 91, -4 |  | **95 → 98, +2** | 95 → 99, +4 |
| neutral · partial · 3-4 below | **40 → 30, -10** | 40 → 38, -2 | **40 → 71, +31** | **40 → 68, +28** |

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
| combined_1 | 27 | 11 | 204 → 112 | 45% | 1 | 0 | 1 |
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

| cell | advice_one | boss_spread_near | combined_1 | advice_no_tm |
|---|---|---|---|---|
| strong · partial · 1-2 below | 96 → 94, -2 | 96 → 94, -2 | 96 → 94, -2 | 96 → 94, -2 |
| strong · none · at ace level |  | **98 → 94, -4** | **98 → 94, -4** |  |
| strong · none · 1-2 below |  | 94 → 87, -7 | 94 → 87, -7 |  |
| strong · none · 3-4 below |  | **73 → 59, -14** | **73 → 59, -14** |  |
| neutral · partial · at ace level | 94 → 94, +1 | 94 → 91, -3 | 94 → 91, -3 | 94 → 96, +2 |
| neutral · partial · 1-2 below | 88 → 84, -4 | **88 → 81, -7** | **88 → 81, -7** | 88 → 86, -2 |
| neutral · none · at ace level |  | **94 → 89, -6** | **94 → 89, -6** |  |
| neutral · none · 1-2 below |  | **81 → 72, -9** | **81 → 72, -9** |  |
| neutral · none · 3-4 below |  | **54 → 44, -9** | **54 → 44, -9** |  |
| weak · full · at ace level | **96 → 85, -11** | 96 → 95, -1 | 96 → 95, -1 | 96 → 91, -5 |
| weak · full · 1-2 below | **85 → 64, -21** | 85 → 79, -6 | 85 → 79, -6 | **85 → 71, -14** |
| weak · none · 3-4 below |  | **28 → 16, -11** | **28 → 16, -11** |  |

| cell | boss_own_first_two | boss_sharp | boss_no_relief | catch_earlier |
|---|---|---|---|---|
| strong · partial · 1-2 below | 96 → 92, -4 | 96 → 98, +2 | 96 → 96, 0 | 96 → 95, -1 |
| strong · none · at ace level | **98 → 88, -10** | 98 → 95, -3 | 98 → 98, 0 | 98 → 97, -1 |
| strong · none · 1-2 below | **94 → 79, -15** | 94 → 92, -2 | 94 → 94, 0 | 94 → 97, +3 |
| strong · none · 3-4 below | **73 → 66, -7** | 73 → 71, -2 | 73 → 73, 0 | 73 → 78, +5 |
| neutral · partial · at ace level | 94 → 90, -4 | 94 → 95, +1 | 94 → 94, 0 | 94 → 94, +1 |
| neutral · partial · 1-2 below | **88 → 81, -7** | **88 → 77, -11** | 88 → 88, 0 | 88 → 82, -6 |
| neutral · none · at ace level | **94 → 88, -6** | **94 → 89, -5** | 94 → 94, 0 | 94 → 91, -4 |
| neutral · none · 1-2 below | **81 → 76, -5** | 81 → 75, -6 | 81 → 81, 0 | 81 → 76, -6 |
| neutral · none · 3-4 below | 54 → 54, +1 | 54 → 58, +4 | 54 → 54, 0 | 54 → 60, +6 |
| weak · full · at ace level | **96 → 91, -5** | 96 → 91, -5 | 96 → 95, -1 | **96 → 89, -8** |
| weak · full · 1-2 below | 85 → 86, +1 | 85 → 85, 0 | 85 → 84, -1 | 85 → 81, -4 |
| weak · none · 3-4 below | 28 → 36, +9 | 28 → 29, +1 | 28 → 25, -2 | 28 → 24, -4 |

| cell | tms_later | catch_later | boss_one_fewer | tm_move_more |
|---|---|---|---|---|
| strong · partial · 1-2 below | 96 → 96, 0 | 96 → 95, -1 | 96 → 95, -1 | 96 → 99, +3 |
| strong · none · at ace level | 98 → 99, +1 | 98 → 99, +1 | 98 → 98, 0 | 98 → 98, 0 |
| strong · none · 1-2 below | 94 → 94, 0 | 94 → 95, +1 | 94 → 96, +2 | 94 → 96, +2 |
| strong · none · 3-4 below | 73 → 72, -1 | 73 → 73, 0 | 73 → 77, +4 | 73 → 73, 0 |
| neutral · partial · at ace level | 94 → 94, +1 | 94 → 91, -3 | 94 → 94, 0 | 94 → 96, +2 |
| neutral · partial · 1-2 below | 88 → 88, +1 | 88 → 84, -4 | 88 → 87, -1 | 88 → 90, +2 |
| neutral · none · at ace level | 94 → 94, -1 | **94 → 88, -6** | 94 → 95, +1 | 94 → 96, +1 |
| neutral · none · 1-2 below | 81 → 81, 0 | 81 → 81, 0 | **81 → 87, +6** | 81 → 86, +4 |
| neutral · none · 3-4 below | 54 → 55, +1 | 54 → 56, +2 | **54 → 63, +9** | **54 → 66, +12** |
| weak · full · at ace level | 96 → 96, 0 | 96 → 94, -2 | 96 → 95, -1 | 96 → 92, -4 |
| weak · full · 1-2 below | 85 → 88, +2 | 85 → 84, -1 | 85 → 88, +2 | 85 → 85, 0 |
| weak · none · 3-4 below | 28 → 31, +4 | 28 → 36, +9 | 28 → 25, -2 | 28 → 35, +8 |

| cell | boss_no_items | boss_spread_far | boss_soft_pair | boss_plain |
|---|---|---|---|---|
| strong · partial · 1-2 below | 96 → 98, +2 | 96 → 98, +2 | 96 → 99, +3 | **96 → 100, +4** |
| strong · none · at ace level | 98 → 99, +1 | 98 → 99, +1 | 98 → 100, +2 | 98 → 100, +2 |
| strong · none · 1-2 below | 94 → 95, +1 | **94 → 98, +4** | **94 → 100, +6** | 94 → 97, +3 |
| strong · none · 3-4 below | **73 → 82, +9** | 73 → 82, +9 | **73 → 89, +16** | **73 → 97, +24** |
| neutral · partial · at ace level | **94 → 96, +2** | 94 → 97, +3 | **94 → 97, +3** | **94 → 99, +6** |
| neutral · partial · 1-2 below | 88 → 91, +3 | 88 → 91, +3 | **88 → 96, +8** | **88 → 97, +9** |
| neutral · none · at ace level | 94 → 96, +2 | 94 → 95, +1 | **94 → 97, +2** | **94 → 99, +5** |
| neutral · none · 1-2 below | **81 → 85, +4** | **81 → 88, +7** | **81 → 92, +11** | **81 → 96, +15** |
| neutral · none · 3-4 below | **54 → 59, +5** | **54 → 72, +18** | **54 → 87, +33** | **54 → 90, +36** |
| weak · full · at ace level | 96 → 99, +2 | 96 → 98, +1 | 96 → 100, +4 | 96 → 99, +2 |
| weak · full · 1-2 below | **85 → 92, +8** | 85 → 89, +4 | 85 → 90, +5 | **85 → 98, +12** |
| weak · none · 3-4 below | 28 → 26, -1 | **28 → 41, +14** | **28 → 61, +34** | **28 → 79, +51** |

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
| combined_1 | 27 | 17 | 160 → 140 | 13% | 7 | 1 | 5 |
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

| cell | boss_spread_near | combined_1 | catch_earlier | boss_sharp |
|---|---|---|---|---|
| strong · partial · 1-2 below | **98 → 84, -14** | **98 → 84, -14** | 98 → 100, +2 | 98 → 92, -5 |
| strong · none · at ace level | 96 → 90, -6 | 96 → 90, -6 | 96 → 96, 0 | 96 → 99, +2 |
| strong · none · 1-2 below | **89 → 74, -15** | **89 → 74, -15** | 89 → 86, -2 | 89 → 86, -2 |
| strong · none · 3-4 below | 65 → 58, -8 | 65 → 58, -8 | 65 → 64, -1 | 65 → 66, +1 |
| neutral · partial · 3-4 below | **40 → 30, -10** | **40 → 30, -10** | 40 → 41, +1 | **40 → 47, +7** |
| neutral · none · at ace level | **91 → 76, -15** | **91 → 76, -15** | **91 → 87, -4** | 91 → 91, 0 |
| neutral · none · 1-2 below | **67 → 48, -19** | **67 → 48, -19** | 67 → 65, -2 | 67 → 71, +4 |
| weak · none · at ace level | 75 → 73, -2 | 75 → 73, -2 | 75 → 77, +2 | 75 → 82, +7 |
| weak · none · 3-4 below | **28 → 12, -17** | **28 → 12, -17** | 28 → 27, -2 | 28 → 20, -8 |

| cell | boss_no_relief | boss_own_first_two | tms_later | boss_no_items |
|---|---|---|---|---|
| strong · partial · 1-2 below | 98 → 98, 0 | 98 → 98, 0 | 98 → 98, 0 | 98 → 96, -1 |
| strong · none · at ace level | 96 → 96, 0 | 96 → 99, +2 | 96 → 95, -1 | 96 → 96, 0 |
| strong · none · 1-2 below | 89 → 89, 0 | 89 → 94, +5 | 89 → 89, 0 | 89 → 89, 0 |
| strong · none · 3-4 below | 65 → 65, 0 | 65 → 71, +6 | **65 → 71, +6** | 65 → 71, +6 |
| neutral · partial · 3-4 below | 40 → 42, +2 | **40 → 37, -3** | 40 → 40, 0 | **40 → 52, +12** |
| neutral · none · at ace level | 91 → 92, +1 | 91 → 91, 0 | 91 → 91, 0 | 91 → 92, +1 |
| neutral · none · 1-2 below | 67 → 67, 0 | 67 → 65, -1 | 67 → 68, +1 | **67 → 76, +9** |
| weak · none · at ace level | 75 → 75, 0 | 75 → 75, 0 | 75 → 75, 0 | 75 → 83, +8 |
| weak · none · 3-4 below | 28 → 28, 0 | 28 → 28, 0 | **28 → 22, -7** | 28 → 35, +7 |

| cell | catch_later | tm_move_more | advice_one | boss_one_fewer |
|---|---|---|---|---|
| strong · partial · 1-2 below | 98 → 99, +1 | 98 → 96, -1 | 98 → 96, -1 | 98 → 95, -2 |
| strong · none · at ace level | 96 → 98, +1 | 96 → 100, +4 |  | 96 → 98, +1 |
| strong · none · 1-2 below | 89 → 92, +4 | 89 → 90, +1 |  | 89 → 89, 0 |
| strong · none · 3-4 below | 65 → 72, +8 | 65 → 71, +6 |  | 65 → 70, +5 |
| neutral · partial · 3-4 below | 40 → 44, +4 | 40 → 47, +7 | 40 → 37, -3 | **40 → 59, +19** |
| neutral · none · at ace level | 91 → 90, -1 | 91 → 92, 0 |  | 91 → 92, 0 |
| neutral · none · 1-2 below | **67 → 74, +7** | **67 → 75, +8** |  | **67 → 75, +8** |
| weak · none · at ace level | 75 → 80, +5 | **75 → 87, +12** |  | 75 → 83, +8 |
| weak · none · 3-4 below | 28 → 28, 0 | 28 → 32, +3 |  | **28 → 43, +15** |

| cell | advice_no_tm | boss_spread_far | boss_soft_pair | boss_plain |
|---|---|---|---|---|
| strong · partial · 1-2 below | **98 → 92, -5** | 98 → 100, +2 | 98 → 99, +1 | 98 → 100, +2 |
| strong · none · at ace level |  | 96 → 96, 0 | 96 → 98, +1 | 96 → 100, +4 |
| strong · none · 1-2 below |  | **89 → 95, +6** | **89 → 96, +8** | **89 → 98, +9** |
| strong · none · 3-4 below |  | 65 → 71, +6 | **65 → 78, +12** | **65 → 94, +29** |
| neutral · partial · 3-4 below | 40 → 39, -1 | **40 → 62, +22** | **40 → 54, +14** | **40 → 79, +39** |
| neutral · none · at ace level |  | **91 → 96, +5** | 91 → 94, +2 | **91 → 98, +6** |
| neutral · none · 1-2 below |  | **67 → 83, +16** | **67 → 76, +10** | **67 → 92, +25** |
| weak · none · at ace level |  | 75 → 83, +8 | 75 → 83, +8 | **75 → 93, +18** |
| weak · none · 3-4 below |  | 28 → 32, +3 | **28 → 52, +23** | **28 → 62, +33** |

## Rival Route 119

Measured pooled cells: 27. Outside the band: 23. Too few fights to say: 4. Boss × type cells outside: 76.

| cell | rate | band | points |
|---|---|---|---|
| strong · full · at ace level | 78 (67–85) | 88–95 | -10 |
| strong · full · 3-4 below | 39 (29–50) | 65–80 | -26 |
| strong · partial · at ace level | 80 (70–87) | 88–95 | -8 |
| strong · partial · 3-4 below | 48 (37–58) | 65–80 | -18 |
| strong · none · at ace level | 76 (66–84) | 88–95 | -12 |
| strong · none · 3-4 below | 52 (42–63) | 65–80 | -12 |
| neutral · full · at ace level | 58 (51–64) | 78–88 | -20 |
| neutral · full · 1-2 below | 46 (39–53) | 68–80 | -22 |
| neutral · full · 3-4 below | 20 (15–27) | 50–65 | -30 |
| neutral · partial · at ace level | 60 (53–67) | 78–88 | -18 |
| neutral · partial · 1-2 below | 38 (32–45) | 68–80 | -30 |
| neutral · partial · 3-4 below | 18 (14–24) | 50–65 | -32 |
| neutral · none · at ace level | 58 (51–65) | 78–88 | -20 |
| neutral · none · 1-2 below | 37 (31–44) | 68–80 | -31 |
| neutral · none · 3-4 below | 21 (16–27) | 50–65 | -29 |
| weak · full · 1-2 below | 28 (19–38) | 45–60 | -18 |
| weak · full · 3-4 below | 15 (9–24) | 25–40 | -10 |
| weak · partial · at ace level | 39 (29–50) | 60–75 | -21 |
| weak · partial · 1-2 below | 20 (13–30) | 45–60 | -25 |
| weak · partial · 3-4 below | 12 (7–22) | 25–40 | -12 |
| weak · none · at ace level | 30 (21–41) | 60–75 | -30 |
| weak · none · 1-2 below | 15 (9–24) | 45–60 | -30 |
| weak · none · 3-4 below | 6 (3–14) | 25–40 | -19 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: boss_soft_pair.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| combined_1 | 27 | 27 | 502 → 44 | 91% | 16 | 6 | 0 |
| boss_one_fewer | 27 | 26 | 502 → 92 | 82% | 11 | 1 | 0 |
| boss_plain | 27 | 27 | 502 → 123 | 75% | 6 | 21 | 0 |
| boss_spread_far | 27 | 20 | 502 → 174 | 65% | 6 | 0 | 0 |
| boss_no_items | 27 | 15 | 502 → 278 | 45% | 1 | 0 | 0 |
| tm_move_more | 27 | 10 | 502 → 344 | 31% | 1 | 0 | 0 |
| tms_later | 27 | 2 | 502 → 485 | 3% | 1 | 0 | 0 |
| catch_later | 27 | 2 | 502 → 490 | 2% | 0 | 0 | 0 |
| boss_own_first_two | 27 | 0 | 502 → 502 | 0% | 0 | 0 | 0 |
| boss_no_relief | 27 | 4 | 502 → 538 | -7% | 0 | 0 | 0 |
| boss_sharp | 27 | 2 | 502 → 540 | -8% | 0 | 0 | 0 |
| catch_earlier | 27 | 3 | 502 → 546 | -9% | 0 | 0 | 0 |
| advice_one | 18 | 4 | 318 → 346 | -9% | 1 | 0 | 0 |
| advice_no_tm | 18 | 3 | 318 → 374 | -18% | 0 | 0 | 0 |
| boss_spread_near | 27 | 24 | 502 → 932 | -86% | 0 | 0 | 0 |

| cell | combined_1 | boss_one_fewer | boss_plain | boss_spread_far |
|---|---|---|---|---|
| strong · full · at ace level | **78 → 90, +12** | **78 → 86, +9** | **78 → 96, +19** | 78 → 82, +5 |
| strong · full · 3-4 below | **39 → 78, +39** | **39 → 71, +32** | **39 → 91, +52** | **39 → 62, +24** |
| strong · partial · at ace level | **80 → 89, +9** | **80 → 91, +11** | **80 → 98, +18** | 80 → 88, +8 |
| strong · partial · 3-4 below | **48 → 79, +31** | **48 → 74, +26** | **48 → 84, +36** | **48 → 66, +19** |
| strong · none · at ace level | **76 → 89, +12** | **76 → 86, +10** | **76 → 98, +21** | 76 → 85, +9 |
| strong · none · 3-4 below | **52 → 82, +30** | **52 → 74, +21** | **52 → 88, +35** | 52 → 62, +10 |
| neutral · full · at ace level | **58 → 81, +24** | **58 → 73, +16** | **58 → 92, +35** | **58 → 70, +12** |
| neutral · full · 1-2 below | **46 → 66, +20** | **46 → 60, +14** | **46 → 82, +36** | **46 → 58, +12** |
| neutral · full · 3-4 below | **20 → 50, +30** | **20 → 38, +18** | **20 → 64, +44** | **20 → 36, +15** |
| neutral · partial · at ace level | **60 → 83, +23** | **60 → 74, +14** | **60 → 86, +26** | **60 → 72, +12** |
| neutral · partial · 1-2 below | **38 → 68, +30** | **38 → 62, +24** | **38 → 82, +44** | **38 → 54, +16** |
| neutral · partial · 3-4 below | **18 → 48, +30** | **18 → 40, +21** | **18 → 66, +48** | **18 → 29, +10** |
| neutral · none · at ace level | **58 → 88, +30** | **58 → 74, +16** | **58 → 90, +32** | **58 → 68, +10** |
| neutral · none · 1-2 below | **37 → 64, +27** | **37 → 62, +25** | **37 → 80, +43** | **37 → 56, +18** |
| neutral · none · 3-4 below | **21 → 49, +28** | **21 → 33, +12** | **21 → 62, +41** | **21 → 29, +8** |
| weak · full · 1-2 below | **28 → 70, +42** | **28 → 54, +26** | **28 → 72, +45** | **28 → 51, +24** |
| weak · full · 3-4 below | **15 → 44, +29** | **15 → 26, +11** | **15 → 48, +32** | **15 → 29, +14** |
| weak · partial · at ace level | **39 → 80, +41** | **39 → 68, +29** | **39 → 85, +46** | **39 → 69, +30** |
| weak · partial · 1-2 below | **20 → 55, +35** | **20 → 50, +30** | **20 → 69, +49** | **20 → 42, +22** |
| weak · partial · 3-4 below | **12 → 39, +26** | **12 → 30, +18** | **12 → 40, +28** | 12 → 14, +1 |
| weak · none · at ace level | **30 → 70, +40** | **30 → 59, +29** | **30 → 79, +49** | **30 → 59, +29** |
| weak · none · 1-2 below | **15 → 48, +32** | **15 → 40, +25** | **15 → 70, +55** | **15 → 29, +14** |
| weak · none · 3-4 below | **6 → 29, +22** | **6 → 16, +10** | **6 → 32, +26** | **6 → 14, +8** |

| cell | boss_no_items | tm_move_more | tms_later | catch_later |
|---|---|---|---|---|
| strong · full · at ace level | 78 → 85, +8 | 78 → 85, +8 | 78 → 80, +2 | 78 → 76, -1 |
| strong · full · 3-4 below | **39 → 55, +16** | 39 → 39, 0 | 39 → 35, -4 | 39 → 39, 0 |
| strong · partial · at ace level | 80 → 84, +4 | 80 → 85, +5 | 80 → 82, +2 | 80 → 79, -1 |
| strong · partial · 3-4 below | 48 → 49, +1 | 48 → 58, +10 | 48 → 48, 0 | 48 → 51, +4 |
| strong · none · at ace level | **76 → 89, +12** | **76 → 86, +10** | **76 → 82, +6** | 76 → 76, 0 |
| strong · none · 3-4 below | 52 → 62, +10 | 52 → 54, +1 | 52 → 54, +1 | 52 → 50, -2 |
| neutral · full · at ace level | **58 → 68, +10** | **58 → 64, +6** | 58 → 57, 0 | 58 → 61, +4 |
| neutral · full · 1-2 below | **46 → 54, +8** | 46 → 50, +4 | 46 → 46, 0 | **46 → 40, -6** |
| neutral · full · 3-4 below | **20 → 28, +7** | **20 → 29, +8** | 20 → 20, 0 | 20 → 22, +1 |
| neutral · partial · at ace level | **60 → 72, +12** | **60 → 66, +6** | 60 → 62, +2 | 60 → 62, +2 |
| neutral · partial · 1-2 below | **38 → 56, +18** | **38 → 50, +12** | 38 → 38, 0 | 38 → 36, -2 |
| neutral · partial · 3-4 below | **18 → 28, +9** | **18 → 26, +7** | 18 → 18, 0 | 18 → 16, -2 |
| neutral · none · at ace level | **58 → 69, +11** | **58 → 68, +10** | 58 → 58, 0 | 58 → 56, -2 |
| neutral · none · 1-2 below | **37 → 54, +16** | **37 → 47, +10** | 37 → 38, 0 | 37 → 38, 0 |
| neutral · none · 3-4 below | 21 → 26, +5 | 21 → 24, +2 | 21 → 22, 0 | 21 → 20, -2 |
| weak · full · 1-2 below | **28 → 40, +12** | 28 → 34, +6 | 28 → 28, 0 | 28 → 35, +8 |
| weak · full · 3-4 below | 15 → 18, +2 | 15 → 16, +1 | 15 → 15, 0 | 15 → 14, -1 |
| weak · partial · at ace level | **39 → 51, +12** | 39 → 44, +5 | 39 → 40, +1 | 39 → 38, -1 |
| weak · partial · 1-2 below | **20 → 34, +14** | **20 → 30, +10** | 20 → 21, +1 | 20 → 25, +5 |
| weak · partial · 3-4 below | 12 → 18, +5 | 12 → 15, +2 | 12 → 14, +1 | **12 → 19, +6** |
| weak · none · at ace level | **30 → 42, +12** | 30 → 39, +9 | 30 → 32, +2 | 30 → 38, +8 |
| weak · none · 1-2 below | **15 → 24, +9** | 15 → 18, +2 | 15 → 11, -4 | 15 → 21, +6 |
| weak · none · 3-4 below | 6 → 10, +4 | 6 → 10, +4 | 6 → 6, 0 | 6 → 6, 0 |

| cell | boss_own_first_two | boss_no_relief | boss_sharp | catch_earlier |
|---|---|---|---|---|
| strong · full · at ace level | 78 → 78, 0 | **78 → 69, -9** | 78 → 75, -2 | 78 → 80, +2 |
| strong · full · 3-4 below | 39 → 39, 0 | 39 → 35, -4 | 39 → 42, +4 | 39 → 40, +1 |
| strong · partial · at ace level | 80 → 80, 0 | 80 → 78, -2 | 80 → 78, -2 | 80 → 81, +1 |
| strong · partial · 3-4 below | 48 → 48, 0 | 48 → 46, -1 | 48 → 41, -6 | 48 → 41, -6 |
| strong · none · at ace level | 76 → 76, 0 | 76 → 71, -5 | 76 → 80, +4 | 76 → 75, -1 |
| strong · none · 3-4 below | 52 → 52, 0 | 52 → 46, -6 | 52 → 50, -2 | **52 → 42, -10** |
| neutral · full · at ace level | 58 → 58, 0 | 58 → 56, -2 | 58 → 56, -1 | 58 → 57, 0 |
| neutral · full · 1-2 below | 46 → 46, 0 | 46 → 44, -2 | **46 → 37, -9** | 46 → 42, -4 |
| neutral · full · 3-4 below | 20 → 20, 0 | 20 → 20, 0 | **20 → 15, -6** | 20 → 18, -3 |
| neutral · partial · at ace level | 60 → 60, 0 | 60 → 60, 0 | 60 → 58, -2 | 60 → 60, 0 |
| neutral · partial · 1-2 below | 38 → 38, 0 | 38 → 36, -2 | 38 → 38, 0 | 38 → 36, -2 |
| neutral · partial · 3-4 below | 18 → 18, 0 | 18 → 17, -2 | 18 → 20, +1 | 18 → 14, -4 |
| neutral · none · at ace level | 58 → 58, 0 | 58 → 60, +2 | 58 → 61, +3 | 58 → 55, -3 |
| neutral · none · 1-2 below | 37 → 37, 0 | 37 → 36, -2 | 37 → 38, +2 | 37 → 37, 0 |
| neutral · none · 3-4 below | 21 → 21, 0 | **21 → 17, -4** | 21 → 20, 0 | **21 → 16, -5** |
| weak · full · 1-2 below | 28 → 28, 0 | 28 → 34, +6 | 28 → 29, +1 | 28 → 30, +2 |
| weak · full · 3-4 below | 15 → 15, 0 | 15 → 16, +1 | 15 → 11, -4 | 15 → 16, +1 |
| weak · partial · at ace level | 39 → 39, 0 | 39 → 40, +1 | 39 → 38, -1 | 39 → 40, +1 |
| weak · partial · 1-2 below | 20 → 20, 0 | 20 → 26, +6 | 20 → 26, +6 | 20 → 24, +4 |
| weak · partial · 3-4 below | 12 → 12, 0 | **12 → 6, -6** | 12 → 11, -1 | 12 → 14, +1 |
| weak · none · at ace level | 30 → 30, 0 | 30 → 35, +5 | 30 → 30, 0 | 30 → 31, +1 |
| weak · none · 1-2 below | 15 → 15, 0 | 15 → 20, +5 | 15 → 12, -2 | 15 → 18, +2 |
| weak · none · 3-4 below | 6 → 6, 0 | **6 → 1, -5** | 6 → 8, +1 | 6 → 5, -1 |

| cell | advice_one | advice_no_tm | boss_spread_near |
|---|---|---|---|
| strong · full · at ace level | 78 → 82, +5 | 78 → 74, -4 | **78 → 56, -21** |
| strong · full · 3-4 below | 39 → 48, +9 | 39 → 36, -2 | **39 → 24, -15** |
| strong · partial · at ace level | 80 → 81, +1 | 80 → 79, -1 | **80 → 61, -19** |
| strong · partial · 3-4 below | 48 → 44, -4 | 48 → 50, +2 | **48 → 22, -25** |
| strong · none · at ace level |  |  | **76 → 59, -18** |
| strong · none · 3-4 below |  |  | **52 → 25, -28** |
| neutral · full · at ace level | 58 → 64, +6 | 58 → 52, -5 | **58 → 42, -16** |
| neutral · full · 1-2 below | **46 → 40, -6** | **46 → 39, -7** | **46 → 23, -23** |
| neutral · full · 3-4 below | 20 → 22, +1 | 20 → 20, -1 | **20 → 8, -12** |
| neutral · partial · at ace level | 60 → 62, +2 | 60 → 60, 0 | **60 → 42, -18** |
| neutral · partial · 1-2 below | 38 → 40, +2 | 38 → 36, -2 | **38 → 20, -18** |
| neutral · partial · 3-4 below | 18 → 19, 0 | 18 → 20, +1 | **18 → 8, -10** |
| neutral · none · at ace level |  |  | **58 → 43, -15** |
| neutral · none · 1-2 below |  |  | **37 → 25, -12** |
| neutral · none · 3-4 below |  |  | **21 → 9, -12** |
| weak · full · 1-2 below | **28 → 15, -12** | 28 → 24, -4 | 28 → 24, -4 |
| weak · full · 3-4 below | 15 → 12, -2 | 15 → 10, -5 | **15 → 8, -8** |
| weak · partial · at ace level | 39 → 32, -6 | 39 → 34, -5 | **39 → 24, -15** |
| weak · partial · 1-2 below | 20 → 18, -2 | 20 → 20, 0 | **20 → 11, -9** |
| weak · partial · 3-4 below | 12 → 9, -4 | 12 → 11, -1 | 12 → 10, -2 |
| weak · none · at ace level |  |  | **30 → 20, -10** |
| weak · none · 1-2 below |  |  | **15 → 5, -10** |
| weak · none · 3-4 below |  |  | 6 → 4, -2 |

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
| combined_1 | 27 | 19 | 394 → 151 | 62% | 5 | 3 | 0 |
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

| cell | combined_1 | advice_no_tm | boss_spread_near | boss_own_first_two |
|---|---|---|---|---|
| strong · full · 1-2 below | 100 → 100, 0 | 100 → 99, -1 | 100 → 100, 0 | 100 → 100, 0 |
| strong · full · 3-4 below | 100 → 98, -2 | **100 → 96, -4** | **100 → 97, -3** | 100 → 100, 0 |
| strong · partial · at ace level | 99 → 98, -1 | 99 → 100, +1 | 99 → 99, 0 | 99 → 98, -1 |
| strong · partial · 1-2 below | 98 → 94, -4 | 98 → 98, 0 | 98 → 98, 0 | 98 → 99, +1 |
| strong · partial · 3-4 below | **96 → 83, -13** | 96 → 96, +1 | **96 → 89, -6** | 96 → 94, -2 |
| strong · none · at ace level | **100 → 92, -8** |  | **100 → 97, -3** | 100 → 98, -2 |
| strong · none · 1-2 below | **98 → 87, -11** |  | 98 → 97, -1 | 98 → 98, 0 |
| strong · none · 3-4 below | **93 → 79, -14** |  | **93 → 83, -10** | **93 → 84, -9** |
| neutral · full · at ace level | 99 → 97, -2 | 99 → 96, -4 | 99 → 99, -1 | 99 → 99, 0 |
| neutral · full · 1-2 below | **99 → 96, -3** | **99 → 93, -6** | 99 → 97, -2 | 99 → 98, -1 |
| neutral · full · 3-4 below | **92 → 86, -6** | 92 → 89, -4 | 92 → 91, -1 | 92 → 91, -1 |
| neutral · partial · at ace level | 95 → 91, -4 | 95 → 94, -1 | 95 → 91, -4 | 95 → 97, +2 |
| neutral · partial · 3-4 below | **80 → 67, -13** | **80 → 74, -6** | **80 → 63, -17** | 80 → 84, +4 |
| neutral · none · at ace level | **93 → 83, -10** |  | **93 → 86, -7** | 93 → 92, -1 |
| neutral · none · 1-2 below | **83 → 71, -11** |  | **83 → 72, -11** | 83 → 83, 0 |
| neutral · none · 3-4 below | **59 → 49, -10** |  | **59 → 46, -13** | **59 → 66, +7** |
| weak · full · at ace level | **98 → 66, -31** | **98 → 86, -11** | **98 → 89, -9** | **98 → 86, -11** |
| weak · full · 3-4 below | **74 → 44, -30** | **74 → 55, -19** | 74 → 71, -2 | **74 → 54, -20** |
| weak · partial · at ace level | **89 → 55, -34** | **89 → 80, -9** | **89 → 76, -12** | **89 → 70, -19** |
| weak · partial · 1-2 below | **75 → 46, -29** | **75 → 68, -8** | **75 → 64, -11** | **75 → 59, -16** |
| weak · partial · 3-4 below | **55 → 30, -25** | 55 → 45, -10 | 55 → 50, -5 | **55 → 45, -10** |
| weak · none · at ace level | **76 → 42, -34** |  | **76 → 66, -10** | **76 → 61, -15** |
| weak · none · 1-2 below | **68 → 30, -38** |  | **68 → 54, -14** | **68 → 46, -21** |
| weak · none · 3-4 below | **40 → 16, -24** |  | 40 → 38, -2 | **40 → 26, -14** |

| cell | advice_one | tms_later | boss_no_relief | boss_sharp |
|---|---|---|---|---|
| strong · full · 1-2 below | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 |
| strong · full · 3-4 below | 100 → 99, -1 | 100 → 99, -1 | 100 → 100, 0 | 100 → 99, -1 |
| strong · partial · at ace level | 99 → 99, 0 | 99 → 99, 0 | 99 → 99, 0 | 99 → 100, +1 |
| strong · partial · 1-2 below | 98 → 99, +1 | 98 → 99, +1 | 98 → 98, 0 | 98 → 99, +1 |
| strong · partial · 3-4 below | 96 → 96, +1 | 96 → 96, +1 | 96 → 96, 0 | 96 → 96, 0 |
| strong · none · at ace level |  | 100 → 100, 0 | 100 → 100, 0 | 100 → 99, -1 |
| strong · none · 1-2 below |  | 98 → 98, 0 | 98 → 98, 0 | 98 → 96, -1 |
| strong · none · 3-4 below |  | 93 → 93, 0 | 93 → 93, 0 | 93 → 93, 0 |
| neutral · full · at ace level | 99 → 96, -4 | 99 → 99, -1 | 99 → 99, 0 | 99 → 99, 0 |
| neutral · full · 1-2 below | **99 → 91, -9** | 99 → 99, -1 | 99 → 99, 0 | 99 → 99, -1 |
| neutral · full · 3-4 below | **92 → 79, -14** | 92 → 96, +4 | 92 → 92, 0 | 92 → 97, +5 |
| neutral · partial · at ace level | **95 → 91, -4** | 95 → 94, -1 | 95 → 95, 0 | 95 → 96, +1 |
| neutral · partial · 3-4 below | **80 → 70, -10** | 80 → 79, -1 | 80 → 80, 0 | 80 → 82, +2 |
| neutral · none · at ace level |  | **93 → 90, -3** | 93 → 93, 0 | 93 → 91, -2 |
| neutral · none · 1-2 below |  | 83 → 83, 0 | 83 → 83, 0 | 83 → 78, -5 |
| neutral · none · 3-4 below |  | 59 → 56, -3 | 59 → 59, 0 | 59 → 59, -1 |
| weak · full · at ace level | 98 → 95, -2 | 98 → 96, -1 | 98 → 98, 0 | 98 → 95, -2 |
| weak · full · 3-4 below | 74 → 72, -1 | 74 → 75, +1 | 74 → 74, 0 | 74 → 74, 0 |
| weak · partial · at ace level | 89 → 82, -6 | 89 → 88, -1 | 89 → 88, -1 | 89 → 89, 0 |
| weak · partial · 1-2 below | 75 → 74, -1 | 75 → 75, 0 | 75 → 74, -1 | 75 → 78, +2 |
| weak · partial · 3-4 below | 55 → 52, -2 | 55 → 55, 0 | 55 → 55, 0 | 55 → 59, +4 |
| weak · none · at ace level |  | 76 → 78, +1 | 76 → 78, +1 | 76 → 78, +1 |
| weak · none · 1-2 below |  | 68 → 68, 0 | 68 → 65, -2 | 68 → 65, -2 |
| weak · none · 3-4 below |  | **40 → 32, -8** | 40 → 39, -1 | 40 → 40, 0 |

| cell | catch_earlier | catch_later | boss_no_items | tm_move_more |
|---|---|---|---|---|
| strong · full · 1-2 below | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 |
| strong · full · 3-4 below | 100 → 99, -1 | 100 → 100, 0 | 100 → 100, 0 | 100 → 99, -1 |
| strong · partial · at ace level | 99 → 99, 0 | 99 → 99, 0 | 99 → 100, +1 | 99 → 100, +1 |
| strong · partial · 1-2 below | 98 → 99, +1 | 98 → 98, 0 | 98 → 99, +1 | 98 → 100, +2 |
| strong · partial · 3-4 below | 96 → 94, -1 | 96 → 98, +2 | 96 → 96, +1 | 96 → 98, +2 |
| strong · none · at ace level | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 | 100 → 99, -1 |
| strong · none · 1-2 below | 98 → 99, +1 | 98 → 99, +1 | 98 → 98, 0 | 98 → 96, -1 |
| strong · none · 3-4 below | 93 → 91, -1 | 93 → 95, +2 | 93 → 94, +1 | 93 → 96, +4 |
| neutral · full · at ace level | 99 → 99, 0 | 99 → 100, +1 | 99 → 99, 0 | 99 → 99, 0 |
| neutral · full · 1-2 below | 99 → 100, +1 | 99 → 99, 0 | 99 → 99, 0 | 99 → 99, -1 |
| neutral · full · 3-4 below | **92 → 97, +5** | 92 → 93, +1 | 92 → 94, +2 | 92 → 94, +1 |
| neutral · partial · at ace level | 95 → 96, +1 | 95 → 97, +2 | 95 → 96, +1 | 95 → 97, +2 |
| neutral · partial · 3-4 below | 80 → 79, -1 | 80 → 79, -1 | 80 → 81, +1 | 80 → 82, +2 |
| neutral · none · at ace level | 93 → 91, -2 | 93 → 91, -1 | 93 → 91, -1 | **93 → 98, +5** |
| neutral · none · 1-2 below | 83 → 84, +1 | 83 → 86, +3 | 83 → 84, +1 | 83 → 80, -3 |
| neutral · none · 3-4 below | **59 → 70, +11** | 59 → 64, +4 | 59 → 63, +4 | 59 → 68, +9 |
| weak · full · at ace level | 98 → 96, -1 | 98 → 99, +1 | 98 → 99, +1 | 98 → 95, -2 |
| weak · full · 3-4 below | 74 → 75, +1 | 74 → 76, +2 | 74 → 81, +8 | 74 → 81, +8 |
| weak · partial · at ace level | 89 → 86, -2 | 89 → 90, +1 | 89 → 90, +1 | 89 → 91, +2 |
| weak · partial · 1-2 below | 75 → 79, +4 | 75 → 75, 0 | 75 → 76, +1 | 75 → 79, +4 |
| weak · partial · 3-4 below | 55 → 62, +8 | 55 → 55, 0 | 55 → 50, -5 | 55 → 61, +6 |
| weak · none · at ace level | 76 → 70, -6 | 76 → 75, -1 | 76 → 76, 0 | **76 → 86, +10** |
| weak · none · 1-2 below | 68 → 60, -8 | 68 → 66, -1 | **68 → 76, +9** | 68 → 74, +6 |
| weak · none · 3-4 below | 40 → 39, -1 | **40 → 50, +10** | 40 → 41, +1 | 40 → 49, +9 |

| cell | boss_soft_pair | boss_spread_far | boss_one_fewer | boss_plain |
|---|---|---|---|---|
| strong · full · 1-2 below | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 |
| strong · full · 3-4 below | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 |
| strong · partial · at ace level | 99 → 99, 0 | 99 → 100, +1 | 99 → 100, +1 | 99 → 100, +1 |
| strong · partial · 1-2 below | 98 → 99, +1 | 98 → 97, -1 | 98 → 100, +2 | 98 → 100, +2 |
| strong · partial · 3-4 below | **96 → 99, +4** | 96 → 99, +3 | 96 → 97, +1 | **96 → 100, +4** |
| strong · none · at ace level | 100 → 100, 0 | 100 → 99, -1 | 100 → 99, -1 | 100 → 100, 0 |
| strong · none · 1-2 below | 98 → 99, +1 | 98 → 100, +2 | 98 → 100, +2 | 98 → 100, +2 |
| strong · none · 3-4 below | 93 → 94, +1 | 93 → 97, +4 | 93 → 96, +3 | **93 → 100, +7** |
| neutral · full · at ace level | 99 → 99, 0 | 99 → 100, +1 | 99 → 100, +1 | 99 → 100, +1 |
| neutral · full · 1-2 below | 99 → 100, +1 | 99 → 99, 0 | 99 → 100, +1 | 99 → 100, +1 |
| neutral · full · 3-4 below | 92 → 96, +4 | **92 → 98, +6** | **92 → 100, +8** | **92 → 99, +7** |
| neutral · partial · at ace level | **95 → 99, +4** | **95 → 99, +4** | **95 → 98, +3** | **95 → 100, +5** |
| neutral · partial · 3-4 below | **80 → 87, +7** | **80 → 87, +7** | **80 → 95, +15** | **80 → 96, +16** |
| neutral · none · at ace level | **93 → 98, +5** | 93 → 96, +3 | 93 → 96, +4 | **93 → 99, +6** |
| neutral · none · 1-2 below | **83 → 89, +6** | **83 → 89, +6** | **83 → 94, +11** | **83 → 98, +15** |
| neutral · none · 3-4 below | **59 → 79, +20** | **59 → 76, +16** | **59 → 84, +25** | **59 → 90, +31** |
| weak · full · at ace level | 98 → 96, -1 | 98 → 100, +2 | 98 → 99, +1 | 98 → 100, +2 |
| weak · full · 3-4 below | **74 → 88, +14** | **74 → 86, +12** | **74 → 94, +20** | **74 → 100, +26** |
| weak · partial · at ace level | 89 → 90, +1 | **89 → 96, +8** | 89 → 89, 0 | **89 → 98, +9** |
| weak · partial · 1-2 below | 75 → 84, +9 | 75 → 82, +8 | 75 → 80, +5 | **75 → 94, +19** |
| weak · partial · 3-4 below | 55 → 64, +9 | **55 → 74, +19** | **55 → 70, +15** | **55 → 91, +36** |
| weak · none · at ace level | 76 → 78, +1 | **76 → 89, +12** | **76 → 91, +15** | **76 → 98, +21** |
| weak · none · 1-2 below | 68 → 65, -2 | 68 → 76, +9 | 68 → 76, +9 | **68 → 91, +24** |
| weak · none · 3-4 below | **40 → 54, +14** | **40 → 59, +19** | 40 → 50, +10 | **40 → 75, +35** |

## Rival Lilycove

Measured pooled cells: 27. Outside the band: 17. Too few fights to say: 10. Boss × type cells outside: 75.

| cell | rate | band | points |
|---|---|---|---|
| neutral · full · at ace level | 64 (58–70) | 78–88 | -14 |
| neutral · full · 1-2 below | 50 (43–56) | 68–80 | -18 |
| neutral · full · 3-4 below | 30 (25–37) | 50–65 | -20 |
| neutral · partial · at ace level | 60 (54–67) | 78–88 | -18 |
| neutral · partial · 1-2 below | 47 (41–54) | 68–80 | -21 |
| neutral · partial · 3-4 below | 28 (22–34) | 50–65 | -22 |
| neutral · none · at ace level | 55 (49–62) | 78–88 | -23 |
| neutral · none · 1-2 below | 40 (34–47) | 68–80 | -28 |
| neutral · none · 3-4 below | 22 (17–28) | 50–65 | -28 |
| weak · full · at ace level | 46 (36–57) | 60–75 | -14 |
| weak · full · 1-2 below | 29 (20–39) | 45–60 | -16 |
| weak · full · 3-4 below | 9 (4–17) | 25–40 | -16 |
| weak · partial · at ace level | 36 (27–47) | 60–75 | -24 |
| weak · partial · 1-2 below | 21 (14–31) | 45–60 | -24 |
| weak · none · at ace level | 35 (25–46) | 60–75 | -25 |
| weak · none · 1-2 below | 20 (13–30) | 45–60 | -25 |
| weak · none · 3-4 below | 8 (3–15) | 25–40 | -18 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: boss_soft_pair.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| boss_one_fewer | 27 | 21 | 375 → 101 | 73% | 4 | 2 | 1 |
| combined_1 | 27 | 21 | 375 → 101 | 73% | 4 | 2 | 1 |
| boss_spread_far | 27 | 17 | 375 → 116 | 69% | 3 | 2 | 0 |
| boss_no_items | 27 | 17 | 375 → 199 | 47% | 2 | 1 | 1 |
| tm_move_more | 27 | 14 | 375 → 204 | 45% | 1 | 0 | 0 |
| boss_plain | 27 | 27 | 375 → 219 | 42% | 2 | 20 | 5 |
| boss_no_relief | 27 | 0 | 375 → 373 | 0% | 0 | 0 | 0 |
| boss_own_first_two | 27 | 0 | 375 → 375 | 0% | 0 | 0 | 0 |
| tms_later | 27 | 1 | 375 → 375 | -0% | 0 | 0 | 0 |
| catch_later | 27 | 2 | 375 → 393 | -5% | 0 | 0 | 0 |
| catch_earlier | 27 | 3 | 375 → 428 | -14% | 0 | 0 | 1 |
| advice_no_tm | 18 | 5 | 214 → 250 | -17% | 0 | 0 | 0 |
| boss_sharp | 27 | 5 | 375 → 450 | -20% | 0 | 0 | 0 |
| advice_one | 18 | 2 | 214 → 264 | -23% | 0 | 0 | 0 |
| boss_spread_near | 27 | 11 | 375 → 573 | -53% | 0 | 0 | 1 |

| cell | boss_one_fewer | combined_1 | boss_spread_far | boss_no_items |
|---|---|---|---|---|
| neutral · full · at ace level | **64 → 79, +15** | **64 → 79, +15** | **64 → 80, +15** | **64 → 75, +10** |
| neutral · full · 1-2 below | **50 → 69, +19** | **50 → 69, +19** | **50 → 63, +13** | **50 → 65, +15** |
| neutral · full · 3-4 below | **30 → 49, +19** | **30 → 49, +19** | **30 → 47, +16** | **30 → 41, +11** |
| neutral · partial · at ace level | **60 → 77, +16** | **60 → 77, +16** | **60 → 75, +15** | **60 → 70, +10** |
| neutral · partial · 1-2 below | **47 → 65, +18** | **47 → 65, +18** | **47 → 60, +13** | **47 → 54, +7** |
| neutral · partial · 3-4 below | **28 → 42, +15** | **28 → 42, +15** | **28 → 44, +16** | 28 → 31, +4 |
| neutral · none · at ace level | **55 → 72, +16** | **55 → 72, +16** | **55 → 71, +15** | **55 → 67, +12** |
| neutral · none · 1-2 below | **40 → 60, +19** | **40 → 60, +19** | **40 → 58, +17** | **40 → 53, +12** |
| neutral · none · 3-4 below | **22 → 43, +21** | **22 → 43, +21** | **22 → 32, +10** | **22 → 29, +7** |
| weak · full · at ace level | **46 → 62, +16** | **46 → 62, +16** | 46 → 56, +10 | 46 → 49, +2 |
| weak · full · 1-2 below | **29 → 44, +15** | **29 → 44, +15** | **29 → 45, +16** | **29 → 41, +12** |
| weak · full · 3-4 below | **9 → 21, +12** | **9 → 21, +12** | **9 → 22, +14** | **9 → 21, +12** |
| weak · partial · at ace level | **36 → 56, +20** | **36 → 56, +20** | **36 → 65, +29** | 36 → 44, +8 |
| weak · partial · 1-2 below | **21 → 38, +16** | **21 → 38, +16** | **21 → 35, +14** | **21 → 38, +16** |
| weak · none · at ace level | **35 → 55, +20** | **35 → 55, +20** | **35 → 58, +22** | 35 → 46, +11 |
| weak · none · 1-2 below | **20 → 35, +15** | **20 → 35, +15** | **20 → 31, +11** | **20 → 32, +12** |
| weak · none · 3-4 below | **8 → 18, +10** | **8 → 18, +10** | 8 → 12, +5 | **8 → 19, +11** |

| cell | tm_move_more | boss_plain | boss_no_relief | boss_own_first_two |
|---|---|---|---|---|
| neutral · full · at ace level | **64 → 72, +8** | **64 → 97, +33** | 64 → 64, 0 | 64 → 64, 0 |
| neutral · full · 1-2 below | **50 → 58, +8** | **50 → 90, +40** | 50 → 50, 0 | 50 → 50, 0 |
| neutral · full · 3-4 below | 30 → 34, +3 | **30 → 75, +45** | 30 → 30, 0 | 30 → 30, 0 |
| neutral · partial · at ace level | 60 → 65, +5 | **60 → 90, +30** | 60 → 60, 0 | 60 → 60, 0 |
| neutral · partial · 1-2 below | **47 → 55, +8** | **47 → 80, +33** | 47 → 47, 0 | 47 → 47, 0 |
| neutral · partial · 3-4 below | **28 → 35, +7** | **28 → 68, +40** | 28 → 28, 0 | 28 → 28, 0 |
| neutral · none · at ace level | 55 → 61, +6 | **55 → 89, +34** | 55 → 55, 0 | 55 → 55, 0 |
| neutral · none · 1-2 below | **40 → 50, +10** | **40 → 83, +43** | 40 → 40, 0 | 40 → 40, 0 |
| neutral · none · 3-4 below | **22 → 30, +8** | **22 → 64, +42** | 22 → 22, 0 | 22 → 22, 0 |
| weak · full · at ace level | 46 → 52, +6 | **46 → 85, +39** | 46 → 45, -1 | 46 → 46, 0 |
| weak · full · 1-2 below | **29 → 39, +10** | **29 → 70, +41** | 29 → 30, +1 | 29 → 29, 0 |
| weak · full · 3-4 below | **9 → 21, +12** | **9 → 49, +40** | 9 → 9, 0 | 9 → 9, 0 |
| weak · partial · at ace level | **36 → 49, +12** | **36 → 85, +49** | 36 → 38, +1 | 36 → 36, 0 |
| weak · partial · 1-2 below | **21 → 34, +12** | **21 → 71, +50** | 21 → 24, +2 | 21 → 21, 0 |
| weak · none · at ace level | **35 → 49, +14** | **35 → 90, +55** | 35 → 35, 0 | 35 → 35, 0 |
| weak · none · 1-2 below | **20 → 36, +16** | **20 → 68, +48** | 20 → 19, -1 | 20 → 20, 0 |
| weak · none · 3-4 below | **8 → 19, +11** | **8 → 41, +34** | 8 → 8, 0 | 8 → 8, 0 |

| cell | tms_later | catch_later | catch_earlier | advice_no_tm |
|---|---|---|---|---|
| neutral · full · at ace level | 64 → 65, +1 | 64 → 62, -2 | 64 → 62, -2 | 64 → 61, -3 |
| neutral · full · 1-2 below | 50 → 47, -2 | 50 → 48, -1 | 50 → 49, 0 | 50 → 50, 0 |
| neutral · full · 3-4 below | 30 → 30, 0 | 30 → 31, 0 | 30 → 31, 0 | 30 → 28, -2 |
| neutral · partial · at ace level | 60 → 60, 0 | 60 → 57, -3 | 60 → 57, -4 | **60 → 56, -5** |
| neutral · partial · 1-2 below | 47 → 48, 0 | 47 → 45, -2 | 47 → 46, -1 | **47 → 42, -5** |
| neutral · partial · 3-4 below | **28 → 26, -2** | 28 → 26, -2 | 28 → 25, -2 | **28 → 24, -4** |
| neutral · none · at ace level | 55 → 55, 0 | 55 → 56, 0 | 55 → 54, -2 |  |
| neutral · none · 1-2 below | 40 → 41, 0 | 40 → 39, -1 | 40 → 38, -2 |  |
| neutral · none · 3-4 below | 22 → 23, +1 | **22 → 17, -5** | 22 → 21, -1 |  |
| weak · full · at ace level | 46 → 46, 0 | 46 → 50, +4 | 46 → 48, +1 | **46 → 30, -16** |
| weak · full · 1-2 below | 29 → 31, +2 | 29 → 30, +1 | 29 → 28, -1 | 29 → 31, +2 |
| weak · full · 3-4 below | 9 → 9, 0 | **9 → 14, +5** | **9 → 14, +5** | 9 → 16, +8 |
| weak · partial · at ace level | 36 → 38, +1 | 36 → 39, +2 | 36 → 39, +2 | 36 → 36, 0 |
| weak · partial · 1-2 below | 21 → 24, +2 | 21 → 24, +2 | 21 → 22, +1 | 21 → 18, -4 |
| weak · none · at ace level | 35 → 32, -2 | 35 → 39, +4 | 35 → 36, +1 |  |
| weak · none · 1-2 below | 20 → 22, +2 | 20 → 24, +4 | 20 → 16, -4 |  |
| weak · none · 3-4 below | 8 → 5, -2 | 8 → 4, -4 | 8 → 6, -1 |  |

| cell | boss_sharp | advice_one | boss_spread_near |
|---|---|---|---|
| neutral · full · at ace level | 64 → 59, -5 | **64 → 55, -9** | **64 → 53, -11** |
| neutral · full · 1-2 below | **50 → 41, -8** | 50 → 44, -6 | **50 → 40, -9** |
| neutral · full · 3-4 below | 30 → 27, -4 | 30 → 27, -4 | **30 → 23, -8** |
| neutral · partial · at ace level | **60 → 52, -8** | 60 → 60, -1 | **60 → 48, -12** |
| neutral · partial · 1-2 below | **47 → 37, -10** | 47 → 45, -2 | **47 → 38, -9** |
| neutral · partial · 3-4 below | 28 → 24, -4 | 28 → 25, -3 | **28 → 17, -10** |
| neutral · none · at ace level | **55 → 49, -6** |  | **55 → 44, -12** |
| neutral · none · 1-2 below | **40 → 32, -8** |  | **40 → 30, -10** |
| neutral · none · 3-4 below | 22 → 21, -1 |  | 22 → 17, -5 |
| weak · full · at ace level | 46 → 39, -8 | 46 → 44, -2 | 46 → 40, -6 |
| weak · full · 1-2 below | 29 → 30, +1 | 29 → 31, +2 | 29 → 25, -4 |
| weak · full · 3-4 below | 9 → 12, +4 | 9 → 10, +1 | 9 → 9, 0 |
| weak · partial · at ace level | 36 → 31, -5 | 36 → 36, 0 | 36 → 39, +2 |
| weak · partial · 1-2 below | 21 → 26, +5 | 21 → 22, +1 | 21 → 21, 0 |
| weak · none · at ace level | 35 → 35, 0 |  | **35 → 20, -15** |
| weak · none · 1-2 below | 20 → 18, -2 |  | 20 → 12, -8 |
| weak · none · 3-4 below | 8 → 11, +4 |  | 8 → 5, -2 |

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
| combined_1 | 27 | 18 | 451 → 225 | 50% | 7 | 0 | 0 |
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

| cell | combined_1 | boss_spread_near | advice_no_tm | advice_one |
|---|---|---|---|---|
| strong · partial · 3-4 below | **95 → 78, -17** | **95 → 87, -8** | 95 → 92, -3 | 95 → 97, +2 |
| strong · none · at ace level | 98 → 97, -2 | 98 → 98, 0 |  |  |
| strong · none · 1-2 below | **93 → 83, -10** | 93 → 90, -3 |  |  |
| strong · none · 3-4 below | 92 → 90, -2 | 92 → 87, -5 |  |  |
| neutral · full · 1-2 below | **96 → 90, -5** | 96 → 93, -2 | **96 → 92, -4** | **96 → 92, -4** |
| neutral · full · 3-4 below | **90 → 77, -13** | 90 → 86, -4 | **90 → 81, -9** | 90 → 86, -4 |
| neutral · partial · at ace level | **96 → 87, -10** | **96 → 92, -4** | 96 → 95, -1 | 96 → 95, -1 |
| neutral · partial · 1-2 below | **90 → 85, -6** | 90 → 86, -4 | 90 → 90, 0 | 90 → 89, -2 |
| neutral · partial · 3-4 below | **81 → 65, -16** | **81 → 75, -7** | 81 → 79, -2 | 81 → 85, +4 |
| neutral · none · at ace level | **94 → 88, -7** | **94 → 89, -5** |  |  |
| neutral · none · 1-2 below | **88 → 81, -7** | **88 → 82, -6** |  |  |
| neutral · none · 3-4 below | **79 → 61, -18** | **79 → 69, -10** |  |  |
| weak · full · 1-2 below | **95 → 87, -8** | **95 → 87, -8** | 95 → 92, -3 | **95 → 82, -13** |
| weak · full · 3-4 below | 77 → 75, -2 | 77 → 73, -3 | 77 → 72, -5 | 77 → 77, 0 |
| weak · partial · at ace level | **90 → 72, -18** | 90 → 87, -3 | 90 → 85, -5 | 90 → 83, -7 |
| weak · partial · 1-2 below | **87 → 75, -12** | **87 → 75, -12** | 87 → 80, -7 | **87 → 80, -7** |
| weak · partial · 3-4 below | **77 → 62, -15** | 77 → 73, -3 | 77 → 75, -2 | 77 → 73, -3 |
| weak · none · at ace level | **75 → 62, -13** | 75 → 63, -12 |  |  |
| weak · none · 1-2 below | **55 → 38, -17** | 55 → 55, 0 |  |  |
| weak · none · 3-4 below | **55 → 30, -25** | **55 → 33, -22** |  |  |

| cell | catch_later | boss_own_first_two | boss_sharp | tms_later |
|---|---|---|---|---|
| strong · partial · 3-4 below | 95 → 90, -5 | 95 → 93, -2 | 95 → 95, 0 | 95 → 97, +2 |
| strong · none · at ace level | 98 → 98, 0 | 98 → 98, 0 | 98 → 98, 0 | 98 → 100, +2 |
| strong · none · 1-2 below | 93 → 93, 0 | 93 → 95, +2 | 93 → 93, 0 | 93 → 93, 0 |
| strong · none · 3-4 below | 92 → 88, -3 | 92 → 88, -3 | 92 → 92, 0 | 92 → 92, 0 |
| neutral · full · 1-2 below | 96 → 94, -2 | 96 → 94, -2 | 96 → 96, 0 | 96 → 96, 0 |
| neutral · full · 3-4 below | 90 → 88, -2 | 90 → 89, -1 | 90 → 90, 0 | 90 → 90, 0 |
| neutral · partial · at ace level | 96 → 96, 0 | 96 → 97, +1 | 96 → 96, 0 | 96 → 96, 0 |
| neutral · partial · 1-2 below | 90 → 90, -1 | 90 → 91, +1 | 90 → 91, 0 | 90 → 90, 0 |
| neutral · partial · 3-4 below | 81 → 79, -2 | 81 → 82, +1 | 81 → 80, -1 | 81 → 80, -1 |
| neutral · none · at ace level | 94 → 93, -1 | 94 → 94, 0 | 94 → 94, 0 | 94 → 94, 0 |
| neutral · none · 1-2 below | 88 → 86, -2 | 88 → 85, -2 | 88 → 88, 0 | 88 → 88, 0 |
| neutral · none · 3-4 below | **79 → 73, -6** | 79 → 78, -1 | 79 → 79, 0 | 79 → 78, 0 |
| weak · full · 1-2 below | 95 → 92, -3 | 95 → 95, 0 | 95 → 95, 0 | 95 → 95, 0 |
| weak · full · 3-4 below | 77 → 82, +5 | 77 → 75, -2 | 77 → 77, 0 | 77 → 77, 0 |
| weak · partial · at ace level | 90 → 88, -2 | 90 → 88, -2 | 90 → 90, 0 | 90 → 90, 0 |
| weak · partial · 1-2 below | 87 → 82, -5 | 87 → 82, -5 | 87 → 87, 0 | 87 → 87, 0 |
| weak · partial · 3-4 below | **77 → 67, -10** | 77 → 73, -3 | 77 → 77, 0 | 77 → 77, 0 |
| weak · none · at ace level | 75 → 73, -2 | 75 → 72, -3 | 75 → 75, 0 | 75 → 77, +2 |
| weak · none · 1-2 below | 55 → 55, 0 | 55 → 55, 0 | 55 → 55, 0 | 55 → 55, 0 |
| weak · none · 3-4 below | 55 → 48, -7 | 55 → 52, -3 | 55 → 55, 0 | 55 → 53, -2 |

| cell | catch_earlier | boss_no_relief | boss_no_items | tm_move_more |
|---|---|---|---|---|
| strong · partial · 3-4 below | 95 → 97, +2 | 95 → 95, 0 | 95 → 92, -3 | 95 → 92, -3 |
| strong · none · at ace level | 98 → 98, 0 | 98 → 98, 0 | 98 → 98, 0 | 98 → 100, +2 |
| strong · none · 1-2 below | 93 → 97, +3 | 93 → 93, 0 | 93 → 95, +2 | 93 → 98, +5 |
| strong · none · 3-4 below | 92 → 92, 0 | 92 → 92, 0 | 92 → 90, -2 | 92 → 93, +2 |
| neutral · full · 1-2 below | 96 → 95, 0 | 96 → 96, 0 | 96 → 96, 0 | 96 → 95, -1 |
| neutral · full · 3-4 below | 90 → 89, -1 | 90 → 90, 0 | 90 → 91, +1 | 90 → 90, 0 |
| neutral · partial · at ace level | 96 → 95, -1 | 96 → 96, 0 | 96 → 97, 0 | 96 → 96, 0 |
| neutral · partial · 1-2 below | 90 → 90, -1 | 90 → 91, 0 | 90 → 92, +2 | 90 → 93, +2 |
| neutral · partial · 3-4 below | 81 → 83, +2 | 81 → 80, -1 | 81 → 84, +2 | 81 → 80, -2 |
| neutral · none · at ace level | 94 → 95, +1 | 94 → 94, 0 | 94 → 95, +1 | 94 → 90, -4 |
| neutral · none · 1-2 below | 88 → 88, 0 | 88 → 88, 0 | 88 → 88, 0 | 88 → 92, +4 |
| neutral · none · 3-4 below | 79 → 78, 0 | 79 → 78, -1 | 79 → 78, 0 | 79 → 80, +1 |
| weak · full · 1-2 below | 95 → 95, 0 | 95 → 93, -2 | 95 → 92, -3 | 95 → 97, +2 |
| weak · full · 3-4 below | 77 → 78, +2 | 77 → 82, +5 | 77 → 82, +5 | **77 → 88, +12** |
| weak · partial · at ace level | 90 → 87, -3 | 90 → 90, 0 | 90 → 87, -3 | 90 → 90, 0 |
| weak · partial · 1-2 below | 87 → 90, +3 | 87 → 88, +2 | **87 → 93, +7** | 87 → 92, +5 |
| weak · partial · 3-4 below | 77 → 75, -2 | 77 → 82, +5 | 77 → 83, +7 | 77 → 80, +3 |
| weak · none · at ace level | 75 → 77, +2 | 75 → 75, 0 | 75 → 78, +3 | **75 → 90, +15** |
| weak · none · 1-2 below | 55 → 58, +3 | **55 → 67, +12** | 55 → 62, +7 | 55 → 63, +8 |
| weak · none · 3-4 below | 55 → 57, +2 | 55 → 58, +3 | 55 → 53, -2 | 55 → 62, +7 |

| cell | boss_one_fewer | boss_soft_pair | boss_spread_far | boss_plain |
|---|---|---|---|---|
| strong · partial · 3-4 below | 95 → 93, -2 | 95 → 95, 0 | 95 → 93, -2 | 95 → 97, +2 |
| strong · none · at ace level | 98 → 100, +2 | 98 → 98, 0 | 98 → 98, 0 | 98 → 100, +2 |
| strong · none · 1-2 below | 93 → 95, +2 | 93 → 98, +5 | 93 → 98, +5 | 93 → 95, +2 |
| strong · none · 3-4 below | **92 → 100, +8** | 92 → 97, +5 | 92 → 92, 0 | 92 → 97, +5 |
| neutral · full · 1-2 below | 96 → 98, +2 | 96 → 98, +2 | 96 → 97, +1 | **96 → 99, +3** |
| neutral · full · 3-4 below | 90 → 92, +2 | 90 → 92, +2 | **90 → 95, +5** | **90 → 98, +8** |
| neutral · partial · at ace level | 96 → 96, 0 | 96 → 96, 0 | 96 → 98, +2 | **96 → 99, +3** |
| neutral · partial · 1-2 below | **90 → 95, +5** | 90 → 93, +2 | **90 → 96, +5** | **90 → 99, +9** |
| neutral · partial · 3-4 below | **81 → 90, +8** | 81 → 85, +4 | **81 → 90, +9** | **81 → 96, +15** |
| neutral · none · at ace level | 94 → 95, 0 | 94 → 93, -1 | 94 → 96, +2 | 94 → 97, +3 |
| neutral · none · 1-2 below | **88 → 94, +6** | 88 → 90, +2 | **88 → 94, +6** | **88 → 98, +10** |
| neutral · none · 3-4 below | **79 → 87, +8** | **79 → 85, +7** | **79 → 86, +8** | **79 → 93, +15** |
| weak · full · 1-2 below | 95 → 95, 0 | 95 → 98, +3 | 95 → 92, -3 | 95 → 97, +2 |
| weak · full · 3-4 below | **77 → 90, +13** | **77 → 97, +20** | **77 → 93, +17** | **77 → 95, +18** |
| weak · partial · at ace level | 90 → 88, -2 | 90 → 95, +5 | 90 → 95, +5 | 90 → 97, +7 |
| weak · partial · 1-2 below | 87 → 90, +3 | 87 → 93, +7 | 87 → 87, 0 | 87 → 90, +3 |
| weak · partial · 3-4 below | 77 → 80, +3 | **77 → 87, +10** | 77 → 88, +12 | **77 → 90, +13** |
| weak · none · at ace level | **75 → 87, +12** | 75 → 85, +10 | **75 → 87, +12** | **75 → 93, +18** |
| weak · none · 1-2 below | **55 → 78, +23** | **55 → 77, +22** | **55 → 77, +22** | **55 → 87, +32** |
| weak · none · 3-4 below | 55 → 65, +10 | 55 → 67, +12 | 55 → 63, +8 | **55 → 70, +15** |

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
| combined_1 | 27 | 19 | 239 → 131 | 45% | 6 | 10 | 2 |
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

| cell | advice_one | advice_no_tm | boss_spread_near | combined_1 |
|---|---|---|---|---|
| strong · partial · at ace level | 100 → 98, -2 | 100 → 100, 0 | 100 → 98, -2 | 100 → 98, -2 |
| strong · none · at ace level |  |  | 94 → 96, +2 | 94 → 90, -4 |
| strong · none · 1-2 below |  |  | 90 → 84, -6 | 90 → 84, -6 |
| strong · none · 3-4 below |  |  | 79 → 70, -9 | **79 → 68, -11** |
| neutral · none · at ace level |  |  | **85 → 76, -9** | **85 → 65, -19** |
| neutral · none · 1-2 below |  |  | **83 → 67, -16** | **83 → 51, -32** |
| neutral · none · 3-4 below |  |  | 58 → 51, -7 | **58 → 34, -24** |
| weak · partial · 3-4 below | **60 → 48, -12** | 60 → 50, -10 | **60 → 35, -25** | **60 → 25, -35** |
| weak · none · at ace level |  |  | **72 → 53, -18** | **72 → 35, -37** |
| weak · none · 1-2 below |  |  | 57 → 60, +3 | **57 → 23, -33** |
| weak · none · 3-4 below |  |  | 42 → 33, -8 | **42 → 10, -32** |

| cell | boss_own_first_two | boss_sharp | catch_later | catch_earlier |
|---|---|---|---|---|
| strong · partial · at ace level | 100 → 100, 0 | 100 → 98, -2 | 100 → 98, -2 | 100 → 100, 0 |
| strong · none · at ace level | 94 → 96, +2 | 94 → 95, +1 | 94 → 90, -4 | 94 → 95, +1 |
| strong · none · 1-2 below | 90 → 92, +2 | 90 → 82, -8 | **90 → 82, -8** | 90 → 90, 0 |
| strong · none · 3-4 below | 79 → 82, +4 | **79 → 64, -15** | 79 → 72, -6 | 79 → 78, -1 |
| neutral · none · at ace level | **85 → 78, -6** | 85 → 82, -3 | 85 → 85, 0 | 85 → 85, 0 |
| neutral · none · 1-2 below | **83 → 75, -8** | **83 → 71, -12** | 83 → 81, -2 | 83 → 80, -3 |
| neutral · none · 3-4 below | 58 → 59, +1 | **58 → 49, -9** | 58 → 57, 0 | **58 → 64, +6** |
| weak · partial · 3-4 below | **60 → 43, -17** | 60 → 47, -13 | 60 → 53, -7 | 60 → 57, -3 |
| weak · none · at ace level | **72 → 53, -18** | 72 → 78, +7 | 72 → 77, +5 | 72 → 70, -2 |
| weak · none · 1-2 below | **57 → 42, -15** | 57 → 50, -7 | 57 → 57, 0 | 57 → 60, +3 |
| weak · none · 3-4 below | **42 → 32, -10** | 42 → 32, -10 | 42 → 35, -7 | 42 → 38, -3 |

| cell | tms_later | boss_no_relief | tm_move_more | boss_spread_far |
|---|---|---|---|---|
| strong · partial · at ace level | 100 → 100, 0 | 100 → 100, 0 | 100 → 96, -4 | 100 → 99, -1 |
| strong · none · at ace level | 94 → 94, 0 | 94 → 94, 0 | 94 → 92, -1 | 94 → 94, 0 |
| strong · none · 1-2 below | 90 → 90, 0 | 90 → 91, +1 | 90 → 88, -2 | 90 → 86, -4 |
| strong · none · 3-4 below | 79 → 79, 0 | 79 → 79, 0 | 79 → 70, -9 | 79 → 76, -2 |
| neutral · none · at ace level | 85 → 85, 0 | 85 → 87, +2 | 85 → 87, +3 | **85 → 91, +6** |
| neutral · none · 1-2 below | 83 → 83, 0 | 83 → 80, -4 | 83 → 81, -2 | 83 → 85, +2 |
| neutral · none · 3-4 below | 58 → 58, 0 | 58 → 62, +5 | 58 → 65, +7 | **58 → 75, +17** |
| weak · partial · 3-4 below | 60 → 60, 0 | 60 → 58, -2 | 60 → 55, -5 | 60 → 63, +3 |
| weak · none · at ace level | 72 → 72, 0 | **72 → 62, -10** | 72 → 77, +5 | 72 → 83, +12 |
| weak · none · 1-2 below | 57 → 57, 0 | 57 → 62, +5 | 57 → 63, +7 | **57 → 73, +17** |
| weak · none · 3-4 below | 42 → 42, 0 | **42 → 53, +12** | 42 → 42, 0 | 42 → 57, +15 |

| cell | boss_no_items | boss_one_fewer | boss_soft_pair | boss_plain |
|---|---|---|---|---|
| strong · partial · at ace level | 100 → 99, -1 | 100 → 100, 0 | 100 → 100, 0 | 100 → 99, -1 |
| strong · none · at ace level | **94 → 100, +6** | **94 → 100, +6** | **94 → 100, +6** | **94 → 99, +5** |
| strong · none · 1-2 below | 90 → 92, +2 | 90 → 95, +5 | **90 → 99, +9** | 90 → 96, +6 |
| strong · none · 3-4 below | 79 → 80, +1 | **79 → 96, +18** | **79 → 98, +19** | **79 → 96, +18** |
| neutral · none · at ace level | **85 → 92, +8** | **85 → 93, +8** | **85 → 94, +9** | **85 → 99, +15** |
| neutral · none · 1-2 below | 83 → 88, +5 | **83 → 90, +6** | **83 → 95, +11** | **83 → 97, +14** |
| neutral · none · 3-4 below | **58 → 70, +12** | **58 → 75, +17** | **58 → 81, +24** | **58 → 94, +36** |
| weak · partial · 3-4 below | 60 → 70, +10 | 60 → 62, +2 | **60 → 73, +13** | **60 → 95, +35** |
| weak · none · at ace level | **72 → 85, +13** | 72 → 83, +12 | **72 → 88, +17** | **72 → 92, +20** |
| weak · none · 1-2 below | **57 → 80, +23** | **57 → 78, +22** | **57 → 83, +27** | **57 → 100, +43** |
| weak · none · 3-4 below | 42 → 53, +12 | **42 → 68, +27** | **42 → 55, +13** | **42 → 82, +40** |

## Wally Victory Road

Measured pooled cells: 27. Outside the band: 3. Too few fights to say: 24. Boss × type cells outside: 11.

| cell | rate | band | points |
|---|---|---|---|
| strong · full · 3-4 below | 89 (83–93) | 65–80 | +9 |
| strong · partial · 3-4 below | 91 (85–94) | 65–80 | +11 |
| strong · none · 3-4 below | 92 (86–96) | 65–80 | +12 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: boss_soft_pair, catch_later, tms_later.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| boss_sharp | 27 | 2 | 60 → 34 | 44% | 1 | 0 | 0 |
| boss_spread_near | 27 | 10 | 60 → 50 | 17% | 1 | 1 | 6 |
| combined_1 | 27 | 10 | 60 → 50 | 17% | 1 | 1 | 6 |
| advice_no_tm | 18 | 0 | 42 → 36 | 13% | 0 | 0 | 0 |
| catch_earlier | 27 | 1 | 60 → 59 | 1% | 0 | 0 | 0 |
| boss_own_first_two | 27 | 0 | 60 → 60 | 0% | 0 | 0 | 0 |
| advice_one | 18 | 2 | 42 → 51 | -22% | 1 | 0 | 1 |
| tm_move_more | 27 | 2 | 60 → 83 | -39% | 0 | 0 | 1 |
| boss_no_relief | 27 | 2 | 60 → 85 | -42% | 0 | 0 | 1 |
| boss_spread_far | 27 | 12 | 60 → 148 | -147% | 1 | 0 | 7 |
| boss_no_items | 27 | 16 | 60 → 245 | -308% | 0 | 1 | 13 |
| boss_one_fewer | 27 | 14 | 60 → 260 | -333% | 0 | 1 | 11 |
| boss_plain | 27 | 25 | 60 → 521 | -768% | 0 | 1 | 14 |

| cell | boss_sharp | boss_spread_near | combined_1 | advice_no_tm |
|---|---|---|---|---|
| strong · full · 3-4 below | 89 → 90, +1 | 89 → 85, -4 | 89 → 85, -4 | 89 → 91, +1 |
| strong · partial · 3-4 below | 91 → 86, -4 | **91 → 84, -7** | **91 → 84, -7** | 91 → 89, -1 |
| strong · none · 3-4 below | **92 → 84, -8** | **92 → 78, -14** | **92 → 78, -14** |  |

| cell | catch_earlier | boss_own_first_two | advice_one | tm_move_more |
|---|---|---|---|---|
| strong · full · 3-4 below | 89 → 91, +1 | 89 → 89, 0 | 89 → 94, +4 | 89 → 89, -1 |
| strong · partial · 3-4 below | 91 → 92, +1 | 91 → 91, 0 | 91 → 90, -1 | 91 → 88, -3 |
| strong · none · 3-4 below | 92 → 91, -1 | 92 → 92, 0 |  | 92 → 91, -1 |

| cell | boss_no_relief | boss_spread_far | boss_no_items | boss_one_fewer |
|---|---|---|---|---|
| strong · full · 3-4 below | 89 → 90, +1 | 89 → 93, +4 | 89 → 91, +2 | 89 → 94, +4 |
| strong · partial · 3-4 below | 91 → 93, +2 | 91 → 92, +1 | 91 → 91, +1 | **91 → 96, +6** |
| strong · none · 3-4 below | 92 → 91, -1 | 92 → 91, -1 | 92 → 89, -4 | 92 → 91, -1 |

| cell | boss_plain |
|---|---|
| strong · full · 3-4 below | **89 → 97, +8** |
| strong · partial · 3-4 below | **91 → 97, +6** |
| strong · none · 3-4 below | **92 → 100, +8** |

## Rival Ever Grande

Measured pooled cells: 27. Outside the band: 13. Too few fights to say: 14. Boss × type cells outside: 37.

| cell | rate | band | points |
|---|---|---|---|
| strong · full · at ace level | 82 (74–88) | 88–95 | -6 |
| strong · partial · at ace level | 78 (70–85) | 88–95 | -10 |
| strong · none · at ace level | 77 (68–83) | 88–95 | -11 |
| neutral · full · at ace level | 51 (42–60) | 78–88 | -27 |
| neutral · full · 1-2 below | 51 (42–60) | 68–80 | -17 |
| neutral · partial · at ace level | 55 (46–64) | 78–88 | -23 |
| neutral · partial · 1-2 below | 50 (41–59) | 68–80 | -18 |
| neutral · none · at ace level | 63 (54–71) | 78–88 | -15 |
| neutral · none · 1-2 below | 45 (36–54) | 68–80 | -23 |
| neutral · none · 3-4 below | 37 (29–46) | 50–65 | -13 |
| weak · partial · at ace level | 50 (41–59) | 60–75 | -10 |
| weak · none · at ace level | 42 (34–51) | 60–75 | -18 |
| weak · none · 1-2 below | 36 (28–45) | 45–60 | -9 |

The simulator said "impossible" (no such fight), where the game as it is has one, for some or all of this boss's fights under: boss_soft_pair, catch_later, tms_later.

| switch | cells counted | can be told | distance (calculated) | closed (calculated) | brought in | jumped past | thrown out |
|---|---|---|---|---|---|---|---|
| boss_no_items | 27 | 26 | 237 → 33 | 86% | 18 | 1 | 3 |
| boss_one_fewer | 27 | 25 | 237 → 34 | 86% | 17 | 4 | 3 |
| combined_1 | 27 | 27 | 237 → 105 | 56% | 11 | 12 | 4 |
| boss_spread_far | 27 | 13 | 237 → 130 | 45% | 7 | 0 | 1 |
| tm_move_more | 27 | 4 | 237 → 177 | 25% | 1 | 0 | 1 |
| boss_own_first_two | 27 | 0 | 237 → 237 | 0% | 0 | 0 | 0 |
| advice_no_tm | 18 | 0 | 140 → 144 | -3% | 0 | 0 | 0 |
| advice_one | 18 | 2 | 140 → 145 | -4% | 0 | 0 | 1 |
| boss_no_relief | 27 | 4 | 237 → 247 | -4% | 1 | 0 | 0 |
| catch_earlier | 27 | 1 | 237 → 252 | -6% | 0 | 0 | 0 |
| boss_sharp | 27 | 3 | 237 → 318 | -34% | 0 | 0 | 0 |
| boss_plain | 27 | 27 | 237 → 365 | -54% | 1 | 22 | 4 |
| boss_spread_near | 27 | 15 | 237 → 445 | -88% | 0 | 0 | 2 |

| cell | boss_no_items | boss_one_fewer | combined_1 | boss_spread_far |
|---|---|---|---|---|
| strong · full · at ace level | 82 → 85, +3 | 82 → 86, +4 | **82 → 92, +10** | 82 → 88, +6 |
| strong · partial · at ace level | **78 → 88, +10** | **78 → 91, +12** | **78 → 95, +17** | **78 → 90, +12** |
| strong · none · at ace level | **77 → 88, +11** | **77 → 91, +14** | **77 → 93, +17** | **77 → 88, +11** |
| neutral · full · at ace level | **51 → 79, +28** | **51 → 76, +25** | **51 → 82, +32** | **51 → 60, +9** |
| neutral · full · 1-2 below | **51 → 72, +21** | **51 → 69, +18** | **51 → 72, +21** | 51 → 56, +5 |
| neutral · partial · at ace level | **55 → 80, +25** | **55 → 78, +23** | **55 → 78, +23** | 55 → 62, +7 |
| neutral · partial · 1-2 below | **50 → 74, +24** | **50 → 69, +19** | **50 → 76, +26** | **50 → 59, +9** |
| neutral · none · at ace level | **63 → 76, +12** | **63 → 82, +19** | **63 → 82, +18** | 63 → 67, +3 |
| neutral · none · 1-2 below | **45 → 73, +28** | **45 → 70, +25** | **45 → 81, +36** | **45 → 61, +16** |
| neutral · none · 3-4 below | **37 → 57, +20** | **37 → 55, +18** | **37 → 67, +30** | 37 → 40, +3 |
| weak · partial · at ace level | **50 → 64, +14** | **50 → 67, +17** | **50 → 69, +19** | 50 → 54, +4 |
| weak · none · at ace level | **42 → 57, +14** | **42 → 63, +21** | **42 → 70, +28** | 42 → 44, +2 |
| weak · none · 1-2 below | **36 → 52, +17** | **36 → 58, +22** | **36 → 63, +28** | 36 → 39, +3 |

| cell | tm_move_more | boss_own_first_two | advice_no_tm | advice_one |
|---|---|---|---|---|
| strong · full · at ace level | 82 → 85, +3 | 82 → 82, 0 | 82 → 76, -6 | 82 → 85, +3 |
| strong · partial · at ace level | 78 → 82, +3 | 78 → 78, 0 | 78 → 79, +1 | 78 → 82, +3 |
| strong · none · at ace level | 77 → 79, +2 | 77 → 77, 0 |  |  |
| neutral · full · at ace level | **51 → 68, +17** | 51 → 51, 0 | 51 → 53, +2 | 51 → 56, +5 |
| neutral · full · 1-2 below | 51 → 47, -4 | 51 → 51, 0 | 51 → 48, -2 | 51 → 49, -2 |
| neutral · partial · at ace level | 55 → 56, +1 | 55 → 55, 0 | 55 → 57, +2 | 55 → 60, +5 |
| neutral · partial · 1-2 below | 50 → 53, +3 | 50 → 50, 0 | 50 → 52, +2 | 50 → 51, +1 |
| neutral · none · at ace level | 63 → 58, -6 | 63 → 63, 0 |  |  |
| neutral · none · 1-2 below | 45 → 53, +8 | 45 → 45, 0 |  |  |
| neutral · none · 3-4 below | 37 → 41, +4 | 37 → 37, 0 |  |  |
| weak · partial · at ace level | 50 → 55, +5 | 50 → 50, 0 | 50 → 50, 0 | 50 → 49, -1 |
| weak · none · at ace level | 42 → 52, +9 | 42 → 42, 0 |  |  |
| weak · none · 1-2 below | 36 → 37, +1 | 36 → 36, 0 |  |  |

| cell | boss_no_relief | catch_earlier | boss_sharp | boss_plain |
|---|---|---|---|---|
| strong · full · at ace level | 82 → 81, -1 | 82 → 78, -3 | **82 → 73, -8** | **82 → 99, +18** |
| strong · partial · at ace level | 78 → 79, +1 | 78 → 75, -3 | 78 → 80, +2 | **78 → 98, +20** |
| strong · none · at ace level | 77 → 78, +2 | **77 → 72, -5** | 77 → 81, +4 | **77 → 94, +18** |
| neutral · full · at ace level | **51 → 59, +8** | 51 → 53, +2 | 51 → 59, +8 | **51 → 92, +42** |
| neutral · full · 1-2 below | 51 → 54, +3 | 51 → 52, +1 | 51 → 42, -8 | **51 → 91, +40** |
| neutral · partial · at ace level | 55 → 53, -2 | 55 → 53, -2 | 55 → 52, -3 | **55 → 92, +37** |
| neutral · partial · 1-2 below | 50 → 57, +7 | 50 → 51, +1 | 50 → 48, -2 | **50 → 87, +37** |
| neutral · none · at ace level | **63 → 53, -10** | 63 → 62, -1 | **63 → 52, -11** | **63 → 96, +32** |
| neutral · none · 1-2 below | 45 → 48, +3 | 45 → 48, +3 | 45 → 41, -4 | **45 → 93, +48** |
| neutral · none · 3-4 below | 37 → 38, +1 | 37 → 38, +2 | 37 → 31, -6 | **37 → 81, +44** |
| weak · partial · at ace level | 50 → 46, -4 | 50 → 49, -1 | 50 → 43, -7 | **50 → 82, +32** |
| weak · none · at ace level | 42 → 43, +1 | 42 → 42, 0 | 42 → 34, -8 | **42 → 83, +41** |
| weak · none · 1-2 below | 36 → 32, -3 | 36 → 36, 0 | 36 → 40, +4 | **36 → 87, +51** |

| cell | boss_spread_near |
|---|---|
| strong · full · at ace level | **82 → 72, -10** |
| strong · partial · at ace level | 78 → 72, -7 |
| strong · none · at ace level | 77 → 78, +1 |
| neutral · full · at ace level | 51 → 48, -3 |
| neutral · full · 1-2 below | **51 → 38, -13** |
| neutral · partial · at ace level | 55 → 52, -3 |
| neutral · partial · 1-2 below | 50 → 43, -7 |
| neutral · none · at ace level | **63 → 52, -11** |
| neutral · none · 1-2 below | 45 → 40, -5 |
| neutral · none · 3-4 below | **37 → 28, -9** |
| weak · partial · at ace level | **50 → 39, -11** |
| weak · none · at ace level | 42 → 35, -8 |
| weak · none · 1-2 below | **36 → 28, -8** |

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
| combined_1 | 27 | 18 | 266 → 221 | 17% | 2 | 3 | 6 |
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

| cell | boss_spread_near | boss_sharp | combined_1 | advice_one |
|---|---|---|---|---|
| strong · full · at ace level | 90 → 91, +1 | 90 → 92, +2 | 90 → 84, -6 | **90 → 98, +8** |
| strong · none · at ace level | 98 → 94, -3 | **98 → 92, -6** | **98 → 89, -8** |  |
| strong · none · 1-2 below | **96 → 88, -8** | 96 → 90, -6 | **96 → 78, -18** |  |
| strong · none · 3-4 below | **92 → 75, -17** | 92 → 85, -7 | **92 → 66, -26** |  |
| neutral · none · at ace level | **88 → 78, -11** | 88 → 88, -1 | **88 → 74, -14** |  |
| neutral · none · 1-2 below | **87 → 74, -13** | **87 → 78, -9** | **87 → 61, -26** |  |
| neutral · none · 3-4 below | **69 → 57, -13** | 69 → 67, -2 | **69 → 56, -14** |  |
| weak · full · at ace level | 53 → 53, 0 | **53 → 67, +13** | 53 → 52, -2 | 53 → 60, +7 |
| weak · none · 1-2 below | **65 → 45, -20** | 65 → 60, -5 | **65 → 50, -15** |  |
| weak · none · 3-4 below | 48 → 45, -3 | 48 → 48, 0 | 48 → 38, -10 |  |

| cell | boss_no_relief | catch_earlier | tm_move_more | boss_own_first_two |
|---|---|---|---|---|
| strong · full · at ace level | 90 → 90, 0 | 90 → 90, 0 | 90 → 91, +1 | 90 → 91, +1 |
| strong · none · at ace level | 98 → 98, 0 | 98 → 98, 0 | 98 → 97, -1 | 98 → 98, +1 |
| strong · none · 1-2 below | 96 → 96, 0 | 96 → 95, -1 | **96 → 90, -6** | 96 → 97, +1 |
| strong · none · 3-4 below | 92 → 92, 0 | 92 → 91, -1 | 92 → 88, -4 | 92 → 93, +2 |
| neutral · none · at ace level | 88 → 88, 0 | 88 → 88, -1 | 88 → 88, -1 | 88 → 88, -1 |
| neutral · none · 1-2 below | 87 → 87, 0 | 87 → 86, -1 | 87 → 83, -4 | 87 → 89, +2 |
| neutral · none · 3-4 below | 69 → 69, 0 | 69 → 68, -1 | 69 → 77, +7 | 69 → 74, +5 |
| weak · full · at ace level | 53 → 55, +2 | 53 → 50, -3 | 53 → 55, +2 | 53 → 47, -7 |
| weak · none · 1-2 below | **65 → 58, -7** | 65 → 63, -2 | 65 → 57, -8 | 65 → 55, -10 |
| weak · none · 3-4 below | 48 → 43, -5 | 48 → 48, 0 | 48 → 55, +7 | 48 → 45, -3 |

| cell | boss_spread_far | boss_soft_pair | boss_one_fewer | advice_no_tm |
|---|---|---|---|---|
| strong · full · at ace level | 90 → 95, +5 | 90 → 92, +2 | **90 → 96, +6** | 90 → 87, -3 |
| strong · none · at ace level | 98 → 99, +2 | 98 → 98, +1 | 98 → 98, 0 |  |
| strong · none · 1-2 below | 96 → 99, +3 | 96 → 96, 0 | 96 → 93, -2 |  |
| strong · none · 3-4 below | 92 → 94, +2 | 92 → 94, +2 | 92 → 91, -1 |  |
| neutral · none · at ace level | 88 → 88, 0 | 88 → 92, +3 | 88 → 93, +5 |  |
| neutral · none · 1-2 below | 87 → 87, -1 | 87 → 89, +2 | 87 → 93, +6 |  |
| neutral · none · 3-4 below | 69 → 76, +7 | **69 → 82, +12** | **69 → 82, +13** |  |
| weak · full · at ace level | **53 → 67, +13** | 53 → 57, +3 | **53 → 72, +18** | 53 → 53, 0 |
| weak · none · 1-2 below | 65 → 70, +5 | 65 → 67, +2 | 65 → 72, +7 |  |
| weak · none · 3-4 below | 48 → 58, +10 | 48 → 52, +3 | **48 → 63, +15** |  |

| cell | boss_no_items | boss_plain |
|---|---|---|
| strong · full · at ace level | **90 → 96, +6** | **90 → 100, +10** |
| strong · none · at ace level | 98 → 99, +2 | 98 → 100, +2 |
| strong · none · 1-2 below | 96 → 98, +2 | **96 → 100, +4** |
| strong · none · 3-4 below | 92 → 92, 0 | **92 → 98, +7** |
| neutral · none · at ace level | **88 → 94, +6** | **88 → 99, +11** |
| neutral · none · 1-2 below | 87 → 89, +2 | **87 → 97, +10** |
| neutral · none · 3-4 below | **69 → 82, +12** | **69 → 97, +27** |
| weak · full · at ace level | **53 → 73, +20** | **53 → 97, +43** |
| weak · none · 1-2 below | **65 → 78, +13** | **65 → 95, +30** |
| weak · none · 3-4 below | **48 → 68, +20** | **48 → 95, +47** |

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
| combined_1 | 27 | 15 | 376 → 303 | 19% | 3 | 0 | 2 |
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

| cell | advice_one | combined_1 | boss_soft_pair | boss_spread_near |
|---|---|---|---|---|
| strong · partial · at ace level | 100 → 99, -1 | **100 → 97, -3** | 100 → 99, -1 | **100 → 96, -4** |
| strong · partial · 1-2 below | 97 → 95, -2 | **97 → 89, -9** | 97 → 96, -1 | 97 → 96, -1 |
| strong · partial · 3-4 below | 94 → 91, -3 | **94 → 84, -10** | **94 → 84, -9** | **94 → 86, -7** |
| strong · none · at ace level |  | **100 → 96, -4** | 100 → 99, -1 | 100 → 98, -2 |
| strong · none · 1-2 below |  | **99 → 90, -9** | 99 → 94, -4 | 99 → 95, -4 |
| strong · none · 3-4 below |  | **92 → 86, -6** | 92 → 88, -4 | 92 → 87, -5 |
| neutral · full · 3-4 below | 92 → 91, -1 | **92 → 86, -6** | 92 → 89, -4 | **92 → 84, -9** |
| neutral · partial · at ace level | 95 → 96, +1 | **95 → 86, -9** | 95 → 94, -1 | 95 → 92, -3 |
| neutral · partial · 1-2 below | 95 → 94, -1 | 95 → 92, -3 | **95 → 89, -6** | 95 → 91, -4 |
| neutral · partial · 3-4 below | 89 → 88, -1 | **89 → 80, -9** | **89 → 80, -9** | 89 → 84, -4 |
| neutral · none · at ace level |  | 94 → 91, -4 | 94 → 91, -3 | 94 → 93, -1 |
| neutral · none · 1-2 below |  | **95 → 87, -8** | 95 → 92, -3 | **95 → 89, -6** |
| neutral · none · 3-4 below |  | 86 → 85, -1 | 86 → 87, +1 | 86 → 85, -1 |
| weak · full · at ace level | **51 → 65, +14** | 51 → 48, -4 | 51 → 50, -1 | 51 → 54, +2 |
| weak · full · 1-2 below | **36 → 52, +16** | 36 → 36, 0 | 36 → 36, 0 | 36 → 36, 0 |
| weak · none · 1-2 below |  | **52 → 41, -11** | 52 → 54, +1 | **52 → 44, -9** |
| weak · none · 3-4 below |  | 39 → 30, -9 | 39 → 40, +1 | 39 → 38, -1 |

| cell | boss_sharp | tm_move_more | boss_own_first_two | catch_earlier |
|---|---|---|---|---|
| strong · partial · at ace level | 100 → 99, -1 | 100 → 98, -2 | 100 → 100, 0 | 100 → 100, 0 |
| strong · partial · 1-2 below | 97 → 96, -1 | 97 → 98, +1 | 97 → 97, 0 | 97 → 97, 0 |
| strong · partial · 3-4 below | 94 → 93, -1 | 94 → 94, +1 | 94 → 94, 0 | 94 → 94, +1 |
| strong · none · at ace level | 100 → 99, -1 | 100 → 99, -1 | 100 → 100, 0 | 100 → 100, 0 |
| strong · none · 1-2 below | 99 → 100, +1 | 99 → 98, -1 | 99 → 99, 0 | 99 → 97, -1 |
| strong · none · 3-4 below | 92 → 90, -2 | 92 → 91, -1 | 92 → 92, 0 | 92 → 93, +1 |
| neutral · full · 3-4 below | 92 → 91, -1 | 92 → 89, -3 | 92 → 92, 0 | 92 → 92, 0 |
| neutral · partial · at ace level | 95 → 94, -1 | 95 → 96, +1 | 95 → 95, 0 | 95 → 96, +1 |
| neutral · partial · 1-2 below | 95 → 93, -2 | 95 → 96, +1 | 95 → 95, 0 | 95 → 96, +1 |
| neutral · partial · 3-4 below | 89 → 86, -2 | **89 → 94, +6** | 89 → 89, 0 | 89 → 87, -1 |
| neutral · none · at ace level | 94 → 93, -1 | 94 → 94, 0 | 94 → 94, 0 | 94 → 95, +1 |
| neutral · none · 1-2 below | 95 → 91, -4 | 95 → 94, -1 | 95 → 95, 0 | 95 → 95, 0 |
| neutral · none · 3-4 below | 86 → 87, +1 | 86 → 90, +4 | 86 → 86, 0 | 86 → 85, -1 |
| weak · full · at ace level | 51 → 54, +2 | 51 → 62, +11 | **51 → 64, +12** | 51 → 52, +1 |
| weak · full · 1-2 below | **36 → 50, +14** | **36 → 51, +15** | **36 → 48, +11** | 36 → 40, +4 |
| weak · none · 1-2 below | 52 → 50, -2 | 52 → 52, 0 | 52 → 51, -1 | 52 → 51, -1 |
| weak · none · 3-4 below | 39 → 32, -6 | 39 → 42, +4 | 39 → 44, +5 | 39 → 36, -2 |

| cell | boss_no_relief | boss_one_fewer | boss_spread_far | advice_no_tm |
|---|---|---|---|---|
| strong · partial · at ace level | 100 → 100, 0 | 100 → 98, -2 | 100 → 100, 0 | 100 → 100, 0 |
| strong · partial · 1-2 below | 97 → 97, 0 | 97 → 99, +1 | 97 → 99, +1 | 97 → 96, -1 |
| strong · partial · 3-4 below | 94 → 94, 0 | **94 → 98, +4** | 94 → 95, +1 | 94 → 95, +1 |
| strong · none · at ace level | 100 → 100, 0 | 100 → 99, -1 | 100 → 99, -1 |  |
| strong · none · 1-2 below | 99 → 99, 0 | 99 → 100, +1 | 99 → 99, +1 |  |
| strong · none · 3-4 below | 92 → 92, 0 | **92 → 97, +5** | **92 → 97, +5** |  |
| neutral · full · 3-4 below | 92 → 92, 0 | 92 → 91, -1 | 92 → 94, +1 | 92 → 89, -3 |
| neutral · partial · at ace level | 95 → 95, 0 | 95 → 96, +1 | 95 → 96, +1 | 95 → 94, -1 |
| neutral · partial · 1-2 below | 95 → 95, 0 | 95 → 94, -1 | 95 → 95, 0 | **95 → 92, -3** |
| neutral · partial · 3-4 below | 89 → 89, 0 | 89 → 92, +4 | 89 → 94, +5 | 89 → 86, -3 |
| neutral · none · at ace level | 94 → 94, 0 | 94 → 98, +4 | 94 → 98, +4 |  |
| neutral · none · 1-2 below | 95 → 95, 0 | 95 → 97, +2 | 95 → 98, +3 |  |
| neutral · none · 3-4 below | 86 → 86, 0 | **86 → 93, +6** | **86 → 96, +9** |  |
| weak · full · at ace level | **51 → 56, +5** | **51 → 74, +22** | **51 → 62, +11** | 51 → 44, -8 |
| weak · full · 1-2 below | 36 → 38, +1 | **36 → 60, +24** | **36 → 51, +15** | 36 → 34, -2 |
| weak · none · 1-2 below | 52 → 51, -1 | 52 → 60, +8 | 52 → 60, +8 |  |
| weak · none · 3-4 below | 39 → 39, 0 | **39 → 56, +18** | 39 → 45, +6 |  |

| cell | boss_no_items | boss_plain |
|---|---|---|
| strong · partial · at ace level | 100 → 99, -1 | 100 → 100, 0 |
| strong · partial · 1-2 below | 97 → 99, +1 | 97 → 98, +1 |
| strong · partial · 3-4 below | 94 → 97, +4 | 94 → 98, +4 |
| strong · none · at ace level | 100 → 100, 0 | 100 → 100, 0 |
| strong · none · 1-2 below | 99 → 100, +1 | 99 → 99, +1 |
| strong · none · 3-4 below | **92 → 99, +6** | **92 → 98, +6** |
| neutral · full · 3-4 below | **92 → 98, +6** | **92 → 99, +6** |
| neutral · partial · at ace level | 95 → 97, +2 | 95 → 99, +4 |
| neutral · partial · 1-2 below | 95 → 94, -1 | 95 → 96, +1 |
| neutral · partial · 3-4 below | 89 → 91, +2 | 89 → 91, +3 |
| neutral · none · at ace level | 94 → 97, +3 | 94 → 98, +4 |
| neutral · none · 1-2 below | 95 → 98, +3 | **95 → 99, +4** |
| neutral · none · 3-4 below | **86 → 96, +9** | **86 → 98, +11** |
| weak · full · at ace level | **51 → 82, +31** | **51 → 89, +38** |
| weak · full · 1-2 below | **36 → 69, +32** | **36 → 85, +49** |
| weak · none · 1-2 below | **52 → 79, +26** | **52 → 74, +21** |
| weak · none · 3-4 below | **39 → 64, +25** | **39 → 66, +28** |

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
| combined_1 | 27 | 17 | 419 → 252 | 40% | 4 | 2 | 0 |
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

| cell | combined_1 | boss_spread_near | advice_no_tm | advice_one |
|---|---|---|---|---|
| strong · full · 3-4 below | **98 → 91, -6** | 98 → 95, -2 | 98 → 95, -2 | 98 → 99, +1 |
| strong · partial · at ace level | 100 → 100, 0 | 100 → 98, -2 | 100 → 100, 0 | 100 → 100, 0 |
| strong · partial · 1-2 below | 100 → 96, -4 | 100 → 98, -2 | 100 → 100, 0 | 100 → 99, -1 |
| strong · partial · 3-4 below | **100 → 90, -10** | **100 → 95, -5** | 100 → 100, 0 | 100 → 100, 0 |
| strong · none · at ace level | 100 → 100, 0 | 100 → 100, 0 |  |  |
| strong · none · 1-2 below | 100 → 96, -4 | 100 → 100, 0 |  |  |
| strong · none · 3-4 below | **100 → 95, -5** | **100 → 92, -8** |  |  |
| neutral · partial · at ace level | **98 → 91, -7** | **98 → 94, -4** | 98 → 96, -2 | **98 → 95, -3** |
| neutral · partial · 1-2 below | **95 → 88, -7** | 95 → 92, -3 | **95 → 91, -4** | 95 → 93, -2 |
| neutral · partial · 3-4 below | **89 → 72, -17** | **89 → 79, -10** | **89 → 82, -7** | **89 → 84, -5** |
| neutral · none · at ace level | **95 → 88, -7** | 95 → 90, -4 |  |  |
| neutral · none · 1-2 below | **89 → 82, -6** | 89 → 85, -3 |  |  |
| neutral · none · 3-4 below | **79 → 66, -13** | 79 → 75, -3 |  |  |
| weak · partial · 1-2 below | **73 → 50, -23** | **73 → 55, -18** | 73 → 72, -2 | 73 → 62, -12 |
| weak · partial · 3-4 below | **57 → 40, -17** | 57 → 52, -5 | 57 → 55, -2 | 57 → 57, 0 |
| weak · none · at ace level | **80 → 67, -13** | 80 → 70, -10 |  |  |
| weak · none · 1-2 below | 57 → 58, +2 | 57 → 57, 0 |  |  |
| weak · none · 3-4 below | **60 → 37, -23** | **60 → 40, -20** |  |  |

| cell | boss_sharp | catch_earlier | tm_move_more | boss_no_relief |
|---|---|---|---|---|
| strong · full · 3-4 below | 98 → 99, +1 | 98 → 96, -1 | 98 → 96, -1 | 98 → 98, 0 |
| strong · partial · at ace level | 100 → 96, -4 | 100 → 99, -1 | 100 → 100, 0 | 100 → 100, 0 |
| strong · partial · 1-2 below | **100 → 94, -6** | 100 → 100, 0 | 100 → 96, -4 | 100 → 100, 0 |
| strong · partial · 3-4 below | **100 → 95, -5** | 100 → 99, -1 | **100 → 94, -6** | 100 → 100, 0 |
| strong · none · at ace level | 100 → 98, -2 | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 |
| strong · none · 1-2 below | 100 → 98, -2 | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 |
| strong · none · 3-4 below | **100 → 95, -5** | 100 → 100, 0 | **100 → 94, -6** | 100 → 100, 0 |
| neutral · partial · at ace level | **98 → 93, -5** | **98 → 95, -3** | 98 → 95, -3 | 98 → 98, 0 |
| neutral · partial · 1-2 below | 95 → 92, -3 | 95 → 94, -1 | 95 → 91, -4 | 95 → 94, -1 |
| neutral · partial · 3-4 below | **89 → 81, -8** | 89 → 90, 0 | 89 → 89, 0 | 89 → 92, +3 |
| neutral · none · at ace level | 95 → 93, -2 | 95 → 94, -1 | 95 → 94, 0 | 95 → 95, 0 |
| neutral · none · 1-2 below | 89 → 86, -3 | 89 → 90, +1 | 89 → 91, +2 | 89 → 90, +1 |
| neutral · none · 3-4 below | 79 → 80, +1 | 79 → 79, 0 | 79 → 82, +3 | 79 → 81, +3 |
| weak · partial · 1-2 below | 73 → 73, 0 | 73 → 73, 0 | 73 → 72, -2 | 73 → 72, -2 |
| weak · partial · 3-4 below | 57 → 65, +8 | 57 → 57, 0 | 57 → 65, +8 | 57 → 60, +3 |
| weak · none · at ace level | 80 → 72, -8 | 80 → 80, 0 | 80 → 80, 0 | 80 → 80, 0 |
| weak · none · 1-2 below | **57 → 72, +15** | 57 → 55, -2 | 57 → 67, +10 | 57 → 58, +2 |
| weak · none · 3-4 below | 60 → 62, +2 | 60 → 60, 0 | 60 → 50, -10 | 60 → 55, -5 |

| cell | boss_own_first_two | boss_soft_pair | boss_spread_far | boss_one_fewer |
|---|---|---|---|---|
| strong · full · 3-4 below | 98 → 100, +2 | 98 → 98, 0 | 98 → 99, +1 | 98 → 99, +1 |
| strong · partial · at ace level | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 | 100 → 99, -1 |
| strong · partial · 1-2 below | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 | 100 → 99, -1 |
| strong · partial · 3-4 below | 100 → 99, -1 | 100 → 100, 0 | 100 → 100, 0 | 100 → 98, -2 |
| strong · none · at ace level | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 | 100 → 99, -1 |
| strong · none · 1-2 below | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 |
| strong · none · 3-4 below | 100 → 100, 0 | 100 → 100, 0 | 100 → 100, 0 | 100 → 98, -2 |
| neutral · partial · at ace level | 98 → 97, -1 | **98 → 95, -3** | 98 → 99, 0 | 98 → 99, 0 |
| neutral · partial · 1-2 below | 95 → 92, -3 | 95 → 96, +1 | 95 → 97, +2 | 95 → 96, +1 |
| neutral · partial · 3-4 below | 89 → 88, -1 | 89 → 91, +2 | 89 → 90, +1 | **89 → 95, +5** |
| neutral · none · at ace level | 95 → 96, +1 | 95 → 95, 0 | 95 → 97, +2 | 95 → 97, +2 |
| neutral · none · 1-2 below | 89 → 90, +1 | 89 → 91, +2 | 89 → 93, +4 | **89 → 94, +5** |
| neutral · none · 3-4 below | 79 → 77, -1 | 79 → 82, +3 | **79 → 86, +8** | **79 → 87, +9** |
| weak · partial · 1-2 below | 73 → 78, +5 | 73 → 75, +2 | 73 → 73, 0 | **73 → 87, +13** |
| weak · partial · 3-4 below | 57 → 65, +8 | **57 → 63, +7** | 57 → 65, +8 | 57 → 70, +13 |
| weak · none · at ace level | 80 → 77, -3 | 80 → 82, +2 | 80 → 80, 0 | 80 → 82, +2 |
| weak · none · 1-2 below | **57 → 75, +18** | **57 → 63, +7** | **57 → 75, +18** | **57 → 80, +23** |
| weak · none · 3-4 below | 60 → 68, +8 | 60 → 65, +5 | 60 → 67, +7 | 60 → 68, +8 |

| cell | boss_no_items | boss_plain |
|---|---|---|
| strong · full · 3-4 below | 98 → 98, 0 | 98 → 99, +1 |
| strong · partial · at ace level | 100 → 100, 0 | 100 → 100, 0 |
| strong · partial · 1-2 below | 100 → 100, 0 | 100 → 100, 0 |
| strong · partial · 3-4 below | 100 → 100, 0 | 100 → 100, 0 |
| strong · none · at ace level | 100 → 100, 0 | 100 → 100, 0 |
| strong · none · 1-2 below | 100 → 100, 0 | 100 → 100, 0 |
| strong · none · 3-4 below | 100 → 100, 0 | 100 → 100, 0 |
| neutral · partial · at ace level | **98 → 100, +2** | **98 → 100, +2** |
| neutral · partial · 1-2 below | **95 → 99, +4** | **95 → 100, +5** |
| neutral · partial · 3-4 below | **89 → 98, +9** | **89 → 97, +8** |
| neutral · none · at ace level | **95 → 98, +4** | **95 → 100, +5** |
| neutral · none · 1-2 below | **89 → 94, +5** | **89 → 99, +10** |
| neutral · none · 3-4 below | **79 → 90, +11** | **79 → 96, +17** |
| weak · partial · 1-2 below | 73 → 82, +8 | **73 → 98, +25** |
| weak · partial · 3-4 below | **57 → 77, +20** | **57 → 93, +37** |
| weak · none · at ace level | **80 → 88, +8** | **80 → 93, +13** |
| weak · none · 1-2 below | **57 → 77, +20** | **57 → 95, +38** |
| weak · none · 3-4 below | **60 → 77, +17** | **60 → 90, +30** |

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
| combined_1 | 27 | 27 | 324 → 248 | 23% | 6 | 8 | 6 |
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

| cell | advice_one | boss_no_relief | combined_1 | boss_spread_near |
|---|---|---|---|---|
| strong · partial · at ace level | 99 → 98, -1 | **99 → 93, -6** | **99 → 84, -15** | 99 → 97, -2 |
| strong · partial · 1-2 below | 98 → 99, +1 | **98 → 93, -5** | **98 → 84, -14** | 98 → 96, -2 |
| strong · partial · 3-4 below | 91 → 91, 0 | **91 → 78, -14** | **91 → 67, -24** | 91 → 91, -1 |
| strong · none · at ace level |  | **99 → 94, -4** | **99 → 88, -11** | 99 → 96, -2 |
| strong · none · 1-2 below |  | **97 → 91, -6** | **97 → 79, -18** | 97 → 97, 0 |
| strong · none · 3-4 below |  | **94 → 81, -13** | **94 → 65, -29** | 94 → 94, 0 |
| neutral · full · at ace level | 81 → 87, +6 | **81 → 67, -14** | **81 → 54, -27** | **81 → 70, -11** |
| neutral · full · 1-2 below | **68 → 88, +20** | **68 → 57, -11** | **68 → 43, -25** | 68 → 68, 0 |
| neutral · partial · 3-4 below | 76 → 70, -6 | **76 → 58, -18** | **76 → 35, -41** | **76 → 57, -19** |
| neutral · none · at ace level |  | **91 → 75, -16** | **91 → 58, -33** | 91 → 85, -6 |
| neutral · none · 1-2 below |  | **80 → 65, -15** | **80 → 51, -29** | 80 → 80, 0 |
| neutral · none · 3-4 below |  | **77 → 61, -16** | **77 → 39, -38** | **77 → 58, -19** |
| weak · partial · 1-2 below | 73 → 67, -7 | 73 → 68, -6 | **73 → 43, -30** | **73 → 56, -18** |
| weak · partial · 3-4 below | **54 → 46, -8** | **54 → 42, -12** | **54 → 38, -17** | 54 → 48, -7 |
| weak · none · at ace level |  | **71 → 59, -12** | **71 → 44, -27** | **73 → 63, -10** |
| weak · none · 1-2 below |  | 63 → 59, -4 | **63 → 32, -31** | **63 → 52, -11** |
| weak · none · 3-4 below |  | 48 → 39, -8 | **48 → 18, -30** | **48 → 38, -10** |

| cell | tm_move_more | boss_own_first_two | boss_soft_pair | boss_sharp |
|---|---|---|---|---|
| strong · partial · at ace level | 99 → 99, -1 | 99 → 99, 0 | 99 → 98, -1 | 99 → 99, 0 |
| strong · partial · 1-2 below | **98 → 95, -3** | 98 → 99, +1 | 98 → 96, -2 | 98 → 97, -1 |
| strong · partial · 3-4 below | 91 → 92, +1 | 91 → 93, +1 | 91 → 89, -3 | 91 → 89, -3 |
| strong · none · at ace level | 99 → 97, -1 | 99 → 98, -1 | 99 → 99, +1 | 99 → 99, 0 |
| strong · none · 1-2 below | 97 → 95, -2 | 97 → 98, +1 | 97 → 96, -1 | 97 → 96, -1 |
| strong · none · 3-4 below | 94 → 91, -2 | 94 → 94, +1 | 94 → 90, -4 | 94 → 94, +1 |
| neutral · full · at ace level | 81 → 85, +4 | 81 → 82, +1 | 81 → 79, -2 | 81 → 81, 0 |
| neutral · full · 1-2 below | **68 → 79, +11** | 68 → 67, -1 | 68 → 72, +4 | **68 → 77, +9** |
| neutral · partial · 3-4 below | **76 → 63, -13** | 76 → 71, -5 | **76 → 67, -9** | 76 → 71, -5 |
| neutral · none · at ace level | 91 → 92, +1 | **91 → 85, -6** | **91 → 84, -7** | 91 → 91, 0 |
| neutral · none · 1-2 below | 80 → 79, -1 | **80 → 70, -10** | 80 → 74, -6 | 80 → 81, +1 |
| neutral · none · 3-4 below | **77 → 63, -14** | 77 → 71, -6 | **77 → 62, -15** | 77 → 74, -3 |
| weak · partial · 1-2 below | 73 → 72, -1 | 73 → 71, -2 | 73 → 70, -3 | 73 → 71, -2 |
| weak · partial · 3-4 below | 54 → 53, -1 | 54 → 54, 0 | 54 → 57, +2 | 54 → 57, +2 |
| weak · none · at ace level | 71 → 72, +2 | 71 → 70, -1 | 71 → 70, -1 | 71 → 68, -2 |
| weak · none · 1-2 below | 63 → 62, -1 | 63 → 61, -2 | 63 → 67, +3 | **63 → 72, +9** |
| weak · none · 3-4 below | 48 → 52, +4 | **48 → 42, -5** | **48 → 58, +11** | 48 → 45, -2 |

| cell | catch_earlier | advice_no_tm | boss_spread_far | boss_one_fewer |
|---|---|---|---|---|
| strong · partial · at ace level | 99 → 99, 0 | 99 → 97, -2 | 99 → 99, -1 | 99 → 100, +1 |
| strong · partial · 1-2 below | 98 → 98, 0 | 98 → 98, 0 | 98 → 98, 0 | 98 → 99, +1 |
| strong · partial · 3-4 below | 91 → 93, +1 | 91 → 91, 0 | 91 → 94, +3 | 91 → 94, +2 |
| strong · none · at ace level | 99 → 98, -1 |  | 99 → 99, 0 | 99 → 99, +1 |
| strong · none · 1-2 below | 97 → 97, 0 |  | 97 → 99, +2 | 97 → 96, -1 |
| strong · none · 3-4 below | 94 → 93, -1 |  | 94 → 96, +3 | 94 → 96, +2 |
| neutral · full · at ace level | 81 → 81, 0 | 81 → 82, +1 | 81 → 87, +6 | 81 → 87, +6 |
| neutral · full · 1-2 below | 68 → 70, +2 | 68 → 75, +7 | **68 → 79, +11** | **68 → 86, +18** |
| neutral · partial · 3-4 below | 76 → 77, +1 | 76 → 76, 0 | 76 → 72, -4 | 76 → 73, -3 |
| neutral · none · at ace level | 91 → 91, 0 |  | 91 → 90, -1 | 91 → 89, -2 |
| neutral · none · 1-2 below | 80 → 82, +2 |  | **80 → 89, +9** | 80 → 83, +3 |
| neutral · none · 3-4 below | 77 → 79, +2 |  | 77 → 76, -1 | 77 → 76, -1 |
| weak · partial · 1-2 below | 73 → 72, -2 | 73 → 78, +5 | 73 → 77, +3 | 73 → 73, 0 |
| weak · partial · 3-4 below | **54 → 51, -3** | 54 → 53, -1 | 54 → 60, +6 | **54 → 72, +18** |
| weak · none · at ace level | 71 → 70, -1 |  | 71 → 78, +7 | 71 → 79, +8 |
| weak · none · 1-2 below | 63 → 62, -1 |  | **63 → 77, +13** | 63 → 67, +3 |
| weak · none · 3-4 below | 48 → 50, +2 |  | **48 → 62, +15** | **48 → 58, +10** |

| cell | boss_no_items | boss_plain |
|---|---|---|
| strong · partial · at ace level | 99 → 99, 0 | 99 → 99, 0 |
| strong · partial · 1-2 below | 98 → 99, +1 | 98 → 99, +1 |
| strong · partial · 3-4 below | **91 → 97, +6** | **91 → 99, +7** |
| strong · none · at ace level | 99 → 99, +1 | 99 → 99, +1 |
| strong · none · 1-2 below | 97 → 99, +2 | 97 → 98, +1 |
| strong · none · 3-4 below | 94 → 97, +4 | 94 → 96, +2 |
| neutral · full · at ace level | **81 → 91, +10** | **81 → 97, +16** |
| neutral · full · 1-2 below | **68 → 85, +17** | **68 → 97, +29** |
| neutral · partial · 3-4 below | 76 → 83, +7 | **76 → 92, +16** |
| neutral · none · at ace level | 91 → 94, +3 | **91 → 99, +8** |
| neutral · none · 1-2 below | **80 → 96, +16** | **80 → 99, +19** |
| neutral · none · 3-4 below | **77 → 88, +11** | **77 → 95, +18** |
| weak · partial · 1-2 below | 73 → 78, +5 | **73 → 95, +22** |
| weak · partial · 3-4 below | **54 → 79, +25** | **54 → 92, +38** |
| weak · none · at ace level | **71 → 83, +12** | **71 → 92, +21** |
| weak · none · 1-2 below | **63 → 80, +17** | **63 → 95, +32** |
| weak · none · 3-4 below | **48 → 67, +19** | **48 → 87, +39** |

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
| combined_1 | 27 | 26 | 282 → 115 | 59% | 6 | 10 | 6 |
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

| cell | boss_no_relief | combined_1 | boss_spread_near | advice_no_tm |
|---|---|---|---|---|
| strong · partial · 3-4 below | **92 → 77, -16** | **92 → 63, -29** | **92 → 84, -8** | 92 → 89, -3 |
| strong · none · at ace level | 94 → 92, -2 | **94 → 80, -14** | 94 → 90, -4 |  |
| strong · none · 1-2 below | **92 → 86, -7** | **92 → 78, -14** | 92 → 88, -4 |  |
| strong · none · 3-4 below | **91 → 76, -15** | **91 → 57, -34** | **91 → 80, -11** |  |
| neutral · partial · 3-4 below | **75 → 60, -15** | **75 → 48, -27** | **75 → 65, -10** | 75 → 74, -1 |
| neutral · none · at ace level | **89 → 71, -18** | **89 → 59, -30** | **89 → 79, -9** |  |
| neutral · none · 1-2 below | **86 → 64, -22** | **86 → 41, -45** | **86 → 76, -10** |  |
| neutral · none · 3-4 below | **64 → 47, -16** | **64 → 34, -30** | 64 → 57, -6 |  |
| weak · partial · 3-4 below | 52 → 45, -7 | **52 → 23, -29** | **52 → 38, -14** | **52 → 46, -6** |
| weak · none · at ace level | **76 → 64, -12** | **76 → 46, -30** | **76 → 64, -12** |  |
| weak · none · 1-2 below | **60 → 49, -11** | **60 → 40, -20** | **60 → 46, -14** |  |
| weak · none · 3-4 below | 44 → 35, -9 | **44 → 20, -24** | **44 → 29, -15** |  |

| cell | advice_one | boss_own_first_two | tm_move_more | catch_earlier |
|---|---|---|---|---|
| strong · partial · 3-4 below | 92 → 89, -3 | 92 → 92, 0 | 92 → 92, -1 | 92 → 92, 0 |
| strong · none · at ace level |  | 94 → 94, 0 | 94 → 97, +2 | 94 → 96, +2 |
| strong · none · 1-2 below |  | 92 → 92, 0 | 92 → 98, +5 | 92 → 92, -1 |
| strong · none · 3-4 below |  | 91 → 91, 0 | 91 → 91, 0 | 91 → 92, +1 |
| neutral · partial · 3-4 below | 75 → 70, -5 | **75 → 67, -8** | 75 → 73, -2 | 75 → 74, -1 |
| neutral · none · at ace level |  | **89 → 81, -8** | 89 → 90, +1 | 89 → 84, -4 |
| neutral · none · 1-2 below |  | **86 → 76, -9** | 86 → 80, -6 | **86 → 77, -9** |
| neutral · none · 3-4 below |  | **64 → 49, -15** | 64 → 68, +5 | 64 → 61, -3 |
| weak · partial · 3-4 below | 52 → 51, -1 | 52 → 49, -3 | 52 → 48, -4 | 52 → 51, -1 |
| weak · none · at ace level |  | 76 → 75, -1 | 76 → 67, -9 | 76 → 78, +2 |
| weak · none · 1-2 below |  | 60 → 61, +1 | 60 → 58, -2 | 60 → 62, +2 |
| weak · none · 3-4 below |  | 44 → 44, 0 | 44 → 47, +3 | 44 → 46, +2 |

| cell | boss_sharp | boss_soft_pair | boss_spread_far | boss_one_fewer |
|---|---|---|---|---|
| strong · partial · 3-4 below | 92 → 92, 0 | 92 → 92, 0 | 92 → 89, -3 | 92 → 97, +4 |
| strong · none · at ace level | 94 → 94, 0 | 94 → 98, +4 | 94 → 97, +2 | **94 → 99, +5** |
| strong · none · 1-2 below | 92 → 92, 0 | 92 → 96, +3 | 92 → 97, +4 | 92 → 96, +3 |
| strong · none · 3-4 below | 91 → 91, 0 | 91 → 95, +4 | 91 → 95, +4 | 91 → 93, +2 |
| neutral · partial · 3-4 below | 75 → 75, 0 | 75 → 75, 0 | **75 → 89, +14** | **75 → 84, +9** |
| neutral · none · at ace level | 89 → 89, 0 | 89 → 86, -3 | 89 → 91, +2 | 89 → 91, +3 |
| neutral · none · 1-2 below | 86 → 86, 0 | 86 → 81, -4 | 86 → 87, +1 | 86 → 90, +4 |
| neutral · none · 3-4 below | 64 → 64, 0 | 64 → 69, +6 | **64 → 78, +14** | **64 → 77, +14** |
| weak · partial · 3-4 below | 52 → 52, 0 | 52 → 60, +8 | 52 → 62, +10 | **52 → 65, +13** |
| weak · none · at ace level | 76 → 76, 0 | 76 → 84, +8 | 76 → 84, +8 | 76 → 78, +2 |
| weak · none · 1-2 below | 60 → 60, 0 | **60 → 76, +16** | 60 → 65, +5 | 60 → 71, +11 |
| weak · none · 3-4 below | 44 → 44, 0 | **44 → 57, +13** | **44 → 58, +14** | 44 → 49, +5 |

| cell | boss_no_items | boss_plain |
|---|---|---|
| strong · partial · 3-4 below | 92 → 97, +4 | **92 → 100, +8** |
| strong · none · at ace level | 94 → 98, +4 | **94 → 100, +6** |
| strong · none · 1-2 below | **92 → 98, +6** | **92 → 100, +8** |
| strong · none · 3-4 below | 91 → 95, +4 | **91 → 99, +8** |
| neutral · partial · 3-4 below | **75 → 90, +15** | **75 → 98, +23** |
| neutral · none · at ace level | 89 → 91, +3 | **89 → 97, +9** |
| neutral · none · 1-2 below | 86 → 86, 0 | **86 → 97, +11** |
| neutral · none · 3-4 below | **64 → 84, +21** | **64 → 94, +30** |
| weak · partial · 3-4 below | **52 → 69, +17** | **52 → 90, +38** |
| weak · none · at ace level | **76 → 86, +10** | **76 → 99, +23** |
| weak · none · 1-2 below | **60 → 75, +15** | **60 → 90, +30** |
| weak · none · 3-4 below | 44 → 52, +8 | **44 → 86, +42** |
