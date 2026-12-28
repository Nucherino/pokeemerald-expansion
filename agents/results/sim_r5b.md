# The simulator at round 5's levels (tag `r5b`)

26,100 scripted battles, run on 18 cloud machines (one a type) on Dec 28 from commit `705bc370d2`: 50 sampled teams a type
against each of 21 bosses, at the level the round's 54 games arrived with (`levels_r5b.csv`), no experience boost in the game.
At the Gyms each team fights twice: with the mentor's advice (his Pokémon in the team, his TMs taught) and without. The
rival, Wally and the League have no advice. Every fight is in `sim_r5b_TYPE.csv`; the line used is in `docs/WORKFLOWS.md`
("The simulator") with `--levels agents/results/levels_r5b.csv --advice both -n 50 --rerun 0 --weak 0 --offsets 0`.

How to read it: the teams are sampled (random species of the type that can be had by then, four kinds of movesets, half
with held items, "average" hands with three healing items), so late in the game the numbers sit well under what the
round's players did with teams they chose (`bosses_r5b.md`): Juan 28% here, 75% first try there; the League 43 to 63% here,
83 to 96% there. The table is best for comparing bosses and types with each other, and for what the advice is worth.

| Boss | Lv | Advice | No advice | Weakest types (with advice) |
|---|---|---|---|---|
| Rival, Route 103 | 5 | 98% | n/a | Electric 92, Psychic 92, Ghost 94, Rock 96 |
| Roxanne | 11 | 93% | 84% | Ice 64, Bug 74, Grass 80, Fire 90 |
| Rival, Rustboro | 14 | 58% | n/a | Fairy 16, Ice 22, Ground 28, Flying 30 |
| Brawly | 16 | 87% | 76% | Bug 46, Grass 56, Psychic 62, Dragon 82 |
| Rival, Route 110 | 19 | 45% | n/a | Bug 8, Dragon 8, Flying 8, Fairy 20 |
| Wally, Mauville | 20 | 42% | n/a | Dark 4, Fire 4, Psychic 4, Ice 8 |
| Wattson | 23 | 82% | 61% | Flying 38, Water 44, Dragon 54, Dark 60 |
| Flannery | 30 | 61% | 47% | Dark 8, Ice 12, Flying 24, Steel 28 |
| Norman | 33 | 92% | 86% | Dark 82, Poison 82, Ghost 86, Psychic 86 |
| Rival, Route 119 | 37 | 97% | n/a | Electric 86, Steel 88, Normal 94, Poison 94 |
| Winona | 41 | 92% | 72% | Fairy 66, Ground 78, Fighting 80, Bug 82 |
| Rival, Lilycove | 45 | 68% | n/a | Bug 20, Grass 48, Ground 56, Ice 56 |
| Tate and Liza | 49 | 69% | 55% | Bug 18, Ice 38, Ghost 48, Rock 54 |
| Juan | 55 | 28% | 16% | Normal 2, Dragon 4, Steel 8, Flying 10 |
| Wally, Victory Road | 65 | 71% | n/a | Flying 26, Poison 40, Fire 48, Steel 50 |
| Rival, Ever Grande | 68 | 49% | n/a | Steel 8, Water 24, Bug 26, Ground 30 |
| Sidney | 69 | 63% | n/a | Steel 38, Bug 44, Poison 46, Psychic 48 |
| Phoebe | 69 | 60% | n/a | Normal 18, Fighting 24, Bug 38, Poison 38 |
| Glacia | 70 | 56% | n/a | Ground 28, Bug 30, Flying 30, Dark 38 |
| Drake | 70 | 60% | n/a | Fire 26, Poison 28, Bug 32, Flying 38 |
| Wallace | 71 | 43% | n/a | Fire 20, Dragon 26, Rock 26, Fighting 30 |

| Type | R:ROUTE03 | ROXANNE | R:RUSTBOR | BRAWLY | R:ROUTE10 | WALLY_MAU | WATTSON | FLANNERY | NORMAN | R:ROUTE19 | WINONA | R:LILYCOV | TATE_AND_ | JUAN | WALLY_VR | R:EVER_GR | Sidney | Phoebe | Glacia | Drake | Wallace |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bug | 100 | 74 | 94 | 46 | 8 | 62 | 90 | 98 | 92 | 100 | 82 | 20 | 18 | 12 | 56 | 26 | 44 | 38 | 30 | 32 | 42 |
| Dark | 100 | 100 | 50 | 100 | 82 | 4 | 60 | 8 | 82 | 100 | 98 | 64 | 74 | 22 | 94 | 38 | 54 | 98 | 38 | 52 | 32 |
| Dragon | 100 | 96 | 36 | 82 | 8 | 12 | 54 | 32 | 90 | 100 | 100 | 68 | 80 | 4 | 58 | 60 | 74 | 76 | 38 | 68 | 26 |
| Electric | 92 | 100 | 82 | 100 | 48 | 98 | 82 | 44 | 96 | 86 | 96 | 58 | 80 | 54 | 88 | 54 | 84 | 86 | 78 | 74 | 70 |
| Fairy | 98 | 94 | 16 | 84 | 20 | 60 | 96 | 96 | 88 | 96 | 66 | 84 | 90 | 56 | 86 | 34 | 82 | 84 | 82 | 76 | 62 |
| Fighting | 100 | 100 | 52 | 100 | 32 | 70 | 72 | 62 | 92 | 98 | 80 | 60 | 70 | 24 | 76 | 54 | 92 | 24 | 90 | 66 | 30 |
| Fire | 100 | 90 | 66 | 82 | 46 | 4 | 96 | 82 | 92 | 100 | 100 | 86 | 76 | 26 | 48 | 42 | 50 | 66 | 54 | 26 | 20 |
| Flying | 100 | 100 | 30 | 94 | 8 | 12 | 38 | 24 | 92 | 100 | 98 | 64 | 68 | 10 | 26 | 40 | 60 | 42 | 30 | 38 | 30 |
| Ghost | 94 | 98 | 100 | 100 | 38 | 58 | 100 | 96 | 86 | 100 | 100 | 100 | 48 | 52 | 98 | 92 | 58 | 82 | 70 | 70 | 46 |
| Grass | 100 | 80 | 76 | 56 | 54 | 66 | 90 | 60 | 98 | 100 | 98 | 48 | 60 | 22 | 74 | 82 | 70 | 54 | 68 | 56 | 50 |
| Ground | 100 | 100 | 28 | 92 | 56 | 26 | 84 | 86 | 88 | 100 | 78 | 56 | 74 | 38 | 82 | 30 | 58 | 60 | 28 | 40 | 46 |
| Ice | 100 | 64 | 22 | 92 | 34 | 8 | 92 | 12 | 96 | 98 | 96 | 56 | 38 | 40 | 74 | 46 | 76 | 88 | 72 | 98 | 50 |
| Normal | 100 | 100 | 58 | 94 | 84 | 14 | 100 | 88 | 100 | 94 | 82 | 82 | 90 | 2 | 92 | 48 | 52 | 18 | 54 | 60 | 48 |
| Poison | 100 | 100 | 82 | 100 | 54 | 30 | 96 | 88 | 82 | 94 | 96 | 70 | 94 | 30 | 40 | 70 | 46 | 38 | 56 | 28 | 70 |
| Psychic | 92 | 100 | 96 | 62 | 62 | 4 | 92 | 92 | 86 | 100 | 100 | 100 | 92 | 14 | 66 | 76 | 48 | 52 | 48 | 54 | 58 |
| Rock | 96 | 96 | 36 | 90 | 78 | 76 | 100 | 36 | 100 | 98 | 96 | 62 | 54 | 68 | 74 | 56 | 68 | 66 | 62 | 92 | 26 |
| Steel | 100 | 90 | 54 | 100 | 40 | 56 | 82 | 28 | 100 | 88 | 94 | 74 | 66 | 8 | 50 | 8 | 38 | 48 | 38 | 82 | 32 |
| Water | 98 | 98 | 64 | 84 | 56 | 90 | 44 | 70 | 98 | 100 | 100 | 68 | 62 | 22 | 94 | 24 | 78 | 62 | 70 | 72 | 32 |

The second table is the win rate of each type against each boss (with the advice at the Gyms). `R:` is the rival.
