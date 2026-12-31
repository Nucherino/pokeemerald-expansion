# Sprites research: people's looks, Pokémon pictures, backgrounds, rights

*Paper of the round `ideas-1`, research, seat `art.sprite-artist`. Handed in on Dec 31, 2026, 13:25 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

*Round ideas-1, seat art.sprite-artist, researcher of the team "sprites". No proposals and no tickets. "Direct" means the page was fetched and read through the fetch tool's reading of it; "search" means only a search result's account. No art file was downloaded and no picture was viewed: where I name a sprite file, I saw its name.*

## Short answer

1. **No set was found that covers all twelve mentors and may be used and passed on.**
2. The nearest is in Pokémon Heart & Soul: 16 of 18 mentors on the map, 10 of the 12 without art in battle. No licence stated.
3. The best-worded free source, Team Aqua's Asset Repo, grants use and editing with credit, not passing on in words. I did not find the twelve in what I opened.
4. For weak Pokémon backs and one-frame fronts I found sets, not fixes.
5. Player opinion on the questions asked is very thin. Treat it as unknown.

## 1. The mentors

| Source | Map sprites of the 12 | Battle pictures of the 12 | Terms read |
|---|---|---|---|
| Heart & Soul repository (direct) | 10: all but Clay, Valerie (plus Brock, Blaine, Misty, Erika, Surge, Sabrina) | 10: all but Clay, Valerie | none stated |
| CrystalDust repository (direct) | 3: Falkner, Bugsy, Whitney | not looked at | none stated |
| DiegoWT Unova pack (direct) | Clay (Unova Leaders; DS look) | no | no redistribution; credit |
| Greenphx 64x64 trainers (search) | no | DS-era characters; which of ours not confirmed | not read |
| Team Aqua repository (direct, partly) | none seen by name | none seen by name | use and edit, credit |

Heart & Soul is finished (v2.0.2 in the thread title) and its maker writes of stepping back. Its README credits sprites to Cesare_CBass, AveonTrainer, PurpleZaffre and BatimaTheBat. A third party (the Facets mod) names more artists for its set and says PurpleZaffre's pack is not to be redistributed. Who drew which file is unknown, and "one style" is not verified.

Valerie: only a request thread and fan art outside the GBA manner turned up.

**For 18 types:** six have official art in the files already, ten could have a Heart & Soul reference, two have nothing. Any plan that uses outside art has to say what Ground and Fairy get, or the types are treated unequally.

Three ways a later proposal could take (not proposals):
- ask the Heart & Soul artists, and draw or commission Clay and Valerie (usual practice);
- make all 18 from stock the game already holds (recolour or re-cast by script), so none depends on a permission (my best fit for this team, though it cannot make a new face);
- keep the sprites and lean on the name in the text.

The audit's Water-mentor fault (the swimmer in water) is a fault fix and needs none of this.

## 2. Telling people apart

- This game's mentor lines already begin "BROCK: ", "WHITNEY: ". The engine has a speaker name box (`setspeaker`, `include/config/name_box.h`); I found no use of it in the monotype scripts.
- Pokémon Odyssey has dialogue portraits for some characters (a guide, search).
- Heart & Soul updated some overworld sprites to match their battle pictures (its release notes).
- **What players say:** nothing found, neither praise nor complaint, on portraits, mugshots, name boxes or companion sprites.

On mixing art: one commenter on an early Unbound alpha told the maker to pick one style (search; one case, old). Heart & Soul's notes include palette fixes, such as Blue's. I found no maker's write-up on FireRed and Emerald palettes. In our engine, dynamic overworld palettes exist in the code; whether they cover busy Hoenn maps with extra Kanto sprites is not checked.

## 3. Pokémon pictures

- The base project credits three community sets and icons "ripped from Pokemon Gaia". Search shows credit rules for the DS-style Gen VI and Gen VII+ threads. I did not read any thread directly, did not find the Sugimori thread's terms, and did not find Gaia's.
- Chaos Rush's GBA-style 64x64 resource asks for front, back and second frame per species (search). It is the first place to look for other backs.
- Smogon's project covers Generation 8 and later and says its sprites are "free for non-profit use", with credit (direct). Its sizes are not the GBA's, and the first post says nothing of backs.
- **Not found:** a named replacement back for any of the seven weak ones; a ready GBA-format set of second frames for Generation 9.

So the likely routes are small pixel touches by script on the few backs, or an artist. A second frame for 185 reachable entries is drawing work, not an import I can point to.

## 4. One look across generations

- Emerald Seaglass and Lazarus (Nemo622) redraw toward one Game Boy Color manner. A blog and a RetroAchievements reviewer praise it (search, one each). This is a whole-game redraw, not an option for this team.
- Unbound: praise for graphics on its release thread, one old complaint about mixing on the alpha.
- Gaia, Sors: nothing usable on sprites.
- Heart & Soul: players praise followers and the look on handhelds (search). No sprite complaint found.
- Cut-off backs: nothing found anywhere. Not evidence that players do not mind.

## 5. Backgrounds, legendaries, admins

- Heart & Soul fixed "Hoenn box legendary battle backgrounds" and added a sunrise and sunset palette of a background (release notes).
- The Team Aqua repository has background folders: CFRU, Chairry, Leob0505, PurrfectDoodle, RavePossum, Ruki, ShinyDragonHunter (Rayquaza). Per-folder terms not read.
- No player praise or complaint found.
- An idea of mine, seen in no hack: a type-coloured palette of an existing background for the legendary and the guardians would serve 18 types by one script. It is new art and waits for the owner.
- Admins: Heart & Soul's Magma folder shows grunts and Maxie only. I found no confirmed hack or set with own map sprites for Tabitha, Shelly or Matt.

## 6. Permission and credit

- The usual rule is credit, to the artist or the thread.
- Common limits: the pack may not be redistributed; non-profit only. A public repository that holds a converted sprite is a form of passing it on, so "free to use" alone is not enough under this project's rule.
- Removal on request exists as practice: Infinite Fusion set up automatic deletion of sprites on an artist's request, after artists objected to AI-written Pokédex text (search). This project is built with AI agents; an artist asked for permission should be told, and may refuse for that reason.
- I found no case of a GBA hack's art taken down for lack of permission. That is one search, not a survey.

## What the evidence does not show

- No picture was seen, so nothing here says any sprite is good, matches Hoenn's, or fits the palette slots.
- Folder listings were often cut off: "not seen" is not "not there".
- The player voices number a handful of single comments.
- No ROM space figure was found for any added art.

## For the owner to open in their own browser

1. The Heart & Soul thread: may its Leader sprites be reused, and who drew them?
2. The 64x64 trainer thread (463927): is Clay in it?
3. The three sprite threads and Gaia's thread that the base credits: their terms.
4. The Team Aqua repository's file search for the twelve names.

## The findings in one table

| # | feature | hack | how_it_works | problem_it_solves | praise | complaints | fit | sources |
|---|---|---|---|---|---|---|---|---|
| 1 | Own map sprite for each known Leader: one repository holds 16 of this game's 18 mentors | Pokémon Heart & Soul (Lil Dill and team). Finished (thread title says v2.0.2 is out); the maker writes they plan to step back after post-release fixes and that a port to pokeemerald-expansion is under way. | graphics/object_events/pics/people/gym_leaders holds files for Whitney, Chuck, Falkner, Janine, Bugsy, Morty, Jasmine, Pryce, Clair, Brock, Blaine, Misty, Erika, Surge and Sabrina; elite_four holds karen. Clay and Valerie are not there. | The audit's finding that no mentor has a look of their own (generic townsperson sprites on 9 to 53 map objects). | Search only: players praise the overworld Pokémon and the look on handhelds. Nothing found on the Leaders' sprites. | None found about these sprites. | Right shape for one mentor a run and a pokeemerald base, and would treat 16 types alike. Better here only if all 18 end level, so Clay and Valerie need an answer too. Blocked on rights: no licence stated; several artists; which artist drew which file is unknown. Pictures not viewed, so one style, size and palette fit are not verified. | ['https://github.com/PokemonHnS-Development/pokemonHnS/tree/main/graphics/object_events/pics/people/gym_leaders', 'https://github.com/PokemonHnS-Development/pokemonHnS/tree/main/graphics/object_events/pics/people/elite_four', 'https://raw.githubusercontent.com/PokemonHnS-Development/pokemonHnS/main/README.md', 'https://github.com/PokemonHnS-Development/pokemonHnS', 'https://www.pokecommunity.com/threads/heart-soul-completed-johto-gba-decomp-hack-v2-0-2-out-now.538287/'] |
| 2 | Own battle picture per Leader, with the map sprite brought to match it | Pokémon Heart & Soul (as above) | graphics/trainers/front_pics holds leader_whitney, chuck, falkner, bugsy, morty, jasmine, pryce, clair, janine and elite_four_karen (the listing was cut off). Release v1.2.1: 'Updated some trainer overworld sprites to match their battle pics'. | A person looking different on the map and in battle; 12 mentors with no battle picture in this game's files. | None found. | None found. That the maker fixed the mismatch shows the maker cared, not that players complained. | A mentor here fights nothing in person (the practice fight is against a Pokémon), so a battle picture has a use only with a portrait, mugshot or new scene. Rights as above: reference only. | ['https://github.com/PokemonHnS-Development/pokemonHnS/tree/main/graphics/trainers/front_pics', 'https://github.com/PokemonHnS-Development/pokemonHnS/releases'] |
| 3 | Team-drawn Johto Leader map sprites, partly done | CrystalDust (Sierraffinity's repository). A Crystal demake on pokeemerald; not finished as far as the thread title says (public alpha); current activity not shown. | Its gym_leaders folder shows bugsy, falkner and whitney among this game's twelve (plus Hoenn Leaders). | Same as above, for 3 of the 12 only. | None found. | None found. | Too partial to treat types alike; no licence stated. | ['https://github.com/Sierraffinity/CrystalDust', 'https://github.com/Sierraffinity/CrystalDust/tree/master/graphics/object_events/pics/people/gym_leaders'] |
| 4 | A shared asset repository for Gen 3 decomp hacks, foldered by artist, with a default use-and-edit rule | Team Aqua's Asset Repo (a community resource, not a hack) | README: 'All assets are both free to use and edit by default', except where an author says otherwise; the original creator is credited. Folders include Overworld Trainer Sprites (35 artist folders shown), Trainer Front Sprites (29 shown), Battle Backgrounds (7 shown), Pokemon (icons, redesigns, regionals, new Megas). | A source of art whose use and editing are stated in words. | None looked for. | None looked for. | The best-licensed place found to look. No folder or file name seen there names any of the twelve mentors, but most folders were not opened. The top level of Pokemon shows no back-sprite or second-frame folder. Passing on inside a patch is not said in words. | ['https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo', 'https://raw.githubusercontent.com/TeamAquasHideout/Team-Aquas-Asset-Repo/main/README.md', 'https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo/tree/main/Overworld%20Trainer%20Sprites', 'https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo/tree/main/Trainer%20Front%20Sprites', 'https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo/tree/main/Pokemon'] |
| 5 | Clay and Valerie are the gap | DiegoWT's Unova overworld pack (a resource); no hack found with either in GBA style | DiegoWT's 'Gen 5 Characters in Gen 4 OW style 2.0' covers Unova's Leaders, in the DS look, with 'Please do not redistribute this resource anywhere' and credit asked. A converted 64x64 battle-sprite thread covers Black/White characters and may hold Clay (not confirmed). For Valerie only a request thread and non-GBA fan art turned up. | Completing the set of twelve. | None found. | One fan project wrote that such packs' sprites were not equal in style and it adapted them (search only, project not identified; no source row). | Two types (Ground, Fairy) would stay generic unless someone draws for them, the mentor is re-cast, or all mentors are made from stock the same way. | ['https://eeveeexpo.com/resources/370/', 'https://www.pokecommunity.com/threads/gba-64x64-16-colour-trainer-sprites.463927/', 'https://www.pokecommunity.com/threads/im-looking-for-gen-iii-rsefrlg-styled-pok%C3%A9mon-sprites-of-xy-based-trainers.542162/'] |
| 6 | Naming who speaks: speaker name box and dialogue portraits | Pokémon Odyssey (PacoScarso; complete per its thread in the round's earlier sources) has portraits for some NPCs and main characters. The name box is a feature of this game's own engine. | Read in the repository: include/config/name_box.h and the setspeaker macro exist; the monotype scripts call setspeaker nowhere and write 'BROCK: ', 'WHITNEY: ' inside the text box. No portrait system was checked in the engine. | Knowing who talks when the map sprite is generic. | None found in player words. | None found. The one search returned no player opinion on portraits. | A name box needs no art and works for 18 types by one rule, but the text already names the mentor, so it adds emphasis more than information. A portrait needs 18 pictures in one style, which is the same rights gap. Either is a screen change: the owner's yes. | ['https://www.pokemoncoders.com/pokemon-odyssey/'] |
| 7 | One drawing manner: players notice mixtures | Pokémon Unbound (Skeli; completed), an early alpha thread | A commenter on the alpha called the mixed Gen 6 and battle sprites bad and told the maker to pick one style; the search says the maker answered with new overworlds and promised new battle sprites. | Clashing art when sources are combined. | Search only: a player on the release thread says the mapping, graphics and sprites match the region. | One commenter, years old, about an alpha. Not evidence about the finished game. | A warning for mixing mentor art from several sets, or Kanto map sprites beside Hoenn ones. One case only. | ['https://pokecommunity.com/showthread.php?t=349049', 'https://www.pokecommunity.com/showthread.php?t=382178'] |
| 8 | Whole-game redraw in one older style | Emerald Seaglass and Lazarus (Nemo622). Seaglass released 2024; Lazarus released with a v2.0 update since (GBAtemp headline). Current activity not checked. | Newer species are redrawn in a Game Boy Color manner to sit with the Gen 1 and 2 art; Seaglass credits outside artists for many. | One look across generations. | A blog calls the redrawn newer Pokémon lovely; a RetroAchievements reviewer prefers newer Pokémon as pixel art and calls Lazarus stylistically a favourite (both search only). | No sprite complaint found. That is a gap in the search, not proof there is none. | Poor fit: this game has about 1,044 reachable entries on one sheet set; redrawing them is beyond the team. It supports fixing the few weak pictures in the manner already used. | ['https://bupigeon.bearblog.dev/emerald-tinted-glasses/', 'https://retroachievements.org/game/34108'] |
| 9 | Battle backgrounds of one's own: legendary and time-of-day variants | Pokémon Heart & Soul; the Team Aqua repository's Battle Backgrounds folders | HnS release notes: 'Fixed Hoenn box legendary battle backgrounds' and 'Added a unique battle background palette for Sunrise/Sunset' (a palette swap, no new picture). The repository lists folders CFRU, Chairry, Leob0505, PurrfectDoodle, RavePossum, Ruki, ShinyDragonHunter (a Rayquaza battle). | Audit finding 8: a type's legendary, guardians and the Totem use the ground's background. | None found. | None found. | A palette of the run's type over an existing background would serve all 18 types by one rule with one script. It is my idea, not seen in a hack, and it is new art in the sense of the owner's yes. HnS states no licence. | ['https://github.com/PokemonHnS-Development/pokemonHnS/releases', 'https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo/tree/main/Battle%20Backgrounds'] |
| 10 | Community sets for backs and second frames | Resources used by many hacks: GBA-style 64x64 (Chaos Rush), DS-style 64x64 threads, Smogon Sprite Project | The GBA-style resource asks for front, back and second frame per Pokémon. The DS-style Gen VII+ repository asks that contributors be credited. Smogon's project covers Generation 8 and beyond and says 'these sprites are free for non-profit use' and free while the spriter or project is credited; its first post says nothing of back sprites. | Weak backs (Rookidee, Garganacl, Rotom Wash, Mega Manectric, Swinub, Spheal, Solosis) and 185 reachable one-frame fronts. | None found. | None found. | No replacement picture was found or confirmed for any of the seven named backs, and no ready GBA-format second-frame set for Gen 9. The base already draws on these threads, so another set may hold the same pictures. A few small touches by script are likelier than an import. | ['https://www.pokecommunity.com/threads/the-gba-style-64x64-pok%C3%A9mon-sprite-resource.397576/', 'https://www.pokecommunity.com/threads/ds-style-gen-vii-and-beyond-pok%C3%A9mon-sprite-repository-in-64x64.368703/', 'https://www.pokecommunity.com/threads/gen-vi-ds-style-64x64-pokemon-sprite-resource.314422/', 'https://www.pokecommunity.com/threads/the-ds-style-64x64-pok%C3%A9mon-sprite-resource-completed.267728/', 'https://www.smogon.com/forums/threads/smogon-sprite-project.3647722/'] |
| 11 | How permission and credit are handled for fan art | Resource threads and packs; Pokémon Infinite Fusion for removal on request | Usual terms: credit the artist or the thread. Common limits: no redistribution of the pack (DiegoWT; PurpleZaffre as relayed by Facets), non-profit only (Smogon). Infinite Fusion, after artists objected to AI-written Pokédex text, removed it and set up automatic deletion of sprites on an artist's request (search only). | Knowing what may go into a public repository and a patch. | None. | The Infinite Fusion case was artists objecting to generative AI, not to art use. It matters here because the project is built with AI agents: an artist may refuse on that ground. | Ask each artist before use, saying the project is AI-assisted; keep a per-piece credit line; be able to remove a piece. No takedown of a GBA hack's art over permission was found. | ['https://bulbapedia.bulbagarden.net/wiki/Pokemon_Infinite_Fusion', 'https://eeveeexpo.com/resources/370/', 'https://github.com/poooooby/facets', 'https://www.smogon.com/forums/threads/smogon-sprite-project.3647722/'] |

## Could not be read (as handed in)

- {"url": "https://www.pokecommunity.com/threads/heart-soul-completed-johto-gba-decomp-hack-v2-0-2-out-now.538287/", "why": "Search only (the site refuses automated readers). It may state whether Heart & Soul's Leader sprites may be reused and who drew them."}
- {"url": "https://www.pokecommunity.com/threads/gba-64x64-16-colour-trainer-sprites.463927/", "why": "Search only. Its list shows which of the twelve have a GBA battle picture, Clay above all, and its terms."}
- {"url": "https://www.pokecommunity.com/threads/the-gba-style-64x64-pok%C3%A9mon-sprite-resource.397576/", "why": "Search only. It may hold other backs and second frames for weak pictures, with contributor credits."}
- {"url": "https://www.pokecommunity.com/threads/ds-style-gen-vii-and-beyond-pok%C3%A9mon-sprite-repository-in-64x64.368703/", "why": "Search only. Its first post and credit sheet say who drew the Gen 7 to 9 pictures the game ships."}
- {"url": "https://www.pokecommunity.com/showthread.php?t=336945", "why": "Not opened. One of the three sets the base project credits; its terms bear on a public patch."}
- {"url": "https://www.pokecommunity.com/showthread.php?t=326118", "why": "Not opened. Gaia's thread: the only place to learn whether its icons may be used."}
- {"url": "https://www.pokecommunity.com/threads/platinum-ow-trainer-sprite-pack-for-pokeemerald-pokefirered.537257/", "why": "Not opened. A recent overworld pack made for pokeemerald that may hold mentors."}
- {"url": "https://api.github.com/repos/TeamAquasHideout/Team-Aquas-Asset-Repo/git/trees/main?recursive=1", "why": "Refused (403). A full file list would show at once whether any of the twelve is in the asset repository; the owner can use the repository's file search."}
- {"url": "https://www.spriters-resource.com/page/faq", "why": "Refused (403). Its use rules bear on any pack built from ripped DS sprites."}

## Not reached (as handed in)

- Sprite or still-picture reception of Pokémon Gaia and Pokémon Sors: searches returned nothing usable
- Player opinion on Lazarus, Unbound or others about cut-off backs or one-frame fronts: nothing found, no thread read
- Most artist folders in Team Aqua's Asset Repo (Overworld Trainer Sprites, Trainer Front Sprites), and each folder's own terms
- Replacement back pictures for Rookidee, Garganacl, Rotom Wash, Mega Manectric, Swinub, Spheal and Solosis: no specific one found
- A GBA-format set of second front frames for Generations 8 and 9, and its ROM cost in other hacks
- Hacks that give villain admins or guardians their own map look: none confirmed
- Makers' own reports on mixing FireRed and Emerald palettes: only one Heart & Soul palette fix seen
- Icon sets for Gen 9
- Whether any hack draws backs larger than 64x64
