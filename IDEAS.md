# Monotype Hack: Design Doc

Write ideas here in any form. Claude reads this file at the start of every session.
Move items to "Decided" once we've agreed on them, and to "Done" once they're built.

## Vision
A replayable monotype journey through a remixed Hoenn. You pick one of 18 types at the start, and the game reshapes itself around it: your starters, the wild Pokémon you find, the gym leaders who test you, your rival, a mentor of your type, and the legendary at the end. Every type should be viable, and every run should feel different.

## Pillars
1. **Every type is viable.** No type should be a joke pick or hit an impossible wall.
2. **Your type shapes the journey.** Content follows your type; it isn't just a restriction.
3. **Respect the player's time.** Strong QoL, no grinding needed, no HM slaves.
4. **Replayable.** 18 types plus variant modes, and the game remembers which types you've beaten.

Inspired by Unbound (difficulty, missions, HM system, DexNav, raids, Monotype Frontier tier) and Lazarus (reworked weak mons, new Megas, overworld encounters, randomized gym teams).

## Core rules
- Only Pokémon that have your type (in either slot) can be in the party. Off-type Pokémon go to the PC.
- Pre-evolutions don't count: the Pokémon's *current* type is what matters (no Azurill on a Water run).
- A party Pokémon that evolves out of your type evolves, then goes to the PC. Exception: your last party Pokémon stays, with a message.
- Field moves (Cut, Surf, Strength, etc.) only need the badge. Any party Pokémon can use them without knowing the move.
- Mega Evolution is the only battle gimmick. No Tera, Z-Moves or Dynamax.

## Decided
**Earlier sessions**
- The type is picked from Birch's bag on Route 101, right before choosing a starter. It can't be changed.
- All 3 starters match the chosen type.
- The Sky Pillar legendary (Rayquaza in vanilla) is replaced by a legendary of the chosen type.
- 2 species of the chosen type are mixed into the grass on Routes 101–104, Petalburg Woods and Route 116 (25% of encounters), so they can be caught before Roxanne.

**Overhaul planning session (2026-12-11)**
- **World:** remixed Hoenn. Keep the Emerald map and story; rework encounters, trainers, gyms and QoL.
- **Difficulty:** one balanced mode (no mode select).
- **Gyms:** leaders keep their type but swap in 1–2 Pokémon picked to test *your* type.
- **Rival:** picks the type that counters yours.
- **Story:** a type mentor NPC for each type gives advice, gifts at milestones, and leads a legendary questline.
- **Availability:** at least 2 new catchable lines of your type between each pair of gyms (~16+ total).
- **Level caps:** none. Scaled EXP (already on in expansion) is the only brake on over-levelling.
- **Systems:** visible overworld encounters, DexNav, totem-style raids (no Dynamax).
- **Off-type catches:** exchange center + Pokédex rewards.
- **Weak types:** new Megas, buffs to weak species, retypes/new forms.
- **Replay:** NG+ with a record of completed types. Optional variant modes: dual-type and random type.
- **QoL:** reusable TMs + move relearner, IV/EV display + Mints/Ability Capsules, speed QoL (auto-run, fast text, big bag, PC from menu), followers.

## Systems
- **Visible overworld encounters (Lazarus).** Lets players skip off-type Pokémon and spot shinies. Expansion: `WE_OW_ENCOUNTERS`.
- **DexNav (Unbound/Lazarus).** Hunt your type's Pokémon with hidden abilities, egg moves, better IVs and shiny chains. Expansion: `include/config/dexnav.h`.
- **Totem raids.** A boosted boss Pokémon with a stat aura (Sun/Moon totem style), fought solo, daily. Rewards: rare on-type Pokémon, Mega Stones, Mints. Uses expansion's `settotemboost` and the RTC.
- **Exchange center.** Trade off-type Pokémon to an NPC (e.g. several for one) for Pokémon of your type or for items. The pool grows with badges.
- **Pokédex rewards.** Items at dex milestones, so catching off-type Pokémon still pays off.
- **NG+ type record.** After the Champion, start again with a new type. The game remembers completed types and gives rewards for each.
- **Variant modes** (chosen at the start):
  - Dual-type: pick 2 types; a Pokémon needs at least one of them.
  - Random type: the game picks your type.

## Content
- **Tailored gyms.** Each leader keeps a pool of their own type. The 1–2 swap-in slots are picked automatically by type effectiveness against your type, so the data stays small.
- **Counter rival.** Per-type rival team tables. Early fights are counter-typed but under-levelled, so they teach the matchup instead of walling you.
- **Type mentor.** One mentor per type, with per-type tables for dialogue and gifts (type-boosting items, coverage TMs before rival fights). Leads the legendary questline, which ends at the Sky Pillar legendary.
- **Per-segment availability.** Extend the early-route injection (`GetMonotypeEarlyWildMon`) into a table per type per gym segment, covering all routes.
- **Weak-type work** (Rock, Bug, Normal, Ice and Grass are the weakest monotype picks per Smogon; Ice, Dragon and Fairy are the thinnest early on):
  - Buffs to stats, abilities and learnsets for weak species (Lazarus and Elite Redux do this).
  - Retypes or new forms to fill thin types.
  - New Megas for weak types' best Pokémon.

## QoL baseline
- **Config flips in expansion:**
  - `I_REUSABLE_TMS`
  - `P_ENABLE_MOVE_RELEARNERS` and `P_TM_MOVES_RELEARNER`
  - `P_SUMMARY_SCREEN_IV_EV_INFO`
  - `OW_FOLLOWERS_ENABLED`
  - `DEXNAV_ENABLED`
  - `WE_OW_ENCOUNTERS`
  - `B_FAST_INTRO_NO_SLIDE` and the other fast battle options
- **Shops:** Mints and Ability Capsules/Patches.
- **Custom work:** auto-run, PC from the menu, bigger bag.

## How it all meshes (watch these)
1. **Counter rival + tailored gyms + one mode + no caps.** Weak types could hit walls, while grinding can flatten everything.
   - The mentor hands out coverage TMs *before* each rival fight.
   - Early rival fights are under-levelled.
   - Balance every gym and rival against the *worst*-matchup type first.
2. **Evolve → PC vs. the type tables.** Eevee (a Normal starter) would leave the party when it evolves.
   - Replace Eevee.
   - Extend `test/monotype.c` so every evolution line in every table stays in its type.
3. **Party lock breaks HMs.** Solved by badge-only field moves.
   - `checkfieldmove` (`asm/macros/event.inc`, used in `data/scripts/field_move_scripts.inc`) is the single check point for most field moves.
   - Surf's check is in C.
4. **Overworld encounters need the same injection.** The visible-encounter spawner must also call `GetMonotypeEarlyWildMon`, or on-type Pokémon vanish when `WE_OW_ENCOUNTERS` is on.
5. **Retypes change the tables.** After any retype, run `make check` and re-check availability per segment.
6. **Dual-type / random variants.** The party rule (`IsBoxMonAllowedInParty`), starters, legendary and rival logic must take a *set* of types. Store the second type in another free var.
7. **18 types means 18× content.** Keep everything table-driven, like `src/monotype.c`.
8. **New Megas need sprites.** Art is the bottleneck, so schedule them late.
9. **Followers + overworld encounters + DexNav** all use overworld sprites. Check performance and sprite limits together.

## Roadmap
- **P1 Rules & safety:**
  - Evolve → PC, with the last-Pokémon guard.
  - Replace Eevee.
  - Extend the table test.
  - Badge-only field moves.
  - QoL config flips.
- **P2 Availability:** per-segment on-type tables for all routes (including the overworld spawner), and DexNav.
- **P3 Opponents:** tailored gym slots, counter rival, trainer rebalance.
- **P4 Story:** type mentors and the legendary questline.
- **P5 Systems:** exchange center, Pokédex rewards, totem raids.
- **P6 Weak-type work:** buffs, retypes, new Megas.
- **P7 Replay:** NG+ type record, and the dual-type and random variants.

## Open questions
- **Exchange center:** what's the rate (3-for-1?) and what's in the pool per badge tier?
- **Pokédex rewards:** which milestones, and which rewards?
- **NG+:** what carries over (Pokédex? boxes? items? money?)
- **Retypes/new forms:** which species?
- **Type mentor:** who is it (one character who changes per type, or 18 characters)? What are the quest beats per type?
- **Raids:** where are the raid dens, and what are the reward tables?
- **Megas:** which Pokémon get new Megas for each weak type?
- **In-battle type changes:** Soak, Forecast, form changes (Rotom etc.): only the species' base type counts for the party rule?
- **Legendary balance:** the per-type legendaries vary a lot in strength (Regigigas is weak; Eternatus and Mewtwo are very strong).

## Implementation notes
- The party lock check is `IsBoxMonAllowedInParty()` in `src/monotype.c`. It's called from:
  - `GiveCapturedMonToPlayer` and `GiveScriptedMonToPlayer` (`src/pokemon.c`)
  - the catch swap prompt
  - daycare eggs
  - in-game trades
  - the PC storage screen
- Not covered: link trades with another cartridge.
- Per-type tables (starters, early wild mons, legendaries) are in `src/monotype.c`. The player's type is `VAR_MONOTYPE`.

## Done
- Party lock. Off-type Pokémon go to the PC from catches, gifts, daycare eggs and in-game trades, and the PC won't let you move them into the party ("It doesn't match your type!"). Eggs count by their species. If the PC is full, the Pokémon goes to the party rather than being lost.
- Type pick, type starters, early wild mons, type legendary. All tables are in `src/monotype.c`; `test/monotype.c` checks that every entry has its type.

## Sources
- **Unbound:**
  - [PokéCommunity thread](https://www.pokecommunity.com/threads/pokemon-unbound-completed.382178/)
  - [GameBrew](https://www.gamebrew.org/wiki/Pokemon_Unbound_GBA)
- **Lazarus:** [2.0 update](https://retrohandhelds.gg/pokemon-lazarus-gets-its-biggest-update-since-launch/)
- **Seaglass:** [cheat codes](https://www.pokemoncoders.com/pokemon-emerald-seaglass-cheats/)
- **Elite Redux:** [PokéCommunity thread](https://www.pokecommunity.com/threads/499227/)
- **Radical Red:** [GameBrew](https://www.gamebrew.org/wiki/Pokemon_Radical_Red_GBA)
- **Smogon monotype:**
  - [Not All Types Are Equal](https://www.smogon.com/articles/monotype-not-equal-types)
  - [Lesser Used Monotypes](https://smogon.com/articles/lesser-used-monotypes)
- **Monotype challenge rules:** [PokéCommunity](https://www.pokecommunity.com/threads/the-monotype-challenge-v8-tera-edition.489918/)
