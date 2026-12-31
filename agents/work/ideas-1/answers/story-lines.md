# Where today's plot is told: every scene and line a new story touches
*Answer paper of the round `ideas-1`, seat player-experience.research-analyst, Dec 31, 2026, afternoon. Read-only.*
*A second agent checked it: where [`checks.md`](checks.md) in this folder differs, that page is right.*

## In short
- 100 scene rows hold 1,511 text boxes (upper bound): 327 made by a script, 1,184 written in the map or `.inc` file. 41 rows have a fight.
- Outside the scenes, 200 more boxes speak of the plot. The busiest maps are Mt. Pyre's summit (32) and Lilycove (22).
- Five speakers or signs never change: a Fortree man, two in Pacifidlog, a Route 110 sign, a Trick House quiz.
- At the least: A rewrites 13 scenes and 98 boxes (an estimate: its scenes and lines are picked by judgement), B 19 scenes and 145, C 72 scenes and 543 (each with 23 boxes of Rayquaza-only lines). That is what cannot stay, not what is to be written.
- Threads lying unused: a Sootopolis cave "made to keep something from getting out", and a Mt. Pyre and Sootopolis link.

## 1. The main plot's scenes in order
The order follows `docs/STORY.md` and the game's usual way. Optional scenes stand where they open. Gym Leader scenes other than Norman are not listed.

Columns: **After** is the Badge or event before the scene. **s/** is `app/data/scripts`, **t/** is `app/data/text`; other folders are in `app/data/maps`. "text X" means no script of its own was followed: X is the first text label counted. **Text**: H is written by hand in the file (Emerald's or ours, not told apart), S is made by `app/dev_scripts/monotype_boss_text.py` or `app/dev_scripts/monotype_mentor_text.py`. **Boxes** sum every branch (win, loss, declined, repeat), and count one rival of the two.

**For each type:** S lines with a type name exist once per type. A mentor scene is 18 texts. A boss's pre-fight 2 boxes come in three versions by matchup. Champion, Rustboro rival and Victory Road Wally lines are one per type. H lines are the same for all, except where a buffer puts in a name.

| # | After | Map folder | Script label (without the map prefix) | Who | What | Boxes | Text | Fight |
|--|--|--|--|--|--|--|--|--|
| 1 | new game | t/birch_speech.inc | text gText_Birch_Welcome | Birch | Speech, name, then the choice of one type | 22 | H | - |
| 2 | start | LittlerootTown_MaysHouse_2F | text MayWhoAreYou | rival | Rival meets the new neighbour and names the study (rival house) | 6 | S | - |
| 3 | start | Route101 | BirchsBag | Birch | Birch chased; player takes a starter from his bag and fights | 6 | H | yes |
| 4 | start | LittlerootTown_ProfessorBirchsLab | GiveStarterEvent | Birch, rival | Gift of the starter, mentor announced, go see the rival | 17 | H 14 + S 3 | - |
| 5 | start | Route103 | Rival | rival | First rival battle; rival picked the type that beats yours | 11 | S | yes |
| 6 | rival 1 | LittlerootTown_ProfessorBirchsLab | GivePokedexEvent | Birch, rival | Pokedex and Balls; the study starts | 23 | H 14 + S 9 | - |
| 7 | rival 1 | OldaleTown_PokemonCenter_1F | mentor scene | mentor | Mentor scene 1: introduction, Roxanne advice, a TM | 6 | S | - |
| 8 | rival 1 | PetalburgCity_Gym | Norman | Norman, Wally | Dad greets; Wally asks for help | 20 | H | - |
| 9 | same | PetalburgCity | WallyTutorial | Wally | Wally catches his first Pokemon (watched or skipped) | 6 | H | scripted catch |
| 10 | same | PetalburgCity_Gym | ReturnFromWallyTutorial | Norman, Wally | Wally thanks and leaves; Dad sends player to Rustboro | 15 | H | - |
| 11 | to Badge 1 | PetalburgWoods | DevonResearcherLeft | Aqua grunt, Devon man | Aqua grunt ambushes a Devon researcher for his papers | 23 | H | yes |
| 12 | Petalburg | PetalburgCity | Scott0 | Scott | A stranger asks if the player is a Trainer | 7 | H | - |
| 13 | Badge 1 | RustboroCity | StolenGoodsTrigger0+HelpGetGoodsTrigger0 | Devon man, grunt | Devon goods stolen; thief runs east | 7 | H | - |
| 14 | Badge 1 | RusturfTunnel | Grunt+Peeko | grunt, Briney | Grunt holds Peeko; beat him, goods back, Briney grateful | 19 | H | yes |
| 15 | Badge 1 | RustboroCity | ReturnGoodsTrigger0 | Devon man | Goods returned; employee leads to the president | 6 | H | - |
| 16 | Badge 1 | RustboroCity_DevonCorp_3F | MeetPresident | Mr. Stone | President asks: letter to Steven, parts to Stern; gives PokeNav | 30 | H | - |
| 17 | Badge 1 | RustboroCity_PokemonCenter_1F | mentor scene | mentor | Mentor scene 2: held item or strong TM; field moves | 5 | S | - |
| 18 | Badge 1 | RustboroCity | Rival | rival | Second rival battle (optional until beaten once) | 17 | H 1 + S 16 | yes |
| 19 | Badge 1 | RustboroCity_PokemonSchool | Scott | Scott | Stranger scouting strong trainers introduces himself | 8 | H | - |
| 20 | Badge 1 | Route104_MrBrineysHouse | Briney | Briney | Briney offers to sail to Dewford | 24 | H | - |
| 21 | Badge 2 | GraniteCave_StevensRoom | Steven | Steven | Letter delivered; Steven sees one-type care, gives a TM | 14 | H | - |
| 22 | Badge 2 | SlateportCity_SternsShipyard_1F | Dock | Dock | Shipbuilder sends the goods on to Stern at the Museum | 8 | H | - |
| 23 | Badge 2 | SlateportCity_OceanicMuseum_1F | FamiliarGrunt | Aqua grunt | The Rusturf grunt hands over a TM (optional) | 6 | H | - |
| 24 | Badge 2 | SlateportCity_PokemonCenter_1F | mentor scene | mentor | Mentor scene 3: a same-type TM | 4 | S | - |
| 25 | Badge 2 | SlateportCity_OceanicMuseum_2F | CaptStern | Stern, grunts, Archie | Two grunts grab the parts; Archie explains Aqua, leaves | 33 | H 21 + S 12 | yes |
| 26 | Badge 2 | SlateportCity | ScottScene | Scott | Scott saw Aqua run off; registers in PokeNav | 12 | H | - |
| 27 | Badge 2 | Route110 | RivalTrigger1 | rival | Third rival battle | 9 | S | yes |
| 28 | Badge 2 | Route110 | BirchScene1 | rival, Birch | Birch added to PokeNav | 11 | H | - |
| 29 | Badge 2 | MauvilleCity | Wally | Wally, uncle | Wally battles to prove he can enter a Gym; loses | 27 | H 25 + S 2 | yes |
| 30 | Wally | MauvilleCity | text ScottYouDidntHoldBack | Scott | Scott praises holding nothing back | 6 | H | - |
| 31 | Wally | VerdanturfTown_WandasHouse | Wally | Wally | Wally vows to challenge Gyms (optional visit) | 6 | H 2 + S 4 | - |
| 32 | Badge 3 | s/monotype_trials.inc | text MentorTrialCall | mentor (phone) | Phone call: the first trial and the Totem Den exist | 5 | H | - |
| 33 | Badge 3, 5, 7 | s/monotype_trials.inc | text TrialGuardianBlocksTheWay | guardian, mentor | Three guardian trials; a Mega handover after the second | 17 | H | 3 guardians + 1 practice |
| 34 | Badge 3 | Route112 | MagmaGrunts | Magma grunts | Grunts block the cable car and speak of a meteorite | 4 | H | - |
| 35 | Badge 3 | Route118 | StevenTrigger | Steven | Steven asks what the player wants from POKeMON | 9 | H | - |
| 36 | Badge 3 | MeteorFalls_1F_1R | MagmaStealsMeteoriteScene | Magma, Archie, Cozmo | Magma takes Cozmo's meteorite; Archie arrives and gives chase | 23 | H | - |
| 37 | Badge 3 | MtChimney | Archie | Archie | Archie asks help stopping Magma's machine | 7 | H | - |
| 38 | Badge 3 | MtChimney | Grunt1+Grunt2 | Magma grunts | Two grunts fight on the way up | 10 | H | yes |
| 39 | Badge 3 | MtChimney | Tabitha | Tabitha | Admin guards the way to Maxie | 9 | H 7 + S 2 | yes |
| 40 | Badge 3 | MtChimney | Maxie | Maxie | Maxie explains more land; battle; retreats | 29 | H 15 + S 14 | yes |
| 41 | Badge 4 | MauvilleCity_PokemonCenter_1F | mentor scene | mentor | Mentor scene 4: a TM against the rival's type | 4 | S | - |
| 42 | Badge 3-4 | PetalburgCity_Gym | text NormanGoToRustboro | Norman | Gate talk: come back with four Badges | 11 | H 10 + S 1 | - |
| 43 | Badge 4 | PetalburgCity_Gym | text NormanIntro | Norman, Wally's father | Dad battles, gives Balance Badge; Wally's father fetches the player | 30 | H 25 + S 5 | yes |
| 44 | Badge 5 | PetalburgCity_WallysHouse | PlayerWallysDadFaceEachOther+GiveHMSurf | Wally's father | Wally's father gives HM Surf | 9 | H | - |
| 45 | Badge 5 | Route119_WeatherInstitute_2F | Grunt2+Grunt3+Grunt5 | Aqua grunts | Aqua holds the Weather Institute | 11 | H | yes |
| 46 | Badge 5 | Route119_WeatherInstitute_2F | Shelly | Shelly, scientist | Beat Shelly; Aqua leaves for Mt. Pyre; Castform gift | 35 | H 33 + S 2 | yes |
| 47 | Institute | Route119 | RivalTrigger1 | rival | Fourth rival battle; HM Fly handed over | 13 | S | yes |
| 48 | rival 4 | Route119 | text ScottWayToGoBeSeeingYou | Scott | Scott passes by and comments | 6 | H | - |
| 49 | Badge 5 | Route120 | Steven | Steven | Steven shows the Devon Scope on an unseen Kecleon | 20 | H | yes |
| 50 | Badge 5 | FortreeCity_PokemonCenter_1F | text Text_WallyFortreeLeftHome | Wally | Wally left home alone; chose your type | 6 | S | - |
| 51 | Badge 6 | LilycoveCity_PokemonCenter_1F | mentor scene | mentor | Mentor scene 5: names the type's legendary | 4 | S | - |
| 52 | Badge 6 | LilycoveCity | Rival | rival | Fifth rival battle; rival goes home to train | 20 | S | yes |
| 53 | Lilycove | LittlerootTown_MaysHouse_2F | RivalsHouse_2F_EventScript_Rival | rival | Rival at home going over notes (optional visit) | 6 | H 1 + S 5 | - |
| 54 | Badge 6 | MtPyre_Summit | Grunt1+Grunt2+Grunt3+.. | Aqua grunts | Aqua grunts on the summit | 18 | H | yes |
| 55 | Badge 6 | MtPyre_Summit | TeamAquaTrigger0 | Archie, old couple | Both Orbs gone; old woman gives the Magma Emblem | 13 | H | - |
| 56 | Orbs | JaggedPass | MagmaHideoutGuard+OpenMagmaHideout | Magma grunt | Emblem opens the hideout door | 8 | H | yes |
| 57 | Orbs | MagmaHideout_1F | text Grunt1Intro | Magma grunts | Hideout floors 1 to 3: grunts fight and gossip | 62 | H | yes |
| 58 | Orbs | MagmaHideout_4F | Tabitha | Tabitha | Admin battle at the bottom | 8 | H 6 + S 2 | yes |
| 59 | Orbs | MagmaHideout_4F | Maxie | Maxie | Maxie wakes Groudon with Blue Orb; it flees; battle | 21 | H 12 + S 9 | yes |
| 60 | Magma Hideout | SlateportCity_Harbor | AquaEscapeTrigger0 | Stern, Archie | Aqua steals the submarine | 9 | H | - |
| 61 | same | SlateportCity | CaptStern | Stern, reporters, grunt | Stern interviewed, then Aqua takes over (city step before harbor) | 5 | H | - |
| 62 | submarine | SlateportCity_Harbor | text SameThugsTriedToRobAtMuseum | Stern | Stern: the sub is gone; catching it needs Dive | 13 | H | - |
| 63 | submarine | AquaHideout_B1F | text OurBossIsSnatchingSomething | Aqua grunts | Hideout grunts fight and gossip | 56 | H | yes |
| 64 | submarine | AquaHideout_B2F | Matt | Matt | Admin stalls while the submarine leaves | 14 | H 12 + S 2 | yes |
| 65 | Badge 7 | MossdeepCity_PokemonCenter_1F | text Text_WallyMossdeepCrossedSea | Wally | Wally crossed the sea on his own | 4 | S | - |
| 66 | Badge 7 | MossdeepCity | text ScottSomethingWrongWithTown | Scott | Scott: something wrong here, a warning letter | 5 | H | - |
| 67 | Badge 7 | MossdeepCity_SpaceCenter_1F | Grunt1+Grunt2+Grunt3+.. | Magma, Steven | Magma threatens the rocket fuel; grunts hold the ground floor | 24 | H | yes |
| 68 | Badge 7 | MossdeepCity_SpaceCenter_2F | ThreeMagmaGrunts+Steven | Steven, Maxie, Tabitha | Steven partners player against Maxie; Magma gives up the fuel | 33 | H | yes |
| 69 | Space Center | MossdeepCity_StevensHouse | StevenGivesDive | Steven | Steven gives HM Dive at home | 9 | H | - |
| 70 | Dive | SeafloorCavern_Entrance | Grunt | Aqua grunt | Aqua grunt bars the cavern door | 12 | H | - |
| 71 | Dive | SeafloorCavern_Room3 | Shelly+Grunt5 | Shelly | Shelly wants payback | 19 | H 17 + S 2 | yes |
| 72 | Dive | SeafloorCavern_Room9 | ArchieAwakenKyogre | Archie, Maxie | Archie wakes Kyogre; battle; Orb acts alone; Maxie arrives | 44 | H 38 + S 6 | yes |
| 73 | Kyogre | Route128 | KyogreAwakenedScene | Archie, Maxie, Steven | Both leaders see the harm; Steven flies to Sootopolis | 23 | H | - |
| 74 | crisis | SootopolisCity | StartLegendariesScene+Steven | Steven | Groudon and Kyogre fight; Steven leads player to the cave | 21 | H | - |
| 75 | crisis | SootopolisCity | text Text_SootopolisNorman | Norman, Winona, Flannery, Wattson, mentor | Leaders and mentor hold the east shore | 14 | H 12 + S 2 | - |
| 76 | crisis | CaveOfOrigin_B1F | Wallace | Wallace | Wallace: three trials wake the legend; quiz on where it sleeps | 28 | H | - |
| 77 | Wallace | SkyPillar_Outside | WallaceScene | Wallace | Wallace opens the tower, returns to Sootopolis | 13 | H | - |
| 78 | 3 trials | SkyPillar_Top | AwakenRayquaza | the legendary | Legendary wakes and flies to Sootopolis | 5 | H | - |
| 79 | awakening | SootopolisCity | StartRayquazaScene+MaxieArchieLeave | legendary, Maxie, Archie | Legendary calms the clash; leaders stay to speak | 0 | S | - |
| 80 | calm | SootopolisCity | Maxie+Archie | Maxie, Archie | Each leader admits fault and leaves (hear both) | 14 | H 10 + S 4 | - |
| 81 | calm | SootopolisCity | Wallace | Wallace | Wallace thanks and gives HM Waterfall | 16 | H 11 + S 5 | - |
| 82 | Badge 8 | SootopolisCity_Gym_1F | text JuanLeagueAsks | Juan | League now asks three legends and four rematches | 5 | S | - |
| 83 | calm | MtPyre_Summit | ArchieMaxieTrigger0 | Maxie, Archie | Orbs returned; both apologise (visit optional) | 9 | S | - |
| 84 | Badge 8 | TerraCave_Entrance, DesertRuins, AncientTomb, MarineCave_Entrance, IslandCave, CaveOfOrigin_1F | Grunt1+Grunt2 | 12 grunts | Grunts who did not give up, before a legend spot | 39 | S | yes |
| 85 | Badge 8 | TerraCave_End | Maxie | Maxie | Maxie: last fight, leaves the legend to the player | 11 | S | yes |
| 86 | Badge 8 | MarineCave_End | Archie | Archie | Archie: last fight, calls his grunts home | 11 | S | yes |
| 87 | 3 spots, 4 rematches | EverGrandeCity | LeagueOfficial | League official | Official lets the player onto Victory Road | 9 | S | - |
| 88 | gate | VictoryRoad_1F | WallyBattleTrigger1+ExitWally | Wally | Wally battles, Mega; his growth shown | 17 | H 15 + S 2 | yes |
| 89 | Victory Road | EverGrandeCity_PokemonCenter_1F | text ScottHappyForYou | mentor, Scott | Mentor scene 6 send-off; Scott wishes luck | 9 | H 5 + S 4 | - |
| 90 | Victory Road | EverGrandeCity | Rival | rival | Sixth rival battle at the League door | 13 | S | yes |
| 91 | League | EverGrandeCity_SidneysRoom | Sidney | Sidney | Elite Four speech, battle, send on | 9 | H 7 + S 2 | yes |
| 92 | League | EverGrandeCity_PhoebesRoom | Phoebe | Phoebe | Elite Four speech, battle, send on | 13 | H 11 + S 2 | yes |
| 93 | League | EverGrandeCity_GlaciasRoom | Glacia | Glacia | Elite Four speech, battle, send on | 13 | H 11 + S 2 | yes |
| 94 | League | EverGrandeCity_DrakesRoom | Drake | Drake | Elite Four speech, battle, send on | 16 | H 14 + S 2 | yes |
| 95 | Elite Four | EverGrandeCity_ChampionsRoom | EnterRoom | Wallace, rival, Birch | Champion battle; rival and Birch run in | 50 | H 41 + S 9 | yes |
| 96 | Champion | EverGrandeCity_HallOfFame | EnterHallOfFame | Wallace | Hall of Fame record | 4 | H | - |
| 97 | credits | s/monotype_story.inc | text Text_RivalRematchOffer | mentor, Birch, rival | Mentor goodbye, Birch closes the study, New Game+, rival rematch | 28 | H 20 + S 8 | - |
| 98 | credits | LittlerootTown_BrendansHouse_1F | GetSSTicketAndSeeLatiTV | Norman, Mom | S.S. Ticket from Dad; TV report of Latias/Latios | 20 | H | - |
| 99 | credits | SSTidalCorridor | text ScottBattleFrontierInvite | Scott | Scott invites to the Battle Frontier | 9 | H | - |
| 100 | credits | MeteorFalls_StevensCave | Steven | Steven | Optional battle with Steven | 13 | H | yes |

The six legendary fights themselves (four caves and tombs, Terra Cave and Marine Cave) and the calming of the clash (row 79) have no box of their own.

## 2. Plot lines elsewhere
A script found 226 texts (678 boxes) in the `.inc` files that name the list. 13 of them (38 boxes) are false hits (Battle Frontier "storm", "stormy" sea, a TV fishing show). 137 (445 boxes) are inside the scenes above. The table holds the rest, plus Rayquaza-only lines that name no one: 200 boxes.

| Map or file | Boxes | Who | When they show | Change after the event (flag) |
|--|--|--|--|--|
| LilycoveCity | 22 | 3 Aqua grunts, sailor, woman, expert | while Aqua holds the cove | grunts leave (`FLAG_HIDE_LILYCOVE_CITY_AQUA_GRUNTS`); sailor, woman (`FLAG_TEAM_AQUA_ESCAPED_IN_SUBMARINE`); expert (`FLAG_BADGE07_GET`) |
| LilycoveCity_CoveLilyMotel_1F | 6 | owner | always | yes (`FLAG_BADGE07_GET`, `FLAG_SYS_GAME_CLEAR`) |
| LilycoveCity_PokemonCenter_1F | 3 | a man | always | yes (`FLAG_BADGE07_GET`) |
| LilycoveCity_DepartmentStore_5F | 1 | woman | during the storm | `VAR_SOOTOPOLIS_CITY_STATE` 1 to 3 |
| FallarborTown_CozmosHouse | 11 | Cozmo, his wife | around the meteorite | yes (`FLAG_DEFEATED_EVIL_TEAM_MT_CHIMNEY`, `FLAG_RECEIVED_TM_RETURN`) |
| MeteorFalls_1F_1R | 9 | Cozmo | with the theft | event only |
| MtChimney | 15 | grunts of both teams, the machine | during the fight there | grunts go (`FLAG_HIDE_MT_CHIMNEY_TEAM_MAGMA`, `..._AQUA`) |
| Route110 | 6 | 3 grunts, a painted sign | before Stern has the goods | grunts go (`FLAG_HIDE_ROUTE_110_TEAM_AQUA`); **the sign never** |
| Route110_TrickHousePuzzle5 | 2 | quiz doll | fifth puzzle | **never** |
| Route119 | 5 | 2 lookouts, a sign | until Shelly falls | grunts go (`FLAG_HIDE_ROUTE_119_TEAM_AQUA`) |
| Route119_WeatherInstitute_1F | 4 | 2 workers | around the takeover; after Badge 8 | yes (`FLAG_BADGE08_GET`, `FLAG_DEFEATED_KYOGRE`, `..._GROUDON`) |
| Route119_WeatherInstitute_2F | 10 | scientist | after Badge 8 | ends when both are dealt with |
| SlateportCity_Harbor | 4 | sailor | after the League | yes (same two flags) |
| SlateportCity_OceanicMuseum_1F, 2F | 3 | a grunt, a submarine model's label | museum | grunt goes; label never (not plot) |
| MossdeepCity | 4 | sailor | before Dive | yes (`FLAG_RECEIVED_HM_DIVE`) |
| MossdeepCity_SpaceCenter_1F, 2F | 15 | staff, visitors, Maxie's one shout | during the raid | yes (`VAR_MOSSDEEP_CITY_STATE`, `FLAG_SYS_GAME_CLEAR`) |
| MagmaHideout_4F | 5 | grunt asides | in the hideout | hidden with the grunts |
| Underwater_SeafloorCavern | 3 | the stolen submarine's hull | from Dive | not checked |
| MtPyre_Summit | 32 | old woman (14), old man (18) | from the Orbs on | yes (`VAR_MT_PYRE_STATE`, `FLAG_RETURNED_RED_OR_BLUE_ORB`, `FLAG_SOOTOPOLIS_ARCHIE_MAXIE_LEAVE`). The old man's second tale ends with a green Pokémon |
| SootopolisCity | 9 | boy, woman, black belt | Kyogre's waking to Badge 8 | residents hidden at Badge 8 (`FLAG_HIDE_SOOTOPOLIS_CITY_RESIDENTS`); the boy has a post-game line. After the calm they say "green POKéMON" |
| SootopolisCity_Mart | 1 | man | during the storm | yes (`VAR_SKY_PILLAR_STATE`) |
| FortreeCity | 4 | man | always | **never**: the thing "seemed to squirm" |
| t/abnormal_weather.inc | 1 | message | when a weather cave ends | one-off |
| t/match_call.inc | 25 | rival (4 and a 7-box "green POKéMON" call), Wallace, Scott, Norman | on the PokeNav | the calls' own conditions were not checked |

Not in the total: PacifidlogTown_House4, a woman and a girl (3 boxes) on a "sky POKéMON". No gate: **they never change**.

**In the C code** (`app/src`): `app/src/monotype/data/quests.h` has 16 Next Step strings that name the plot; each goes when its step is done. `app/src/monotype/data/boss_text.h` has 32 matching strings (60 boxes), nearly all boss pre-fight lines; three more are in `app/src/monotype/mentor.c`. Pokédex and move texts say "storm" but not this one.

## 3. What the unread texts hold
| Who or where | What it holds | Thread for a new story |
|--|--|--|
| Sidney | likes your look; "it was fun" | none |
| Phoebe | trained on Mt. Pyre, communes with Ghosts; praises the bond | Mt. Pyre as a place of training |
| Glacia | came from afar; found only weak challengers | an outsider's view of Hoenn |
| Drake | asks what a trainer needs: "a virtuous heart"; Pokémon "learn good from wrong" | the one theme that answers the villains |
| Wallace as Champion | opens on the Sootopolis crisis and elegance | already tied to the plot |
| Scott | scouts strong trainers across 11 stops, ends at the Battle Frontier; left home to search | a wandering witness; calls mention "odd gangs" and the sea floor |
| Scott's house (Frontier) | 17 texts, 49 boxes, about the Frontier | none (opening lines read only) |
| Devon theft and Rusturf | hostage Peeko; grunt: "The BOSS told me this would be slick-and-easy" | the grunt returns at the museum with a TM |
| Mr. Stone | letter to Steven, parts to Stern, PokeNav; names Magma and Aqua as rumour | Devon as sponsor of both chases |
| Devon 1F panels | Devon began by producing stones and iron from sand; now sells balls | a company with a quarry past |
| Dock, Stern, shipyard | a ferry, a submarine, Briney's help; "the sea is like a living thing" | the sea expedition; the Scanner trade |
| Norman before Badge 5 | Rustboro, Dewford, "you have gotten stronger" | a father who measures |
| Norman's fight and after | "a real battle with my own child"; "I lost to PLAYER?"; "My dream... has already come true" | warm, no plot |
| Wally's father | gives HM Surf; Wally is in Ever Grande later | the parents' disbelief |
| Trade, Rustboro | girl trades, "my POKéMON is cute" | none |
| Trade, Fortree | man shouts that he needs it; trading is trading memories | a joke and a line on memory |
| Trade, Pacifidlog | birthday catch; wants a Pokémon "that another TRAINER caught" | none |
| Trade, Frontier Lounge | a cute trade; "A SKITTY is so much cuter" | none |

The trade species are set by type in code (`app/src/monotype/monotype.c`, `GetMonotypeTrade`). Trade mail was not read.

**Talk-only rooms.** My rule (a town interior, not Center, Mart, Gym, store, tent or contest, with no item, fight, shop or trade) finds 44; six have no text. It also lets in a few rooms with scripted rewards, marked (s).

| Room | Holds | Thread |
|--|--|--|
| DewfordTown_House1 | slow island life with Pokémon | none |
| EverGrandeCity_HallOfFame (s) | Wallace records the champions | ending |
| FortreeCity_House3 | met Steven hunting rare stones | Steven |
| FortreeCity_House5 | people adapt to nature, not the reverse | tone against both teams |
| CoveLilyMotel_1F | jokes about mascots; Aqua scared tourists off | town that felt the villains |
| CoveLilyMotel_2F (s) | Game Freak staff jokes; Scott asleep | none |
| LilycoveCity_House1 | Pokémon are partners, not tools | counter to the villains |
| LilycoveCity_House3 | long Pokéblock lesson | none |
| LilycoveCity_House4 | secrets on the sea floor; a trench from Mossdeep to Sootopolis | **hint** |
| LilycoveCity_PokemonTrainerFanClub | 113 boxes of fans; compares the player with Norman | reputation as a mirror |
| MossdeepCity_House1 | Pokéblock tastes | none |
| MossdeepCity_House2 | mail to Fortree | none |
| MossdeepCity_House4 | secret bases | none |
| OldaleTown_House1, 2 | battle tips | none |
| PacifidlogTown_House1 | three sealed Regis; "Six dots open three doors" | **hint** for the ruins |
| PacifidlogTown_House4 | sky Pokémon; "born at the bottom of the sea?" | Rayquaza only |
| PacifidlogTown_House5 | Mirage Island | weather mystery |
| PetalburgCity_House1, 2 | wish for adventure; Norman came from far | Norman's past |
| RustboroCity_DevonCorp_1F | theft gossip, the panels above | Devon |
| RustboroCity_Flat1_1F | abilities | none |
| RustboroCity_Flat1_2F (s) | a baby laughs at a phrase | joke |
| RustboroCity_Flat2_1F, 2_3F | the president and his son collect rare stones | Steven's family |
| RustboroCity_House2 | Roxanne and the school | none |
| RustboroCity_House3 | nickname joke (PEKACHU) | joke |
| SlateportCity_SternsShipyard_1F (s), 2F | ferry, the living sea; buoyancy | sea expedition |
| SootopolisCity_House2 | two Orbs on Mt. Pyre are soothing | **lore** |
| SootopolisCity_House3 | Juan's fans, his student Wallace | Wallace before Badge 7 |
| SootopolisCity_House4 | ancient ruin under the sea | **hint** |
| SootopolisCity_House5 | a Sootopolis and Mt. Pyre connection, once researched at a lab | **strong thread** |
| SootopolisCity_House7 | city in a volcano's crater; the cave "made to keep something from getting out" | **strong thread** |
| SootopolisCity_MysteryEventsHouse_B1F | "a draw" | none |
| VerdanturfTown_FriendshipRatersHouse (s) | friendship lines | none |
| VerdanturfTown_House | the League's four in a row | none |
| VerdanturfTown_WandasHouse (s) | Wally's family, the tunnel | Wally |

## 4. What A, B and C would touch
These are floors. The rule, applied by script to the rows of part 1:
- **A** (structure stays): only scenes where an audit of `agents/work/ideas-1/audit` names a fault or weak part, and in them only the labels that carry it (admin motives, clashing Emerald villain lines, the legendary's explanation, the storm's mentor lines). Picking the labels is my judgement.
- **B** (guardians and legendaries move): A, plus in the trial, cave, Sky Pillar, Sootopolis calm, Juan and League-official scenes every text that names a place, a Badge, trials, "three" or a legend.
- **C** (order changes): B, plus every text that names a town, route, cave, mountain, Gym or Badge, plus the 27 boxes of the six mentor scenes (they are written to one Gym order).

| | Scenes | Boxes, at least | All boxes of those scenes | Plus lines outside scenes |
|--|--|--|--|--|
| A | 13 | 75 | 216 | 23 |
| B | 19 | 122 | 320 | 23 |
| C | 72 | 520 | 1,164 | 23 |

The 23 are the old man's green tale (9), the Fortree man (4), two Sootopolis lines (3) and the rival's call (7).

What the floors leave out: a rewritten box in an S row may need 3 or 18 versions; a moved scene usually needs its neighbours reread; new chapters are new text; Next Step, the mentor's seven Gym tips and the documents change too. B's and C's real figure lies nearer the "all boxes" column (inferred).

## How it was counted
- The scripts (lib.py, scenes.py, table.py, q2.py, q4.py, rooms.py) were scratch files and are not stored. They only read.
- A box is one `\p`-separated page of a `.string`. A scene's texts are those reachable from its script labels, or a list picked by hand where one script serves several scenes. S lines in C headers (mentor scenes, pre-fight lines, study ending) are added as fixed numbers.
- The scene list, the "who" and "what" words and the cuts of shared scripts are by hand.
- Name search: Magma, Aqua, the leaders and admins, the three legends, drought, storm, Orbs, meteorite, submarine, abnormal weather, hideout, super-ancient.
- FRLG files are left out. Nothing was seen on screen.

## Not answered
- Which H lines are Emerald's and which ours: the clone's history is too short. A copy of the 1.18.1 base settles it.
- Lines that mean the plot without naming it (beyond the sightings found): a reading pass of all town text.
- When the match calls stop, and whether the hull text changes: read the call conditions, or one story-check run.
- Courtney: no text in the map or script files names one (`app/src` not searched for the name).
