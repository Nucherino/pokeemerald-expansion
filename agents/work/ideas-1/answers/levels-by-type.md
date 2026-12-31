# Levels and growth, type by type

*Answer paper of the round `ideas-1`, seat balance.encounter-analyst, Dec 31, 2026, afternoon. Read-only.*
*A second agent checked it: where [`checks.md`](checks.md) in this folder differs, that page is right.*

## In short

- Types differ little in need for a typical six: 74 (Bug) to 87 (Dragon) extra three-Pokémon trainers to 90, 119 to 137 to 100. The growth rate of the six picked matters far more: 26 to 149 to 90.
- No type has a stretch without a new family. The thin ones have 1 or 2 new wild ones.
- The usual repeatables pay little, except Leader rematches (about 55,000 a member a round at level 70) and the League rooms (about 44,000 a run).
- No Lucky Egg, Exp. Candy or Exp. Charm can be had. 16 Rare Candies lie before the League.

## 1. The 18 types side by side

**Dragon and Fighting are hardest, Bug and Fairy easiest; the factor is 1.18 to 90 and 1.15 to 100.** In raw experience from 67: 1.10 and 1.11. Roster size differs by 1.8 (Water 69, Dragon 38).

`all` = families catchable or given before the League (starters, wild, Egg, guardians, legendary, six spots; no exchange aides, no Petalburg gift). `wild` = picks, Hoenn's own and the three starters. Growth columns split `all`. `M` = million experience for six typical members from 67. `tr` = extra par-level trainers of three after all of today's, `--need` weighted by the growth mix.

| Type | all | wild | fast | med-fast | med-slow | slow | erratic | fluct. | M to 90 | M to 100 | tr to 90 | tr to 100 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Normal | 55 | 48 | 11 | 21 | 10 | 12 | 1 | 0 | 2.62 | 4.28 | 75 | 121 |
| Fighting | 47 | 38 | 1 | 19 | 12 | 13 | 0 | 2 | 2.87 | 4.70 | 86 | 137 |
| Flying | 53 | 45 | 2 | 19 | 12 | 16 | 3 | 1 | 2.76 | 4.51 | 82 | 130 |
| Poison | 44 | 36 | 0 | 21 | 12 | 9 | 0 | 2 | 2.84 | 4.66 | 84 | 135 |
| Ground | 47 | 38 | 0 | 24 | 11 | 11 | 1 | 0 | 2.74 | 4.48 | 81 | 129 |
| Rock | 47 | 38 | 3 | 17 | 8 | 15 | 4 | 0 | 2.68 | 4.36 | 78 | 125 |
| Bug | 44 | 38 | 3 | 24 | 5 | 7 | 4 | 1 | 2.60 | 4.23 | 74 | 119 |
| Ghost | 45 | 35 | 4 | 21 | 8 | 10 | 1 | 1 | 2.72 | 4.45 | 79 | 127 |
| Steel | 41 | 33 | 2 | 21 | 5 | 12 | 1 | 0 | 2.73 | 4.45 | 80 | 128 |
| Fire | 44 | 34 | 0 | 16 | 15 | 13 | 0 | 0 | 2.83 | 4.63 | 84 | 134 |
| Water | 69 | 60 | 4 | 26 | 14 | 21 | 2 | 2 | 2.80 | 4.57 | 83 | 132 |
| Grass | 56 | 48 | 0 | 19 | 23 | 11 | 2 | 1 | 2.77 | 4.53 | 82 | 130 |
| Electric | 43 | 35 | 1 | 24 | 5 | 12 | 1 | 0 | 2.73 | 4.46 | 80 | 128 |
| Psychic | 54 | 44 | 8 | 25 | 5 | 16 | 0 | 0 | 2.70 | 4.42 | 79 | 126 |
| Ice | 39 | 30 | 1 | 18 | 5 | 15 | 0 | 0 | 2.83 | 4.62 | 85 | 135 |
| Dragon | 38 | 30 | 0 | 8 | 7 | 20 | 3 | 0 | 2.86 | 4.65 | 87 | 137 |
| Dark | 49 | 40 | 2 | 17 | 15 | 13 | 0 | 2 | 2.86 | 4.69 | 85 | 136 |
| Fairy | 45 | 36 | 10 | 17 | 5 | 10 | 2 | 1 | 2.61 | 4.26 | 74 | 120 |

All 860 entries: fast 52, medium-fast 357, medium-slow 177, slow 236, erratic 25, fluctuating 13.

**By growth rate, for six of one rate** (`--need 90|100 --growth G`): erratic 26 / 45, fast 47 / 83, medium-fast 72 / 117, medium-slow 80 / 129, slow 105 / 162, fluctuating 149 / 235.

A random six holds at least one slow or fluctuating member with chance 72% (Bug, 8 of 44) to 99% (Dragon, 20 of 38). The mean understates the wait for the last member.

## 2. Experience the model leaves out

Figures are experience for one member of six, sent out against one foe in six, held at the level shown.

| Source | From | How often | Foe level | One fight gives |
|---|---|---|---|---|
| Route trainers again, Vs. Seeker (only the 64 that have a team for it) | Badge 5 (Norman gives it, `app/data/maps/PetalburgCity_Gym/scripts.inc`) | every 100 steps, trainers on screen, no limit seen | first again: median top 28.5, max 43; later, after Fortree: 31.5, max 46 (64 trainers) | at 70: median 312, max 981. At 90: 205, max 680 |
| Same, after Champion and Steven | after the story | same | median 37, max 52 | at 70: 716, max 2,025 |
| Match call rematches | never of use | they need 5 Badges and no Vs. Seeker, which comes with the fifth (`app/src/battle_setup.c`) | - | 0 (inferred) |
| Leader rematches | Badge 8 | each once a day | 60, one or two at 62 | at 70: 6,900 each, 55,500 all eight. At 90: 5,000 and 39,800 |
| Totem Den | Badge 3 | one foe a day | 19 to 46 by Badges; 66 after Champion | at 70: 573 at level 46; 1,300 at 66 |
| Villain spots, 12 grunts | Badge 8 | once | top 49 to 54 | at 70: 2,300 to 4,500. **Already in the model** |
| Spot legendaries | Badge 8 | once each | about 52 | at 70: about 1,200 (not in model) |
| League rooms again | the first visit | a loss resets the rooms (`EventScript_WhiteOut` in `app/data/event_scripts.s`) and costs money; after a win, any time | 62 to 72 | whole run at 70: 44,300; at 90: 32,300. A part run before the Champion costs a loss (inferred) |
| Wild, Victory Road | Badge 8 | no limit | at most 61 (lead 65 or higher) | at 70: about 610 for a Hoenn species (mean yield 102, 162 table slots); about 1,150 for a type pick (yield 191) |
| Wild, Routes 124 to 134 water | Surf, late | no limit | at most 61 | at 70: about 590 |

Also: catching a wild Pokémon gives experience (`B_EXP_CATCH`). Not counted: Gabby and Ty, later Trick House rounds.

## 3. What shortens the way

**Rare Candies.** 16 before the League, one each unless marked:

- Item balls: `GraniteCave_B2F`, `Route110`, `Route114`, `Route119`, `MagmaHideout_1F`, `ShoalCave_LowTideInnerRoom`, `Route127`, `Route132`.
- Hidden: `PetalburgCity`, `Route108`, `Route111`, `Route120` (two), `Route123`, `MtPyre_Summit`.
- Gift: Trick House, first puzzle.

More: Birch gives 1 at 25 kinds caught, 2 at 75, 2 at 150, 3 at 250 (`sDexRewards` in `app/src/monotype/mentor.c`); the last is out of reach for one type, whose widest roster is 69 families, so plan on the 16 (corrected after the check). The Den leaves one every fourth day (`app/src/monotype/trials.c`). Pickup can find one (about 0.5% a battle at high level). The Lilycove Lady can give one (not checked how often). No shop sells them (script search). `SafariZone_Northeast` has one, after the League.

**Not there:** Exp. Candies, Lucky Egg (no script gives it, no species holds it), Exp. Charm.

**Boosts that work** (`ApplyExperienceMultipliers`): friendship 220 and up, x1.2; traded Pokémon, x1.5 (up to three in-game trades before the League, all of the player's type); past its evolution level and unevolved, x1.2. Soothe Bell: Slateport fan club.

Extra trainers after all of today's, from the model's arrival level:

| Six members with | to 90, med-fast / slow | to 100, med-fast / slow |
|---|---|---|
| nothing | 72 / 105 | 117 / 162 |
| 16 Rare Candies on the top levels (about, interpolated) | 61 / 91 | 104 / 146 |
| friendship, only after Juan | 60 / 88 | 98 / 135 |
| friendship, all game | 51 / 77 | 89 / 125 |
| all six traded, only after Juan (upper bound; only three can be) | 48 / 70 | 79 / 108 |

Candies save 0.38 M (medium-fast) to 90 and 0.47 M to 100: 15% and 11% of the way from 67. From exactly 67, friendship cuts 87 / 132 trainers to 72 / 110 (medium-fast) and 108 / 165 to 90 / 138 (slow).

## 4. What a new fight is worth

Member at the foe's level, late average yield 181. A double counts two of six as sent out (inferred from the code).

| Foe level | 3, single | 6, single | 3, double | 6, double |
|---|---|---|---|---|
| 60 | 3,804 | 7,608 | 4,347 | 8,694 |
| 70 | 4,438 | 8,875 | 5,071 | 10,142 |
| 80 | 5,071 | 10,142 | 5,795 | 11,590 |
| 85 | 5,386 | 10,773 | 6,156 | 12,312 |
| 90 | 5,704 | 11,409 | 6,519 | 13,038 |
| 95 | 6,020 | 12,040 | 6,880 | 13,760 |

Fights needed, in the same column order:

| Way | Foes | medium-fast | slow |
|---|---|---|---|
| 72 to 90 | own level | 70 / 35 / 61 / 31 | 87 / 44 / 77 / 39 |
| 72 to 90 | all 70 | 97 / 49 / 85 / 43 | 121 / 61 / 106 / 53 |
| 72 to 90 | all 80 | 72 / 36 / 63 / 32 | 90 / 45 / 79 / 40 |
| 90 to 100 | own level | 46 / 23 / 40 / 20 | 57 / 29 / 50 / 25 |
| 90 to 100 | all 85 | 58 / 29 / 51 / 26 | 72 / 36 / 63 / 32 |
| 90 to 100 | all 70 | 90 / 45 / 79 / 40 | 112 / 56 / 98 / 49 |

## 5. Where each type's run is thin

**No type has a stretch with no new family.** Each cell: all new families (of them wild or starter). Column = Badges held.

| Type | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---|---|---|---|---|---|---|---|---|
| Normal | 8 (8) | 6 (6) | 7 (6) | 7 (6) | 5 (5) | 6 (6) | 6 (6) | 3 (2) | 7 (3) |
| Fighting | 3 (3) | 4 (4) | 6 (6) | 5 (5) | 3 (3) | 7 (6) | 3 (3) | 6 (4) | 10 (4) |
| Flying | 5 (5) | 8 (8) | 6 (5) | 7 (7) | 4 (4) | 7 (7) | 5 (5) | 3 (2) | 8 (2) |
| Poison | 3 (3) | 6 (6) | 7 (7) | 7 (7) | 3 (3) | 6 (5) | 2 (2) | 3 (2) | 7 (1) |
| Ground | 4 (4) | 3 (3) | 3 (2) | 5 (5) | 7 (7) | 8 (7) | 6 (6) | 4 (3) | 7 (1) |
| Rock | 3 (3) | 4 (4) | 5 (4) | 8 (7) | 3 (3) | 7 (7) | 2 (2) | 6 (5) | 9 (3) |
| Bug | 5 (5) | 6 (6) | 9 (9) | 6 (5) | 2 (2) | 5 (5) | 2 (2) | 4 (2) | 5 (2) |
| Ghost | 3 (3) | 5 (5) | 5 (4) | 4 (3) | 1 (1) | 6 (5) | 5 (5) | 6 (5) | 10 (4) |
| Steel | 3 (3) | 4 (4) | 4 (3) | 5 (5) | 2 (2) | 5 (5) | 3 (3) | 3 (2) | 12 (6) |
| Fire | 5 (5) | 2 (2) | 4 (3) | 5 (5) | 3 (3) | 11 (10) | 3 (3) | 4 (2) | 7 (1) |
| Water | 6 (6) | 9 (9) | 7 (6) | 6 (6) | 4 (4) | 16 (15) | 6 (6) | 8 (7) | 7 (1) |
| Grass | 6 (6) | 5 (5) | 7 (6) | 6 (6) | 6 (6) | 11 (11) | 4 (4) | 3 (2) | 8 (2) |
| Electric | 3 (3) | 4 (4) | 9 (8) | 7 (7) | 3 (3) | 4 (4) | 1 (1) | 4 (3) | 8 (2) |
| Psychic | 4 (4) | 5 (5) | 6 (5) | 7 (6) | 5 (5) | 8 (8) | 6 (6) | 5 (3) | 8 (2) |
| Ice | 4 (4) | 2 (2) | 5 (4) | 4 (3) | 2 (2) | 7 (7) | 3 (3) | 6 (4) | 6 (1) |
| Dragon | 4 (4) | 1 (1) | 3 (3) | 3 (2) | 3 (3) | 9 (9) | 2 (2) | 5 (4) | 8 (2) |
| Dark | 4 (4) | 5 (5) | 5 (5) | 7 (6) | 3 (3) | 7 (7) | 4 (4) | 5 (3) | 9 (3) |
| Fairy | 6 (6) | 5 (5) | 6 (6) | 5 (4) | 2 (2) | 5 (5) | 2 (2) | 5 (3) | 9 (3) |
| **best wild catch** | 11 | 16 | 23 | 31 | 32 | 34 | 42 | 49 | 61 |
| **next top level** | 11 | 16 | 25 | 33 | 34 | 42 | 50 | 59 | 67 |

- The best wild level is one rule for all types (`GetTeamWildLevel` in `app/src/monotype/monotype.c`): it needs a lead four levels higher. So types differ in how many catches they get, not how strong.
- Above the row: a guardian new to the run joins at least at 36 (5 Badges), the legendary at 50 (7 Badges). An evolved pick joins at its evolution level (Grass, Servine 17 at 1 Badge).
- Thinnest in all families: Ghost at 4 Badges (1), Dragon at 1 (1), Electric at 6 (1).
- Wild ones before Badge 8 (column, types): one new only for Dragon at 1, Ghost at 4, Electric at 6. Two only: Fire and Ice at 1; Ground at 2; Dragon at 3; Bug, Steel, Ice, Fairy at 4; Poison, Rock, Bug, Dragon, Fairy at 6; Normal, Flying, Poison, Bug, Steel, Fire, Grass at 7.

## How it was counted

- `rosters.py`, a scratch script that is not stored. It reads the tables through the parsing part of `showcase/showcase_data.py`, joins evolution lines the same way, and reads `growthRate` from `app/src/data/pokemon/species_info` (seven macro-built species by hand). League totals match the first audit (38 to 69, mean 47.8); wild with starters matches `docs/DESIGN.md` (30 to 60, mean 39.2).
- Stretch of a map: `app/src/monotype/data/places.h`, else by my hand (list `HAND`). Water from 5 Badges, rods by where they are given.
- `q1q5.py`, `q234.py` use `agents/orchestrator/level_curve.py`'s own formula and `--need`. It is a model: no wild battles, all six present throughout.
- Vs. Seeker: team of each rematch row in `app/src/battle_setup.c` (64 non-boss rows).
- Left out: encounter chances, money, exchange aides, per-type level shifts.

## Not answered

- How often a type pick appears against a Hoenn species on Victory Road: read the encounter code further, or count in an emulator.
- Whether every Rare Candy spot can be reached on foot: a walk script over `agents/mcp/play/maps.py`.
- The minutes one fight or one Vs. Seeker round costs a person: players only.
- How many families a player really catches: players only.
