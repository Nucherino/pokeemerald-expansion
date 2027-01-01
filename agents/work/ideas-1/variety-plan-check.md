Over the seven points: holds 3, holds in part 3, wrong 1, not settled 0. Own scripts in this folder. Nothing built or run.

## 1. The 35 lines: holds in part
Types, single typing, no line twice, and BST all hold. Apart from regional forms, only Lapras, Tropius and the Aron line have two types today, and the plan names each drop. Only Watchog and Gumshoos need a raise. Cubone (Fire) and Sandshrew (Steel) double a regional line the type has; both are named.
Forms not named that cannot take the new pair:
- White-Striped Basculin evolves to Basculegion, Water/Ghost (`gen_5_families.h` (line 4699)). It must stay.
- Hisuian Samurott is Water/Dark. Hoenn cannot reach it (same file (line 723)). It must stay.
Alolan Sandshrew and Sandslash stay Ice/Steel. Lapras and Kingler Gigantamax and the Lurantis and Gumshoos totems need the new pair too.

## 2. The moves: holds
Two today on every stage: 8 lines, as named. One added: 6 (Shelmet, Sandshrew, Mudbray, Snubbull, Dondozo, Tropius). Two added: 21. Every added move is in the build, damaging and of the type. None is absurd. Source: `level_up_learnsets/gen_9.h`, read for each stage by `lines.py`. Accelgor's two Poison moves are level 1 only.

## 3. Counts: holds
My recount matches all 18 types, today and after. Dragon 45. No type differs. Source: `count.py` over `wild_lists.h`, `starters.h`, `trials.c`, `legendary_spots.h`, `wild_encounters.json`.

## 4. The four type changes: holds in part
Named fights and the two Water tests are right. Missing:
- Steven fights beside the player at the Space Center with Aggron and Dragon Claw (`app/src/data/battle_partners.party` (lines 36 and 44)). The simulator measures this fight (`app/src/monotype/sim.c` (line 263)).
- Base tests break. `effectiveness.c` (line 11) expects Steel/Rock Aggron. `salt_cure.c` (lines 59 and 83) uses Lapras as a Water type. `revelation_dance.c` (line 114) expects Aggron "mostly ineffective". All are under `tests/unit/battle/`. Read, not run. 127 test files name a retyped species, so more may fail.
- Ice's gym advice also names Lapras (`gym_advice.h` (lines 166 and 168)), not only Water's.
Gifts, trades, static fights, mentor lines and story checks: nothing more found.

## 5. Fights that change: wrong
Eleven, not ten: add the Space Center tag fight. The other ten are right. 52 ordinary trainers, 14 rival types and 13 Wally types hold.

## 6. Where they stand: holds
My port of the placing code: no stretch above six, no map above eight, every pick shows and comes back (`place.py`, after `tests/unit/monotype.c` (line 435) and `app/src/monotype/data/places.h`). The list of fuller maps is short: also Dark S5 (7 to 8), and Electric before Gym 1 (2 to 3) and S1 (4 to 5) from early Klink.

## 7. The proposals: holds in part
The parser accepts all nine. Form, paths that exist, and owner's yes are there. No title is a duplicate.
- None names a test that would fail without the change.
- `TESTS=Monotype` matches name starts only (`app/test/test_runner.c` (line 42)). It skips "Every monotype starter..." and "No monotype starter...", and all base tests.
- `wild_lists.h` (line 3) says to rerun three scripts. All nine lack `gym_tms.h`; eight lack `gym_advice.h`.

## Also wrong in the plan
`variety-plan.md` (line 5): "the other five short types at 46". There are six: Poison, Bug, Steel, Fire, Electric, Ice.

## Before filing
Plan, `agents/work/ideas-1/variety-plan.md`:
1. Line 5: "five" should be "six".
2. Lines 8 and 212: 10 should be 11. Add Maxie and Tabitha at the Space Center.
3. Line 51: "Glacia's own five" should be "Glacia's own six, Lapras fifth".
4. Line 52: add Ice's gym advice.
5. Line 65: add Steven's partner Aggron.
6. Line 208: add Dark S5, Electric early and S1.
7. Line 220: Normal, Ground, Grass and Psychic also have lines that gain a type. Only Ghost is untouched. Measure those too.

Drafts, `agents/work/ideas-1/variety/proposals-variety-draft.md`:
1. All `tests` lines: use `make check -j4`. Add `monotype_gym_tms.py` and `monotype_gym_advice.py`.
2. All `paths`: add `gym_tms.h` and `gym_advice.h`.
3. All "Accepted when": name a new test, for example "Monotype: every second type holds on every stage, with two attacks of it", listing each line. The four additions without a retype need a slot check.
4. First proposal: add `tests/unit/battle/` to paths; add the Space Center fight to the measured list. Say that rerunning the advice script also changes other advice (`docs/DESIGN.md` (line 216)).
5. Line 43 area (thirteen): Basculin is Red and Blue only.
6. Ice: Hisuian Samurott keeps Water/Dark.
7. Steel: Alolan Sandshrew and Sandslash keep Ice/Steel.
8. Other proposals: run the full tests, and add `tests/unit/battle/` to paths where a base test fails.
