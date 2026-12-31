# Research: screens for a longer game (team ui), round `ideas-1`

*Paper of the round `ideas-1`, research, seat `art.art-director`, by a stand-in (this seat's own model was not available on that day; the seat's next holder may answer it). Handed in on Dec 31, 2026, 13:25 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

*This paper is by a stand-in on the opus family for the seat's own model. It is research, not a proposal.*

## How far to trust this

- "Read" means I fetched the page. The reader gives a summary with quotes, not the raw page. "Search" means I saw only what a web search returned.
- PokéCommunity, Reborn Evolved and RetroAchievements refuse an automated reader, so **most player views here are search excerpts**. For long threads the exact page is sometimes uncertain; the source rows say where.
- The numbers are small, usually one to four voices a topic. "I found none" means a few searches found none.
- "Here" means this game. I checked those points by searching its code. I ran nothing.

## 1. Quest logs

**The best documented model is Pokémon Unbound's mission log.** psf rebuilt it for Emerald's source, starting from ghoulslash's quest menu (read: [wiki](https://github.com/PokemonSanFran/pokeemerald/wiki/Unbound-Quest-Menu)). Belle (lienne) ported it to pokeemerald-expansion ([wiki](https://github.com/lienne/pokeemerald-expansion/wiki/Unbound-Quest-Menu)). It has:

- parent quests with children
- a state of its own for "done, reward not yet collected"
- a filter by state (R), sorting by name (START) and favourites that stay on top (SELECT)
- a place name for each entry
- a cost of 25 bytes in the save for 30 parents and 30 children

An addition by RubyRaven6 lets an entry's text, place and icon change as the quest moves on.

**What players say**

| View | Where | How read |
|---|---|---|
| The log is "a thoughtful touch" | [review of Unbound](https://animecollective.com/pokemon-unbound-review/) | read |
| A log was missed | [review of Gaia](https://animecollective.com/pokemon-gaia-review/), same site | read |
| Needs a better list, with completed quests | [Lazarus comments](https://retroachievements.org/game/34108/comments) | search |
| Useful for people who come back after a break | [Rejuvenation blog](https://www.rebornevo.com/rejuvdev/records/progress-transparencyquest-overhaul-patreon-post-r10/) | search |
| A list turns play into ticking boxes | [Rejuvenation thread](https://www.rebornevo.com/forums/topic/56215-rejuvenations-quest-system-is-severely-flawed-heres-why/) | search |

**Rejuvenation is the useful story**, because its log was rebuilt after complaints. Quests used to be taken, dropped and paid out at one Help Center. Version 13.5 lets them start where the person stands, and lists active, completed and expired quests apart ([blog](https://www.rebornevo.com/rejuvdev/records/135-update-new-ui-gdc-update-help-wanted-r50/), search). One player then found the log naming the wrong person for a reward.

**What this means here**

- The audit's flat list could become parents (chapters) and children (steps), with finished chapters folded away. **None of the logs I read about groups by chapter: this is my inference.**
- The page already has its own look, so the idea is worth more than the code.
- Two rules follow from the complaints: the person repeats the direction when asked again, and the log and the person say the same.
- I found no example of a log that marks a *changed* entry again. The owner kept NEW as it is (UI-012).

## 2. The next step, and the map

**Words on the pause screen.** Unbound players say the next objective stands at the top of the pause screen as well as in the log ([thread](https://www.pokecommunity.com/showthread.php?p=10543444), search). The usual answer to a lost player is to check the log and the Town Map together. This game has the words already, two presses away.

**A mark on the map.** One fan guide says Unbound marks main missions on its map ([guide](https://thatvideogameblog.com/pokemon-unbound/), read). I did not find the maker saying so. The Emerald port only names the place.

**Praise or hand-holding?** I found no hack player calling a map mark hand-holding. The nearest complaint, on Rejuvenation, is about people having to name an exact place. In the official Scarlet and Violet, one essayist missed the *level* of each goal and used an outside map for it (search).

**What would be different from UI-021**

1. A campaign with chapters has more places between two Badges.
2. Two goals may be open at once.
3. New places are off the Emerald route that a returning player remembers.

A middle way exists: help on request. In Scarlet and Violet a Center clerk names and marks the next place when asked (search). Here that could be the open quest entry. The evidence does not show that words alone fail.

## 3. A roster of 20 to 50 of one type

**A PC from anywhere is common and praised.** (All search, except the branch list.)

- Elite Redux has one, so the party can change without a Center.
- HeartGold Generations opens it with L.
- Super Emerald's L menu holds PC, Auto Run, Repel and Fly.
- A Platinum Redux player loves it, and a Platinum Unlocked player asks for one.
- montmoguri's branch opens the PC with R from the party screen ([list](https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches), read).

I found no complaint against the feature itself. "Too easy" was said of whole hacks.

**This game is nearer to it than the audit says.** The base has a Box Link item with its use function and script (`app/src/item_use.c`, `app/data/scripts/pc.inc`). I found no script that gives it to the player. Nobody has tested it here, nor whether the type rule holds when it is used outside a Center. Where it may be used (Gyms, dungeons, between League fights) is a balance question for the owner.

**The box panel and TMs.** montmoguri also redrew the whole PC with an information panel ([page](https://github.com/montmoguri/pokeemerald-expansion/wiki/Sword-&-Shield-Storage-System), read). The text does not say what the panel shows. TheXaman's TM Case greys out party members who cannot learn a move (search).

**Two gaps in what I found:** no Gen 3 hack that shows which *boxed* Pokémon learn a TM, and none that gives experience to the box. The first is a chance to be better here than elsewhere, because this game's TM pocket already does it well for the party.

**Complaints about boxes** in the official games: cycling through boxes one by one is a chore, and a list of boxes was missed ([VideoGamer](https://www.videogamer.com/news/pokemon-scarlet-and-violet-community-pleads-for-fix-to-terrible-box-management-system/), read).

**On UI-004** (types in the box were declined): with a large bench of one type, the shared type says nothing and the second type is what tells them apart.

## 4. A larger cast

| Means | What exists | What players say |
|---|---|---|
| Name box | in the engine: mudskipper13 after Tustin2121 ([guide](https://github.com/rh-hideout/pokeemerald-expansion/blob/master/docs/tutorials/how_to_namebox.md), read) | nothing found |
| Portraits in scenes | Mudskip's Field Mugshot branch | "eye candy" (Radiant White); an older framed kind looked unprofessional to some (search) |
| Face and place in the log | Unbound, late in its postgame ([wiki](https://unboundwiki.com/walkthrough/part-40/), read) | nothing found |
| Page of people met | found in no hack | nothing found |
| Story journal | Odyssey's "Story Log" item; Elysium's simple quest log (search) | nothing on the item's worth |
| Log of spoken lines | a mod for Rejuvenation, a PC game (search) | replies not read |

- The name box is the cheapest step and works for all types. Its command also takes a pointer to text, so the mentor's name can probably follow the type (not tested).
- Portraits need art for 18 mentors and the cast. The 64x64 trainer pictures in the game are the cheap way (my inference).
- A journal of two or three lines per finished chapter needs only the chapter reached. Pokémon: Fissures gives forgetting as the reason for its Logbook (search).

## 5. The move menu and knowing the boss (report only)

- One Smogon request for an effectiveness mark was approved, and nobody opposed it in the posts I read ([thread](https://smogon.com/forums/threads/add-some-indicator-of-move-effectiveness-successfulness-when-selecting-a-move.3667894)). It asks for x4 apart from x2.
- Elite Redux shows power, accuracy and contact on L (search). Modern Emerald has a move page on START ([README](https://github.com/resetes12/pokeemerald), read). This game has its own move page on L.
- I found no hack that shows the effect of all four moves at once.
- Flash1Lucky's branch changes the shown power by ability and item.

**Nothing here is a new reason to reopen UI-020.**

Before a boss, players rely on outside documents (Radical Red, Run & Bun). One commenter complained when a hack had none. I found no hack that tells the Leader's team inside the game. **The mentor's advice here already does more than that**, and is worth saying aloud as a strength.

## 6. Shortcuts

No source counts presses. "Here" is from the audit and the code.

| Shortcut | Elsewhere | Here |
|---|---|---|
| Swap two in the party | SELECT (Modern Emerald, Heart & Soul) | not present; changing the lead takes 11 presses |
| Fly | in a menu on R (Re:Emerald) or L (Super Emerald) | 6 presses plus map steps; Fly from the PokéNav map is behind a flag set to 0 |
| Portable heal | PokeVial, a few charges (Radical Red) | not found in the scripts I searched; a balance question |
| Several items on one button | a list on SELECT (iriv24 after TheXaman) | one registered item |
| Last Ball | R (Re:Emerald) | R |

Only the PokeVial came with players' praise: "very useful for dungeons and gauntlets" (Smogon, search). The other rows are makers' lists.

## 7. What exists in public, and on what terms

| Piece | Maker | Base | Terms read |
|---|---|---|---|
| Quest menu | psf | Emerald | credits listed; no licence |
| Quest menu with changing quests | Belle (lienne) | expansion 1.17 | credit all creators; no licence |
| Quest icons over people | Belle (lienne) | expansion | no licence; artist not named |
| PC from the party | montmoguri | expansion 1.14.2 | credit all creators; no licence |
| Sword and Shield style PC | montmoguri | expansion 1.15.2 | the same |
| Field mugshots | Mudskip | Emerald, expansion 1.10 | none seen; not checked |
| Registered items list | iriv24, TheXaman | expansion 1.10 | credit asked; read in a list only |
| Moving move numbers | Flash1Lucky | expansion 1.14 | none seen; not checked |
| Name box, Box Link | RHH and contributors | already in this game | credit RHH |

**No interface branch I read states a licence**, so under the round's rule each is a reference only until its maker says yes. Team Aqua's asset collection says its assets are "free to use and edit by default" but does not mention passing them on.

## 8. What stands out for the leads

1. **Strongest evidence:** a log that shows what is done, and a PC from anywhere. Several hacks have each, and players praise or ask for them.
2. **Cheap to try because the base has it:** the name box, the Box Link, Fly from the PokéNav map. None was tested here.
3. **Open ground:** TM fit for boxed Pokémon, a page of people met, a log grouped by chapter. I found no example, so there is no proof that players want them either.
4. **Weak evidence:** a goal mark on the map. One guide praises it and nobody was found against it.

## 9. Not shown

- Whether a person playing *this* game misses any of this. Round 4's wishes came from AI players.
- What any feature costs in this code.
- Reddit's view: only mirrors of it came up in searches, and I opened none.

## The findings in one table

| # | feature | hack | how_it_works | problem_it_solves | praise | complaints | fit | sources |
|---|---|---|---|---|---|---|---|---|
| 1 | A mission log with states, filters, favourites and child quests | Pokémon Unbound by Skeli (complete, version 2.1.1.1); rebuilt for Emerald's source by psf from ghoulslash's quest menu, then ported to pokeemerald-expansion by Belle (lienne) | In the port a quest can have children (subquests: locked or complete). Parent quests have a separate state for 'done, reward not yet collected'. R cycles a filter by state, START sorts by name, SELECT makes a favourite that turns green and stays on top. Each entry has a map name: where to start, or for a child where to complete it. The page gives 25 bytes in SaveBlock2 for 30 parents and 30 children, and room for about 100 parents and 168 children. Belle's version adds RubyRaven6's 'Complex Quests' (text, place and icon that change as a quest moves on). In Unbound itself the log also counts things found, and missions not yet taken show as question marks. | A flat list that cannot carry many entries; not seeing what is done; forgetting tasks. Pokémon: Fissures gives forgetting as the reason for its Logbook. | One reviewer: the log is 'a thoughtful touch that significantly enhances the RPG experience'. The same site missed one in Gaia. One Rejuvenation player calls a log useful for people who come back after a break. | In Lazarus a player asks for a better quest list that shows completed quests, and another answers that there is none. One user of the older ghoulslash menu complained that it keeps only one active quest. In a thread for makers, one voice found a start-menu line too much for optional quests and preferred a key item. | Good. Parent and child would answer the audit's flat list: a chapter as parent, its steps as children, finished chapters folded away. That use is my inference; no log I read about groups by chapter. To be better here: the steps speak in the player's type (mentor, guardian, legendary), the current chapter opens first, and a changed entry is marked again. The owner kept NEW as it is (UI-012), so that last point needs a new reason. The project's own page has its look, so the idea is worth more than the code. The save cost must be checked: the seen marks hold 32 ids and 23 are used. | ['https://github.com/PokemonSanFran/pokeemerald/wiki/Unbound-Quest-Menu', 'https://github.com/lienne/pokeemerald-expansion/wiki/Unbound-Quest-Menu', 'https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches', 'https://animecollective.com/pokemon-unbound-review/', 'https://animecollective.com/pokemon-gaia-review/', 'https://retroachievements.org/game/34108/comments', 'https://www.pokecommunity.com/posts/10805296/', 'https://unboundwiki.com/walkthrough/part-40/', 'https://www.pokecommunity.com/threads/pokefirered-pokeemerald-quest-menu.434462/', 'https://www.pokecommunity.com/threads/quest-system.390875/', 'https://www.pokecommunity.com/showthread.php?t=345166', 'https://www.rebornevo.com/rejuvdev/records/progress-transparencyquest-overhaul-patreon-post-r10/'] |
| 2 | The current goal in words where the player already looks: the pause screen | Pokémon Unbound (complete) | By players' posts the next objective stands at the top of the pause screen and again in the mission log, under a main mission called 'A Hero's/Heroine's Journey'. I read this through search only. | Not knowing where to go after a break, without opening a second page. | Used as the standard answer to lost players: check the mission log and the Town Map, 'the two combined almost always help you'. | None found about the line. Several posts explain where the log is, which suggests it was hard to find. | Good, and light. The game already has Next Step in words, two presses away (START, SELECT). One line in the start menu would bring it to one press. The line must fit beside the menu on 240x160 and be short for all 18 types. It is a new element, so the owner sees pictures first. | ['https://www.pokecommunity.com/showthread.php?p=10543444', 'https://www.pokecommunity.com/threads/pok%C3%A9mon-unbound-completed.382178/page-59'] |
| 3 | The goal or main mission marked on the map | Pokémon Unbound (complete), by a fan guide; compared with the official Scarlet and Violet | The guide says Unbound marks main missions on the map. I did not find the maker saying so. The Emerald port of its quest menu only names a map in words. In Scarlet and Violet a Pokémon Center clerk names the next recommended place on request and marks it on the map. | Knowing the name of a place but not where it lies. | The guide calls it 'ease of access'. A Nintendo Life writer says that even with everything marked you still find things by chance. | I found no hack player who calls a map mark hand-holding. What Scarlet and Violet's critics miss is the level of each goal: one essayist used an outside map that listed levels. | Declined once (UI-021). Different in a campaign with chapters: more places between Badges, perhaps two open goals at once, and places off the known Emerald route, where a returning player's memory does not help. The middle way seen is help on request: from the open quest entry, or from the Center. Nothing found shows that players need more than the words this game already has. | ['https://thatvideogameblog.com/pokemon-unbound/', 'https://primagames.com/tips/how-to-know-where-to-go-next-in-pokemon-scarlet-and-violet', 'https://sam-grant.squarespace.com/blog/the-paldea-problem', 'https://www.nintendolife.com/features/soapbox-how-to-improve-pokemon-scarlet-and-violets-open-world', 'https://github.com/PokemonSanFran/pokeemerald/wiki/Unbound-Quest-Menu'] |
| 4 | A quest list rebuilt after complaints | Pokémon Rejuvenation (PC fan game; version 13.5 is the one described; whether it is finished was not checked) | Before: quests were taken at, dropped at and paid out at a Help Center, one at a time. In 13.5 a request starts where the person stands; it goes into a menu that lists active, completed and expired quests apart, with what to do and the reward. | Walking back to one building; forgetting who asked for what. | In the older thread some defended the central place: in a large game one forgets where a person stands. One player welcomed the log for people who take a break. | The long critique: a list turns play into ticking boxes, everyone must name an exact place, and some people do not repeat the direction when asked again. After 13.5 one player found the log naming the wrong person for a reward. | The lesson suits any type: the person repeats the direction, the log says the same thing, and the log is right about who pays. This hack has one source for Next Step already. With chapters, a test that each step has an entry and a place would keep it true. | ['https://www.rebornevo.com/forums/topic/56215-rejuvenations-quest-system-is-severely-flawed-heres-why/', 'https://www.rebornevo.com/rejuvdev/records/135-update-new-ui-gdc-update-help-wanted-r50/', 'https://www.rebornevo.com/forums/topic/65936-135-mareep-location/', 'https://www.rebornevo.com/rejuvdev/records/progress-transparencyquest-overhaul-patreon-post-r10/'] |
| 5 | The PC from anywhere | Elite Redux (2.65 beta), Pokémon HeartGold Generations (DS, 2.0), Platinum Redux (DS), Super Emerald; as a branch: Party Menu PC Access by montmoguri | One button or a key item opens the boxes in the field. HeartGold Generations: L. Super Emerald: L opens a small menu with PC boxes, Auto Run, Infinite Repel and Fly. The branch: R in the party screen opens the PC's Move Pokémon mode. | The walk to a Center to change one team member. | Elite Redux's thread: no need to go back to a Center just to change the party. A Platinum Redux player loves 'pokevial, portable PC, all that'. A Platinum Unlocked player asks for one. On Radical Red, one commenter said a PokeVial with a few charges plus a portable PC would solve most complaints. | None found against the feature itself. 'Too easy' was said of whole hacks. Bugs: one FireRed hack's portable PC fails after long emulator sessions; one player found the PC only late in the game. | Very good: one type a run means a deep bench and few answers in the party. The audit estimates about 15 presses for a swap after reaching a Center. The base already has the item (Box Link), its use function and its script; a search of the game's scripts found nothing that gives it. Not tested. To be decided: from which Badge, and whether it is closed in Gyms, dungeons and the League, since a free change between two fights alters balance. The rule that only the type stays in the party must hold there too. | ['https://www.pokecommunity.com/threads/pok%C3%A9mon-elite-redux-v2-65-beta-complete-%E2%80%94-unique-multi-ability-difficulty-hack.499227/', 'https://pokehackzone.com/hacks/elite-redux', 'https://www.pokecommunity.com/threads/pok%C3%A9mon-heartgold-generations-v2-0.537551/page-19', 'https://www.pokecommunity.com/threads/pok%C3%A9mon-platinum-redux.525725/page-2', 'https://pokecommunity.com/threads/platinum-unlocked-v1-3-demo-1-updated-21-02-25.530747/page-2', 'https://www.pokecommunity.com/threads/pok%C3%A9mon-super-emerald-gba-an-adventure-across-hoenn-johto-kanto-the-sevii-islands-and-sinnoh.544663/', 'https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches', 'https://github.com/montmoguri/pokeemerald-expansion/tree/party_menu_pc_access', 'https://www.pokecommunity.com/threads/pokemon-nkp-v1-0-available.378987/'] |
| 6 | Seeing and managing a large bench: box panel, TM fit, experience | SwSh Storage System by montmoguri (a branch for the expansion); the TM Case port by TheXaman; compared with the official Scarlet and Violet | The branch redraws the PC after Sword and Shield with an information panel; its page does not say what the panel shows. The TM Case port shows party icons and greys out who cannot learn the move: the party only. In Scarlet and Violet the TM machine filters TMs by a chosen Pokémon. | Choosing from 20 to 50 Pokémon that share a type, where second type, level and moves decide. | No player comment on the branches found. | Official games: moving Pokémon between boxes is a chore when each box must be cycled through; a list of boxes was missed; one player asked for automatic sorting. | This is the clearest gap in what I found: no Gen 3 hack that shows which boxed Pokémon learn a TM, and none that gives experience to the box. This hack's TM pocket already does it well for the party, so a line such as 'in the box: 4 can learn it' would go further than what I read about. Types in the box panel were declined (UI-004); what is different is a bench of 20 or more, where the shared type says nothing and the second type does. Experience for the box is a balance question and I have no players' view on it. | ['https://github.com/montmoguri/pokeemerald-expansion/wiki/Sword-&-Shield-Storage-System', 'https://www.pokecommunity.com/showpost.php?p=10464666', 'https://www.videogamer.com/news/pokemon-scarlet-and-violet-community-pleads-for-fix-to-terrible-box-management-system/', 'https://community.pokemon.com/en-us/discussion/comment/58356', 'https://primagames.com/gaming/how-to-filter-tms-in-pokemon-scarlet-and-violet'] |
| 7 | Name boxes, portraits and faces for a larger cast | pokeemerald-expansion (name box, built in); Field Mugshot by Mudskip (branch), used in Pokémon SpinSpinSpin; Radiant White (status unclear, once delayed for lack of sprites); Pokémon Evo; Unbound's log | The name box sits on the message box and is set by one script command; it closes with the message. The mugshot branch shows a face as a sprite during a scene; it uses two temporary variables that scripts may already use. Unbound's log shows the place and face of who gives a mission, for missions not yet taken, late in the postgame. | Who is speaking, and who that was three chapters ago. | Radiant White: mugshots and tiles are 'absolute eye candy'; another says they turned out clean. On pre-battle portraits: they make hacks 'feel more lively'. | An earlier hack's framed portraits looked unprofessional to some; older portrait code put a box round the picture. On name boxes I found no opinion either way. | The name box suits all 18 types: the command also takes a pointer to text, so the mentor's name can probably follow the type (not tested). It replaces names typed into the line. Portraits cost art for 18 mentors and the cast; the 64x64 trainer pictures the game already has are the cheap way (my inference). A page of people met was found in no hack, so there is no praise or complaint to report. | ['https://github.com/rh-hideout/pokeemerald-expansion/blob/master/docs/tutorials/how_to_namebox.md', 'https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches', 'https://www.pokecommunity.com/threads/pok%C3%A9mon-radiant-white.429538/', 'https://www.pokecommunity.com/threads/pok%C3%A9mon-spinspinspin.531663/', 'https://www.pokecommunity.com/threads/nds-style-pre-battle-mugshots.334091/', 'https://www.pokecommunity.com/threads/dialogue-portraits.382391', 'https://www.pokecommunity.com/threads/pok%C3%A9mon-evo.407016/', 'https://unboundwiki.com/walkthrough/part-40/'] |
| 8 | A journal of the story so far, or a log of what was said | Pokémon Odyssey by PacoScarso (complete, 4.1.1): a key item renamed from Quest Log to Story Log; Pokémon Elysium: a simple log of the main quest and major side quests; a Message Log mod for Rejuvenation 13.5 by Lucimus Ace | Odyssey and Elysium: a key item. The mod keeps the lines of a scene and of trainers' defeats for reading again. | A long story with breaks between sittings; a line clicked away. | The mod's page shows about 1,700 views and 3 replies; I could not read the replies. The wish for a log after a break stands in the Rejuvenation comments. | Elysium's change notes mention the log not updating correctly in some cases. | Two or three lines per finished chapter, inside the quest page, would be the light form. The save needs only the chapter reached; the text needs the player's type put in. A full message log costs memory on the GBA and I found it only on PC. | ['https://www.pokecommunity.com/threads/pokemon-odyssey-complete-v4-1-1.488536/page-20', 'https://www.pokecommunity.com/threads/pok%C3%A9mon-elysium-gba.502953/', 'https://www.rebornevo.com/forums/topic/79333-rejuv-135-mod-message-log/', 'https://www.rebornevo.com/rejuvdev/records/progress-transparencyquest-overhaul-patreon-post-r10/'] |
| 9 | Move information in battle, and what players want to know before a boss | Elite Redux (2.65 beta), Emerald Imperium, Modern Emerald (3.6, open source); branch: Dynamic Move Descriptions by Flash1Lucky | Elite Redux: L on a move shows power, accuracy and contact. Modern Emerald: START opens a page on the chosen move. Imperium: type icons and a move power calculator in battle. The branch changes the shown power and accuracy by ability, item and other effects, in colour. None of these was found to show all four moves' effect at once. | Knowing the better move without an outside page. | Smogon: a request for an effectiveness mark (with x4 apart from x2) is marked approved; its supporter says a hidden command helps little because 'not everyone really knows that stuff exists'. | No post against it in the part I read. Before a boss: a commenter complained that a hack had no documents on Gym trainers; Radical Red's and Run & Bun's teams are in outside documents. I found no hack that tells the team in the game. | Reported only: the owner keeps today's menu (UI-020). The page on L exists here (B_SHOW_MOVE_DESCRIPTION is on), so this game matches the usual practice. The mentor's advice and the talk after a loss already do in the game what other hacks leave to a spreadsheet: a strength to keep. | ['https://www.pokecommunity.com/threads/pok%C3%A9mon-elite-redux-v2-65-beta-complete-%E2%80%94-unique-multi-ability-difficulty-hack.499227/page-5', 'https://www.pokecommunity.com/threads/new-release-pokemon-emerald-imperium.534582/', 'https://github.com/resetes12/pokeemerald', 'https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches', 'https://smogon.com/forums/threads/add-some-indicator-of-move-effectiveness-successfulness-when-selecting-a-move.3667894', 'https://www.pokecommunity.com/threads/pok%C3%A9mon-run-bun-v1-07.493223/'] |
| 10 | Shortcuts: Fly, heal, swap, items | Re:Emerald (0.2.0), Super Emerald, Modern Emerald (3.6), Radical Red (4.1); branch: Register Items List Menu by iriv24 after TheXaman | Re:Emerald: R in the field opens a menu with Repel, Sweet Scent and Fly. Super Emerald: the same idea on L. Modern Emerald: SELECT in the party swaps two Pokémon; two items can be registered (press and hold SELECT). Radical Red: L opens a menu with Auto Run, Infinite Repel and the PokeVial, a portable heal with a few charges refilled at a Center. The branch: one item on SELECT is used at once, several open a list. | Long ways through menus for things done a hundred times. | PokeVial on Smogon: 'very useful for dungeons and gauntlets', a useful time-saver. For the R and L menus and the SELECT swap I found makers' lists, no players' views. | None found against a shortcut itself. | No source counts presses; a one-button menu is one press to open. Against the audit's counts here: Fly 6 plus map steps, lead change 11. SELECT to swap is not in this game's party screen (searched in the code). Fly from the PokéNav map exists behind a flag set to 0 (OW_FLAG_POKE_RIDER). Repeat the last Ball on R exists. A portable heal changes balance between fights and is the owner's question; the mentor or the Totem Den could be its giver. | ['https://www.pokecommunity.com/threads/pokemon-re-emerald-improvement-hack-version-0-2-0-released.529990/', 'https://www.pokecommunity.com/threads/pok%C3%A9mon-super-emerald-gba-an-adventure-across-hoenn-johto-kanto-the-sevii-islands-and-sinnoh.544663/', 'https://github.com/resetes12/pokeemerald', 'https://github.com/PokemonHnS-Development/pokemonHnS', 'https://www.smogon.com/forums/threads/ardy-plays-radical-red-3-1-completed.3722327/', 'https://www.pokecommunity.com/threads/pok%C3%A9mon-radical-red-version-4-1-released-gen-9-dlc-pokemon-character-customization-now-available.437688/page-95', 'https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo/wiki/Feature-Branches'] |

## Could not be read (as handed in)

- {"url": "https://www.rebornevo.com/forums/topic/56215-rejuvenations-quest-system-is-severely-flawed-heres-why/", "why": "Refused (403). The longest player debate I found for and against a quest list; matters most for chapters in the log."}
- {"url": "https://www.pokecommunity.com/showthread.php?p=10543444", "why": "The site refuses automated readers. Unbound players say here where the game shows the next objective."}
- {"url": "https://www.pokecommunity.com/threads/unbound-quest-menu.477500/latest", "why": "The site refuses automated readers. The quest menu's own thread: pictures, users' problems and perhaps its terms of use."}
- {"url": "https://retroachievements.org/game/34108/comments", "why": "The game's page was refused (403). Players of a long, new hack say what its quest list lacks."}
- {"url": "https://www.rebornevo.com/rejuvdev/records/135-update-new-ui-gdc-update-help-wanted-r50/", "why": "Same site as the refused pages; read by search only. Shows, with pictures, a quest log rebuilt after complaints."}
- {"url": "https://www.pokecommunity.com/threads/pok%C3%A9mon-super-emerald-gba-an-adventure-across-hoenn-johto-kanto-the-sevii-islands-and-sinnoh.544663/", "why": "The site refuses automated readers. Shows a one-button quick menu with PC and Fly in an Emerald hack."}

## Not reached (as handed in)

- Players' views on experience for boxed Pokémon: one search, nothing found
- A hack whose TM screen or box shows which boxed Pokémon learn a move: nothing found, no proof that none exists
- Players' views on name boxes, and any page of people met in a hack: nothing found
- The maker's own words on whether Unbound marks the goal on its map
- Press counts from any source: none gives them
- Moving pictures of the branches (what the storage panel shows): not looked at; a job for an inspector
- The last 25,000 characters of Team Aqua's branch list, and the code of any branch
- The guide of the Field Mugshot branch and RubyRaven6's tutorial on changing quests
- Whether the Box Link works in this game as it is, and whether the type rule holds when it is used outside a Center: needs a build and a test
- Seaglass, Emerald Rogue, R.O.W.E. and Insurgence on these topics: searches gave nothing usable; two Google documents answered 410
- Reddit: only mirrors of it came up in searches; I opened none and used none
