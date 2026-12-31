# Research, bugs: room for a longer game, old saves, and testing a campaign

*Paper of the round `ideas-1`, research, seat `engineering.architect`, by a stand-in (this seat's own model was not available on that day; the seat's next holder may answer it). Handed in on Dec 31, 2026, 13:23 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

*Round `ideas-1`, research only, for the team Bugs. Written by a stand-in on the opus family.*

This paper holds findings, not proposals. "Search" means that I read only what a web search returned of a page. All other pages were read directly, but through a tool that answers questions about a page, so its quotes are the tool's. Most evidence is a maker's own report about their own project. I did not run any of these games.

## In short

1. **Trainer room is a solved problem.** Six public projects show ways past or around the limit of 864. The best fit for us leaves the old flags alone and puts new ones in the third save block.
2. **Old saves break in quiet ways that sizes do not show.** One of them is very likely in our own code.
3. **Makers have four honest ways to treat old saves.** I found too few players' voices to say which one players like.
4. **A script can play a long campaign from start to end.** One project on our base reports doing so.
5. **The base will not solve the trainer limit for us.** Our copy is also slightly older than the released 1.18.1.

## 1. More trainers

The limit exists because each trainer has a flag for "beaten". The base's own comment says the limit can be raised, at the price of save space. It is still 864 in [the coming version](https://github.com/rh-hideout/pokeemerald-expansion/blob/upcoming/include/constants/opponents.h).

| Project | State | Trainers | How | Old saves |
|---|---|---|---|---|
| [Pokémon World](https://raw.githubusercontent.com/evilchinesefood/PKMN-World/master/src/battle_setup.c) | complete, active | ids up to 1800 | new flags in save block 3 | that layout stays |
| [Super Emerald](https://raw.githubusercontent.com/LiderMorti00/SuperEmerald/HEAD/include/constants/flags.h) | playable, bug fixes | room for 1,536 more | new range at the end of save block 1 | meant to stay |
| [Dreamwake](https://github.com/wnn884y2ws-star/pokeemerald-expansion-dreamwake/pull/49) | in development | 874 | ten unused system flags | meant to stay |
| [Jorgemori06's fork](https://github.com/Jorgemori06/pokeemerald-expansion/pull/85) | in development | within 864 | used ids that were free | meant to stay |
| [Crossroads](https://github.com/eonlynx/pokecrossroads/blob/master/include/constants/opponents.h) | unfinished | 1,478 of 1,622 | limit raised in place | Emerald saves [do not work](https://github.com/eonlynx/pokecrossroads) |
| [ProjectDitto](https://github.com/Sasb-Industries/ProjectDitto/pull/4) | in development | limit 2,272 | second range, link features removed | invalid |

"Meant to stay" is the maker's claim. None of those three pages shows an old save being loaded.

**What the best model does.** Pokémon World calls its old range frozen. Growing it, says the comment, would shift later flags and corrupt saves. New trainers have banks of their own in save block 3. One function turns an id into a flag, and every place must use it. The build stops if a bank overflows.

**What that means here.** The audit measured 1,620 free bytes in save block 3. A thousand trainers need 125. Two things would need care:

- Twelve lines in `app/src` add an id to `TRAINER_FLAGS_START` themselves: six in `battle_setup.c`, three in `debug.c`, and one each in `monotype.c`, `mentor.c` and `quests.h`. For ids above 863 each would be wrong.
- `TRAINER_PARTNER` numbers partner trainers from 864 up. A new trainer 864 would share its number with a partner. The Dreamwake change had to touch this too.

Three more projects use the third block for their own data. [One](https://github.com/poketopia-lab/pokeemerald-expansion/pull/8) keeps a version number there. [Another](https://github.com/rh-hideout/pokeemerald-expansion/pull/11199) keeps 1,024 flags with a marker of their own. Jorgemori06's fork grew it to 764 bytes. The Spanish text of that change gives the same reason as our audit: the game clears the sector before saving, so new space reads as empty in an old save.

This answers the audit's questions 1 and 3.

## 2. Old saves

### Four policies

| Policy | Who | What the player meets |
|---|---|---|
| Append only, nothing moves | Super Emerald, for flags and pockets | the save simply loads |
| A version number, converted at load | Pokémon World up to v1.7; [pret's guide](https://github.com/pret/pokeemerald/wiki/How-to-Support-Savefile-Backwards-Compatibility) | loads, but not in the old version again |
| A converter outside the game | [Emerald Revisited](https://github.com/ATClemente/PokemonEmeraldRevisited/releases) at v2.0 | one step on a web page |
| Refuse, and say why | Pokémon World at v1.8 | a message in the main menu |

A fifth way is to break saves and announce it in the thread. Search results show this for Scorched Silver 1.3 (a bigger bag), Energized Emerald 1.1.0 and Emerald Rogue 2.

Pokémon World's history is the most useful, because it changed its mind. It [converted old saves](https://github.com/evilchinesefood/PKMN-World/releases) through several releases. At v1.8 it refused them all. At v1.9 it loads v1.8 saves again. Its [release rules](https://raw.githubusercontent.com/evilchinesefood/PKMN-World/master/RELEASING.md) say that a change of the save must lead the release notes, and that the last commit of a format is tagged, so that players can finish their game on it.

pret's guide has limits that matter for us. It puts the version number at the start of save block 2, which moves everything in it. Our free third block could hold such a number without moving anything. The guide also does not carry over the state of a map: the player wakes at the last healing place.

### Saves that load and are still wrong

This is the part that no size check sees.

**A map that gained an object.** A save keeps the list of people and objects of the map the player stands on. Pokémon World added objects to 26 maps. Saves made there before then [showed a stray player sprite](https://github.com/evilchinesefood/PKMN-World/issues/1044) in a corner, and the new object was missing until the player left the map. Saving again kept the fault. The [cure](https://github.com/evilchinesefood/PKMN-World/pull/1048) compares the lists on Continue and reloads the map once.

Our `LoadSaveblockObjEventScripts` in `app/src/overworld.c` also refreshes only the scripts and keeps the rest of the old list. So I expect the same fault here whenever a chapter adds a person to an existing map. I read this and did not test it.

**Flags that only New Game sets.** Emerald Horizons' maker explains (search) that some events are prepared at the start of a new file. An old save can then meet a person who should not be there. Pokémon World met the same: a guard blocked its Johto League on every save, because nothing set his hide flag. It now [sets such a flag again](https://github.com/evilchinesefood/PKMN-World/pull/358) when the player enters a place on the way.

**Moved content.** For one version, Horizons' maker advised a fresh save, because moved content would upset the quests (search).

### What players say

Very little, and only through search:

- One Super Emerald player saw only "New Game" after a patch. The cause is not known.
- One Scorched Silver player would start fresh and play better this time.
- One Energized Emerald player suggested moving trained Pokémon over with a save editor.
- Several Emerald Horizons players asked for help with carrying a save over.

That is not enough to say that players hate restarts or accept them. It does show that they ask, and that makers answer the question in nearly every thread I met.

This answers the audit's question 4.

## 3. Testing a long campaign

I found one project that reports a full scripted run, and it is on our base. [Pokémon World's bot](https://raw.githubusercontent.com/evilchinesefood/PKMN-World/master/test/overworld/world-playthrough/README.md) plays from a fresh save to three Halls of Fame, in two orders. The maker reports 438 of 438 and 406 of 406 checks passed.

How it is built:

- The story is cut into named beats. A run can start and stop at any beat, so one fault does not cost the whole run.
- After each beat, the script checks the story's state.
- Some warps and full bags are written directly, "only where they do not bypass what is under test".
- A [second mode](https://github.com/evilchinesefood/PKMN-World/pull/382) uses three Pokémon caught on the way and no debug healing. It reached the end of each region, with 13, 42 and 24 losses.

What it found is a good list of what goes wrong. One [review](https://github.com/evilchinesefood/PKMN-World/pull/358) named eleven blockers in Johto. Among them:

- a League door that nobody could reach;
- a loss in the first town that froze the game;
- a saved game in a cleared Elite Four room whose doors were shut again;
- Gym wins that marked other trainers as beaten;
- two story parts done in an order nobody had planned.

The maker is open about what it does not prove. Forced battle results do not show a natural game, and a simple bot makes fights look harder. A [copy of its README](https://github.com/fewepis/PKMN-World) says that a full playthrough by a person was still unverified.

**For this game.** The audit's largest gap is that no check walks the doors in order. A walk for all 18 types would be slow: the story check already takes about 85 minutes. The doors are mostly the same for every type, so the walk and the type-specific scenes are two different questions.

Two smaller ideas are around:

- [A fork](https://github.com/88jcw86csb-coder/pokeemerald-expansion/pull/3) checks by script that both ends of every warp stand on walkable ground. It shows no result.
- The base has a [draft](https://github.com/rh-hideout/pokeemerald-expansion/pull/11311) for tests that press buttons in the running game. It is unfinished and aims at a later version.

This answers the audit's question 7: such a run exists, but tied to its own project. I found no ready tool to take.

## 4. How large these games get

- **Pokémon World:** 1,151 maps and 24 Badges in one ROM. It got there by [removing the Pokémon of Generations 4 to 9](https://raw.githubusercontent.com/evilchinesefood/PKMN-World/master/CHANGELOG.md), which took the ROM from 90.9% to 67.0% full. We cannot follow: 18 types need those Pokémon.
- **Monomyth:** reported as a [32 MB file](https://levelandleague.com/news/pokemon-monomyth-is-finally-out-and-this-free-emerald-rom-hack-promises-360-pokemon-and-75-hours/), over 75 hours, over 200 music tracks, about seven years of work. The file size does not say how full it is.
- **This game:** 519 maps and 18% of the ROM free, by the audit.

So maps and scripts will not fill our ROM. This agrees with the audit.

The limits that makers named are others:

- **Sprite slots** ran out on crowded screens and stopped the game.
- **Place names.** Pokémon World has late maps whose [place name does not fit](https://github.com/evilchinesefood/PKMN-World/pull/1139) in the Pokémon's record. New names were added at the end, so that no old one moved. We have about 40 left.
- **Maps in a group:** 127 (search). A new group is the known way out.

I found nothing solid on RAM, second tilesets or palettes. The audit's question 8 stays mostly open.

## 5. Bosses and gates without Badges

Pokémon World shows progress on a [Story screen](https://raw.githubusercontent.com/evilchinesefood/PKMN-World/master/docs/story-progress/README.md): chapter, next step, place and a short recap. It stores nothing. It works everything out from flags that exist, so it also fits an older save. A script checks that every written goal is reached by some state.

Our Next Step follows the same idea. The check on the goals is what could be borrowed.

On a ninth Badge I found one thread with a question and no finished answer (search). Crossroads has 16 Badges and lists as a known fault that Kanto's are missing from the Trainer Card. Both support the audit: a boss without a Badge is the cheaper way.

I found no player opinion on bosses without Badges.

## 6. The base after our version

- **1.18.1 was released on Dec 31, 2026.** Our copy marks itself as untagged, with 1.18.0 as the last version. It has fixes merged on Dec 2 and Dec 9. It lacks at least one from Dec 30.
- That one is the [Palafin fix](https://github.com/rh-hideout/pokeemerald-expansion/pull/11312/files): Palafin did not transform after a switch by hand. It would touch Water runs. Whether the fault shows here was not tested.
- The [list for 1.18.1](https://raw.githubusercontent.com/rh-hideout/pokeemerald-expansion/master/docs/changelogs/1.18.x/1.18.1.md) has about 40 battle fixes. I compared four entries of the list with our code. Our documents say "1.18.1", which is not exact.
- **Nothing for a longer campaign is on the way** in what I read: no new trainer room and no change to the save blocks.
- The base's style guide says it will not break saves until it can convert them, and will then gather such changes in a new major version. That would be the change to fear.

This answers the audit's question 2: there is nothing to take over.

A fork's audit found a [TV that could lock the game](https://github.com/trey-gonsoulin/pokeemerald-expansion/issues/39) in an earlier state of the base. The faulty line is not in our script.

## 7. The white storm caves

No report about Terra Cave or Marine Cave turned up. One project (search) saw Pokémon turn white in the same kind of fog and suspects how fog mixes colours by day. That is a guess about sprites, not about walls. A picture of the plain game beside ours is still the way to settle it.

## What the owner might take from this

- **The question of old saves need not be all or nothing.** Trainers, flags and a version number can be added without moving anything. Only a change in the middle of a block forces the choice.
- **"The save loads" is not the same as "the story still fits".** Every new chapter has to say what an old save meets.
- **The proof that a longer game can be finished is work of its own.** The one project that has it built it beside the game and still found blockers late.

## What this does not show

- Nothing here was tested on our game.
- Six trainer cases are few, and three of them are unfinished projects.
- The strongest model, Pokémon World, is one maker's project. I found no players' reviews of it.
- The licences of the code named here were not read. It is an example, not something to copy yet.

## The findings in one table

| # | feature | hack | how_it_works | problem_it_solves | praise | complaints | fit | sources |
|---|---|---|---|---|---|---|---|---|
| 1 | More trainers: new defeat flags in the third save block, old flags frozen | Pokémon World (PKMN-World) by evilchinesefood. Its README says complete; still worked on (v1.9, Dec 22, 2026). Three regions on pokeemerald-expansion. | Old trainer ids keep their flags in save block 1, and that range is declared frozen. Higher ids use their own banks in save block 3. One function turns any trainer id into its flag. Build-time checks stop the banks from overflowing or overlapping. | Passes the 864 limit without moving Badges, variables or anything else in an old save. | None found from players; players do not see it. The maker's comments give the reason: growing the old block would shift later flags and corrupt saves. | None from players. The maker's trailing comment on the total (1796) does not match the ids (highest 1800), so such numbers need a check, not a comment. | Fits all 18 types alike. This game has 1,620 bytes free in that block; 1,000 trainers need 125. Twelve lines in app/src add an id to TRAINER_FLAGS_START directly, three of them the hack's own, and would have to use one function. TRAINER_PARTNER starts at 864 and must move or be told apart. To be better here: a check that a reused id is never already beaten in an old save. | ['https://raw.githubusercontent.com/evilchinesefood/PKMN-World/master/src/battle_setup.c', 'https://raw.githubusercontent.com/evilchinesefood/PKMN-World/master/include/constants/opponents.h', 'https://raw.githubusercontent.com/evilchinesefood/PKMN-World/master/include/global.h'] |
| 2 | More trainers and flags appended at the end of save block 1 | Pokémon Super Emerald by LiderMorti00, on expansion 1.18.0. Playable through five areas; bug-fix updates only, according to its thread (search). | A new range of 4,864 flags holds Johto and Sinnoh events and 512 + 1,024 trainers. It sits last in the block, so older saves keep their layout and read zeros there. Three link features (Mystery Gift, event buffers, Enigma Berry) are switched off, which frees about 2,000 bytes. | Several times more trainers and story flags in one save. | No player praise of this part found. | In the thread (search) one player reports that a new patch showed only New Game instead of the old save. A later update fixed a fault that could damage saves after a catch. | Type-neutral. Save block 1 has only 128 bytes free here, and the switches that free more remove fields from its middle, which breaks our old saves. The third block fits better. The lesson to keep is: append last, and let zero mean 'not yet'. | ['https://raw.githubusercontent.com/LiderMorti00/SuperEmerald/HEAD/include/constants/flags.h', 'https://raw.githubusercontent.com/LiderMorti00/SuperEmerald/HEAD/include/global.h', 'https://github.com/LiderMorti00/SuperEmerald/blob/HEAD/include/config/save.h', 'https://raw.githubusercontent.com/LiderMorti00/SuperEmerald/HEAD/src/event_data.c', 'https://www.pokecommunity.com/threads/pok%C3%A9mon-super-emerald-gba-an-adventure-across-hoenn-johto-kanto-the-sevii-islands-and-sinnoh.544663/'] |
| 3 | A handful of extra trainers in unused system flags | Dreamwake, a public fork of the expansion by wnn884y2ws-star. In development; change merged Dec 20, 2026. | Ten new ids (864 to 873) are mapped to ten unused system flags by one function. The constant that fixes the flag positions stays at 864. | A few bosses more, with no change to the save's shape. | None found. | None found. The change also had to touch the debug menu, trainer slides, the partner numbering and a test. | The smallest step for one chapter: the audit counted 70 unused system flags here. Too small for three chapters. Same trap with partner numbers. | ['https://github.com/wnn884y2ws-star/pokeemerald-expansion-dreamwake/pull/49'] |
| 4 | Raising the limit or changing the layout and giving up old saves | Pokémon Crossroads by eonlynx (unfinished, Beta 1.4 of Apr 25, 2026) and ProjectDitto by Sasb-Industries (in development, merged Dec 20, 2026). | Crossroads raises the constant itself to 1,622, with 1,478 used. ProjectDitto goes to 2,272 with a second flag range and removes Mystery Gift and e-Reader storage, taking the main block from 99.24% to 87.27% full. | Room for a second region at once, with simple code. | None found. | Crossroads says existing Emerald saves do not work and are unlikely ever to. ProjectDitto says old saves are invalid, and Mystery Gift links no longer work. | Only if the owner gives up today's saves. The gain is simplicity; the third-block way gives as much room as three chapters need without that price. | ['https://github.com/eonlynx/pokecrossroads', 'https://github.com/eonlynx/pokecrossroads/blob/master/include/constants/opponents.h', 'https://raw.githubusercontent.com/eonlynx/pokecrossroads/master/include/constants/flags.h', 'https://github.com/Sasb-Industries/ProjectDitto/pull/4'] |
| 5 | A save version number with conversion at load | pret's community guide by tustin2121; in use in Pokémon World (complete, active) and in poketopia-lab's fork (in development). | The guide copies the old save structures into a file, adds a marker and a version, detects an old save at start, tells the player, converts, and lets the player save. Pokémon World converted v7 to v9 saves for several releases, then refused all older ones at v1.8 and says so in the main menu. poketopia-lab keeps its version inside the third block and converts step by step. | A new version can change its save and still open the player's old game. | None found from players. | The guide warns that it does not carry over map state: the player wakes at the last healing place. Moved maps, flags, species and items each need a translation table. A converted save does not load in the older version. | This game's saves have no version number that the audit names. A number placed in the free third block costs a few bytes and moves nothing; the guide's own place at the start of block 2 would shift that block. Conversion is only needed once something must move. | ['https://github.com/pret/pokeemerald/wiki/How-to-Support-Savefile-Backwards-Compatibility', 'https://github.com/evilchinesefood/PKMN-World/releases', 'https://github.com/poketopia-lab/pokeemerald-expansion/pull/8'] |
| 6 | Converting a save outside the game | Pokémon Emerald Revisited by ATClemente. Released, v2.3 of Dec 4, 2026; still updated. | Version 2.0 added 35 species and broke old saves. The maker put a converter on a web page and links it from the release notes. | The game stays free of conversion code. | None found. | None found; no player report on the converter either way. | Possible, but it needs a page to keep up, and many play on a phone. Weaker than appending, which needs no converter. | ['https://github.com/ATClemente/PokemonEmeraldRevisited/releases', 'https://www.hackdex.app/hack/pokemon-emerald-revisited'] |
| 7 | The save loads, but the story in it is out of step | Pokémon World (complete, active) and Pokémon Emerald Horizons (complete, v1.16; search only). | Pokémon World: a save keeps its map's list of people and objects. If a later version adds an object to that map, Continue shows a stray player sprite in a corner and the new object is missing until the map is left; 26 maps were affected. The cure reloads the map once when the lists differ. Emerald Horizons: some events are set up only at the start of a new file, so an old save can meet a person who should not be there. Pokémon World sets such flags again when the player enters a place on the way. | Chapters added in the middle of a game already begun. | None found. | Horizons' maker advised a fresh save for one version because moved content would upset quest progress. | Directly relevant. Our LoadSaveblockObjEventScripts also refreshes only the scripts, so the same fault is likely here; read, not tested. It holds for all 18 types. To be better here: every new hide flag needs a second place that sets it, and a stored old save should be loaded in a check. | ['https://github.com/evilchinesefood/PKMN-World/issues/1044', 'https://github.com/evilchinesefood/PKMN-World/pull/1048', 'https://github.com/evilchinesefood/PKMN-World/pull/358', 'https://www.pokecommunity.com/threads/pok%C3%A9mon-emerald-horizons-emerald-difficulty-hack-complete-v1-16-ft-new-rocket-storyline-boss-gauntlet-gen-1-8-side-quests-and-qol-features.498874/page-22'] |
| 8 | A script that plays the whole campaign | Pokémon World by evilchinesefood. Complete, active. | The run is cut into story beats and slices that can start and stop at a named beat. A bot plays them and asserts story state. Two region orders passed 438 of 438 and 406 of 406 checks. A second mode uses three caught Pokémon, normal experience and no debug heals; it reached the end of each region with 13, 42 and 24 losses. | A door that waits for a flag nothing sets. One review found eleven blockers in Johto, among them a League door nobody could reach. | None from players. | The maker names the limits: some warps and setup are written directly, forced battle results do not prove a natural game, and the simple bot makes difficulty look higher than it is. A copy of the README says a full playthrough by a person was still unverified. | Answers the audit's largest gap. Our story check already has the parts but warps and holds every Badge. Here one run per type would be too slow; the doors could be walked in order with one type, and the parts that differ by type checked for all 18 as today. | ['https://raw.githubusercontent.com/evilchinesefood/PKMN-World/master/test/overworld/world-playthrough/README.md', 'https://github.com/evilchinesefood/PKMN-World/pull/382', 'https://github.com/evilchinesefood/PKMN-World/pull/358', 'https://github.com/evilchinesefood/PKMN-World', 'https://github.com/fewepis/PKMN-World'] |
| 9 | In-game tests and warp checks around the base | pokeemerald-expansion by rh-hideout (active) and the Eryon project in a public fork (in development). | The base has a draft for tests that describe button input in the running game, with a WALK command; the groundwork was merged on Dec 29, 2026. Eryon checks by script that each warp's entry and exit on 42 maps stands on walkable ground. | Scenes and maps that no battle test reaches. | None found. | The draft's task list is wholly open. Eryon's page shows no result of its check. | The draft targets a later version and is out of reach while this game is frozen. The warp check reads map files only, so it suits a proposal for many new maps. The project's own map check (in work) may already cover it; I did not look. | ['https://github.com/rh-hideout/pokeemerald-expansion/pull/11311', 'https://github.com/rh-hideout/pokeemerald-expansion/pull/11310', 'https://github.com/88jcw86csb-coder/pokeemerald-expansion/pull/3'] |
| 10 | How big the engine gets | Pokémon World (complete), Pokémon Monomyth by Team Monomyth (released Oct 30, 2026; updates since). | Pokémon World holds 1,151 maps and 24 Badges in one ROM. It removed the Pokémon of Generations 4 to 9, which took the ROM from 90.9% to 67.0% full. Monomyth is reported as a 32 MB file with 75 hours or more and over 200 music tracks. | Shows that maps and scripts are not what fills a cartridge. | Not looked at here; Story's researchers cover long hacks. | Limits their makers name: sprite slots ran out on crowded screens, and the place name stored with a Pokémon has too few numbers for late maps. | This game has 519 maps and 18% of its ROM free. It cannot copy the cure, because 18 types need the later Generations. New music and sprites are the thing to ration, and place names should be reused. | ['https://github.com/evilchinesefood/PKMN-World', 'https://raw.githubusercontent.com/evilchinesefood/PKMN-World/master/CHANGELOG.md', 'https://github.com/evilchinesefood/PKMN-World/pull/1139', 'https://levelandleague.com/news/pokemon-monomyth-is-finally-out-and-this-free-emerald-rom-hack-promises-360-pokemon-and-75-hours/'] |
| 11 | Progress shown without a Badge | Pokémon World by evilchinesefood. Complete, active. | A Story screen in the Start menu gives chapter, next action, place and recap. It keeps no record of its own: it works everything out from existing flags, so it also fits older saves. A script checks that every written goal can be reached by some state. | A boss without a Badge still counts visibly, and a returning player knows where to go. | None found. | None found. | This game's Next Step already works this way. What it could borrow is the check that every goal is reachable by some state. A ninth Badge stays the dearer way; I found no finished guide for it, only one thread with an open question (search). | ['https://raw.githubusercontent.com/evilchinesefood/PKMN-World/master/docs/story-progress/README.md', 'https://www.pokecommunity.com/threads/pokeemerald-increase-the-number-of-badges.538944/'] |
| 12 | What the base changes after our version | pokeemerald-expansion by rh-hideout. Active. | Version 1.18.1 was released on Dec 31, 2026, and the 1.18.2 cycle began the same day. Its save rule: nothing that forcefully breaks saves is merged until save migration exists; breaking changes are gathered for a new major version. The 864 limit is unchanged in the coming version. | Tells the owner that waiting for the base will not bring trainer room. | Not looked for. | Not looked for. | Our copy calls itself 1.18.1 but marks itself untagged, with 1.18.0 as the last version. It holds fixes merged on Dec 2 and Dec 9 and lacks the Palafin fix of Dec 30 (Palafin not transforming after a manual switch), which would touch Water runs. Whether the fault shows here was not tested. The full difference was not listed. | ['https://github.com/rh-hideout/pokeemerald-expansion/commits/master/', 'https://raw.githubusercontent.com/rh-hideout/pokeemerald-expansion/master/docs/changelogs/1.18.x/1.18.1.md', 'https://github.com/rh-hideout/pokeemerald-expansion/pull/11312/files', 'https://github.com/rh-hideout/pokeemerald-expansion/pull/11221/files', 'https://github.com/rh-hideout/pokeemerald-expansion/pull/11225/files', 'https://github.com/rh-hideout/pokeemerald-expansion/pull/11007/files', 'https://github.com/rh-hideout/pokeemerald-expansion/blob/upcoming/include/constants/opponents.h'] |

## Could not be read (as handed in)

- {"url": "https://pokecommunity.com/showthread.php?p=10085135", "why": "Refused (403). 'Maximum number of trainers in Pokeemerald': where makers discuss the 864 limit and what broke when they raised it."}
- {"url": "https://www.pokecommunity.com/threads/pok%C3%A9mon-super-emerald-gba-an-adventure-across-hoenn-johto-kanto-the-sevii-islands-and-sinnoh.544663/page-25", "why": "Not opened directly, because the site refuses automated readers. The most open account of a big hack on our base repairing damaged saves, with players' reports."}
- {"url": "https://www.pokecommunity.com/threads/pok%C3%A9mon-emerald-horizons-emerald-difficulty-hack-complete-v1-16-ft-new-rocket-storyline-boss-gauntlet-gen-1-8-side-quests-and-qol-features.498874/page-22", "why": "Not opened directly, same reason. Shows what happens to players when story is added to a game they have already begun."}
- {"url": "https://www.pokecommunity.com/threads/pokeemerald-increase-the-number-of-badges.538944/", "why": "Not opened directly, same reason. The only thread found on more than eight Badges; an answer may stand further down."}
- {"url": "https://krlw890.itch.io/blooming-beast/devlog/970412/pokmon-blooming-beast-v034-patch", "why": "Refused (403). A maker's own patch notes with players' comments below; would have shown reactions to an update."}

## Not reached (as handed in)

- What players feel about broken saves: only a handful of single remarks, all through search. No count or trend can be given.
- Reddit: no post on the topic came up in the searches.
- The full list of fixes that the released 1.18.1 has and this game's copy lacks; four entries were compared.
- Whether Palafin misbehaves in this game, and whether an old save on a changed map shows the stray sprite here. Both need the game to run.
- Map and trainer counts of Monomyth, Unbound, Emerald Imperium and Heart & Soul; no maker's number found.
- What large projects say about large RAM, second tilesets and palettes: only sprite slots and place names came up.
- How R.O.W.E. shows its 16 Badges and how its field moves hang on them.
- Field moves taken off the Badges: only search results of forks were seen, so the amount of work is not known.
- The white fog in the storm caves: no report about those caves; one unproven guess about fog and sprite colours.
- Licences of the code named here. It was read as an example; before any of it is copied, its licence must be read at the source.
