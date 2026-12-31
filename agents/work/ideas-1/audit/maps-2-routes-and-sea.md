# Audit, maps, part 2 of 3: the routes, the sea and the underwater maps

*Paper of the round `ideas-1`, audit, seat `art.environment-artist`. Handed in on Dec 31, 2026, 13:15 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

Round `ideas-1`, seat `art.environment-artist`. Audit only: nothing here is a proposal.

## How this was measured

- **SAW:** the route and underwater pictures (scaled down, without weather or motion).
- **READ:** `app/data/maps/*/map.json`, `app/src/data/wild_encounters.json`, `app/src/monotype/data/{places,wild_lists,starters}.h`.
- **COMPUTED:** a scratch path model over each layout's collision, ledges, currents, elevation and trainer sight. It assumes every field move and Surf, crosses each route once by the shortest way, and ignores scripted stops, NPC blockers and timing past turning trainers. It is not a play test.

"Blocks" is the fewest trainers any path must meet: first number counts only trainers who never turn or move, second counts every direction they can face. "Off screen" is the share of reachable ground that never appears on a 15 x 10 screen along the shortest crossing.

## The short answer

- **Worth walking:** 104, 110, 111, 112-114, 118-121, 123. Each has a look, a place to step off and something to pick up. 101-103 are small openers.
- **Mostly distance:** 107, 122, 127-131, 132-134, and after them 105, 108, 124, 125. 126 has a view (the crater) but little to do.
- **Room for a longer campaign:** the sea and the water the story never asks for.
- **The limit:** trainer ids and flags, more than ground.

## Inventory

Columns: size in tiles; role; shortest crossing in steps; trainers that block / placed; item balls + hidden; types with nothing of their own on the water (of 18; "-" no water list).

| Route | Size | Role and ways off | Steps | Blocks / placed | Items | Water gap | Its moment |
|---|---|---|---|---|---|---|---|
| 101 | 20x20 | opening | 34 | 0 / 0 | 0+0 | - | the start |
| 102 | 50x20 | main | 64 | 1 / 4 | 1+0 | 15 | pond |
| 103 | 80x22 | rival; east side later; Altering Cave | 80 | 0-3 / 9 | 2+0 | 13 | rival |
| 104 | 40x80 | main, in two halves; Woods, Briney, flower shop | 50 + 38 | 0 / 8 | 4+5 | 14 | pier, pond bridge |
| 105 | 40x80 | by boat first; Island Cave, dive | 79 | 0 / 7 | 1+2 | 9 | cave islet |
| 106 | 80x20 | to Granite Cave | 18 | 0 / 4 | 1+3 | 15 | cave beach |
| 107 | 60x20 | by boat first | 59 | 0-4 / 7 | 0+0 | 9 | none |
| 108 | 60x20 | by boat first; Abandoned Ship | 59 | 0 / 6 | 1+1 | 9 | the wreck |
| 109 | 40x63 | Slateport beach; Seashore House | 57 | 0 / 14 | 2+6 | 13 | parasols |
| 110 | 40x100 | main; Cycling Road, Trick House, New Mauville | 164 | 4-5 / 14 | 3+4 | 13 | the Cycling Road |
| 111 | 40x140 | main, visited in pieces; desert, Mirage Tower, ruins, two houses, Trainer Hill | 91 (to 112) | 0-2 / 17 | 4+3 | 12 | sandstorm |
| 112 | 40x60 | main; Fiery Path, cable car, Jagged Pass | 18 (to Fiery Path) | 0-2 / 6 | 1+0 | - | cable car |
| 113 | 100x20 | main; glass workshop, legend spot | 106 | 0-3 / 11 | 3+3 | - | falling ash |
| 114 | 40x80 | to Meteor Falls; two houses | 147 | 1-4 / 13 | 3+2 | 14 | falls and bridge |
| 115 | 40x80 | side (grass needs Surf); Meteor Falls | 89 | 0 / 10 | 6+1 | 15 | shore |
| 116 | 100x20 | to Rusturf Tunnel | 57 | 1-5 / 10 | 5+2 | - | tunnel mouth |
| 117 | 60x20 | side to Verdanturf; Day Care | 59 | 0-2 / 10 | 2+1 | 13 | Day Care |
| 118 | 80x20 | main; Totem Den | 70 (to 119) | 2-3 / 7 | 1+2 | 13 | river mouth |
| 119 | 40x140 | main; Weather Institute, a house | 206 | 0 / 17 | 9+4 | 9 | rain, bridges |
| 120 | 40x100 | main; Ancient Tomb, Scorched Slab | 192 | 0-2 / 13 | 5+4 | 7 | rain, Kecleon bridge |
| 121 | 80x20 | main; Safari Zone | 94 | 1-5 / 11 | 3+4 | 7 | Safari gate |
| 122 | 40x40 | water to Mt. Pyre | 54 | 0 / 0 | 0+0 | 7 | Mt. Pyre from the water |
| 123 | 140x20 | side, one way from 122 to 118; Berry Master | 137 | 1-3 / 16 | 5+5 | 7 | berry field |
| 124 | 80x80 | to Mossdeep; treasure hunter's house, dive | 99 | 1-2 / 9 | 3+0 | 7 | the house |
| 125 | 80x40 | side; Shoal Cave, dive | 34 (to cave) | 0 / 9 | 1+0 | 7 | Shoal Cave |
| 126 | 80x80 | dive to Sootopolis | 62 | 0 / 8 | 1+0 | 7 | the crater |
| 127 | 80x80 | to 128; dive | 79 | 0 / 8 | 3+0 | 7 | none |
| 128 | 120x40 | dive to Seafloor; to Ever Grande | 103 | 0-2 / 7 | 0+3 | 6 | dark water |
| 129 | 80x40 | sea; dive | 33 | 0 / 5 | 0+0 | 6 | none |
| 130 | 80x40 | sea; Mirage Island | 79 | 0 / 3 | 0+0 | 6 | the rare island |
| 131 | 60x40 | to Pacifidlog; Sky Pillar | 59 | 0-3 / 8 | 0+0 | 6 | the Pillar's door |
| 132 | 80x40 | side, one way | 89 | 0 / 8 | 2+0 | 6 | currents |
| 133 | 80x40 | side, one way | 79 | 0 / 7 | 3+0 | 6 | currents |
| 134 | 80x40 | side, one way; Sealed Chamber dive | 84 | 0 / 9 | 2+0 | 6 | currents |

Water gap for 109-118 counts picks and the base list together. Roles "main" and "by boat" follow Emerald's story and audit `story-2-shape.md`; they were not traced script by script.

| Underwater map | Size | What is in it |
|---|---|---|
| Route124 | 80x80 | seaweed, wild, 7 hidden items |
| Route126 | 80x80 | ring round the crater, 8 hidden items, way to Sootopolis |
| Route127 | 80x80 | deep trenches, 4 hidden items |
| Route128 | 120x40 | trench, 2 hidden items, way to Seafloor |
| Route105, 125, 129 | 40x80, 80x40, 80x40 | one short passage each, to the storm cave |
| SootopolisCity, SeafloorCavern, MarineCave, Route134 | about 20x10 | one screen with a door |
| SealedChamber | 22x48 | one shaft, the braille |

Every underwater map is the same lavender rock (SAW). None has a trainer.

## What is weak

1. **Trainers are scenery more than gates** (computed). Across the main crossings about 12 trainers certainly block and about 50 at most, of 295 placed. On 119 none of 17 must be met. A campaign that counts on route trainers for levels counts on players choosing to fight them.
2. **The sea is thin** (computed, SAW). 100 to 824 reachable tiles for each placed trainer, against 62 to 180 on land. 40 to 80 percent stays off screen. 129, 130 and 131 have nothing to pick up.
3. **The water has little for most types** (computed). Early water gives 12 to 15 types nothing of their own; the late sea still gives 6 or 7 nothing. Normal, Fighting, Bug, Steel, Fire and Electric never find one on 128-134. Off-type catches still pay the exchange aides, so the water is not wholly useless. On grass every type has something on every route (median 3 to 6 species).
4. **Neighbours that look alike** (SAW; how much it matters is taste): 129-131; 132-134; 105, 107, 108. 101-103 share tileset and music, which suits an opening.
5. **One plain land area** (SAW, taste): the eastern half of 116 is a blank rock face.
6. **Findability** (read): round 4's players asked for help with the dive spot on 128 (11 lines), the storm errand (about 21) and Island Cave (8). Keyword counts.

## Walking back

With Fly from Badge 3 and no HM Pokémon, little must be re-walked on foot. Before Fly: 101 back to Littleroot (short), and Rustboro through the Woods to Briney. After it, repeats come from story order: Route 112 and Mt. Chimney, Jagged Pass, 120 back to Fortree. Whether each of these adds anything belongs to the story; several have no new trainers or items by the files, but I did not trace which events fire on a second visit.

## Badge 7 to the League

The way is Mossdeep, 127/128, the dive to the Seafloor, Sootopolis, Sky Pillar on 131, Juan, then 128 to Ever Grande and Victory Road. It is short in tiles (33 to 103 a route) and long in sameness: one water, one music theme or two, trainers that can be sailed round. A round 4 player scored the stretch 6/10 and named the surf-only trainer routes (one review; not a measure). The after-Juan errand (three of six spots, four rematches) can add the currents of 134 for the Sealed Chamber, if the player picks a Regi spot.

## Where a longer campaign could find room on what is there

| Ground | Why it has room | What a proposal would have to answer |
|---|---|---|
| 105-108, Abandoned Ship | skipped by boat; 27 trainers, open from Badge 5 | what brings the player here; wild picks for 9 types |
| 115, 117 and Verdanturf, 103 east | off the main line | Surf gating; level of old trainers |
| 111 desert, Mirage Tower | optional, large | entry item and order |
| 125 and Shoal Cave | one errand today | tide clock; 7 types without water picks |
| 127, 128 and underwater | islands with little on them, bare trenches | a reason to dive; marking dive spots |
| 132-134, Pacifidlog | one way, seen by under half of round 4's games (36-56 of 126, a floor) | one-way flow; getting back |
| Underwater 105, 125, 129 | exist only for a storm | whether a second use conflicts with the legend |

Full already: 102, 104, 110, 113, 116, 117, 121, 123.

Constraints any proposal meets: trainer flags are full (864), with about 4 ids no file names; new trainers need engineering first. New or changed maps, wild lists and art need the owner's yes. A wild change for water touches the exchange, Gym TM and advice scripts.

## Not known

Seconds spent on water and whether people mind; what scripts and NPCs force; how weather and dive patches look on screen; how often the Mirage Island appears; whether the hack changed route layouts or items against the base.

## Questions for the researcher

1. How do well-regarded Hoenn-based hacks treat Routes 105-109 and 124-134: redraw, add land, add a sea base, shorten, leave? What do players say?
2. Do monotype and challenge hacks give every type something on water, or move water-route catching elsewhere?
3. What share of route trainers do long hacks make unavoidable, and what do players call too much?
4. How do hacks make a second visit to a route worth it (new trainers after a story step, rematch tiers, storms, time of day)?
5. What length and reward make a side path "worth it" in players' words?
6. How have hacks built on this base passed the trainer limit?
7. Do hacks mark dive spots or cave entrances, and how?
8. Which hacks placed a whole chapter on open sea or underwater, and was it praised or called padding?

## The findings in one table

| # | what | where | evidence | cases | weight |
|---|---|---|---|---|---|
| 1 | Route trainers can nearly all be walked round. In the main crossing of each route, about 12 trainers certainly block the way (fixed-facing only) and about 50 at most (counting turning and walking trainers), of 295 placed. Sea trainers are almost all avoidable. | Routes 101-134: map.json object events against layout collision | READ and computed: my path model over map.bin (collision, ledges, currents, elevation, sight range), checked by eye on a drawing of Routes 110, 111, 116, 119, 120, 123. Scripted stops, NPC blockers and timing past turning trainers are not modelled. | 34 routes, one story crossing each (more for 104, 106, 110, 111, 118, 121, 128, 131); not played | high |
| 2 | The sea is thin: 3 to 8 times more ground per trainer than land routes, 40 to 80 percent of reachable water never on screen on the shortest crossing, and Routes 101, 122, 129, 130, 131 have no item at all (101 and 122 have no trainer either). | Routes 105-109, 122, 124-134 | Computed: reachable tiles per placed trainer is 100-824 at sea (107: 100, 130: 824, 124-128: 257-561) against 62-180 on land. SAW the open water in the route sheets. | 18 water routes | high |
| 3 | On water most types find little or nothing of their own type. Early water (102-104, 106, 109-118): 12 to 15 of 18 types have none. 105, 107, 108, 119: 9. 120-127: 7. 128-134: 6 (Normal, Fighting, Bug, Steel, Fire, Electric). On grass every type has at least one on every route. | app/src/monotype/data/places.h, wild_lists.h, app/src/data/wild_encounters.json | READ and computed: GetPlacePicks replicated in a scratch script plus the base lists' species by type (parser taken from showcase_data.py); day lists only. Off-type catches still pay the exchange aides. | all routes with wild lists x 18 types | high |
| 4 | Look-alikes: 129, 130, 131 are open water between rows of the same rocks; 132, 133, 134 are three current mazes with one look and one way; 105, 107, 108 are close to them. 126 (white crater), 110 (cycling road), 111 (desert), 112, 113, 119, 120 have looks of their own. | layouts Route105-134 | SAW in the route sheets (scaled down; no weather or animation shown). How alike they feel in play is taste. | about 9 look-alike routes of 34 | normal |
| 5 | Water the main line never asks for, or crosses by boat first: 105, 107, 108 (Briney's boat, open from Badge 5), 115, 117, 123 (one way, 122 to 118), 125, 132-134 (one way to Slateport), the east half of 103. This is where a longer campaign has room without a new map. | Routes 103, 105-108, 115, 117, 123, 125, 132-134 | READ: connections and audit story-2's stretches; boat crossings and optional status are from Emerald's story flow, not traced in the hack's scripts. One-way 123 and 133/134 confirmed by the path model. | 11 routes | high |
| 6 | Full routes, little room for more trainers or a side path: 102, 104, 110, 113, 116, 117, 121, 123 (62-137 tiles per trainer, small or already criss-crossed). Room on land is mainly 111's desert, 119, 120 and 115. | route maps | Computed density; SAW the sheets. Whether a given spot takes a trainer was not checked tile by tile. | 34 routes | normal |
| 7 | New route trainers are limited by data, not space: the trainer flag range is full (864), and my search finds only 4 trainer ids no file names (CINDY_2, AMY_AND_LIV_3, GINA_AND_MIA_2, LUCAS_2) and 2 placeholders. | app/include/constants/opponents.h | READ; agrees with audit story-2 finding 10. Ids used only by arithmetic would look unused or used wrongly; engineering to confirm. | 863 ids searched | high |
| 8 | The dive spot for the Seafloor Cavern is hard to find for the AI players, and the storm and Island Cave errands draw many hint requests. | Route128, Route105, Marine Cave routes | READ r4-maps.txt: 11 hint lines on the Route 128 or Seafloor dive, 8 lines naming Island Cave, about 21 hint lines on the scientist's storm (keyword counts, floors). Agents see no motion; a person may see the dark patch better. | 126 games, round 4 | normal |
| 9 | Underwater maps are corridors with no trainer, no people and no sign of a moment except two: 124 and 126 carry seaweed, wild lists and 15 hidden items; 127 and 128 have 6 hidden items and bare trenches; 105, 125, 129 are one-passage rooms used only for the storm cave; 134 to the Sealed Chamber is the braille puzzle. | 12 Underwater_* maps | SAW the underwater sheets; READ map.json | 12 maps | normal |
| 10 | About half of Route 116 is one unbroken rock face, the plainest large area on any land route. | Route116, east half | SAW in the route sheet and in my path drawing. That it is a weakness is taste. | 1 map | low |
| 11 | A script of mine wrote one picture into the repository (app/paths.png, because it had changed into app/ before saving); I moved it to my scratch folder. | app/paths.png | ls showed 13:11:43 UTC; git status afterwards no longer lists it. The other changes git status shows are not mine. | 1 file | low |

## Not known (as handed in)

- How long a sea crossing takes in seconds with its wild battles, and whether a person finds it dull. Needs a timed trace or a study with people or players (owner's yes; cost: a player round in tokens, or a person's time).
- Which scripted stops, NPC blockers and story flags force extra trainers or detours. A story-check trace per type would tell (engineering run, no tokens beyond the run; not started).
- Whether the hack changed any route's layout or item balls against the base. A git diff against the base tag would tell (script).
- How weather (rain on 119, 120, 123, ash on 113, sandstorm on 111, storms) and dive patches look on screen: the sheets show none. Pictures from the built game for an inspector.
- How often Route 130's Mirage Island appears in this build, and whether anyone has ever seen it.
- Whether the four unnamed trainer ids are truly free and what it costs to add flag space (engineering).
- How players with their own feet use these routes: round 4's agents fly, and its game counts are floors.

## Not reached (as handed in)

- Places inside routes (Trick House, Winstrate house, Seashore House, Weather Institute, Abandoned Ship, caves): other parts' maps; named here only as ways off.
- A comparison of route maps with the base game's (diff).
- Album pictures from player runs.
- A walk-back count along the whole story in steps, including Fly landing points; only per-route crossings were measured.
- Night and evening wild lists, and the levels of wild Pokemon per route (the hack raises them to the team).
