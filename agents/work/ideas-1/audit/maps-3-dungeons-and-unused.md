# Audit, maps, part 3 of 3: dungeons, trials and the places kept but not used

*Paper of the round `ideas-1`, audit, seat `art.environment-artist`. Handed in on Dec 31, 2026, 13:15 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

*Paper of the round `ideas-1`, audit, seat `art.environment-artist`, Dec 31, 2026. Audit only: nothing here is a proposal.*

**How to read.** "Saw" means seen in a picture drawn from the game's files (no water animation, no weather or darkness, no people's sprites). "Read" means read in a file or counted by a script. "Games" is the number of round 4's 126 games in which a tool call ended on the place (a floor). Trainers are sight trainers on the maps; levels are base parties before the shifts by type. Nothing was built or played.

**Scope.** The 109 maps of the dungeon group, 7 Safari Zone maps and 28 event island maps (144; the task says 146, the other two were not identified), plus facilities and leftovers.

## 1. Dungeons in play

| Place (maps) | How it plays | Fights, finds | Trials | Games |
|---|---|---|---|---|
| Petalburg Woods (1) | open wood with side loops, 2 Cut trees | 2 trainers Lv3-9; 4 balls, 4 hidden | Poison 1, Bug 1, Grass 1 | 126 |
| Rusturf Tunnel (1) | short, Rock Smash | 1; 2 balls | Ground 1, Steel 1, Dark 1 | 126 |
| Granite Cave (4) | 2 dark floors, ladders, 7 rocks | no trainers; 4 balls, 2 hidden | Fighting 1, Rock 1, Ghost 1 | 126 |
| Fiery Path (1) | one ring, Strength boulders | none; TM Toxic, Fire Stone | Fire 1 | 83 |
| Mt. Chimney, Jagged Pass (2) | climb, story fights, ledges | 8 and 5, Lv19-28 | Flying 1 | 126 |
| Meteor Falls (5) | water, waterfalls, back rooms later; Steven after the credits | 3; 5 balls (2 TMs) | Water, Psychic, Ice, Dragon 1 | 125 |
| Mirage Tower (4) | crumbling floors; appears at random on Route 111 | no trainers, no items; a fossil | none | 0 |
| New Mauville (2) | switch and door puzzle | no trainers; 8 balls, some are Voltorb | Steel 2, Electric 2 | 37 |
| Abandoned Ship (13) | Surf and Dive, key hunt through small cabins | 8 trainers Lv25-26; 10 balls, 4 keys | Poison, Water, Dark 2 (deck) | 21 |
| Scorched Slab (1) | one room | TM Sunny Day | Fire 2 | 8 |
| Mt. Pyre (8) | climb inside, then outside; floor holes | 16, Lv26-32; 7 balls, 4 hidden | Ghost, Psychic, Ice, Dragon 2 (summit) | 126 (6F and below barely) |
| Magma Hideout (8) | long linear chain, boulders | 17, Lv28-40; 7 balls | Fighting, Ground, Fire 3 (1F) | 126 |
| Aqua Hideout (3 in play) | warp panel puzzle | 8, Lv31-39; Master Ball, Electrode balls | none | 126 |
| Shoal Cave (7) | high and low tide by the clock; ice room | no trainers; 5 balls | Rock, Ghost, Ice, Fairy 3 (entrance) | 28 |
| Seafloor Cavern (10 with underwater) | longest maze: loops, currents, 27 boulder and 9 rock objects | 6; 1 ball (TM Earthquake) | Poison, Water, Dark 3 (entrance) | 126 |
| Cave of Origin (3 in play) | straight walk, dark; a legend spot | 2; no items | none | 126 |
| Sky Pillar (8) | climb with cracked floors (Mach Bike) | no trainers, no items; story summit | none | 126 |
| Desert Ruins, Island Cave, Ancient Tomb (3) | Sealed Chamber opens them; one room each | 2 each, Lv50-52; legend spots | none | 13 / 6 / 0 |
| Sealed Chamber (3 with underwater) | braille wall | none | none | 22 |
| Marine, Terra Cave (4 and 1 underwater) | two rooms each; legend spots | 3 each, Lv53-55 | none | 118-119 |
| Victory Road (3) | the largest: bridges, dark floors, boulders, water | 16, Lv54-60; 5 balls, 3 hidden | none | 126 |
| Desert Underpass (1) | one long map, opens at Badge 8 | nothing but a fossil; wild 35-45 | none | 1 |
| Artisan Cave (2) | maze between two Frontier doors, after the credits | 2 balls, 4 hidden vitamins; wild 40-50 | none | 0 |
| Altering Cave (1) | one room, after the credits | wild only | none | 0 |
| Totem Den (1) | a clearing of 360 squares | daily totem (15-46, 66 after), Hyper Training | the Den | 0 (the map may be newer than round 4) |

**Trials** (read, `trials.c`): 54 entries on 20 maps. A guardian is one object on an existing map: no room, way or puzzle belongs to a trial. Routes and towns hold the rest; Mossdeep City alone serves five types' third trial.

## 2. The weakest to play

Judged from files and pictures; no player study stands behind it, and "weak" is partly taste.

1. **Desert Underpass.** A long strip of one texture (saw), with no fight, item or obstacle (read).
2. **Mirage Tower.** Four floors of one square ring (saw), no fight, no item, shown at random (read).
3. **Cave of Origin.** Concentric rings repeated (saw); the way is a straight walk (read).
4. **The three ruins.** The same two-part plan three times (saw), one room each.
5. **Sky Pillar.** The story's climax climbs five floors of one plan with a central pit (saw), with nothing to find.
6. **Shoal Cave.** Seven maps without a fight; the lower room is nearly empty (saw).
7. **Seafloor Cavern.** Much length for one item and six fights.

Also thin: Granite Cave, Fiery Path and Artisan Cave (no trainers). The Abandoned Ship's trainers (25-26) sit far under a party that has Surf. The fullest are Victory Road, the Magma Hideout and Mt. Pyre.

**Navigation from round 4** (read, a floor): the seafloor has the most lines with "lost" words (8 of 24); several ask where the dive spot on Route 128 is. Stops by looping are single games (Magma Hideout 4F, Victory Road B1F) and may be the tool's.

## 3. Looks

- **Brown cave** (the Cave tileset, 43 of 109 dungeon-group maps): Granite, Seafloor, Victory Road, Shoal, Artisan, Underpass, Marine, Terra, Altering, ruins, Sealed Chamber, Scorched Slab.
- **Red rock** (Lavaridge, 11 maps): Chimney, Jagged Pass, Fiery Path, Magma Hideout. The hideout reads as more mountain, with little that says "base" outside its two machine rooms (saw; taste).
- **Indoor facility** (17 maps): Mt. Pyre, Aqua Hideout, parts of New Mauville and the Ship.
- **Own looks:** Meteor Falls (purple-grey), Mirage Tower (yellow sand), Sky Pillar (slate), Ship cabins (orange), ice room.
- **Near copies** (saw): the ruins; Marine and Terra ends; Sky Pillar floors; Mirage floors; Origin rooms; Ship cabins.

No broken tiles were noticed at sheet size; this was not a check for faults. Trainer Hill's floors and the Pyramid floor draw blank, being filled by the game while running.

## 4. Kept but not used

| Material | What is there | Reachable today | What it would need | What its look suits (taste) |
|---|---|---|---|---|
| Aqua Hideout unused 1-3 | complete rooms: machines, water; no warps, events or wild | no | warps, events, people | a villain base or lab |
| Cave of Origin unused 1-3 | ring rooms, chained, exits to 1F and B1F; wild lists | no (no way in) | one way in, events | deeper levels under Sootopolis |
| Unused layouts: Origin lava floor, Seafloor Room 9 lava | full caves, no map | no | a map, or a swap of layout | a changed, later state of a place |
| Ruby/Sapphire contest lobby and hall | two whole interiors, no map | no | map, warps | a hall or tournament stage |
| Southern Island (2) | jetty, cliff wood, pool glade | no (event ticket) | ticket or a new way there; review of old script | a quiet sanctuary |
| Faraway Island (2) | cliffs, jungle with tall grass | no | the same | overgrown, remote |
| Birth Island (2) | harbour, bare triangle | no | the same | one ritual scene only |
| Navel Rock (22) | harbour, pale tunnels, peak, pit with waterfall; 15 near-identical small rooms | no | the same; most rooms are filler | an ordeal, up or down |
| Safari Zone, 4 areas | large grass, sand, water; 5 balls, 4 hidden; wild; the type's picks placed; no trainers | yes, with Pokéblock Case and fee; 0 games | a reason to go; trainers need flags | a reserve, poachers, a guardian hunt |
| Safari NE, SE | more of the same, no picks | after the credits | move the gate | the same |
| Mirage Island (Route 130) | a whole islet layout | in name only: needs a random number to match a party member | another condition | a hidden isle |
| Battle Frontier (47) | two large, rich outdoor maps with two tilesets used nowhere else; domes, palace, pike, pyramid, lounges | after the credits | move the gate or borrow rooms; facility scripts are not plain maps | a tournament town |
| Trainer Hill (7) | entrance, 4 generated floors, roof | after the credits | gate; its floors are data | a tower gauntlet |
| Battle Tents, contest halls, SS Tidal | small arenas, stages, cabins | tents and halls yes; ferry after the credits | - | side events |
| Secret bases (24) | tiny rooms | not traced | - | little for a campaign |
| Unused contest halls (6), UnusedCave1-14 | 1x1 placeholders | no | a layout from nothing | nothing there |
| UnusedOutdoorArea | 58x26, names tileset 0 | no | unknown; could not be drawn | unknown |

**Kanto:** no maps and no layouts. FireRed tileset files lie in the repository but are compiled out of this build; wild lists for Kanto and Sevii stand in `wild_encounters.json`. Using them would be porting work for engineering to judge, and art questions of their own.

**Looks no map uses:** only `Unused1` (2 metatiles) and `Unused2` (58). Looks seen only off the campaign's path: Navel Rock, island harbour, the Frontier sets, Trainer Hill.

## 5. What a longer campaign could be built from, and what is open

Without a new tile there is enough space: six unwired rooms, 28 island maps, the Safari Zone, the Abandoned Ship, Shoal Cave, Desert Underpass, Mirage Tower, two lava variants, and behind the credits gate the Frontier. Space is not the limit. A proposal would have to answer:

- which post-League gate moves, since nothing required may follow the Champion;
- how new fights get trainer flags (the story audit reports them full);
- what each place holds for all 18 types (picks are placed per map in `places.h`; Rusturf, Meteor back rooms, the Underpass, Artisan and Altering Cave and Safari NE/SE have none);
- the field moves and Badges that gate it, and whether Fly and the Bike rules allow it;
- whether old maps are walkable and old scripts still run (untested);
- whether reusing a near copy adds anything the player can tell apart.

## 6. Questions for the researcher

1. Which hacks reopened event islands, Navel Rock, the Safari Zone, the Frontier or the Abandoned Ship for story, and what did players say?
2. Which reused Ruby's unused rooms or Emerald's leftover maps?
3. What do successful hacks put in a long dungeon (length, fights per room, items, shortcuts), and when do players call one a slog?
4. How do they rework Seafloor Cavern, Sky Pillar, Mirage Tower and the Regi ruins?
5. How do they tell apart several caves on one tileset (palette, weather, light, a landmark) without new tiles?
6. How do trial or guardian systems give each trial a place, and how does that work when the choice of type changes where the player goes?
7. Which monotype or challenge hacks use a tournament town or facility before the League to raise a party?
8. Which hacks brought Kanto maps into an Emerald base, at what cost, and were they liked?

## The findings in one table

| # | what | where | evidence | cases | weight |
|---|---|---|---|---|---|
| 1 | Six finished-looking interior maps cannot be reached: AquaHideout_UnusedRubyMap1-3 have no warps in or out; CaveOfOrigin_UnusedRubySapphireMap1-3 are wired to each other and have exits to 1F and B1F, but no warp leads into the chain. | app/data/maps/AquaHideout_UnusedRubyMap1..3, CaveOfOrigin_UnusedRubySapphireMap1..3 | Script over every map.json warp list (read); rooms drawn and seen in pictures. | 6 maps of 519 | high |
| 2 | Four event islands (28 maps) are closed in normal play; their tickets come only from mystery-gift and cable-club scripts. | SouthernIsland (2), FarawayIsland (2), BirthIsland (2), NavelRock (22); LilycoveCity_Harbor/scripts.inc, data/scripts/gift_*.inc | grep of ticket and FLAG_ENABLE_SHIP use (read); maps seen in pictures. Whether their scripts still work in the hack is not verified. | 28 maps | high |
| 3 | Much of the other unused space is locked behind the credits: Battle Frontier (47 maps, incl. Artisan Cave's two doors), Trainer Hill (7), Altering Cave, Safari Zone Northeast and Southeast. Required content cannot sit there unless the gate moves, because nothing required may follow the Champion. | SlateportCity_Harbor/LilycoveCity_Harbor scripts, TrainerHill_Entrance:124, Route103 OnTransition, data/scripts/hall_of_fame.inc:16-17 | Scripts test FLAG_SYS_GAME_CLEAR (read). | about 59 maps | high |
| 4 | Every tileset compiled into this Emerald build is used by at least one map except Unused1 (2 metatiles) and Unused2 (58). The FRLG tileset files are compiled out and there are no Kanto maps or layouts; wild_encounters.json does hold Kanto and Sevii lists. | app/src/data/tilesets/headers.h (#if !IS_FRLG), app/data/layouts/layouts.json, app/src/data/wild_encounters.json | Script cross-check of headers, layouts and maps (read). | 75 compiled tilesets, 442 layouts | normal |
| 5 | 22 layouts are named by no map, script or C file. Five were drawn and look whole (Cave of Origin lava floor, Seafloor Room 9 lava variant, two Ruby/Sapphire contest rooms) or are used rarely (Mirage Island). UnusedCave1-14 and UnusedContestRoom1-3 are 1x1 placeholders, as are the maps UnusedContestHall1-6. UnusedOutdoorArea (58x26) names tileset 0 and could not be drawn. | app/data/layouts/layouts.json | Script (read) and a scratch drawing (seen). | 22 layouts | normal |
| 6 | Desert Underpass is the weakest dungeon to play: one long map of one cave texture, no trainers, no item, no obstacle, a fossil at the end; its wild list (35-45) gets none of the type's picks. | app/data/maps/DesertUnderpass | Seen: a featureless strip. Read: map.json, places.h. 1 of 126 games (floor). 'Weakest' is judgement. | 1 map | high |
| 7 | Several dungeons give little to do: Mirage Tower (no trainers, no items, floors alike, shows at random), Sky Pillar (8 maps, no trainers or items, 1F-5F one plan), Shoal Cave (7 maps, no trainers), Cave of Origin (a straight walk through 3 maps, no items on the way). | the named maps | Plans seen in pictures; counts from map.json (read). Judged as weak partly by taste. | 4 dungeons, 23 maps in play | high |
| 8 | Seafloor Cavern is long and pays little: 10 maps with loops, 27 boulder and 9 rock objects, 6 sight trainers, one item ball. Rooms look alike. | app/data/maps/SeafloorCavern_* | Counts (read), rooms seen. In r4-maps.txt 8 of 24 lines naming the seafloor hold a lost-word; several are about finding the dive spot on Route 128 (at least 7 games' hints), made by agents that see no motion. | 10 maps; 126 games | normal |
| 9 | Lookalikes: Desert Ruins, Island Cave and Ancient Tomb are one room three times; Marine and Terra Cave differ mostly in water or lava at the end; Cave of Origin, Sky Pillar, Mirage Tower and Navel Rock's 15 small rooms repeat one plan each. 43 of 109 dungeon-group maps share the Cave tileset. | dungeon maps | Seen in pictures; tileset count by script. | about 40 maps in the repeats | normal |
| 10 | The three trials add no place or puzzle: each guardian is one object on an existing map, often a dungeon's first room; the Totem Den is one 360-square clearing with a daily fight and Hyper Training. | app/src/monotype/trials.c sTrials; data/scripts/monotype_trials.inc; maps/TotemDen | Read: 54 trial entries on 20 maps (13 in caves, woods, towers or wrecks). Mossdeep City serves 5 types' third trial. Den seen in a picture. | 18 types x 3 | high |
| 11 | The type's wild picks are not placed in Rusturf Tunnel, Meteor Falls B1F and Steven's Cave, Desert Underpass, Artisan Cave, Altering Cave or Safari Northeast/Southeast. | app/src/monotype/data/places.h; monotype.c GetMapPicks | Maps with wild lists missing from sPlaces return no picks (read). Whether intended is not known. | 9 maps | low |

## Not known (as handed in)

- Whether the unwired and closed maps are walkable and their old scripts still run: a walk test in the emulator after an owner-approved change, or a read-only collision script for reachability.
- Whether people find the named dungeons weak: round 4 agents travel with Fly and see no motion. A player study on the owner's yes (paid sessions) would answer it.
- Which trainers in a dungeon are forced by sight lines: a script over sight ranges and collision.
- Whether trainer flags, map slots, save and ROM space allow new fights and maps (the story audit reports trainer flags full): engineering.
- What UnusedOutdoorArea holds: it names tileset 0; try drawing it with guessed tilesets.
- Whether secret bases can be opened in this hack (Secret Power source not traced).
- Whether the Route 128 dive spot is visibly marked: a screenshot for an inspector (needs an emulator, on request).
- Which 2 maps make the task's 146 beyond the 144 counted here (109 dungeon-group, 7 Safari, 28 island).

## Not reached (as handed in)

- Trick House as a dungeon (likely in the rooms part); only its trainer count was read.
- The underwater maps as ways (they have their own sheets).
- The Frontier, contest, secret base and link rooms one by one (seen as sheets only).
- Player reports read one by one per dungeon, and the stops counts beyond their top lines.
- Per-type wild contents of each dungeon.
