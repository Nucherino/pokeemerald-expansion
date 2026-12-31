# Research, maps: changed towns, unused places, dungeons, the sea, training grounds and tiles

*Paper of the round `ideas-1`, research, seat `art.environment-artist`. Handed in on Dec 31, 2026, 13:25 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

*Round `ideas-1`, research for the team "maps", seat `art.environment-artist`, 2026-12-31. Findings only, no proposals.*

"Direct" means the page was read through a tool that summarises it; "search" means only a search extract was seen. Nothing was played, and no file of art was downloaded or looked at.

## In short

- Web search gave thin results here. Several of the team's questions have no player evidence.
- The cheapest change of a place needs no art: weather already in the engine.
- No hack was found that rebuilds Hoenn's unused places into its main story with a player response on record.
- No public damaged or flooded town tileset with clear rights to change and pass on was found.

## Towns that change

- **Pokémon Reborn** (complete, not Gen 3) restores its city through quests. Search extracts show one player moved by flying back to a restored city, and one who preferred the darker old look. Few voices.
- No Hoenn or monotype hack with a remembered damaged, flooded, ashed or festive town was found (3 searches). That is not proof none exists.
- On a [Smogon favourite-places page](https://www.smogon.com/forums/threads/your-favourite-place-route-city-etc-in-pokemon.3601564/page-3) (direct), players name Route 119 for rain, Route 113 for ash, Meteor Falls for looks and music, and Sky Pillar partly for narration during the climb.

For this game: weather, people and a few tile swaps are in reach; a second town layout costs more. The audit's point stands that a change nobody is sent back to may go unseen. Watch that rain, drought or sandstorm on a map also act in battle and may favour a type.

## Places the base leaves unused

- **Modern Emerald** ([resetes12](https://github.com/resetes12/pokeemerald), direct): Navel Rock becomes a proper dungeon with the Unown Chamber, a few new maps serve the Regis and legendary events, a Safari area holds the Hoenn starters, and Mirage Island can be forced. No player response found; version and upkeep not stated.
- Parallel Emerald says it reworked all maps, and Emerald EX adds routes and towns (search). Neither extract says how the sea or unused places are treated.
- Emerald Seaglass keeps the original map and story ([guide](https://romhackguides.com/hacks/emerald-seaglass/), direct), so it is no model for this.

So "praised or called filler" cannot be answered from what was read.

## Dungeons

Search extracts of forum talk about the official games:

- Faulted: Seafloor Cavern (dull, few species, tedious), Rock Tunnel, Ice Path, Mt. Coronet, Victory Roads (length, HMs).
- Liked: Meteor Falls, Shoal Cave, Sinnoh's and Kalos's Victory Roads (the latter for many trainers and varied areas).

The search did not tie each sentence to one link, so weigh this lightly. It agrees with the audit on Seafloor Cavern. No source gives a good length, fights per room, or a rule for shortcuts or healing.

Telling caves apart without new tiles: weather (shade, fog, ash), darkness, a landmark, music and a scripted voice during the climb. Only the last and weather and music have any player mention, and each from one or two people.

## The sea

A [ResetEra thread](https://www.resetera.com/threads/almost-10-years-later-do-you-think-the-too-much-water-ign-criticism-was-stupid-or-just-poorly-explained.798309/) (direct, December 2023) polled 773 people on the "too much water" line: 40.4% fair but badly worded, 36.7% fair and well explained, 21.5% nonsense. Posters fault constant wild battles, few species, look-alike water, losing one's bearings, dull swimmers, required HMs and Dive. Defenders call it minor. One Smogon poster likes underwater for its calm and new areas.

This is mostly about the remakes, not hacks. What it suggests for a redraw: landmarks and islets, fewer encounters, more varied trainers (our trainer flags are full), and marked dive spots. No player response to any hack's sea redraw was found.

## Side paths and second visits

One mapping tutorial advises optional areas with a rare item (search). Nothing usable was found on second visits, side-path length, or the share of forced trainers. This remains open.

## A training or tournament place before the League

No hack with such a town was found (3 searches). Already in the story paper: Reborn's daily trainer hall, Emerald Horizons' level grinder in Slateport, Sors' tournaments.

New, from official games:

- **Battle Chateau**, X and Y ([Serebii](https://www.serebii.net/xy/battlechateau.shtml), direct). Ranks rise with wins; foe levels go 15 to 60; 6 to 10 trainers a visit; Leaders and later the Elite Four appear; trainers change every few hours.
- **Champion Cup**, Sword and Shield. A bracket replaces Victory Road. One writer before release welcomed a tournament inside the story and asked what a loss does ([TheGamer](https://www.thegamer.com/pokemon-sword-shield-shonen-tournament-arc/), direct).

Adapted here, a tiered house in an existing hall, its tiers opened by Badges or story steps, would serve level-100 goal A and help B, for all 18 types by one rule, without candies. Its foes must work without trainer flags, and it should not double the Leader rematches. A tournament used once gives a reason for strong fights; a loss must not end it.

## Tools and tiles

- [Porymap](https://github.com/huderlem/porymap/releases) 6.3.1 is the newest release shown; 6.2.0 added a view of unused palette colours.
- [Porytiles](https://github.com/grunt-lucas/porytiles) (MIT) compiles tiles from images and says it works with pokeemerald-expansion.
- [Team Aqua's Asset Repo](https://raw.githubusercontent.com/Pawkkie/Team-Aquas-Asset-Repo/main/README.md) has 37 full tileset folders, among them Autumn Ruins, Volcano, Beach Cave, Caves Alt and Underwater Reef. It says assets are free to use and edit by default. It has no words on passing them on, so `may_pass_on` is no.
- Three catches: the exchange says the vast majority of its sets use triple-layer metatiles, and our engine has 8 tiles per metatile (`app/include/fieldmap.h`); credit lists run to dozens of names; one cave set says its tiles come from Pokémon Reborn, and the reef set includes official-game rips.
- EeveeExpo packs (Foxowl, Aki, Ekat) ask for credit or state nothing; none says in words that editing and passing on are allowed.
- DeviantArt refused a direct read. Magiscarf's set is said (search) to be CC BY-NC-SA 3.0; worth opening in a browser.

## For the owner's browser

1. Magiscarf, Tileset ver.3: the licence.
2. Ekat99, More Ruins Tiles: ruin tiles and terms.
3. Reborn Evolved, "Reborn City aftermath": do players remember a changed town.
4. PokéCommunity, "Hoenn: too much water?" and "Ew not this place again".
5. Bulbagarden, least favourite dungeon of each region.

## Three readings for the leads (not proposals)

| Question | Usual practice | Best fit here | Another way |
|---|---|---|---|
| Change a town | people and dialogue only | weather, people and a few tile swaps at one or two required returns | a second layout with quests to repair it |
| Sea | leave it | marked dive spots, fewer encounters, a few landmarks | redraw with islets or a sea base |
| Levels before the League | route trainers and rematches | a tiered house in an existing hall | a one-time cup |

## Limits

One seat, about 45 turns. Most player evidence concerns official games, not hacks. Summarising readers can lose or bend wording; quotes of terms should be re-read at the source before any use.

## The findings in one table

| # | feature | hack | how_it_works | problem_it_solves | praise | complaints | fit | sources |
|---|---|---|---|---|---|---|---|---|
| 1 | A city that is rebuilt through quests after the story broke it | Pokémon Reborn (RPG Maker fan game, not Gen 3; complete at Episode 19; story research already lists it) | The player funds restoration projects through quests late in the game (a walkthrough extract says donations open after the 14th badge), and city wards are visibly fixed up. | A reason to return to a known town and a visible mark of what the player did. | Search extracts only: a forum post asks whether others were moved on flying back to a fully restored city; a TV Tropes note says the city is fixed up considerably; one walkthrough calls a restoration's rewards useful later. | One forum voice preferred the dark original look to the brighter one (search extract). How many agree is not known. | Good in idea, costly in form. Gen 3 has no free way to hold two versions of a town: it needs tile swaps or a second layout plus a flag. Better here: one or two towns, changed at story steps already on the path, healed at a later step, with services kept reachable for all 18 types. Fly from Badge 3 makes a voluntary return cheap, but a change nobody is sent back to may go unseen. | ['https://reborn-rebalance-out.pages.dev/walkthroughs/19_city_quests', 'https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/PokemonReborn', 'https://www.rebornevo.com/forums/topic/28831-reborn-city-aftermath-spoilers/'] |
| 2 | Weather as a place's identity or changed state (ash, rain, darkness) | Base Emerald places as players name them; no hack | A map carries a weather type, and a script can set another one. Our engine lists ash, rain, thunderstorm, downpour, drought, fog, sandstorm, shade and underwater bubbles. | Tells look-alike places apart and marks a story state with no new tiles. | Smogon favourite-places page 3: one poster names Route 119 for its rain (first overworld rain they saw), another Route 113 for the ash-covered path, another Meteor Falls and Mt. Pyre's outside for looks and music, and Sky Pillar partly for the narration during the climb. Three to four posters, taste. | None found on weather as such. | High: one rule for all 18 types, no art, no owner art decision. Watch that weather does not change battles in a way that favours a type (rain, sandstorm and drought start battle weather in the base; to be checked per map). | ['https://www.smogon.com/forums/threads/your-favourite-place-route-city-etc-in-pokemon.3601564/page-3'] |
| 3 | An event island turned into a proper dungeon, plus a new Safari area and an easier Mirage Island | Modern Emerald by resetes12 (pokeemerald; repository public, version and upkeep not stated on the page) | Its page says Navel Rock is now a proper dungeon that includes the Unown Chamber, adds a few new maps for the Regis and legendary events, adds a Safari zone for the Hoenn starters, and lets Mirage Island be forced with a certain Pokémon. | Uses maps the base leaves closed or nearly unreachable. | None found: the source is the maker's own page. | None found. Not searched beyond one failed query. | Navel Rock's 22 maps are on disk here and mostly identical small rooms (audit), so it needs a cut, not only an opening. A type-neutral ordeal would fit all 18; a catch-a-species gate (as used for Mirage Island) does not fit one type a run unless chosen per type. Whether Modern Emerald keeps these in the main story or after it is not stated. | ['https://github.com/resetes12/pokeemerald'] |
| 4 | Hoenn redrawn or expanded as a whole | Pokémon Parallel Emerald and Pokémon Emerald EX (status of both not checked) | Search extracts: Parallel Emerald says all Hoenn maps are redesigned, expanded or reworked; an Emerald EX article says it adds routes, towns, events and special areas and expands existing ones, with 16 Gyms. | More room and variety in a known region. | None read. | None read. | Shows it is done, not that it works. Nothing says how either treats the sea. Full redraw is far beyond what this project's gaps need. | ['https://pokecommunity.com/threads/pok%C3%A9mon-parallel-emerald-v1-2.525245/', 'https://retrododo.com/pokemon-emerald-ex-brings-new-towns-gyms-more-in-new-rom-hack/'] |
| 5 | What players fault in Hoenn's sea | Official Emerald and ORAS, discussed by players; no hack | A ResetEra thread (December 2023) on the 'too much water' review line, with a poll of 773 votes: 40.4% a fair point badly worded, 36.7% fair and well explained, 21.5% makes no sense, 1.4% other. | Says what a sea redraw should answer. | Defenders in the thread call it a minor point. One Smogon poster likes the underwater maps for calm, music and new areas. | Constant wild battles, the same two or three species, endless look-alike water, disorientation, dull swimmers, required HMs, tedious Dive. | Matches the maps audit (thin trainers, nothing to pick up on 129 to 131, 6 to 7 types with no water pick late). Field moves already need only the Badge. Remedies in reach: fewer encounters, more type-varied trainers (trainer flags are full), landmarks and islets (new maps need the owner's yes), marked dive spots. | ['https://www.resetera.com/threads/almost-10-years-later-do-you-think-the-too-much-water-ign-criticism-was-stupid-or-just-poorly-explained.798309/', 'https://www.smogon.com/forums/threads/your-favourite-place-route-city-etc-in-pokemon.3601564/page-3'] |
| 6 | Which dungeons players call a slog and which they like | Official games; no hack evidence found | Forum extracts read through search. The search did not show which link held which sentence. | Guides the length and content of any new or reworked dungeon. | Named as liked: Meteor Falls, Shoal Cave, Sinnoh's Victory Road, Stark Mountain; Kalos's Victory Road for many trainers and varied areas. | Seafloor Cavern (dull design, few species, tedium), Rock Tunnel, Ice Path, Mt. Coronet; Victory Roads for length and HM demands. | Seafloor Cavern is also our longest maze with one item and six fights (audit), a candidate to shorten or reward. HM demands are already gone here. No source gives a good length, fights per room, or a rule for shortcuts and healing points. | ['https://www.smogon.com/forums/goto/post?id=6786323', 'https://www.pokecommunity.com/threads/victory-roads.341460'] |
| 7 | A reward off the main path | A mapping tutorial (PokéCommunity Daily); not a hack | Search extract: let the player leave the main path to an optional area holding a possibly rare item. | Gives side paths a point. | A designer's advice, not player response. | None read. | Usual practice; fits any type. Says nothing about length or second visits, for which no usable source was found. | ['https://daily.pokecommunity.com/2017/09/14/fangame-tutorials-mapping-routes/3'] |
| 8 | A training house with ranks before the League | Battle Chateau in official Pokémon X and Y (not a hack) | A building on Route 7. Rank rises with trainers beaten (5, 20, 40, 140). Base foe levels go 15, 20, 25, 35, 45, 60; 6 to 10 trainers a visit; Leaders from the fourth rank, Elite Four from the fifth; trainers change every few hours; bought writs add trainers or levels. When the building opens is not stated on the page. | Experience from real fights that grow with the player, with no walking for wild battles. | Not read: no player source. | Not read. | Strong for level-100 goal A and for raising a bench (B), for all 18 types by one rule, in an existing room (a Battle Tent or contest hall). Better here: tiers tied to Badges or story steps, not to 140 wins or a clock; foes per type. Needs no candies. Trainer flags are full, so foes must be flagless. Leaders already rematch here, so avoid doubling them. | ['https://www.serebii.net/xy/battlechateau.shtml'] |
| 9 | A tournament as the main story's finale | Champion Cup in official Sword and Shield (not a hack) | A bracket of known characters in a stadium takes the place of Victory Road and leads to the Champion. | Strong fights in one place with a reason and an audience. | One writer before release (TheGamer, 2019) welcomed a tournament inside the main story rather than optional. | The same writer asked how a knockout bracket works when the player can lose. No player account was read. | A pre-League open cup could reuse halls on disk and suits any type. A loss must not end the run or block levels. Sors (in the story paper) warns that repeated tournaments break the plot. | ['https://www.thegamer.com/pokemon-sword-shield-shonen-tournament-arc/'] |
| 10 | Map tools current for this base | Porymap (huderlem) and Porytiles (grunt-lucas); both maintained by the look of their pages | Porymap 6.3.1 is the newest release shown (12 April, no year on the page); 6.2.0 added views of unused palette colours and export of Porytiles layers. Porytiles (MIT) compiles tiles from images into Porymap files and says it works with pokeemerald-expansion. | Cheaper tile work and a check of free tiles and colours per tileset. | Not read. | Not read. | Both fit. Porytiles is an extra build step; generated files would have to come from a script, as the project's rules ask. | ['https://github.com/huderlem/porymap/releases', 'https://github.com/grunt-lucas/porytiles'] |
| 11 | A public tile exchange with ruin, volcano, cave and underwater sets | Team Aqua's Asset Repo, The Great Tileset Exchange (community, active) | 37 folders were listed, among them Autumn Ruins, Volcano, Beach Cave, Caves Alt, Underwater Reef. The repository's page says assets are free to use and edit unless an author says otherwise; each set asks for credit to all names in its list and the submitter. | Alternate looks for caves and seabed, and ruin pieces, without drawing from nothing. | Not read. | None read. | Most sets are built for triple-layer metatiles; our engine has 8 tiles per metatile, so they need a base change or rework. Credits run to dozens of names including fan-game teams, and one set says its tiles come from Pokémon Reborn. No words allow passing on, so treat all as reference until the owner and a rights check say otherwise. No damaged or flooded town set was seen in the list. | ['https://raw.githubusercontent.com/Pawkkie/Team-Aquas-Asset-Repo/main/README.md', 'https://github.com/Pawkkie/Team-Aquas-Asset-Repo/tree/main/Tilesets/The%20Great%20Tileset%20Exchange/Full%20Tilesets'] |

## Could not be read (as handed in)

- {"url": "https://www.deviantart.com/magiscarf/art/Tileset-ver-3-Free-690477146", "why": "Refused (403). If it really says CC BY-NC-SA 3.0, it is the clearest public tileset that may be changed and passed on."}
- {"url": "https://www.deviantart.com/ekat99/art/More-Ruins-Tiles-881757883", "why": "Refused (403). Ruin tiles for a damaged town; terms need reading."}
- {"url": "https://www.rebornevo.com/forums/topic/28831-reborn-city-aftermath-spoilers/", "why": "Refused (403). Best lead on whether players remember a town that changes."}
- {"url": "https://www.pokecommunity.com/showthread.php?t=465862", "why": "'Hoenn: too much water?'; the site refuses automated readers, seen through search only."}
- {"url": "https://www.pokecommunity.com/threads/ew-not-this-place-again.524880", "why": "Likely the closest player talk on second visits; the site refuses automated readers, not fetched."}
- {"url": "https://www.pokecommunity.com/threads/how-do-you-feel-about-dungeons.400156", "why": "Players on dungeon length and slog; the site refuses automated readers, not fetched."}
- {"url": "https://bulbagarden.net/threads/what-is-your-least-favourite-dungeon-of-each-region.120256/", "why": "Refused (403). Names the least liked Hoenn dungeon with reasons."}

## Not reached (as handed in)

- Share of route trainers that long hacks make unavoidable, and what players call too much (two searches, nothing usable)
- What makes a second visit worth it: new trainers after a story step, rematches, weather, time of day
- What length and reward make a side path worth it, in players' words
- Dungeon length, fights per room, items, shortcuts and healing points as numbers
- Player response to any Hoenn hack that redrew Routes 105 to 109 or 124 to 134, added a sea base, shortened the sea or marked dive spots
- A hack with a tournament or training town before the League that levels a whole roster (none found in three searches)
- A hack using event islands, Ruby's unused rooms, the Abandoned Ship or the Frontier's outdoor maps in its main story, with player response
- Navel Rock reception in Modern Emerald
- Town tasks from the audit: houses with nothing in them, Gym exteriors, how a monotype hack lets a town speak of the chosen type, signposting optional rooms
- Whether monotype hacks give every type a catch on water (not searched)
- The 'Other Tilesets' folder of Team Aqua's repo, credits of the underwater sets, and pictures of any tileset
- No picture sheet was made: no art of any piece was downloaded or looked at
