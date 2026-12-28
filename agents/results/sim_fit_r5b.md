# The simulator against the real games of round `r5b`

Made by `python3 agents/sim/fit.py r5b ...` from 27,750 simulated fights and the first tries of 45 real games (15 types). Win rates in percent. **As played**: the team has as many of the mentor's Pokémon as the real ones had, without his TMs, and begins the fight with the HP the real ones had; this is the column that should match. **Full advice**: all his Pokémon with their TMs. **None**: none of them. The three differ in nothing else. **Gap**: points between the real rate and the one as played (for a boss without advice, the only one). The game heals the party before every fight with the rival or Wally since these games were played, and the simulator fights those at full HP. Where the games came to one worn out, the row is marked * with the HP they had: the real rate there is too low to compare, and it is left out of the means. **Replay**: the simulator fights with the real games' own teams. **Before**: an earlier simulation, and the points to the nearer of its two columns (0 between them).

| Boss | real | games | as played | full advice | none | gap | replay | before: with | without | gap |
|---|---|---|---|---|---|---|---|---|---|---|
| BRENDAN_ROUTE_103_MUDKIP * (94% HP) | 76 | 45 | 89 | - | - | 13 | 87 | 98 | - | 23 |
| ROXANNE_1 | 64 | 45 | 66 | 89 | 55 | 2 | 68 | 93 | 83 | 18 |
| BRENDAN_RUSTBORO_MUDKIP | 66 | 41 | 75 | - | - | 9 | 78 | 60 | - | 6 |
| BRAWLY_1 | 64 | 45 | 50 | 74 | 45 | 15 | 60 | 85 | 76 | 12 |
| BRENDAN_ROUTE_110_MUDKIP * (78% HP) | 29 | 45 | 57 | - | - | 28 | 55 | 44 | - | 15 |
| WALLY_MAUVILLE | 58 | 45 | 57 | - | - | 1 | 54 | 37 | - | 21 |
| WATTSON_1 | 69 | 45 | 71 | 80 | 63 | 2 | 73 | 81 | 63 | 0 |
| FLANNERY_1 | 53 | 45 | 55 | 74 | 49 | 2 | 71 | 65 | 45 | 0 |
| NORMAN_1 | 60 | 45 | 69 | 86 | 69 | 9 | 67 | 91 | 85 | 25 |
| BRENDAN_ROUTE_119_MUDKIP * (97% HP) | 98 | 45 | 97 | - | - | 1 | 96 | 98 | - | 0 |
| WINONA_1 | 76 | 45 | 69 | 91 | 67 | 7 | 70 | 93 | 73 | 0 |
| BRENDAN_LILYCOVE_MUDKIP | 64 | 14 | 77 | - | - | 12 | 69 | 68 | - | 4 |
| TATE_AND_LIZA_1 | 78 | 45 | 83 | 92 | 84 | 5 | 80 | 70 | 58 | 8 |
| JUAN_1 | 70 | 44 | 69 | 87 | 70 | 1 | 60 | 27 | 17 | 44 |
| WALLY_VR_1 * (94% HP) | 93 | 44 | 93 | - | - | 0 | 98 | 72 | - | 21 |
| BRENDAN_EVER_GRANDE | 91 | 44 | 83 | - | - | 8 | 88 | 51 | - | 40 |
| SIDNEY | 84 | 44 | 88 | - | - | 4 | 86 | 62 | - | 22 |
| PHOEBE | 95 | 44 | 92 | - | - | 3 | 93 | 63 | - | 33 |
| GLACIA | 95 | 44 | 91 | - | - | 5 | 86 | 54 | - | 41 |
| DRAKE | 86 | 44 | 88 | - | - | 1 | 88 | 56 | - | 30 |
| WALLACE | 89 | 44 | 90 | - | - | 1 | 93 | 45 | - | 43 |

| Mean gap | bosses | as played | to the nearer column | before, the same way | replay |
|---|---|---|---|---|---|
| early (Gyms 1 to 3) | 5 | 6 | 2 | 11 | 6 |
| middle (Gyms 4 to 7) | 5 | 7 | 5 | 7 | 7 |
| late (Juan on) | 7 | 3 | 3 | 36 | 5 |
| all | 17 | 5 | 4 | 20 | 6 |

## The types

Each type's rate over the same bosses, best first in the real games (52 to 62 first tries a type, so a real rate is good to about 6 points).

**The real games cannot rank the types**: their rates are 5 points apart (standard deviation) and chance alone would put them 6 apart, so the agreement below says little about the simulator.

The two orders agree at -0.52 (rank correlation; 1 is the same order, 0 none), before -0.39.

| Type | real | simulator | before |
|---|---|---|---|
| Fairy | 80 | 70 | 70 |
| Ice | 80 | 72 | 63 |
| Flying | 79 | 77 | 50 |
| Bug | 78 | 74 | 54 |
| Psychic | 77 | 78 | 69 |
| Dark | 77 | 82 | 62 |
| Dragon | 77 | 70 | 57 |
| Poison | 75 | 76 | 66 |
| Water | 75 | 79 | 68 |
| Ground | 74 | 80 | 60 |
| Normal | 74 | 80 | 65 |
| Electric | 71 | 82 | 77 |
| Grass | 69 | 76 | 70 |
| Fire | 69 | 72 | 61 |
| Ghost | 62 | 82 | 79 |
