# The simulator against the real games of round `r5b`

Made by `python3 agents/sim/fit.py r5b ...` from 33,300 simulated fights and the first tries of 54 real games (18 types). Win rates in percent. **As played**: the team has as many of the mentor's Pokémon as the real ones had, without his TMs, and begins the fight with the HP the real ones had; this is the column that should match. **Full advice**: all his Pokémon with their TMs. **None**: none of them. The three differ in nothing else. **Gap**: points between the real rate and the one as played (for a boss without advice, the only one). The game heals the party before every fight with the rival or Wally since these games were played, and the simulator fights those at full HP. Where the games came to one worn out, the row is marked * with the HP they had: the real rate there is too low to compare, and it is left out of the means. **Replay**: the simulator fights with the real games' own teams. **Before**: an earlier simulation, and the points to the nearer of its two columns (0 between them).

| Boss | real | games | as played | full advice | none | gap | replay | before: with | without | gap |
|---|---|---|---|---|---|---|---|---|---|---|
| BRENDAN_ROUTE_103_MUDKIP * (94% HP) | 78 | 54 | 90 | - | - | 12 | 89 | 98 | - | 21 |
| ROXANNE_1 | 67 | 54 | 68 | 87 | 58 | 2 | 63 | 93 | 84 | 17 |
| BRENDAN_RUSTBORO_MUDKIP | 64 | 50 | 76 | - | - | 12 | 76 | 58 | - | 6 |
| BRAWLY_1 | 67 | 54 | 54 | 78 | 49 | 12 | 60 | 87 | 76 | 10 |
| BRENDAN_ROUTE_110_MUDKIP * (79% HP) | 31 | 54 | 61 | - | - | 29 | 55 | 45 | - | 13 |
| WALLY_MAUVILLE | 59 | 54 | 63 | - | - | 3 | 49 | 42 | - | 18 |
| WATTSON_1 | 74 | 54 | 72 | 82 | 62 | 2 | 72 | 82 | 61 | 0 |
| FLANNERY_1 | 54 | 54 | 56 | 71 | 53 | 2 | 67 | 61 | 47 | 0 |
| NORMAN_1 | 61 | 54 | 72 | 87 | 72 | 11 | 72 | 92 | 86 | 24 |
| BRENDAN_ROUTE_119_MUDKIP * (97% HP) | 98 | 54 | 97 | - | - | 1 | 94 | 97 | - | 1 |
| WINONA_1 | 78 | 54 | 71 | 91 | 68 | 7 | 73 | 92 | 72 | 0 |
| BRENDAN_LILYCOVE_MUDKIP | 62 | 16 | 75 | - | - | 12 | 67 | 68 | - | 5 |
| TATE_AND_LIZA_1 | 74 | 54 | 81 | 92 | 81 | 7 | 81 | 69 | 55 | 6 |
| JUAN_1 | 75 | 53 | 70 | 87 | 72 | 5 | 67 | 28 | 16 | 47 |
| WALLY_VR_1 * (93% HP) | 92 | 53 | 94 | - | - | 1 | 98 | 71 | - | 22 |
| BRENDAN_EVER_GRANDE | 92 | 53 | 82 | - | - | 10 | 90 | 49 | - | 44 |
| SIDNEY | 83 | 53 | 89 | - | - | 6 | 87 | 63 | - | 20 |
| PHOEBE | 94 | 53 | 90 | - | - | 4 | 90 | 60 | - | 34 |
| GLACIA | 96 | 53 | 92 | - | - | 5 | 87 | 56 | - | 40 |
| DRAKE | 89 | 53 | 89 | - | - | 1 | 90 | 60 | - | 28 |
| WALLACE | 91 | 53 | 88 | - | - | 2 | 90 | 43 | - | 48 |

| Mean gap | bosses | as played | to the nearer column | before, the same way | replay |
|---|---|---|---|---|---|
| early (Gyms 1 to 3) | 5 | 6 | 3 | 10 | 7 |
| middle (Gyms 4 to 7) | 5 | 8 | 6 | 7 | 8 |
| late (Juan on) | 7 | 5 | 4 | 37 | 4 |
| all | 17 | 6 | 4 | 20 | 6 |

## The types

Each type's rate over the same bosses, best first in the real games (52 to 62 first tries a type, so a real rate is good to about 6 points).

**The real games cannot rank the types**: their rates are 5 points apart (standard deviation) and chance alone would put them 5 apart, so the agreement below says little about the simulator.

The two orders agree at -0.16 (rank correlation; 1 is the same order, 0 none), before -0.33.

| Type | real | simulator | before |
|---|---|---|---|
| Fighting | 84 | 79 | 66 |
| Steel | 82 | 82 | 59 |
| Fairy | 80 | 70 | 70 |
| Ice | 80 | 72 | 63 |
| Flying | 79 | 77 | 50 |
| Rock | 79 | 88 | 70 |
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
