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

Inspired by Unbound (difficulty, missions, HM system, DexNav, raids, Monotype Frontier tier) and Lazarus (reworked weak mons, new Megas, overworld encounters, randomized gym teams). Retypes and stat buffs follow proven hacks: Renegade Platinum (RP) and Polished Crystal (PC).

## Core rules
- Only Pokémon that have your type (in either slot) can be in the party. Off-type Pokémon go to the PC.
- Pre-evolutions don't count: the Pokémon's *current* type is what matters (no Azurill on a Water run).
- A party Pokémon that evolves out of your type evolves, then goes to the PC. Exception: your last party Pokémon stays, with a message.
- Field moves (Cut, Surf, Strength, etc.) only need the badge. Any party Pokémon can use them without knowing the move.
- Mega Evolution is the only battle gimmick. No Tera, Z-Moves or Dynamax.
- The type chart stays official (Gen 6+). Weak types are helped through stats, retypes, moves and Megas instead.

## Decided
**Earlier sessions**
- The type is picked from Birch's bag on Route 101, right before choosing a starter. It can't be changed.
- All 3 starters match the chosen type.
- The Sky Pillar legendary (Rayquaza in vanilla) is replaced by a legendary of the chosen type.
- 2 species of the chosen type are mixed into the grass on Routes 101–104, Petalburg Woods and Route 116 (25% of encounters), so they can be caught before Roxanne.

**Overhaul planning, session 1 (2026-12-11)**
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

**Overhaul planning, session 2 (2026-12-11)**: details are in the sections below.
- **Pokémon data:** BST floor for final evolutions, a list of proven retypes, a weather/terrain setter for each type, easier evolutions, Munchlax replaces Eevee.
- **Moves:** ~100 reusable TMs, a STAB guarantee rule, buffs to Rock, Bug and Ice moves.
- **Shinies:** base rate 1/4096, Shiny Charm as a reward, double odds for your type.
- **Bosses:** team sizes 3/4/4/5/5/6/6/6, Megas for the E4, Champion, rival and admins, smart-but-fair sets.
- **E4 + Champion:** tailored like gyms (theme kept, 1–2 swap-ins).
- **Legendaries:** weak types get upgraded legendaries.
- **Exchange center:** 3 off-type Pokémon for 1 on-type, from a pool that grows with badges.
- **NG+:** carries over the type record, its rewards, and the Pokédex.
- **Mentors:** 18 type specialists who reuse existing trainer sprites. They pair with the optional leaders.
- **EXP Share:** a toggleable key item (`I_EXP_SHARE_ITEM`).
- **Pokédex rewards:** every 25 caught, big milestones (100/200/300) and per-type completion.

## Pokémon data
**Code:** species live in `src/data/pokemon/species_info/gen_N_families.h` (`.types = MON_TYPES(...)`, `.baseHP`, `.abilities`, `.evolutions`). After any change, run `make check`: `test/monotype.c` verifies every type table.

### Retype rule
- **Adding a type to the final evolution is safe**, because nobody evolves out of your type.
- **If a retype removes a type, the whole line changes together**, so evolving never knocks a Pokémon out of your party.
- **Megas keep the base Pokémon's new types.** For example, Mega Glalie becomes Ice/Rock, Mega Feraligatr becomes Water/Dark, and Mega Charizard Y becomes Fire/Dragon.

### Retypes (decided; precedent in brackets)
**Starter finals**
- Meganium Grass/Fairy [PC, RP; official Mega Meganium matches]
- Typhlosion Fire/Ground [PC]
- Feraligatr Water/Dark [PC, RP]
- Charizard Fire/Dragon [PC, RP]
- Blastoise Water/Steel [PC]
- Sceptile Grass/Dragon [RP; official Mega Sceptile matches]

**Final evolution gains a type**
- Milotic Water/Fairy [RP]
- Glalie Ice/Rock [RP]
- Lopunny Normal/Fighting [RP; official Mega Lopunny matches]
- Ampharos Electric/Dragon [PC, RP; official Mega Ampharos matches]
- Ninetales Fire/Fairy [RP]
- Luxray Electric/Dark [RP]
- Golduck Water/Psychic [PC, RP]
- Butterfree Bug/Psychic [PC]
- Electivire Electric/Fighting [PC, RP]
- Magmortar Fire/Fighting [PC]
- Rapidash Fire/Fairy [PC]
- Bellossom Grass/Fairy [PC]
- Politoed Water/Grass [PC]

**Single-stage Pokémon**
- Volbeat Bug/Electric [RP]
- Illumise Bug/Fairy [RP]
- Seviper Poison/Dark [RP]
- Luvdisc Water/Fairy [RP]
- Farfetch'd Fighting/Flying [RP]

**Whole lines**
- Masquerain Bug/Water [RP]. Fixes Surskit (Bug/Water) evolving out of Water.
- Trapinch Bug/Ground → Vibrava and Flygon Bug/Dragon [RP]
- Swablu Fairy/Flying → Altaria Dragon/Fairy [RP; official Mega Altaria matches]
- Misdreavus and Mismagius Ghost/Fairy [RP]
- Hoothoot and Noctowl Ghost/Flying [PC typing, applied to the whole line]
- Ledyba and Ledian Bug/Fighting [PC typing, applied to the whole line]
- Spinarak and Ariados Bug/Dark [PC typing, applied to the whole line]
- Dunsparce and Dudunsparce Normal/Ground [PC typing, applied to the whole line]

**Knock-on effects for our tables**
- Hoothoot (a Flying early mon) now also counts for Ghost.
- Surskit stays Water when it evolves.
- Swablu becomes an early Fairy option.
- Trapinch gives Bug runs a strong ace.

### Base stats
- **BST floor:** every final evolution gets at least ~450 BST, with priority on weak types (Rock, Bug, Normal, Ice, Grass).
- **Proven buffs to copy:**
  - Butterfree: SpA 110, SpD 100, Spe 90 [RP]
  - Beedrill: Atk 115, SpD 95, Spe 95 [RP]
  - Ledian: Atk 105, SpA 35, HP 65 [RP]
  - Ariados: Atk 110, Spe 80 [RP]
  - Delibird: BST 450 [RP]
  - Dunsparce: HP 105, Atk 95, Def 95 [RP]
  - Furret: HP 95, Atk 85, Spe 105 [RP]
  - Sunflora: Def 85, SpA 125 [RP]
  - Azumarill: HP 110, SpA 80 [RP]
  - Quagsire: Atk 95, Def 95 [RP]
  - Glalie: Atk 110, Def 110, SpA 60 [RP]
  - Mightyena: Atk 110, Spe 95 [RP]
  - Poochyena: Atk 75, Spe 65 [RP]
  - Masquerain: SpA 110, SpD 100, Spe 100 [RP]
  - Beautifly: SpA 125 [RP]
  - Dustox: SpD 115 [RP]
  - Vibrava: SpA 90 [RP]
  - Flygon: SpA 130 [RP]
  - Tropius: 110/95/95/95/95/45 [RP]
  - Luvdisc: Def 75, SpD 75, Spe 125 [RP]
  - Spinda: all stats 75 [RP]
  - Banette: Atk 125, SpA 93 [RP]
  - Absol: SpA 85, Spe 85 [RP]
  - Mawile: Def 115 [RP]
  - Marowak: Spe 70 [PC]

### Abilities
- **One weather or terrain setter per type**, on an obtainable line of that type. Most already exist officially:
  - Sun (Fire): Drought on Vulpix/Ninetales [PC]
  - Rain (Water): Drizzle on Pelipper [official; Wingull lacks it]
  - Sand (Rock): Sand Stream on Tyranitar [official; Larvitar and Pupitar lack it]
  - Sand (Ground): Sand Stream on Hippopotas [official] or Dunsparce [PC]
  - Snow (Ice): Snow Warning on Snover/Abomasnow [official]
  - Grassy Terrain (Grass): Grassy Surge on Grookey/Rillaboom [official hidden ability]
  - Psychic, Misty and Electric Terrain: see Open questions.
- **Proven ability changes to copy:**
  - Abra: Magic Guard [RP]
  - Magnemite line: Levitate [PC]
  - Treecko line: Unburden [RP]
  - Torchic line: Speed Boost [RP]
  - Azurill: Huge Power [RP]
  - Mawile: Huge Power/Intimidate [RP]
  - Swablu line: Cloud Nine/Natural Cure [RP]
  - Glalie: Levitate/Ice Body [RP]
  - Vibrava/Flygon: Compound Eyes/Levitate [RP]
  - Kangaskhan: Parental Bond [PC]
  - Shuckle: Solid Rock [PC]

### Evolutions
- **Late evolutions:** final evolutions come by the 7th gym's levels (~40–45). That covers Dratini, Bagon, Deino, Dreepy, Larvitar, Goomy, Axew and similar lines.
- **Trade evolutions:** all become level-up or item evolutions (there's no link trading).
- **Item and friendship evolutions are easier:** stones are sold earlier, friendship thresholds are lower, and time-of-day requirements are relaxed.
- **Munchlax replaces Eevee** as a Normal starter, because every Eeveelution leaves Normal.

## Moves
**Code:** move data is in `src/data/moves_info.h`, the TM list is in `include/constants/tms_hms.h` (`FOREACH_TM`), and learnsets are in `src/data/pokemon/level_up_learnsets/`.
- **TMs:** about 100 modern, reusable TMs (`I_REUSABLE_TMS`), e.g. U-turn, Scald, Drain Punch, Knock Off.
- **Where coverage comes from:**
  - TM shops that stock more after each badge
  - Mentor gifts (coverage TMs before rival fights)
  - Town move tutors
  - A relearner that also teaches egg moves
- **STAB guarantee:** every line learns a STAB move by about Lv 10, and an 80+ power STAB move by the 4th gym's levels. Add a test that checks this rule for every species in the type tables.
- **Move buffs:**
  - Rock: Rock Slide accuracy 90→100, Stone Edge 80→90, Rock Tomb 95→100.
  - Bug: stronger early Bug moves (Bug Bite, Struggle Bug), and Signal Beam returns as a TM.
  - Ice: Icicle Crash accuracy 90→100, and Ice Fang/Punch are easier to get.

## Shinies and catching
- **Base rate 1/4096:** set `SHINY_ODDS` from 8 to 16 in `include/constants/pokemon.h`.
- **Shiny Charm** (+2 rolls, `I_SHINY_CHARM_ADDITIONAL_ROLLS`) is a Pokédex reward.
- **Your type has double shiny odds:** add extra rerolls for on-type species in the shiny check in `src/pokemon.c` (~line 885, next to the Shiny Charm and DexNav rerolls).
- **Hidden abilities:** found through the DexNav search level, and Ability Patches are in the shop. Ability Capsules are available early.
- **Off-type Pokémon are easier to catch:** boost catch odds for off-type species in the catch calculation in `src/battle_script_commands.c` (~line 5730).
- Critical captures stay on.

## Bosses
**Code:** teams are in `src/data/trainers.party`, Showdown format.
- **Gym team sizes:** 3, 4, 4, 5, 5, 6, 6, 6.
- **Tailoring:** gym leaders, the E4 and the Champion keep their type theme. 1–2 slots are swapped in automatically by type effectiveness against your type.
- **Megas:** the E4 each have one (Sidney Mega Absol, Phoebe Mega Banette, Glacia Mega Glalie, Drake Mega Salamence). Wallace and the rival's final team also have one, and so do Maxie and Archie (Mega Camerupt and Mega Sharpedo). Gym leaders don't.
- **Sets:** smart but fair. Bosses get held items, natures, good moves and smart AI. Full EVs only from the E4 on. Regular trainers stay simpler.
- **Optional leaders:** strong optional trainers from other regions, with unique rewards. They double as the 18 type mentors.
- **Gym rematches:** Emerald's Match Call rematches become post-game full-team fights.
- **Badge rewards:** each badge also gives a TM picked for *your* type's coverage needs.

## Legendaries
Weak types get stronger legendaries:
- **Rock:** Diancie (expansion has a Mega for it) instead of Regirock.
- **Normal:** Regigigas, with a better ability than Slow Start.
- **Grass (Zarude) and Bug (Genesect):** keep their legendaries, with buffs.

All legendaries are in `gMonotypeLegendaries` in `src/monotype.c`.

## Megas
Expansion already has Legends Z-A Megas for many weak-type Pokémon, so no new art is needed:
- Froslass, Glimmora, Scolipede, Victreebel, Barbaracle, Excadrill, Golurk, Chandelure
- Crabominable, Baxcalibur, Falinks, Golisopod, Staraptor, Skarmory, Clefable, Starmie
- Dragalge, Pyroar, Eelektross, Scrafty, Meganium, Feraligatr, Emboar, Chesnaught, Delphox

Use these before making new Megas (which need sprites). Every Mega keeps its base Pokémon's types (see Retype rule).

## Systems
- **Visible overworld encounters (Lazarus).** Lets players skip off-type Pokémon and spot shinies. Expansion: `WE_OW_ENCOUNTERS`.
- **DexNav (Unbound/Lazarus).** Hunt your type's Pokémon with hidden abilities, egg moves, better IVs and shiny chains. Expansion: `include/config/dexnav.h`.
- **Totem raids.** A boosted boss Pokémon with a stat aura (Sun/Moon totem style), fought solo, daily. Rewards: rare on-type Pokémon, Mega Stones, Mints. Uses expansion's `settotemboost` and the RTC.
- **Exchange center.** Trade 3 off-type Pokémon for 1 Pokémon of your type. The pool grows with badges.
- **Pokédex rewards:**
  - Every 25 caught: small rewards (Rare Candy, Mints, evolution stones).
  - At 100, 200 and 300 caught: big rewards (Ability Patch, Shiny Charm).
  - Catching every species of a type: a per-type reward.
- **NG+ type record.** After the Champion, start again with a new type. The type record, its rewards and the Pokédex carry over.
- **Variant modes** (chosen at the start):
  - Dual-type: pick 2 types; a Pokémon needs at least one of them.
  - Random type: the game picks your type.
- **EXP Share:** a toggleable key item (`I_EXP_SHARE_ITEM`).

## Content
- **Tailored gyms, E4 and Champion.** Each boss keeps a pool of their own type. The swap-in slots are picked automatically by type effectiveness against your type, so the data stays small.
- **Counter rival.** Per-type rival team tables. Early fights are counter-typed but under-levelled, so they teach the matchup instead of walling you.
- **18 type mentors.** One specialist per type (reusing existing trainer sprites), who is also an optional leader. Per-type tables for dialogue and gifts (type-boosting items, coverage TMs before rival fights). The mentor leads the legendary questline, which ends at the Sky Pillar legendary.
- **Per-segment availability.** Extend the early-route injection (`GetMonotypeEarlyWildMon`) into a table per type per gym segment, covering all routes.

## QoL baseline
- **Config flips in expansion:**
  - `I_REUSABLE_TMS`
  - `P_ENABLE_MOVE_RELEARNERS` and `P_TM_MOVES_RELEARNER`
  - `P_SUMMARY_SCREEN_IV_EV_INFO`
  - `OW_FOLLOWERS_ENABLED`
  - `DEXNAV_ENABLED`
  - `WE_OW_ENCOUNTERS`
  - `I_EXP_SHARE_ITEM`
  - `B_FAST_INTRO_NO_SLIDE` and the other fast battle options
- **Shops:** Mints, Ability Capsules and Ability Patches.
- **Custom work:** auto-run, PC from the menu, bigger bag.

## How it all meshes (watch these)
1. **Counter rival + tailored bosses + one mode + no caps.** Weak types could hit walls, while grinding can flatten everything.
   - The mentor hands out coverage TMs *before* each rival fight.
   - Early rival fights are under-levelled.
   - Balance every boss against the *worst*-matchup type first.
2. **Retypes must never make a Pokémon evolve out of its type unexpectedly.** Follow the Retype rule, and extend `test/monotype.c` so every evolution line in every type table stays in its type.
3. **Party lock breaks HMs.** Solved by badge-only field moves.
   - `checkfieldmove` (`asm/macros/event.inc`, used in `data/scripts/field_move_scripts.inc`) is the single check point for most field moves.
   - Surf's check is in C.
4. **Overworld encounters need the same injection.** The visible-encounter spawner must also call `GetMonotypeEarlyWildMon`, or on-type Pokémon vanish when `WE_OW_ENCOUNTERS` is on.
5. **Retypes change the type tables.** Re-check per-segment availability after each batch of retypes.
6. **Dual-type / random variants.** The party rule (`IsBoxMonAllowedInParty`), starters, legendary, rival, shiny boost and catch boost must all take a *set* of types. Store the second type in another free var.
7. **18 types means 18× content.** Keep everything table-driven, like `src/monotype.c`.
8. **Shinies.** The on-type boost plus the 1/4096 base rate makes about 1/2048 for your type. Monotype players skip most encounters, so this balances out.
9. **Followers + overworld encounters + DexNav** all use overworld sprites. Check performance and sprite limits together.

## Roadmap
- **P1 Rules & data foundation:**
  - Evolve → PC, with the last-Pokémon guard.
  - Munchlax replaces Eevee.
  - Extend the table test.
  - Badge-only field moves.
  - QoL config flips.
  - Shiny rate and on-type shiny boost.
  - EXP Share key item.
- **P2 Pokémon data:**
  - Retypes.
  - BST floor and stat buffs.
  - Weather/terrain abilities and ability changes.
  - Evolution changes (levels, trade evolutions, items).
  - Mega types follow the base Pokémon.
- **P3 Moves:** ~100 TMs, badge-gated TM shops, tutors, relearner with egg moves, STAB guarantee (with a test), move buffs.
- **P4 Availability:** per-segment on-type tables for all routes (including the overworld spawner), DexNav, off-type catch boost.
- **P5 Bosses:**
  - Team sizes.
  - Tailored slots for gyms, the E4 and the Champion.
  - Counter rival.
  - Boss Megas.
  - Smart-but-fair sets.
  - Badge TMs.
  - Rematches.
- **P6 Story:** 18 mentors / optional leaders, legendary questline, legendary upgrades for weak types.
- **P7 Systems:** exchange center, Pokédex rewards, totem raids.
- **P8 Replay:** NG+ (type record, rewards, Pokédex), dual-type and random variants.

## Open questions
- **Terrain setters:** which Psychic, Fairy and Electric lines get them?
  - Official options are Indeedee (Psychic Surge), Galarian Weezing (Misty Surge) and Pincurchin (Electric Surge).
  - Or add them to a more common line, which has no precedent.
- **BST floor:** exactly 450, or higher for weak types?
- **TMs:** which ~100? (Start from the Gen 9 list, and make sure every type has coverage options.)
- **Legendaries:** what replaces Slow Start for Regigigas? Which buffs for Zarude and Genesect?
- **Raids:** where are the raid dens, and what are the reward tables?
- **Mentors:** which 18 specialists? What are the quest beats per type?
- **Optional leaders:** what are their rewards?
- **In-battle type changes:** Soak, Forecast, form changes (Rotom etc.): only the species' base type counts for the party rule?
- **Dual-type mode:** how do starters and the legendary work (which type's tables are used)?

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
- **Renegade Platinum (RP):**
  - [Pokémon changes](https://www.emulatorhacks.com/2021/03/pokemon-renegade-platinum-pokemon.html)
  - [Changelog](https://fredericdlugi.github.io/platinum-renegade-wiki/changelog)
- **Polished Crystal (PC):** [type, ability and stat changes](https://github-wiki-see.page/m/Rangi42/polishedcrystal/wiki/Pokemon-Type%2C-Evolution%2C-Ability%2C-and-Stat-Changes)
- **Unbound:**
  - [PokéCommunity thread](https://www.pokecommunity.com/threads/pokemon-unbound-completed.382178/)
  - [GameBrew](https://www.gamebrew.org/wiki/Pokemon_Unbound_GBA)
  - [Shiny Charm](https://unboundwiki.com/items/key-items/shiny-charm/)
- **Lazarus:** [2.0 update](https://retrohandhelds.gg/pokemon-lazarus-gets-its-biggest-update-since-launch/)
- **Emerald Imperium:** [game info](https://emeraldimperium.pages.dev/game-info.html)
- **Seaglass:** [cheat codes](https://www.pokemoncoders.com/pokemon-emerald-seaglass-cheats/)
- **Elite Redux:** [PokéCommunity thread](https://www.pokecommunity.com/threads/499227/)
- **Radical Red:** [GameBrew](https://www.gamebrew.org/wiki/Pokemon_Radical_Red_GBA)
- **Smogon monotype:**
  - [Not All Types Are Equal](https://www.smogon.com/articles/monotype-not-equal-types)
  - [Lesser Used Monotypes](https://smogon.com/articles/lesser-used-monotypes)
- **Monotype challenge rules:** [PokéCommunity](https://www.pokecommunity.com/threads/the-monotype-challenge-v8-tera-edition.489918/)
