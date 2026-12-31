# Research, tools: making maps, tiles and scenes faster, and checking them

*Paper of the round `ideas-1`, research, seat `engineering.architect`, by a stand-in (this seat's own model was not available on that day; the seat's next holder may answer it). Handed in on Dec 31, 2026, 13:23 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

Round `ideas-1`, seat `engineering.architect`, researcher of the team "tools". This paper reports what I found on the web. It proposes nothing.

**How it was read.** Nothing was installed or run. GitHub pages and manuals were fetched, but a small reading model answered my questions about them, so I did not see every page word for word. Check a quotation at the source before relying on it. PokeCommunity and Reddit were read through search only. Statements about this repository come from its own files or from the round's audit.

## In short

| Audit's gap | Is there a public tool? | How sure |
|---|---|---|
| Write a map without a screen | Yes, one: porymap-mcp. New, no outside users found | Maker's claims only |
| Check a map's walls and reachability | None found | One web search, four GitHub searches |
| Picture to tiles | Yes: Porytiles, stable since June 2026 | Good documents, not tried here |
| Write scenes faster | Yes: Poryscript | Praised by two posters, never measured |
| See a scene as pictures | None found | One GitHub search, no web search |
| Plan levels to 90 or 100 | None that reads the game's trainers | Two web searches |
| Damage documents for players | Yes, but they expect one team per boss | Documents only |

## 1. Making maps

### Porymap, the usual editor

Porymap by huderlem is the editor the expansion's own install guide names. The latest release is 6.3.1 of April 12, 2026.

- **It has no command-line mode.** The maker asked for one himself in April 2021 ([issue 364](https://github.com/huderlem/porymap/issues/364)). The request is still open, with one supporting comment. The start of the program reads no arguments of its own.
- **Its plug-ins help a person, not an agent.** They are written in JavaScript and can set squares, walls, heights and palettes. The manual describes no function that opens or saves a map.
- **The version matters.** This repository's tilesets are declared with `INCGFX`, and Porymap lists support for that from 6.3.1. An older copy may misread them. That is my inference from the release note.
- **A virtual screen is possible in principle.** The program for it, Xvfb, is on this machine. I did not test Porymap in it, and somebody would still have to steer the clicks.

### porymap-mcp, a program that writes the same files

[porymap-mcp](https://github.com/hugomrts/porymap-mcp) by hugomrts (MIT licence, 1.0.0 of October 31, 2026) comes closest to what the audit missed. It offers an agent 24 tools:

- list maps, tilesets and metatiles;
- paint squares with wall and height values, fill areas, stamp prepared blocks;
- create, resize and register a map;
- add warps, people, signs and triggers;
- draw the result, with walls, heights, grid and events marked if wanted.

Its maker reports 465 passing tests and drawings identical to Porymap's on five maps. It is built for the expansion.

What speaks for caution:

- It has 0 stars, and I found no outside opinion.
- Its status page names no version of the expansion, so 1.18.1 is unproven.
- It does not draw map connections and has no undo.
- The design record of its painting tools checks a metatile number only against the highest possible number, not against what the tileset holds. Later code may differ.
- No check of warps or reachability is described.

The repository already draws maps (`map_table.py --draw`). What it lacks is the writing half.

### Others I looked at

- [TORCH](https://github.com/eagredev/TORCH) by eagredev is a local workshop for the expansion. Its licence reserves all rights, so it is an example and not a part to take in (section 4).
- [poryrom](https://github.com/scotbearss/poryrom) by scotbearss (MIT) guides an AI agent through building a hack and tests it in an emulator. This project already does that in more depth.
- [pokeemerald-ide](https://github.com/mbarcellosdias/pokeemerald-ide) by mbarcellosdias is a proof of concept with three commits.

## 2. What makes a good map

The most complete text I could read is [Compact Mapping](https://eeveeexpo.com/resources/372/) by AenaonDogsky (2020). It is written for fan games on RPG Maker, and two reviewers gave it 5 of 5. Its main points:

1. Lay out the bare map with five or six ground tiles and walk it. Decorate last.
2. Build from the middle outwards.
3. Judge at the size the player sees, not in the editor. A GBA screen shows 15 by 10 squares.
4. Keep at least two points of interest in view.
5. Avoid square rooms and symmetry.
6. Keep Gen 3 maps more compact than Gen 4 maps.

From search only: a [PokeCommunity Daily guide](https://daily.pokecommunity.com/2017/09/14/fangame-tutorials-mapping-routes) says a route should give battles or items, and that a map should keep to one style of trees. [Neti's tutorial](https://www.pokecommunity.com/threads/netis-natural-mapping-tutorial.170454/page-2) teaches loose, varied trees and winding water and mountains. One commenter liked the water and mountains and called the trees a drawback in play.

**On size, posters disagree.** One advises shorter dungeons and some sparse routes; another says better big than small ([thread](https://eeveeexpo.com/posts/85933), three repliers). In a [second thread](https://www.pokecommunity.com/threads/how-large-of-a-map-is-too-large.347445/page-2) a poster says Emerald's Victory Road is not large and feels long because of what fills it. For a longer campaign this suggests that walking time counts more than squares, but it rests on a handful of voices.

porymap-mcp carries a [list of 12 points](https://raw.githubusercontent.com/hugomrts/porymap-mcp/main/.claude/agents/map-design-critic.md) for judging a map. Some could be checked by a script: connections line up, people do not stand in walls, dead ends hold something, and 40 to 60% of a town and 50 to 75% of a route can be walked. No measurement is given for the percentages. The 519 maps in this repository could supply real ones for Hoenn.

No guide covers what this game needs besides: grass where the type's own picks appear, and a way through without an HM Pokémon. Maps are shared by all 18 types, so a good map serves all of them at once.

## 3. From a picture to tiles

[Porytiles](https://github.com/grunt-lucas/porytiles) by grunt-lucas (MIT) is a command-line compiler. You give it up to three PNG layers and a list of behaviours. It works out the palettes and writes the tiles, metatiles and attributes. Version 1.0.0 came on June 5, 2026 and 2.0.0 on August 27, both with Linux binaries.

**Does it fit 1.18.1?** On paper, yes:

| Point | This repository | Porytiles |
|---|---|---|
| Declaration of tilesets | `INCGFX_U32`, `INCGFX_U16` | import fixed for it in 2.0.0 |
| Limits | 512 of 1,024 tiles, 6 of 13 palettes | read from `fieldmap.h` |
| Layers | two (8 tiles a metatile) | two or three; content on all three is an error with two |
| Attribute size | two bytes | must be set to 2 for the expansion's Emerald |

Its weak spots: several manual pages are still placeholders, and its quick start says that taking in the general Emerald tileset gives errors that must be resolved. That tileset is the full one (512 of 512 metatiles, by the audit). A new second tileset for one place looks like the easier case.

Porytiles draws nothing. It removes the handwork between art and game, not the need for art.

[Porymap With Curry Tools](https://github.com/CurryEx/Porymap-With-Curry-Tools) does something similar inside an editor, but was last pushed to in 2022. [porypal](https://github.com/Loxed/porypal) helps with sprite palettes through a local web page (GPL-3.0); no batch command line is described.

### Ready art and its rights

[Team Aqua's Asset Repo](https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo) is the best-known collection I found. Its [tileset exchange](https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/The-Great-Tileset-Exchange) lists 21 sets, among them volcano, underwater ruins, autumn ruins, snow and caves. Two things stand in the way:

1. **Rights.** The front page says all assets are "free to use and edit by default", with credit. It names no licence and does not say whether files may be passed on. This repository is public, so that question must be answered first. The volcano set alone credits dozens of names. By the round's rule the pieces are references only for now.
2. **Layers.** The sets are meant for three-layer tiles; this game has two. The [pret wiki](https://github.com/pret/pokeemerald/wiki/Triple-layer-metatiles) describes the change and links a script that converts existing tilesets, but it touches map drawing, doors and the shop, which this hack has rebuilt.

Emerald's own tilesets, and the 64 unused FireRed and LeafGreen sets the audit found, avoid the question of a fan artist's permission. The latter divide their tiles differently.

## 4. Writing scenes

[Poryscript](https://github.com/huderlem/poryscript) by huderlem (MIT, 3.6.1 of May 31, 2026) turns a readable script into the file the game already uses. It has if, while and switch, text and movement written in place, and automatic line breaks from a table of letter widths.

**Beside hand-written scripts?** Very probably. Its build rule makes only those files that have a `.pory` source, so the rest stay as they are. This is my reading of the rule; the manual does not promise it. The project's text scripts would have to keep writing files that no `.pory` source owns.

**What does it save?** I found opinions, not figures. One [PokeCommunity thread](https://www.pokecommunity.com/threads/stop-binary-hacking-its-holding-back-the-entire-community.488749/post-10587332) says complex scripts are written several times faster than in the older XSE style, with fewer mistakes. A Reddit commenter finds it "less chunky" than the plain language. Another poster calls rewriting the existing scripts a huge ordeal with little reason.

For this project the gain is smaller than for a person at a keyboard: the audit's cost per scene lies in the hand-written check and the unseen staging, and Poryscript changes neither. That is my judgement.

**Showing a scene.** I found no tool that turns a scene into pictures. The nearest idea is in TORCH: a map on which flags and variables are switched by hand while people appear, move or vanish. Here the story steps are already a table, so the same idea could be fed from it. It would show who stands where, not how they move.

## 5. Checking without playing

I found no public checker of warps, reachability or unused flags for this engine that could be taken over. What exists in parts:

- Porymap warns when a warp stands on a square of the wrong kind (since 5.2.0).
- TORCH lists where each flag is used and which are orphaned.
- The expansion's [test system](https://rh-hideout.github.io/pokeemerald-expansion/tutorials/how_to_testing_system.html) runs script commands, but its guide says the overworld is not loaded, so a scene with moving people cannot be tested there.

The audit's scratch script already compared sizes, warps, labels and connections of 519 maps in seconds. What nobody offers is the walk over the squares: from each entrance, with walls, heights and ledges, which warps, people and items can be reached. Because field moves here need only their Badge, one such walk per Badge stage would answer for all 18 types.

## 6. Teams, levels and experience

**Damage calculators.** Most build on the [public calculator](https://github.com/smogon/damage-calc) of Smogon (MIT). hzla publishes [a version that loads a hack's data](https://github.com/hzla/Dynamic-Calc-Decomps) and [scripts that read the expansion's source](https://github.com/hzla/Decomp-Calc-Generation-Scripts). The scripts state no licence, and their maker warns that they need repair when a copy differs from the default. [EKalc](https://github.com/dekzeh/calc) by dekzeh has every trainer of one hack filled in.

Two limits for this game. A boss's team depends on the player's type, so each boss needs 18 lists. And the simulator already fights with the game's own code, so a calculator would add nothing to balance work. Its use would be a page for players, if the owner wants teams shown at all.

**Levels.** I found no tool that reads a hack's trainers and says where a party ends up. Makers describe ladders set by hand and tuned by play tests. General sites only compute the experience between two levels.

One fact matters for the owner's two level-100 goals. The total to level 100 depends on a Pokémon's growth group (Bulbapedia, through search; not compared with the game's tables):

| Group | Experience to level 100 |
|---|---|
| Erratic | 600,000 |
| Fast | 800,000 |
| Medium Fast | 1,000,000 |
| Slow | 1,250,000 |
| Fluctuating | 1,640,000 |

The slowest needs 2.7 times the fastest. So "six Pokémon at 100" and "the whole roster at 100" differ by type and by team, not only by headcount. A useful sum must read the 18 rosters, the trainers and this game's settings, which scale experience by level, do not split it and give no trainer bonus.

## 7. Trainers and old saves

The [pret wiki's guide](https://github.com/pret/pokeemerald/wiki/How-to-Support-Savefile-Backwards-Compatibility) shows how to convert old saves: keep the old structure, add a version number, copy field by field when an old save loads. It warns that a missed structure or a renumbered id spoils the save. The engine-room audit says room for trainers can be made without touching old saves; that would avoid this work. I did not find how another hack passed 864.

## Answers to the audit's questions

1. **Maps by several people, without a screen, by script?** No screenless Porymap. One young tool writes layouts. How teams share the work: not found.
2. **Picture to tiles?** Porytiles: MIT, command line, names the expansion.
3. **Poryscript?** Yes for new scenes, probably beside the old ones; savings are opinions.
4. **How do large hacks check maps?** Not found. No public checker turned up.
5. **Past 864 trainers?** Not found; a general guide to converting saves exists.
6. **How long does a map take?** No figure found.
7. **Public art with clear rights?** None whose right to pass on is stated in words. Overworld people were not looked at.
8. **How are high levels planned?** By hand-made ladders and play tests, by a few forum posts.

## What this does not show

- That any tool works with this repository. Each would need a small trial.
- What users think of Porytiles, porymap-mcp or TORCH. I found no opinions.
- That no map checker exists. My searches were few, and much of this community's talk is on Discord, which I cannot read.

## The findings in one table

| # | feature | hack | how_it_works | problem_it_solves | praise | complaints | fit | sources |
|---|---|---|---|---|---|---|---|---|
| 1 | Writing and drawing maps without the map editor | porymap-mcp by hugomrts, a tool and not a hack. Version 1.0.0 is dated Oct 31, 2026, the last push I saw is the same day, and its release steps were still open on its status page. | A Python 3.11+ server with 24 tools. It lists maps, tilesets and metatiles; paints single squares, rectangles and fills with collision and height; creates, resizes and registers maps; adds warps, people, signs and triggers; and returns a picture, with overlays for collision, height, grid and events if wanted. Porymap need not run. Its own loop is paint, draw, score against 12 points, repair. | Audit rank 2: layouts are binary and nothing in the repository writes one. | No player or outside user found. The maker reports 465 passing tests and pictures identical to Porymap's export on five maps, and a demo score going from 7 to 21 of 36 after one pass. | No outside voice found. The maker's own limits: no tileset editing, map connections are not drawn, no undo. The design record of the painting tools checks a metatile number only against the largest possible one, not against what the tileset holds, and sets no map size limit. No check of warps or reachability is described. | The closest match to the need, and independent of type: one map serves all 18. It aims at the expansion, but its status page gives no tested version, so 1.18.1 is unproven. To be better here, it would need this game's own building blocks taken from existing maps, a check of metatile numbers and of the 10,240-square limit, and the walk check described under map checks. The repository's map_table.py already draws maps, so the writing half is the new part. | ['https://github.com/hugomrts/porymap-mcp', 'https://raw.githubusercontent.com/hugomrts/porymap-mcp/main/README.md', 'https://raw.githubusercontent.com/hugomrts/porymap-mcp/main/STATUS.md', 'https://raw.githubusercontent.com/hugomrts/porymap-mcp/main/CHANGELOG.md', 'https://raw.githubusercontent.com/hugomrts/porymap-mcp/main/docs/decisions/0006-l1-mutation-tools-api.md'] |
| 2 | The usual map editor and its scripts | Porymap by huderlem, a tool. Latest release 6.3.1 of Apr 12, 2026; the repository was pushed to on Dec 25, 2026. | A desktop editor for tiles, collision, events, connections and tilesets. JavaScript plug-ins can read and set squares, collision, height, tilesets and palettes, and add menu actions. The manual describes no function that opens or saves a map. The program's start code reads no arguments of its own. | Lets a person see and draw a map by hand. | Named by the expansion's own install guide; 695 stars on GitHub, which shows use and not contentment. | Its maker opened a request in April 2021 to call it from the command line; it is still open, with one supporting comment and an assignment in Nov 2024. Linux users build it from source. | Good for the owner or a person at a desk, poor for an agent. This repository's tilesets use INCGFX, which Porymap supports from 6.3.1, so an older copy may misread them (inferred from the release note, not tested). A virtual screen program (Xvfb) is on this machine, but running Porymap in it was not tried and would still need clicks to open and save. | ['https://github.com/huderlem/porymap', 'https://github.com/huderlem/porymap/issues/364', 'https://raw.githubusercontent.com/huderlem/porymap/master/src/main.cpp', 'https://huderlem.github.io/porymap/manual/scripting-capabilities.html', 'https://api.github.com/repos/huderlem/porymap/releases?per_page=4', 'https://api.github.com/search/repositories?q=porymap&sort=stars&per_page=40'] |
| 3 | What guides and players say makes a good map | Mapping guides: Compact Mapping by AenaonDogsky (2020, for fan games on RPG Maker), Neti's Natural Mapping Tutorial (PokeCommunity), the PokeCommunity Daily route guide (2017), and the 12-point list inside porymap-mcp. | Compact Mapping: test a bare layout of 5 or 6 ground tiles by walking it, decorate last, build from the middle outwards, avoid square rooms and symmetry, keep two points of interest in view, judge at the size the player sees, and keep Gen 3 maps more compact than Gen 4 maps. The route guide, seen through search: a route should give battles or items. The 12 points include: every dead end pays, paths bend and vary from 1 to 3 squares, connections line up, and 40 to 60% of a town and 50 to 75% of a route can be walked. | Gives a finished map something to be judged by besides taste. | Compact Mapping: 5 of 5 from two reviews. One commenter liked Neti's water and mountain methods. | One commenter felt that Neti's loose trees get in the way of play. On size, posters differ: one advises shorter dungeons and sparse routes, another says better big than small. In another thread a poster says Victory Road feels long through what fills it, not its size. | Suits every type, since maps are shared by all 18. The percentages are one maker's figures without a stated measurement; the 519 maps already in this repository could give real ones for Hoenn. Here a route must also hold grass for the type's picks and need no HM Pokemon, which no guide covers. | ['https://eeveeexpo.com/resources/372/', 'https://eeveeexpo.com/resources/372/reviews', 'https://raw.githubusercontent.com/hugomrts/porymap-mcp/main/.claude/agents/map-design-critic.md', 'https://daily.pokecommunity.com/2017/09/14/fangame-tutorials-mapping-routes', 'https://www.pokecommunity.com/threads/netis-natural-mapping-tutorial.170454/page-2', 'https://www.pokecommunity.com/threads/how-large-of-a-map-is-too-large.347445/page-2', 'https://eeveeexpo.com/posts/85933'] |
| 4 | From a drawn picture to tiles and metatiles | Porytiles by grunt-lucas, a tool. First stable release June 5, 2026; 2.0.0 on Aug 27, 2026; snapshot of Nov 24, 2026. Actively worked on. | A command-line compiler. You give up to three PNG layers (bottom, middle, top) and a list of behaviours; it works out palettes and tiles and writes tiles.png, metatiles.bin, the attributes and the palettes. It can also take in an existing tileset and make the C entries for a new one. | Audit rank 6: everything between a picture and a metatile is manual today. | No user opinions found. The maker says it makes importing or editing tilesets easier. | Several pages of the new manual are placeholders. The quick start says taking in the general Emerald tileset gives errors that must be resolved. The older version could not take animations apart by itself. | Likely fits 1.18.1: it names the expansion, reads include/fieldmap.h (512 tiles, 6 of 13 palettes, 8 tiles a metatile here), fixed the INCGFX form this repository uses, and needs one setting, attribute size 2 for Emerald. Two-layer output is supported, but a square with something on all three layers is an error. Untested here. It turns art into tiles and draws nothing, so rights and quality stay with the art. | ['https://github.com/grunt-lucas/porytiles', 'https://raw.githubusercontent.com/grunt-lucas/porytiles/develop/README.md', 'https://raw.githubusercontent.com/grunt-lucas/porytiles/develop/LICENSE', 'https://raw.githubusercontent.com/grunt-lucas/porytiles/develop/CHANGELOG.md', 'https://api.github.com/repos/grunt-lucas/porytiles/releases?per_page=6', 'https://grunt-lucas.github.io/porytiles-user-docs/quickstart.html', 'https://grunt-lucas.github.io/porytiles-user-docs/configuration.html', 'https://github.com/grunt-lucas/porytiles/wiki/Decompiling-A-Primary-Tileset'] |
| 5 | Ready tilesets shared for this engine | Team Aqua's Asset Repo, The Great Tileset Exchange: 21 finished tilesets, among them volcano, underwater ruins, autumn ruins, snow, sewers and Gen 4 caves. | Folders prepared for pokeemerald with credits. The project's front page says assets are free to use and edit by default unless an asset says otherwise, and asks for credit. | New places without drawing new art. | No player opinion of these sets found. | No licence is named and passing files on is not addressed. The volcano set's credits list dozens of names, including other fan-game teams, so each origin is hard to prove. | Two obstacles. The exchange is meant for three-layer tiles; this game has two layers, so a set must be adapted or the whole game's drawing changed, for which the pret wiki has a method and a conversion script. And this repository is public, so the open question about passing files on matters. The project's own 64 unused FireRed and LeafGreen tilesets and existing Emerald sets avoid this question of a fan artist's permission. | ['https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo', 'https://raw.githubusercontent.com/TeamAquasHideout/Team-Aquas-Asset-Repo/main/README.md', 'https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/The-Great-Tileset-Exchange', 'https://github.com/pret/pokeemerald/wiki/Triple-layer-metatiles'] |
| 6 | A higher-level language for scenes | Poryscript by huderlem, a tool. Latest listed version 3.6.1 of May 31, 2026; pushed to on Dec 29, 2026. | A .pory file is compiled into the .inc file the game already reads. It offers if, while and switch, text written in place, automatic line breaks from a table of letter widths, movement lists in place, and raw blocks of old script. A helper can wrap existing script files. | Audit rank 3 in part: less label and jump bookkeeping per scene, and line breaks by width for hand-written text. | Seen through search: one PokeCommunity poster says complex scripts are written several times faster than in the older XSE style and mistakes are fewer; a Reddit commenter finds it less chunky than the plain language. | One poster calls rewriting the existing scripts a huge ordeal with little reason. No measured saving found. | Can probably live beside hand-written scripts: the build rule only covers files that have a .pory source. That is my reading of the rule, since the manual does not promise it. It does not know the 18 types: the mentor and boss text scripts stay, and would have to keep writing files that no .pory file owns. It neither shows nor tests a scene. An agent gains less from shorter typing than a person does; that is my judgement. | ['https://github.com/huderlem/poryscript', 'https://raw.githubusercontent.com/huderlem/poryscript/master/README.md', 'https://raw.githubusercontent.com/huderlem/poryscript/master/CHANGELOG.md', 'https://www.pokecommunity.com/threads/stop-binary-hacking-its-holding-back-the-entire-community.488749/post-10587332', 'https://red.127.pp.ua/r/PokemonROMhacks/comments/ugjr74/biweekly_questions_thread/i7n5r4b/?context=3'] |
| 7 | One workshop for maps, flags, scripts and trainers | TORCH by eagredev, a tool by one person; 66 commits, pushed to on Nov 12, 2026. | A local web page and terminal program for the expansion, 1.6.0 to the latest by its own words. It has a map canvas with a panel where flags and variables are switched and people appear, move or vanish; a flag browser that finds where flags are used and which are orphaned; a trainer editor for .party files; and checks of names before a build. | Shows who stands where at each story state without playing, and finds unused flags. | No outside opinion found. | Its licence says all rights reserved, no passing on, and no use as the basis of a competing tool. Outside changes are not accepted. | A model for an idea, not a part to take in. Showing a map's people at a given story step suits this game well, because the story steps are already a table. A version here could read that table and use the repository's own map drawer. | ['https://github.com/eagredev/TORCH', 'https://raw.githubusercontent.com/eagredev/TORCH/main/README.md'] |
| 8 | Checking maps and scenes without playing | No public checker found for this engine. Nearest: the expansion's own test system, Porymap's warp warning (5.2.0), TORCH's checks, and poryrom by scotbearss, which tests changes in an emulator. | The expansion's tests can run script commands that do not touch the overworld; its guide says commands such as addobject cannot be tested because the overworld is not loaded. Porymap warns when a warp sits on a square of the wrong kind. | Would find a warp to nowhere or an unreachable item before a 97 to 145 minute story check. | None found. | None found; the gap itself is the finding, from one web search and four GitHub searches of limited depth. | The audit's scratch script compared sizes, warps, labels and connections of all 519 maps in seconds. What is missing is walls and height: a walk over the squares from each entrance. That serves all 18 types at once, as field moves here need only their Badge. The pictures of a scene have no public model either, so the story check's own full-size screenshots are the nearest source. | ['https://rh-hideout.github.io/pokeemerald-expansion/tutorials/how_to_testing_system.html', 'https://huderlem.github.io/porymap/reference/changelog.html', 'https://github.com/scotbearss/poryrom'] |
| 9 | Damage calculators filled with the hack's own trainers | Dynamic Calc for decomps by hzla (pushed to on Dec 31, 2026), its generation scripts for the expansion (Mar 8, 2026), and EKalc by dekzeh; its page speaks of R&B changes, which I read as the hack Run & Bun. | Forks of the public Showdown damage calculator (MIT). Scripts read species, moves and sets out of the expansion's source and write a data file; the calculator is a web page that loads it. | Players of hard hacks see in advance what a boss can do; makers get a document of teams that does not drift from the game. | One Smogon poster describes using the Run & Bun calculator for a Nuzlocke run. No broader opinion found. | Posters report the Run & Bun calculator being offline for a time and a fault in loading saved sets; both posts undated in what I saw. The scripts' maker warns they need repair when a copy differs from the default expansion. | Partly. Here a boss's team changes with the player's type, so one list per boss is wrong: it needs 18, plus the swaps in bosses.h, and the retyped species. The simulator already uses the game's own battle code, so a second calculator adds nothing for balance work. Its value would be a page for players, if the owner wants teams shown at all. The scripts state no licence. | ['https://github.com/hzla/Decomp-Calc-Generation-Scripts', 'https://github.com/hzla/Dynamic-Calc-Decomps', 'https://github.com/dekzeh/calc', 'https://github.com/smogon/damage-calc', 'https://www.smogon.com/forums/posts/10788189'] |
| 10 | Planning levels up to 90 or 100 | No tool found that reads a decompilation's trainers and gives the party's level at each boss. Makers describe hand-made level ladders and play tests. | The general sites compute the experience between two levels. The totals to level 100 differ by growth group: 600,000 (Erratic), 800,000 (Fast), 1,000,000 (Medium Fast), 1,250,000 (Slow) and 1,640,000 (Fluctuating). | Audit rank 5: every proposal about a League at 90 or 95 needs the same sums. | None found. | One forum poster says a level curve is hard to get right without much play testing. | The growth groups matter for one type a run: two families of one type can need totals 2.7 times apart, so a whole roster at 100 is not a multiple of one figure. A script here would have to read the 18 rosters, trainers.party and the experience settings (scaled by level, no split, no trainer bonus, all at the latest generation), and be compared with the levels of real games already on record. | ['https://bulbapedia.bulbagarden.net/wiki/Experience', 'https://www.pokecommunity.com/threads/do-you-think-that-this-level-curve-is-good.442930/latest', 'https://www.pokecommunity.com/threads/whats-the-best-way-to-add-difficulty-pros-cons.444011', 'https://west-games.com/pokemon-level-calculator/'] |
| 11 | Keeping old saves when the save's shape changes | The pret wiki's guide to savefile compatibility, a community guide for pokeemerald. | Keep a copy of the old save structure, put a version number at the front, notice an old save when it loads, and copy field by field into the new structure; the player wakes at the last healing place. | The trainer id limit: raising 864 moves the flags after it, so old saves would be misread. | None found. | The guide itself warns that every changed structure needs its old copy, renumbered ids need tables, and a failed conversion loses the save. | Applies to all types alike. The engine-room audit says there are ways to make room for trainers that leave old saves alone; those would avoid this work, so the guide is the fallback. I did not find how a large hack on this base went past 864. | ['https://github.com/pret/pokeemerald/wiki/How-to-Support-Savefile-Backwards-Compatibility', 'https://github-wiki-see.page/m/pret/pokeemerald/wiki/How-to-create-a-new-regular-trainer-battle'] |

## Could not be read (as handed in)

- {"url": "https://daily.pokecommunity.com/2017/09/14/fangame-tutorials-mapping-routes", "why": "Refused (403). A whole guide on what makes a good route; only a few lines came through search."}
- {"url": "https://daily.pokecommunity.com/2017/10/31/fangame-tutorials-mapping-cities/4", "why": "Refused (403). The matching guide for towns and cities; the part of the topic I have least on."}
- {"url": "https://www.pokecommunity.com/threads/170454", "why": "PokeCommunity refuses automated readers (the round's measurement; I did not try again). Neti's Natural Mapping Tutorial: its example pictures are the point, and none came through search."}
- {"url": "https://www.pokecommunity.com/threads/how-large-of-a-map-is-too-large.347445", "why": "Same refusal. What makers and players say on map size, useful before anyone plans a large dungeon."}
- {"url": "https://www.pokecommunity.com/threads/poryscript-scripting-language-for-the-decompilation-projects.445423/", "why": "Same refusal. The language's own thread, the likeliest place for users' experience over several years."}
- {"url": "https://api.github.com/repos/TeamAquasHideout/Team-Aquas-Asset-Repo/git/trees/main?recursive=1", "why": "Refused (403). The full file list of the art collection; the owner can browse the same folders and pictures on the project's GitHub page to see whether any tileset suits a new place."}

## Not reached (as handed in)

- Whether any of these tools really runs with this repository at 1.18.1: nothing was installed or run, by the task's rule
- How large hacks on this base divide mapping work between people, and how many hours a town, route or dungeon takes: one search gave no figure
- How another hack went past 864 trainers and what it did about old saves
- Public overworld people and trainer portraits with clear rights: only tilesets were looked at
- Dungeon and cave design in depth, and town guides: only general advice was read
- The pictures of the public tilesets, and the credits of all but one of them
- Whether Porymap runs in a virtual screen on this machine
- The rest of TORCH's and poryrom's guides, and the second half of three long GitHub search lists
- Opinions of users on Porytiles, porymap-mcp and TORCH: one search each for the first two found none, and none was made for TORCH
