# Where players stand, and what was measured there

Made by `agents/sim/calibration/pacing.py`. Real players: the first tries in `agents/results/calibration_r5t/real_levels.csv`, the median level of the Pokémon that could fight against the boss's highest. Measured: 18 simulator CSV files, all 18 types counted equally (not in the shares players chose them), first-try wins in percent with the 95% interval. Nothing is weighted or worked out from other rates.
- 2,792 rows left out: a level no team can stand at (impossible).
- 3 rows left out: no result (a timeout or a fault).

## Where they stood

Shares of the boss's first tries. Median step: levels from the ace. Advice: of the mentor's, at the Gyms only.

| boss | first tries | Above the ace | At ace level | 1-2 below | 3-4 below | 5 or more below | median step | full advice | partial advice | no advice |
|---|---|---|---|---|---|---|---|---|---|---|
| Rival Route 103 | 54 | 67% | 33% | 0% | 0% | 0% | +1 |  |  |  |
| Roxanne | 54 | 26% | 22% | 46% | 6% | 0% | -1 | 0% | 91% | 9% |
| Rival Rustboro | 50 | 22% | 10% | 44% | 22% | 2% | -2 |  |  |  |
| Brawly | 54 | 35% | 17% | 35% | 13% | 0% | 0 | 0% | 78% | 22% |
| Rival Route 110 | 54 | 48% | 19% | 26% | 7% | 0% | 0 |  |  |  |
| Wally Mauville | 54 | 17% | 15% | 39% | 20% | 9% | -2 |  |  |  |
| Wattson | 54 | 9% | 17% | 50% | 20% | 4% | -2 | 0% | 81% | 19% |
| Flannery | 54 | 0% | 4% | 15% | 50% | 31% | -3 | 0% | 43% | 57% |
| Norman | 54 | 7% | 15% | 61% | 17% | 0% | -2 | 0% | 57% | 43% |
| Rival Route 119 | 54 | 98% | 2% | 0% | 0% | 0% | +6 |  |  |  |
| Winona | 54 | 0% | 6% | 24% | 35% | 35% | -4 | 0% | 28% | 72% |
| Rival Lilycove | 16 | 75% | 6% | 19% | 0% | 0% | +2.5 |  |  |  |
| Tate and Liza | 54 | 6% | 15% | 37% | 31% | 11% | -2 | 0% | 35% | 65% |
| Juan | 53 | 8% | 8% | 38% | 34% | 13% | -2 | 0% | 25% | 75% |
| Wally Victory Road | 53 | 79% | 8% | 13% | 0% | 0% | +3 |  |  |  |
| Rival Ever Grande | 53 | 100% | 0% | 0% | 0% | 0% | +5 |  |  |  |
| Sidney | 53 | 60% | 23% | 15% | 2% | 0% | +1 |  |  |  |
| Phoebe | 53 | 49% | 26% | 23% | 2% | 0% | 0 |  |  |  |
| Glacia | 53 | 25% | 8% | 38% | 23% | 8% | -1 |  |  |  |
| Drake | 53 | 53% | 9% | 32% | 4% | 2% | +1 |  |  |  |
| Wallace | 53 | 43% | 13% | 32% | 9% | 2% | 0 |  |  |  |

## The measured rate at those steps

Real: the share of first tries at the step, and how many of them were won. The three rates are the controlled run's at that step; blank where it did not fight it.

| boss | step | real share | real won | full advice | partial advice | no advice |
|---|---|---|---|---|---|---|
| Rival Route 103 | above the ace | 67% | 27/36 |  |  |  |
| Rival Route 103 | at ace level | 33% | 15/18 |  |  | 80 (76–84) |
| Roxanne | above the ace | 26% | 13/14 |  |  |  |
| Roxanne | at ace level | 22% | 10/12 | 95 (93–96) | 83 (81–85) | 67 (64–69) |
| Roxanne | 1-2 below | 46% | 12/25 | 80 (77–82) | 62 (60–65) | 43 (40–46) |
| Roxanne | 3-4 below | 6% | 1/3 | 49 (46–52) | 28 (25–31) | 17 (15–19) |
| Rival Rustboro | above the ace | 22% | 10/11 |  |  |  |
| Rival Rustboro | at ace level | 10% | 3/5 | 91 (89–92) | 89 (87–91) | 85 (83–87) |
| Rival Rustboro | 1-2 below | 44% | 14/22 | 80 (78–82) | 74 (72–77) | 71 (69–74) |
| Rival Rustboro | 3-4 below | 22% | 4/11 | 61 (58–64) | 54 (51–57) | 50 (47–53) |
| Rival Rustboro | 5 or more below | 2% | 1/1 |  |  |  |
| Brawly | above the ace | 35% | 15/19 |  |  |  |
| Brawly | at ace level | 17% | 8/9 | 86 (84–88) | 70 (67–72) | 55 (52–58) |
| Brawly | 1-2 below | 35% | 7/19 | 64 (61–67) | 40 (37–43) | 30 (28–33) |
| Brawly | 3-4 below | 13% | 6/7 | 23 (21–26) | 13 (11–15) | 9 (7–10) |
| Rival Route 110 | above the ace | 48% | 9/26 |  |  |  |
| Rival Route 110 | at ace level | 19% | 3/10 | 58 (55–61) | 55 (52–58) | 54 (51–57) |
| Rival Route 110 | 1-2 below | 26% | 5/14 | 39 (36–42) | 37 (34–40) | 35 (32–38) |
| Rival Route 110 | 3-4 below | 7% | 0/4 | 18 (16–20) | 16 (14–18) | 14 (12–16) |
| Wally Mauville | above the ace | 17% | 7/9 |  |  |  |
| Wally Mauville | at ace level | 15% | 6/8 | 84 (81–86) | 83 (82–85) | 82 (80–84) |
| Wally Mauville | 1-2 below | 39% | 10/21 | 68 (65–71) | 67 (64–70) | 68 (65–70) |
| Wally Mauville | 3-4 below | 20% | 6/11 | 42 (39–45) | 40 (37–43) | 40 (37–43) |
| Wally Mauville | 5 or more below | 9% | 3/5 |  |  |  |
| Wattson | above the ace | 9% | 4/5 |  |  |  |
| Wattson | at ace level | 17% | 7/9 | 94 (93–96) | 88 (86–89) | 81 (78–83) |
| Wattson | 1-2 below | 50% | 22/27 | 86 (85–88) | 74 (72–77) | 64 (61–67) |
| Wattson | 3-4 below | 20% | 7/11 | 61 (58–64) | 48 (45–51) | 37 (34–40) |
| Wattson | 5 or more below | 4% | 0/2 |  |  |  |
| Flannery | at ace level | 4% | 2/2 | 96 (95–97) | 94 (93–95) | 90 (89–92) |
| Flannery | 1-2 below | 15% | 3/8 | 90 (88–92) | 85 (83–87) | 75 (73–78) |
| Flannery | 3-4 below | 50% | 11/27 | 72 (70–75) | 60 (57–63) | 51 (48–54) |
| Flannery | 5 or more below | 31% | 13/17 |  |  |  |
| Norman | above the ace | 7% | 4/4 |  |  |  |
| Norman | at ace level | 15% | 8/8 | 96 (95–97) | 91 (90–93) | 90 (88–92) |
| Norman | 1-2 below | 61% | 15/33 | 85 (83–87) | 78 (76–80) | 73 (70–75) |
| Norman | 3-4 below | 17% | 6/9 | 63 (60–66) | 48 (45–51) | 44 (41–47) |
| Rival Route 119 | above the ace | 98% | 52/53 |  |  |  |
| Rival Route 119 | at ace level | 2% | 1/1 | 61 (58–64) | 60 (57–63) | 58 (55–61) |
| Rival Route 119 | 1-2 below | 0% |  | 45 (43–48) | 40 (37–43) | 41 (38–44) |
| Rival Route 119 | 3-4 below | 0% |  | 21 (18–23) | 21 (19–23) | 22 (19–24) |
| Winona | at ace level | 6% | 3/3 | 99 (99–100) | 95 (94–96) | 92 (90–93) |
| Winona | 1-2 below | 24% | 11/13 | 96 (95–97) | 91 (89–93) | 86 (84–88) |
| Winona | 3-4 below | 35% | 14/19 | 92 (90–93) | 82 (79–84) | 69 (67–72) |
| Winona | 5 or more below | 35% | 14/19 |  |  |  |
| Rival Lilycove | above the ace | 75% | 9/12 |  |  |  |
| Rival Lilycove | at ace level | 6% | 0/1 | 65 (63–68) | 61 (58–64) | 56 (53–59) |
| Rival Lilycove | 1-2 below | 19% | 1/3 | 53 (50–56) | 48 (45–51) | 41 (38–44) |
| Rival Lilycove | 3-4 below | 0% |  | 34 (31–36) | 32 (29–35) | 26 (23–28) |
| Tate and Liza | above the ace | 6% | 2/3 |  |  |  |
| Tate and Liza | at ace level | 15% | 8/8 | 98 (96–98) | 96 (94–97) | 91 (89–93) |
| Tate and Liza | 1-2 below | 37% | 16/20 | 96 (95–97) | 91 (89–93) | 85 (82–87) |
| Tate and Liza | 3-4 below | 31% | 10/17 | 89 (87–91) | 83 (81–86) | 76 (73–78) |
| Tate and Liza | 5 or more below | 11% | 4/6 |  |  |  |
| Juan | above the ace | 8% | 4/4 |  |  |  |
| Juan | at ace level | 8% | 3/4 | 95 (94–96) | 91 (89–93) | 86 (84–88) |
| Juan | 1-2 below | 38% | 16/20 | 91 (89–92) | 83 (81–85) | 76 (74–79) |
| Juan | 3-4 below | 34% | 12/18 | 81 (78–83) | 71 (68–74) | 63 (60–66) |
| Juan | 5 or more below | 13% | 5/7 |  |  |  |
| Wally Victory Road | above the ace | 79% | 39/42 |  |  |  |
| Wally Victory Road | at ace level | 8% | 3/4 | 85 (83–87) | 86 (84–88) | 82 (80–84) |
| Wally Victory Road | 1-2 below | 13% | 7/7 | 78 (76–81) | 77 (75–79) | 74 (71–76) |
| Wally Victory Road | 3-4 below | 0% |  | 68 (66–71) | 65 (62–68) | 64 (61–67) |
| Rival Ever Grande | above the ace | 100% | 49/53 |  |  |  |
| Rival Ever Grande | at ace level | 0% |  | 63 (60–66) | 61 (58–64) | 61 (58–64) |
| Rival Ever Grande | 1-2 below | 0% |  | 55 (52–58) | 52 (49–55) | 52 (49–55) |
| Rival Ever Grande | 3-4 below | 0% |  | 44 (41–46) | 40 (37–43) | 41 (38–44) |
| Sidney | above the ace | 60% | 26/32 |  |  |  |
| Sidney | at ace level | 23% | 11/12 | 84 (82–86) | 85 (83–87) | 86 (84–88) |
| Sidney | 1-2 below | 15% | 6/8 | 80 (77–82) | 79 (77–81) | 81 (78–83) |
| Sidney | 3-4 below | 2% | 1/1 | 70 (67–72) | 69 (67–72) | 71 (68–73) |
| Phoebe | above the ace | 49% | 25/26 |  |  |  |
| Phoebe | at ace level | 26% | 13/14 | 88 (86–90) | 88 (86–90) | 88 (86–90) |
| Phoebe | 1-2 below | 23% | 11/12 | 84 (82–86) | 86 (84–88) | 85 (83–87) |
| Phoebe | 3-4 below | 2% | 1/1 | 79 (77–81) | 79 (77–82) | 79 (76–81) |
| Glacia | above the ace | 25% | 13/13 |  |  |  |
| Glacia | at ace level | 8% | 4/4 | 94 (93–96) | 95 (93–96) | 94 (92–95) |
| Glacia | 1-2 below | 38% | 20/20 | 91 (89–92) | 91 (90–93) | 88 (86–90) |
| Glacia | 3-4 below | 23% | 11/12 | 86 (84–88) | 86 (84–88) | 83 (80–85) |
| Glacia | 5 or more below | 8% | 3/4 |  |  |  |
| Drake | above the ace | 53% | 25/28 |  |  |  |
| Drake | at ace level | 9% | 4/5 | 88 (86–90) | 85 (83–87) | 84 (81–86) |
| Drake | 1-2 below | 32% | 15/17 | 81 (79–84) | 82 (79–84) | 79 (77–81) |
| Drake | 3-4 below | 4% | 2/2 | 72 (69–75) | 71 (69–74) | 69 (66–72) |
| Drake | 5 or more below | 2% | 1/1 |  |  |  |
| Wallace | above the ace | 43% | 21/23 |  |  |  |
| Wallace | at ace level | 13% | 7/7 | 92 (90–94) | 89 (87–91) | 86 (84–88) |
| Wallace | 1-2 below | 32% | 15/17 | 89 (87–91) | 84 (81–86) | 79 (77–82) |
| Wallace | 3-4 below | 9% | 4/5 | 81 (78–83) | 71 (69–74) | 66 (63–69) |
| Wallace | 5 or more below | 2% | 1/1 |  |  |  |

Not fought by the controlled run, at any boss: above the ace, 5 or more below.

Not fought at some bosses: Rival Route 103 (1-2 below, 3-4 below).
