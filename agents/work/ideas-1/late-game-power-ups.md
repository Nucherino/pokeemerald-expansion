# Power-ups from level 50 to 100: a study, Jan 2, 2027, 00:29 UTC

*By the seat player-experience.research-analyst, on the owner's word of Jan 2 ("we can look into other options as
well if we think it'll give the player more power ups later in the game"). The analyst reported by reply, having no
tool to write; the orchestrator wrote this paper from its report. Nothing was changed, built, played or simulated.
Each part says whether it was measured in the repository, read on the web, or is the analyst's judgement.*

**Result:** the team stops changing around Badge 6 of 14, not at level 50. The main pick is more Mega Stones plus
battle items, spread over Badges 7 to 13. Neither needs new art.

## 1. What the game gives past Badge 6 (measured)

**Today, with eight Badges**

- Badge 5: trial 2 gives the Mega Ring and one stone.
- Badge 6: the last aura stage, the mentor's fifth gift, 8 more TMs.
- Badge 7: trial 3 (guardian, Poké Flute), the last 2 TMs (100 in all), the last evolution items, Dive, an exchange,
  the type's legendary.
- Badge 8: six legendary spots, rematches, the ninth exchange, Waterfall, 3 Full Restores from the mentor. No new TMs.
- League: nothing new. The Totem Den (from Badge 3) and the relearner (egg moves after Badge 3) go on.

**In The Fourteen**

- The Mega comes at Badge 6 (trial 2). The aura would end at Badge 8.
- Sleepers at 7, 9, 10, 11 and 13; a guardian at 11; the legendary at 12. TM and exchange steps are not yet tabled.
- Evolutions in the exchange lists happen by level 45 (Hisuian Goodra: 50), and the ladder has the team at 46 on
  reaching Badge 6.
- **The longest stretch with nothing new: Badge 9 to the League**, about level 63 to 100. A Pokémon the player has
  gains no new mechanic there, only level-up moves and whatever TMs are spread there. After the sleeper at 13 there
  are no new Pokémon either.
- Moves still arrive: in 603 of 827 type-and-family lines a final form learns one after level 50, and in 234 after 60.

## 2. What the engine holds (measured)

- **Switched on:** Mega Evolutions with the newest ones (97 forms, none with the placeholder picture), Primal,
  Gigantamax and Tera forms, fusions, regional forms, and all later-generation evolutions.
- **Unused:** Z-Moves, Dynamax and Terastal are compiled, but no item or flag turns them on.
- **Mega Stones today:** the second guardian's, and Diancite for Rock. No other source was found in the map scripts.
- **Never given:** stones for legendaries a player can own (Mewtwo, Latias, Latios, Darkrai, Heatran, Zeraora).
- **Battle items:** no Life Orb, Choice item, Focus Sash, Assault Vest, Eviolite or Rocky Helmet was found to get in
  Hoenn before the League. Bosses use some of them.

Families are lines in the exchange lists (no legendaries; regional lines counted apart). "Late" is a last step at
level 50 or more, or by an item sold from Badge 5 today.

| Type | Families | With a Mega | Late evolution | Neither |
|---|---|---|---|---|
| Normal | 68 | 7 | 1 | 60 |
| Fighting | 45 | 12 | 1 | 32 |
| Flying | 55 | 8 | 1 | 46 |
| Poison | 39 | 7 | 1 | 31 |
| Ground | 41 | 6 | 3 | 33 |
| Rock | 40 | 5 | 1 | 34 |
| Bug | 43 | 6 | 1 | 37 |
| Ghost | 38 | 6 | 1 | 31 |
| Steel | 39 | 10 | 2 | 27 |
| Fire | 38 | 9 | 2 | 27 |
| Water | 75 | 11 | 1 | 63 |
| Grass | 53 | 7 | 0 | 46 |
| Electric | 43 | 4 | 2 | 37 |
| Psychic | 47 | 10 | 0 | 37 |
| Ice | 39 | 5 | 1 | 33 |
| Dragon | 37 | 13 | 2 | 22 |
| Dark | 46 | 9 | 1 | 36 |
| Fairy | 41 | 5 | 1 | 35 |

## 3. What other hacks do (read on the web)

"Page" means read on the page itself; "search" means seen in a search result only.

- **Radical Red:** 63 Mega Stones from trainers, places and Gym rematches, some in late areas
  ([page](https://www.fandomspot.com/pokemon-radical-red-all-mega-stones/)).
- **Unbound:** stones through the story, 6 marked post-game ([page](https://unboundwiki.com/mega-stones/)); many
  Z-Crystals are post-game ([page](https://unboundwiki.com/z-crystals/)).
- **Inclement Emerald:** Life Orb and Choice items as gifts of side fights, other items unlocked in the Mart by Badge
  ([page, about four fifths read](https://mail.romhackdex.net/inclement-emerald/items/)).
- **Emerald Rogue:** charms and curses, and shop unlocks through quests
  ([page](https://www.pokeporto.com/pokemon-emerald-rogue-changelog/)).
- **Elite Redux:** extra fixed abilities; in one mode, Gym wins unlock more
  ([page](https://lutris.net/games/pokemon-elite-redux/)).
- **Emerald Imperium:** new Mega Evolutions ([page](https://emeraldimperium.pages.dev/game-info.html)).
- **Rising Crystal:** new evolutions of its own for end-game strength
  ([search](https://www.pokecommunity.com/threads/448400/)).
- **New evolutions:** one Emerald hack's maker made two of them opt-in because many players are wary of invented
  Pokémon ([search](https://www.pokecommunity.com/showthread.php?p=9914650)).
- **Three types:** Too Many Types does it, with 62 types
  ([search](https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/PokemonTooManyTypes)).
- No hack with a true fourth stage was found. That does not show that none exists.

## 4. Options (the analyst's judgement)

Each needs the owner's yes. None needs new sprites but G, and H where it is tied to G. "Simulate" means for all 18
types.

| | What the player gets | What it touches | New art | Size |
|-|-|-|-|-|
| A | **More Mega Stones:** three for lines of the player's type, at Badges 8, 10 and 12. Still one Mega a battle, so it adds a choice | no rule; a table for 18 types and gifts. Every type has at least 3 Mega families beside the guardian's. Simulate each stone from Badge 8 to the League | no | normal |
| B | **Battle items** at Badges 7 to 13 (Focus Sash, Choice items, Life Orb and so on) | no rule; gifts or Mart steps, and the simulator's choice of item. Simulate with and without, from Badge 7 | no | small to build, normal to measure |
| C | **Later evolutions:** all are on already, so nothing is left to switch on. Moving some from 45 to 55 to 65 gives late events, mostly to Dragons, and weakens the middle game | data only; simulate from Badge 6. The analyst advises against | no | small code, hard balance |
| D | **The type's Z-Crystal** and the Z-Ring at Badge 10 | breaks "Mega Evolution is the only battle gimmick". All 18 types have a crystal, so one rule fits. It takes the held-item slot. Gifts, the bosses' use, the simulator. Simulate all late bosses | no | normal code, large measurement |
| E | **A perk from the aura or the seal marks** at Badges 11 and 14, the same for every type, no dice | in effect a second gimmick; battle engine and simulator. Simulate all late bosses | no | hard |
| F | **Later TMs and a move tutor:** TMs spread to Badge 13, the tutor relearner (in the engine, off) from Badge 9 | no rule; much of it moves power later instead of adding it. Simulate from Badge 3 if TMs move | no | normal |
| G | **A fourth stage.** At three a type about 54 new Pokémon, with data and learnsets; fewer where types share | no written rule; an art yes. Simulate every late fight | **yes** | several rounds of its own |
| H | **A third type.** The chart stays official, but no official Pokémon has three types. A battler has three slots in memory; species data has two, and screens need work | simulate the changed lines against all bosses | with G | a round of its own |

A small addition to B: seal marks could give an Ability Patch, mints or bottle caps.

## 5. The three picks

- **The usual practice among hacks and the best fit for this game are the same, so A with B is heavily
  recommended.** For example a stone at Badges 8, 10 and 12, and an item at 7, 9, 11 and 13.
- **Another:** D, if the owner drops the one-gimmick rule. It is the most visible new power.
- **Another:** G, kept as a later project for when the art tools can draw it.

## Not checked

- No fight was simulated or played, so how far A or B move win rates is unknown. Boss teams would likely need tuning.
- Whether each Mega family can be caught by the Badge where its stone would come.
- How the newest Mega Evolutions look in the game, and what the tutor would teach.
- Nothing useful was found on the late game of Gaia, Clover or Altered Emerald and Platinum, or on whether players
  enjoy new evolutions or three types. Sites that refuse an automated reader were read through search results only.
