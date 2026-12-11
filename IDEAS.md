# Rom Hack Ideas

Write ideas here in any form. Claude reads this file at the start of every session.
Move items to "Decided" once we've agreed on them, and to "Done" once they're built.

## Core concept: Monotype run
- Early in the game, the player picks one type (e.g. Fire).
- Only Pokémon that have that type can be in the party. Dual types count if either type matches (Fire/Fighting is fine for a Fire run).
- The player can still catch anything. Pokémon that don't match go straight to the PC box.

## Open questions
- Does in-battle type change (Soak, Terastallize, Forecast, etc.) matter, or only the species' base types?
- A party Pokémon that evolves out of the type (e.g. Eevee → Vaporeon on a Normal run) is currently allowed to stay. Keep, block the evolution, or send it to the PC?
- Do pre-evolutions count (Azurill for a Water run)?
- What if the player's party is empty of matching Pokémon (e.g. the starter)? There has to be one valid Pokémon before the first forced battle.
- Balance: which types have too few early-game options? (Ice, Dragon, Ghost, Fairy...)

## Balance ideas
- Make sure every type has an option before the first gym. This is the biggest complaint about monotype runs in vanilla games (Ice, Dragon, Poison and Ghost come late or have only 1–2 options).
  - Fakemon FireRed: one of each type (or something that evolves into it) before Brock.
  - Elite Redux v2.1: added 15 new starter options, one per type, for monotype runs.
- Idea: the type the player picks decides the starter (e.g. pick Ghost, get a Ghost starter). This settles the "starter doesn't match" question.
- Idea: change wild encounter tables on the early routes so each type shows up somewhere.
- Common community rules worth copying: dual types count; a Pokémon that *evolves into* the type counts (e.g. Azurill → Marill for Water); the type is based on the species, not on mid-battle changes (Tera, Soak).
- Difficulty hacks to look at for level curves and trainer design:
  - Inclement Emerald (decomp, 3 difficulty modes)
  - Emerald Legacy Buff (adjusted level curve, on GitHub)
  - Verklempt Emerald (built on expansion, rebalances every Pokémon)
  - Emerald Engage (more variety in wild encounters, coverage moves learned by level-up)
- Too Many Types (made for Alpharad) was built for monotype runs but only changes types. Its lesson: a monotype hook alone isn't enough content.

## Implementation notes
- The party lock check is `IsBoxMonAllowedInParty()` in `src/monotype.c`. It's called from `GiveCapturedMonToPlayer` and `GiveScriptedMonToPlayer` (`src/pokemon.c`), the catch swap prompt, daycare eggs, in-game trades and the PC storage screen.
- Not covered: link trades with another cartridge.

## Decided
- The type is picked from Birch's bag on Route 101, right before choosing a starter. It can't be changed.
- All 3 starters match the chosen type.
- The Sky Pillar legendary (Rayquaza in vanilla) is replaced by a legendary of the chosen type.
- 2 species of the chosen type are mixed into the grass on Routes 101–104, Petalburg Woods and Route 116 (25% of encounters), so they can be caught before Roxanne.

## Done
- Party lock. Off-type Pokémon go to the PC from catches, gifts, daycare eggs and in-game trades, and the PC won't let you move them into the party ("It doesn't match your type!"). Eggs count by their species. If the PC is full, the Pokémon goes to the party rather than being lost.
- Type pick, type starters, early wild mons, type legendary. All tables are in `src/monotype.c`; `test/monotype.c` checks that every entry has its type.
