# Rom Hack Ideas

Write ideas here in any form. Claude reads this file at the start of every session.
Move items to "Decided" once we've agreed on them, and to "Done" once they're built.

## Core concept: Monotype run
- Early in the game, the player picks one type (e.g. Fire).
- Only Pokémon that have that type can be in the party. Dual types count if either type matches (Fire/Fighting is fine for a Fire run).
- The player can still catch anything. Pokémon that don't match go straight to the PC box.

## Open questions
- Does in-battle type change (Soak, Terastallize, Forecast, etc.) matter, or only the species' base types?
- What about trades, gift Pokémon, eggs, and in-game events that add to the party?
- Do pre-evolutions count (Azurill for a Water run)?
- What if the player's party is empty of matching Pokémon (e.g. the starter)? There has to be one valid Pokémon before the first forced battle.
- Can the chosen type ever be changed?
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
- `GiveCapturedMonToPlayer()` in `src/pokemon.c` (~line 2940) is the single place where caught Pokémon *and* scripted gifts choose party vs. PC. Add the type check there.
- Other ways a Pokémon reaches the party, which need their own checks: withdrawing from the PC (`pokemon_storage_system.c`), trades (`trade.c`), eggs hatching, and the daycare.

## Decided
- The type is picked from Birch's bag on Route 101, right before choosing a starter. It can't be changed.
- All 3 starters match the chosen type.
- The Sky Pillar legendary (Rayquaza in vanilla) is replaced by a legendary of the chosen type.
- 2 species of the chosen type are mixed into the grass on Routes 101–104, Petalburg Woods and Route 116 (25% of encounters), so they can be caught before Roxanne.

## Done
- Type pick, type starters, early wild mons, type legendary. All tables are in `src/monotype.c`; `test/monotype.c` checks that every entry has its type.
