# Sprites audit, part 2: the people and the things (round ideas-1)

*Paper of the round `ideas-1`, audit, seat `art.sprite-artist`. Handed in on Dec 31, 2026, 13:15 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

*Seat `art.sprite-artist`, Dec 31, 2026. An audit, not a proposal. Nothing was built, run or changed. SAW = seen in a picture of the game's files; READ = read in a file. Nothing was seen in the running game.*

## Short answer

Can a player tell the cast apart by sight? The Hoenn cast, mostly yes. The type mentors, no.

Text boxes show no face, so the small map sprite is the face in every talk scene. A story that asks the player to care leans first on the mentor, the one companion in every run, then on the villains' admins if their arcs grow. The files hold official art for 6 of the 18 mentors and for none of the other 12.

## Who has a picture

| Who | On the map | In battle | Note |
|---|---|---|---|
| Rival (Brendan or May) | own | own front and back | clear |
| Wally | own | own front and back | clear |
| Type mentor (18) | a generic townsperson or trainer | none | see below |
| Maxie, Archie | own | own | clear |
| Tabitha | a Magma grunt | Magma Admin | no face on the map |
| Shelly, Matt | an Aqua grunt | Aqua Admin F, M | no face on the map |
| Grunts | 2 per team (M, F) | 2 per team | one picture for many, as intended |
| Steven | own | own front and back | clear |
| Wallace | own | Champion | clear |
| Norman, the other Gym Leaders | own | own (Tate and Liza share one) | clear |
| Elite Four | own | own | clear |
| Birch | own | none needed (intro speech picture) | clear |
| Mom, Scott | own | none | clear |
| Capt. Stern | the generic scientist | none | same as the aide and the Fire mentor |
| Mr. Stone | the generic gentleman | none | same as the Ground mentor |
| Exchange aide | the generic scientist | none | in every Center |
| Trial guardians, Totem | Pokémon overworld sprite | the Pokémon | no human guardian exists |

## The mentors

Map sprite READ in `app/src/monotype/mentor.c`; "objects" counts map objects with that sprite over all 519 maps, the mentor's own slot not counted.

| Type | Mentor | Stands as | Objects | Own art in the files |
|---|---|---|---|---|
| Normal | Whitney | Lass | 36 | none |
| Fighting | Chuck | Black Belt | 40 | none |
| Flying | Falkner | Man 3 | 53 | none |
| Poison | Janine | Ninja Boy | 36 | none (her father Koga has both) |
| Ground | Clay | Gentleman | 34 | none |
| Rock | Brock | Hiker | 29 | yes |
| Bug | Bugsy | Bug Catcher | 9 | none |
| Ghost | Morty | Psychic M | 15 | none |
| Steel | Jasmine | Woman 5 | 52 | none |
| Fire | Blaine | Scientist 1 | 53 | yes |
| Water | Misty | Swimmer F | 34 | yes |
| Grass | Erika | Beauty | 27 | yes |
| Electric | Lt. Surge | Sailor | 33 | yes |
| Psychic | Sabrina | Hex Maniac | 10 | yes |
| Ice | Pryce | Old Man | 19 | none |
| Dragon | Clair | Woman 2 | 49 | none |
| Dark | Karen | Expert F | 23 | none |
| Fairy | Valerie | Girl 3 | 36 | none |

"Own art" means a map sprite and a battle picture from FireRed and LeafGreen. The battle pictures are in the ROM and unused (READ in `pokeemerald.map`). The map sprites and their palettes sit inside `IS_FRLG` and are not built (READ).

### Faults

1. **Misty stands as a swimmer in water** (SAW the sprite, READ the table). `swimmer_f.png` is head, shoulders and splashes in every frame. The mentor appears on the dry floors of Centers and in town scenes. A full-body `swimmer_f_land.png` exists. A fault's fix needs no yes under the team's brief; it should be confirmed in game.
2. **Blaine is the aide** (READ). The exchange aide stands in every Pokémon Center with the same sprite, four tiles from the mentor's spot in the five mentor Centers. Capt. Stern wears it too.
3. **Other look-alikes in the mentor's room** (READ): Ground (Oldale), Fairy (Oldale, Rustboro), Electric (Slateport), Steel (Slateport, Ever Grande).

### Looks against the character (SAW; how much it matters is taste)

Karen is a grey-haired old woman, Janine a small boy, Valerie a child, Blaine dark-haired and young-looking, Brock a hiker in a pink hat. Several others differ in hair colour. The characters' usual looks are general knowledge, not checked against a source. One stored player report took the name LT. SURGE for a text mix-up: 1 case.

## Stock in the files

- **Battle pictures:** 180. 98 are worn by no trainer a script names: 86 from FireRed and LeafGreen (24 of them pixel-identical to an Emerald picture, so 62 different), and 12 others (7 Frontier Brains, who do appear in the Frontier; leaf, red, the two Ruby and Sapphire players, "none").
- **Map people:** 225 images, 89 built only for FireRed. Spare Hoenn faces are almost absent: of the unplaced names checked, only an unused woman, a plump figure and the Mystery Event deliveryman are built (the last two not checked in C code).
- **Back pictures** (SAW): Brendan, May, their Ruby and Sapphire versions, Leaf, Red, Steven, Wally, an old man, the Pokédude. A new partner in a double battle would have few to choose from.

So a new or re-cast character gets a battle picture from the stock far more easily than a face on the map.

## Battle backgrounds (READ only)

- Own pictures exist for grass, long grass, sand, water, pond, underwater, rock, cave, building and plain, for Gym, Leader and Frontier, for the Aqua and Magma scenes, the Elite Four and Champion, and for Groudon, Kyogre and Rayquaza.
- A legendary of any other species takes the ground's background. The Sky Pillar top is an outdoor route, so by the rule the type's legendary there gets the plain one, where Emerald gave Rayquaza its sky.
- Trial guardians and the Totem take the ground's too.
- Entries for Sky Pillar, snow, ice, volcano, space and others have no picture.
- The Magma scene is set only on unused maps; Magma fights take the ground's. Likely the base's own.

No background was looked at.

## Items (SAW two sheets; colours may be the file's own)

874 item entries use 612 icon names. Families look alike at this size: Mega Stones are small marbles, memory discs look like TM discs, the room keys look the same. 21 Mints have 5 colours. The Plates the trials give share one shape. Only the empty item uses the question mark. Mostly the base's own, and taste. Low weight.

## Style

No clear break among trainer pictures: all are in the Game Boy Advance style. The Kanto map sprites look a little different from the Hoenn ones (taste).

## What players said

The 43 report lines the digest gives this team concern screens, a back sprite's place, the surf mount and specks in the Magma Hideout. None of the first lines speaks of telling people apart. Silence from AI players is not evidence that it is fine.

## What a later proposal would have to answer

- Is a mentor to look like the known character, or only to be one recognisable person?
- What do the 12 without art get: a re-cast from the stock, a recolour, licensed art from outside, new pixel art (drawn by the owner or an artist), or other names? All 18 types should end level: 6 with their own face and 12 without would treat types unequally.
- Does the mentor ever need a battle picture or a portrait?
- Do admins need map faces if the villain arcs deepen?
- Does a new chapter need new people, when spare map faces hardly exist?
- Do guardians stay Pokémon only, and do legendary and guardian fights need places of their own?
- What do extra sprites and palettes cost in ROM space and palette slots?

## Questions for the researcher

1. Which public sprite collections hold Gen 3 style map sprites (16x32, 9 frames) for Whitney, Chuck, Falkner, Janine, Clay, Bugsy, Morty, Jasmine, Pryce, Clair, Karen and Valerie? For each: maker's published name, link, licence, may it be changed and passed on.
2. The same for 64x64 battle pictures in 16 colours.
3. Do any sets cover all twelve in one style, so types are treated alike?
4. How do hacks with a mentor or companion make them recognisable: own sprite, portrait in the text box, mugshot, colour? What do players praise or criticise?
5. How do hacks mix FireRed and Emerald sprites, and what trouble with palettes do their makers report?
6. Which hacks give admins, guardians or chosen legendaries their own look or battle background, and which background sets are free to use, with rights?
7. How do monotype and challenge hacks, the nearest relatives, handle this?

## Not checked

The game on screen; background pictures; ordinary trainers' map sprite against battle picture; item icons at game size; palette slots for the Kanto sprites; story people outside the main cast.

## The findings in one table

| # | what | where | evidence | cases | weight |
|---|---|---|---|---|---|
| 1 | The Water mentor (Misty) uses the in-water swimmer sprite, so she would stand as a head with splashes on the floor of Pokémon Centers and towns. This is a fault, not taste; a land version of the sprite already exists. | app/src/monotype/mentor.c line 77 (OBJ_EVENT_GFX_SWIMMER_F); app/graphics/object_events/pics/people/swimmer_f.png and swimmer_f_land.png | SAW both sprite files: every frame of swimmer_f is head and shoulders with water splashes; swimmer_f_land is a full body. Read: mentor gfx is used as is at Centers, practice and loss scenes. NOT seen in the running game. | 1 of 18 types (Water), at every mentor appearance | high |
| 2 | The Fire mentor (Blaine) is the same sprite as the exchange aide, who stands in every Pokémon Center; a Fire player sees two identical people in the mentor's room. Capt. Stern wears the same sprite. | app/src/monotype/mentor.c (SCIENTIST_1); map.json of the Oldale, Rustboro, Slateport, Lilycove and Ever Grande Pokémon Centers | Read: aide at (13,3), mentor at (9,5) in all five mentor Centers. Stern's objects also use SCIENTIST_1. Not seen in game. | 5 of 5 mentor Centers, Fire runs | high |
| 3 | No mentor has a look of their own or any battle picture. All 18 use generic trainer or townsperson map sprites, so the recurring companion cannot be picked out from the crowd. | app/src/monotype/mentor.c sMentors table; all 519 map.json files | Read: each mentor sprite is on 9 (Bug) to 53 (Flying, Fire) map objects. Other Center people share the mentor's sprite: Ground in Oldale; Fairy in Oldale and Rustboro; Electric in Slateport; Steel in Slateport and Ever Grande; Fire in all five. No trainer picture or text-box portrait is used for a mentor (practice fight is against a Pokémon). | 18 of 18 mentors | high |
| 4 | Several mentor sprites contradict the named character in age, sex or hair: Karen is a grey-haired old woman, Janine a small boy, Valerie a child, Blaine a dark-haired man, Brock a hiker in a pink hat. | app/src/monotype/mentor.c; map sprites in app/graphics/object_events/pics/people/ | SAW the 18 sprites with the game's NPC palettes beside their names. What these characters look like in other games is general knowledge, not checked against a source. How much it matters is taste. One stored player report took the name LT. SURGE for a text mix-up (agents/results/agent_reports.md line 130). | at least 5 clear of 18; more differ in hair colour | normal |
| 5 | The repository already holds official art for 6 mentors (Brock, Misty, Lt. Surge, Erika, Sabrina, Blaine). Their battle pictures are compiled into the ROM and unused; their map sprites and those sprites' palettes are inside IS_FRLG and not built. The other 12 have no art in the files. | app/graphics/trainers/front_pics/leader_*_frlg.png; app/graphics/object_events/pics/people/{brock,misty,lt_surge,erika,sabrina,blaine}.png; app/src/data/object_events/object_event_graphics.h 469-635; app/src/event_object_movement.c 535 | SAW the six pairs. Read the build guards and pokeemerald.map (front pictures present, map sprites absent). Whether the palettes fit a Hoenn map's 4 NPC slots was not checked. | 6 with art, 12 without | high |
| 6 | Team admins have a battle picture but no map sprite: Tabitha, Shelly and Matt stand on the map as ordinary grunts. | map.json of MtChimney, MagmaHideout_4F, MossdeepCity_SpaceCenter_2F, Route119_WeatherInstitute_2F, SeafloorCavern_Room3, AquaHideout_B2F | Read: MAGMA_MEMBER_M, AQUA_MEMBER_F, AQUA_MEMBER_M. SAW that the admin battle pictures differ from the grunts'. This is Emerald's own behaviour. | 3 named admins | normal |
| 7 | There is almost no unused Hoenn map person for a new character, while there is a large stock of unused battle pictures, nearly all Kanto. | app/graphics/object_events/pics/people/ and app/graphics/trainers/front_pics/ | Script: 225 people images, 89 only in the FRLG build; of a checked list of unplaced names only unused_woman, quinty_plump and mystery_event_deliveryman are built (the latter two not checked for use in C code). 180 front pictures; 98 worn by no script-named trainer: 86 FRLG (24 pixel-identical to an Emerald one) and 12 others (7 Frontier Brains, who do appear in the Frontier, leaf, red, brendan_rs, may_rs, none). | see counts; the map search covered maps, scripts and src/monotype only | normal |
| 8 | A type's legendary other than Groudon, Kyogre or Rayquaza has no background of its own; by the rule the Sky Pillar top gives the plain one. Trial guardians and the Totem have no arena picture either, and the Magma scene is set only on unused maps. | app/src/battle_bg.c GetBattleEnvironmentOverride; app/src/battle_setup.c BattleSetup_GetEnvironmentId; app/src/data/battle_environment.h | Read only: the override handles three species; SkyPillar_Top is map type ROUTE and starts a legendary battle. No battle was seen. Entries such as Sky Pillar, snow, ice, volcano, space have no background graphics. | depends on each type's legendary; 54 trial cells; 1 Totem Den | normal |
| 9 | Item icons: many families look alike at this size (Mega Stones are near-identical marbles, memory discs look like TM discs, room keys look the same), and some share one icon. | app/src/data/items.h; app/graphics/items/ | SAW the two item sheets (colours may be the file's own). Script: 874 item entries, 612 distinct icon names; 21 Mints in 5 colours (4 identical each); the 17 Plates, which the trials give, share one shape with their own palettes. Mostly the base's own; taste. | 619 icons seen at sheet size | low |
| 10 | No clear break of style among trainer pictures: all 180 are in the Game Boy Advance style (Emerald, FRLG, RS). The Kanto map sprites look slightly different from the Hoenn ones. | app/graphics/trainers/front_pics/; app/graphics/object_events/pics/people/ | SAW the sheets and the comparison. Taste; no in-game view. | 180 front pictures, 6 Kanto map sprites compared | low |

## Not known (as handed in)

- How the mentors look in the running game, above all the Water mentor on a floor and the Fire mentor beside the aide: one screenshot each from a story-check scene, judged by an inspector (needs a build and an emulator, no players).
- Whether building the six Kanto map sprites and their palettes into this ROM causes palette-slot trouble on busy Hoenn maps, and what ROM space it takes: a read and a trial build by engineering.
- Whether players notice or care that mentors look generic: a question in a later play round's interview (needs the owner's yes; costs a round of players). AI players see still pictures only.
- Which background each type's legendary and each guardian really gets: a script over the sites' tiles, or screenshots from story-check scenes.
- Whether the owner wants mentors to look like the known characters, or only to be recognisable as one person: a question for the owner when proposals come.
- Rights for art of the 12 mentors with none in the files: the researcher's rows; maker, source, licence, change and pass on.

## Not reached (as handed in)

- Battle background pictures themselves: no sheet was provided and none was looked at; only the code that picks them was read.
- The back pictures beyond one sheet (no fault looked for in battle).
- Trainer class pictures against their names or trainers (851 script-named trainers), and map sprite against battle picture for ordinary trainers.
- People seen only in scripts or scenes beyond the story cast (Devon staff, Briney, Elite Four room scenes, credits).
- Item icons one by one at game size; which of them the hack's players receive.
- The full text of the 43 player report lines (first 400 characters of each read).
