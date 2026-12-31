Holds 7, holds in part 3, wrong 1, not settled 1.

Own scripts: `mine.py`, `p1.py` to `p6.py` in this folder. Study = `agents/work/ideas-1/variety-study.md`. Data = `app/src/monotype/data/`.

## 1. Count per type: holds
No type differs, not even by one. Mean 39.3, lowest 30, highest 60, as `docs/DESIGN.md` (line 63) says. Under 40: the same 12. Under 45: the same 14, 125 short. With gifts and given Pokémon: 7 types, 22 short.

## 2. "16 families nobody catches": holds in part
- As "no type catches or is given it": yes, the same 16. Red and White Basculin count as two lines. Merged, it is 15.
- As "cannot be had": no. **All 16 are on exchange aide lists** (`exchange.h:6,38-56,81,487-504,543-562,631`). All open at 0 Badges. Bibarel opens at 1, but Bidoof at 0. The aide takes three off-type Pokémon for one, once plus once per Badge (`docs/DESIGN.md` (lines 134 to 138)).
- Outside those, I found no other uncaught non-legendary family.
- Legendary, mythical, Ultra Beast, Paradox: 26 Pokémon (by Pokédex number) are given to no type, of 125 in the build. With forms that is 68 families by my grouping. The study's "123 left out" (line 92) is a list of species and forms; many are given to some type.
- "Only other free additions": holds. Larvitar (Dark) also gets the type only at its last form.
- Larvitar, Onix, Skorupi barred: **holds** (`tests/unit/monotype.c`, lines 68 to 83 and 233 to 254). All three are still on aide lists (`exchange.h`, lines 195, 217 and 243). Onix changes by Metal Coat, like the approved Scyther exception (line 232).

## 3. 40 regional lines, 38 caught: holds
Same. Uncaught: Aqua Tauros and Galarian Articuno. Aqua Tauros is on two aide lists. The six "one type misses it" cases match. White Basculin (Hisui's form in the games) is not counted; Ghost catches it as Basculegion (`wild_lists.h` (line 97)).

## 4. Proposed second types: holds (all 54 checked, not 15)
- All 50 retypes are single-typed. All finals are 450 or more, except Patrat and Yungoos, as flagged.
- Every move has the right type. Every L, + and unmarked mark matches the lists. All B marks match `trainers.party`. 14 boss picks: yes.
- "27 of 50 have no level move": holds for damaging moves in Hoenn. But 36 of 50 have fewer than two, so they need moves written.

**L moves, holds in part.** These L moves are only on an evolved form: Superpower (Beartic 51); Acid Spray (Accelgor), Poison Tail (Goodra), Heat Wave (Weezing), Fire Punch (Dusclops), Throat Chop (Barraskewda), all level 1; Iron Tail (Hisuian Goodra, level 0). Level 1 usually means the relearner.

**Absol's M mark, holds in part.** The build also has Mega Absol Z, Dark/Ghost (`form_change_tables.h` (line 787)). With Dark/Ice it cannot keep both. I found no place that gives Absolite Z.

## 5. Rules: holds, one wrong sentence
No addition is a family its type is given. No retype drops a type.

**Wrong** (line 212): "Water has the white form". Water catches no Basculin. Ghost catches the white line. Both forms are only on Water's aide list (`exchange.h` (lines 491 to 492)).

## 6. Precedents: not settled
I found **none** in `research/` or `sources.csv` for any proposed species. The only named ones are already in the game (`docs/DESIGN.md` (lines 80 to 84)): Serperior, Huntail, Sentret and Furret, Raichu, Minun, Piplup. The study says precedent was not looked up. The round's papers also record that changed types surprised players (`proposals-player-experience.md` (line 117)).

## What the owner must not be told
- Not "only 16 families are left that nobody can get". Say: "Only 16 families are in no grass, list or gift. All 16 can be had now from an exchange aide."
- Not "the game has run out of species". Say: "Nearly every family is already in some type's grass or gifts. Each type can also trade for any non-legendary line of its own type."
- Not "adding these four free kinds gives new Pokémon". Say: "They move four Pokémon from the aide to the grass."
- Not "123 legendaries are not in the game". Say: "26 are given to no type."
- Not "Water has White Basculin". Say: "Ghost catches it, as Basculegion."
- Not "these are retypes like the earlier ones". Say: "No precedent has been looked up for these 50."
