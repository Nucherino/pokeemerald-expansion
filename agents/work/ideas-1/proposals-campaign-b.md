# Campaign direction B: one Hoenn, two arcs ("The Mending")

*Round `ideas-1`, seat player-experience.lead, Dec 31, 2026. Nothing is built. Beside it: `map-sketch-b.png`, `sample-dialogue-b.md`, `plan-b.txt`.*

## Premise and themes

The storm over Sootopolis no longer ends the story: it ends the first arc. Groudon and Kyogre cracked the six old seals of Hoenn; Maxie and Archie go home to mend, and the admins they dismissed by letter do not. The player closes the seals with the three guardians, and the eighth Badge and the League close what the storm opened.

Themes: what is owed after being wrong; a promise kept too long; type without a trainer against type with one (Birch's question, answered before the credits).

## Keeps, changes, adds

- **Keeps** arc 1 whole: seven Gyms at 11 to 50, the storm, every level under 58; eight Badges, field moves by Badge, New Game+.
- **Changes** Juan's place: from after the storm (ace 59) to the close of arc 2 (ace 86). The gate of 3 spots and 4 rematches goes; the gate is the Badge again. The six legendary spots become the ends of arc 2's chapters. The guardians and the Totem Den get a cause.
- **Adds** one chapter in arc 1 and seven in arc 2, 10 named fights without a Badge, about 91 trainers, doors into six closed rooms, two changed layouts from tiles that exist (ash on `FallarborTown`, a flooded lower ring in `SootopolisCity`).

## Chapters

Every arc-2 boss has a helper who heals at its door, costs no money when lost, and keeps a shortcut open after the first arrival. Plan, for `level_curve.py --plan`: trainers x Pokémon, level, share that must be fought.

| #, after | Where | What happens; boss | New to the player | Heal and save; walked again | Cost, hours | Plan |
|---|---|---|---|---|---|---|
| 4b, Flannery | `Route111`, `MirageTower_1F` to `4F` | The tower no longer fades. On top, a Pokémon of the player's type, swollen by something below: the first Totem (35) | a place in the thinnest stretch; the first Totem | Mauville's Center; a rope down, so one floor | 6 ids, 3 flags, a steady door; 0.3 h | 6x3, 33, 0.5 |
| 0, the calm | `SootopolisCity`, `LilycoveCity`, `LilycoveCity_Harbor` | Juan shuts his Gym: half the city is under water, its people housed in Lilycove, where Holdouts recruit. The rival answers Route 104 without a fight. No boss | a town with a mark; an enemy with a following | Lilycove's Center; nothing | 4 ids, 4 flags, 1 layout; 0.4 h | 4x4, 58, 0.5 |
| S, 0 | `FallarborTown`, `DesertUnderpass`, `DesertRuins` | Magma Holdouts dig to the ruin from below. Captain: today's grunt of "I wanted to hear it from him." Then the ruin's Pokémon in Totem state | a guardian leads the way | Fallarbor's Center, Roxanne at the door; one map | 13 ids, 5 flags; 0.8 h | 12x4 and 1x6, by order, 0.5 and 1 |
| S, 0 | `DewfordTown`, `Route108`, `AbandonedShip_Deck` and below, `IslandCave` | Archie and Matt run a rescue boat; Aqua Holdouts strip the wreck. Captain below deck, then the cave's Pokémon | a former enemy as ally; a ship to search | Archie's boat heals and ferries; no walk | 13 ids, 5 flags; 0.8 h | same |
| S, 0 | `FortreeCity`, `Route120`, `ScorchedSlab`, `AncientTomb` | Wally holds Fortree's bridge beside the player, his father watching. Captain: the grunt Lavaridge was kind to | a partner of the player's own type | Fortree's Center, Wally at the tomb; one map | 13 ids, 5 flags; 0.8 h | same |
| 4, three seals | `AquaHideout_B2F`, `AquaHideout_UnusedRubyMap1` to `3` | The camp: machines that force a seal's power into Pokémon. Birch sees his own study in it. The rival asks one fight (76). Matt fights (76), then opens the last door and leaves with Archie | the turn; the frame's question | Lilycove's Center, Birch in the first room; a warp pad | 16 ids, 6 flags, 3 doors, the pads' warps; 1.0 h | 14x4, 73, 0.5; 2x6, 76, 1 |
| 5, 4 | `Route116`, `TerraCave_Entrance`, `TerraCave_End`; `ShoalCave_LowTideIceRoom`, `Underwater_Route125`, `MarineCave_End` | Tabitha (80) wakes the land cave, Shelly (80) the sea cave. Maxie and Archie each lose to their own admin; the player goes on | the old leaders pay; the legendary's reason | Verdanturf's and Mossdeep's Centers, Maxie or Archie at the mouth; two maps | 14 ids, 6 flags, each cave fixed to one route; 1.0 h | 12x4, 78, 0.5; 2x6, 80, 1 |
| 6, 5 | `MtPyre_3F` to `6F`, `MtPyre_Summit`, `CaveOfOrigin_UnusedRubySapphireMap1` to `3` | Phoebe and the old couple tell what joins Mt. Pyre and Sootopolis. Below: Shelly (84), Tabitha (84), the cave's Pokémon in Totem state. Wallace shuts the cave for good | the oldest mystery answered; a loss that stays | Sootopolis's Center, the mentor between the three fights; a lost fight starts at that fight | 12 ids, 8 flags, 1 door; 1.0 h | 10x4, 82, 0.5; 2x6, 84, 1 |
| B8, 6 | `SootopolisCity_Gym_1F` | Juan reopens the Gym (86) | Waterfall; the League's road | as every Gym | Gym levels and tips; 0.3 h | stand-in rows |

The three seals are fought in any order; their foes stand at 62, 66 and 70 by order, and Next Step says so (an open rule).

Sum: 91 ids, about 45 flags and 3 variables (279 and 35 are free), 0 new maps. Hours: about 6 on top of round 4's 11 agent hours (my scaling; a person's: not known).

## Levels

| Stretch | Top today | Proposed | Added, and why |
|---|---|---|---|
| Badges 1 to 7, the storm | 11, 16, 25, 33, 34, 42, 50; Maxie 52 | the same | Mirage Tower (35) in Badge 4 to 5 |
| Three seals | none | 62, 66, 70 | steps of 4 in the order a type likes |
| Machine rooms | none | rival 76, Matt 76 | the turn |
| Storm caves | Maxie 53, Archie 55 | Tabitha 80, Shelly 80 | the admins take the leaders' place |
| Deep seal | spot 50 | 84 | the climax |
| Juan | 59 | 86 | the last Badge 10 under the Champion, not 37 |
| Victory Road, Wally, rival | 54 to 57, 64, 66 | 82 to 86, 89, 91 | as today, moved |
| League | 67, 68, 71, 70, 72 | 92, 93, 94, 95, 96 | below |

Today's levels are those of `campaign-facts.md` (from `app/src/data/trainers.party` and `app/src/monotype/data/rivals.h`); I did not read the files again.

**The way of six** (`level_curve.py --plan plan-b.txt`, a model, run on Dec 31). Story alone, 75% of the optional trainers: 85 at the deep seal and 91 at the League's door (medium-fast), 80 and 87 (slow). With the Leaders' four optional rematch rounds: 98 and 93. Everything: medium-fast 100 before the last round; slow 96, and 100 with friendship; a six of fluctuating growth 93. Only what blocks the way: 75 at the deep seal, 9 under, where today's is 16 under Juan. Limits: the tool cannot move Juan; his Gym, Victory Road, Wally and the rival stand in as rows, and today's late fights count twice (about 2 levels).

**Why 92 to 96.** What carries six to 100 carries a story-only six to 91. Aces at 90 lie under players who do nothing extra; aces at 100 make the optional rounds a duty. At 92 to 96 the story-only six stands as today's does, and a six at 100 stands 4 to 8 above, where average hands win 94 to 98 of 100 single fights against today's teams. So levels cannot answer "good decisions"; the teams must.

**The others** join at most 6 under the lead (the wild limit follows the next named ace) and stay where they are left.

## People and powers

**Villains.** Maxie and Archie keep their apology and then work: a dig crew, a boat crew. Tabitha and Shelly were promised a new world and dismissed by letter; they take in people the flood made homeless. Matt turns in chapter 4. Nobody dies. Tabitha's partner leaves her, the lower ring stays flooded, both answer to the Leaders, and Drake's "virtuous heart" names them.

**Rival and Wally.** The rival evacuates Sootopolis in the storm, answers "…I'll think about it." in chapter 0, works for Birch, fights at 76 and at the League's door. Wally fights beside the player before his father, which closes the parents' thread, then on Victory Road.

**Mentor.** One shared arc in four new scenes with a box or two of the mentor's own (18 texts a scene): a want (they came for the Totem Den's Pokémon), a doubt (the Holdouts do by force what the mentor studied), an answer before the League. After a lost arc-2 boss the mentor talks as after a Gym.

**Guardians and Totem.** "It's guarding something old" becomes: it left its post to fetch a trainer. Each leads back to one ruin; the scene needs its name, not a place in the party. Totem is the state of a Pokémon at a cracked seal; the six spot Pokémon are met in it, caught or beaten as today. That makes the ordinary species of Normal, Bug and Ice right. The Den is the one old leak, tended.

**Legendaries.** The type's legendary is the seals' warden: it calmed the clash because the clash was breaking them. One passage per type; the legendaries made by people get a line that admits it, tied to chapter 4. None is a counter to a boss.

**League and ending.** Each room asks one thing: Sidney a punished set-up turn, Phoebe status and length, Glacia snow and screens from turn one, Drake set-up that punishes waiting, Wallace rain and two places built against the player's type. All 30 hold an item, no Full Restores, healing between rooms stays. A loss costs no money, wakes in Ever Grande's Center with the mentor's talk, and is walked again from the lobby. After Wallace, Birch closes the study in the Champion's room: the trainer, not the type. Nothing required follows the credits.

## What it touches

- **Badges and field moves:** eight. Waterfall and Dig come with Badge 8, so later; no arc-2 place needs them (the ruins stand open: the Holdouts read the braille).
- **Wild levels, shops, Vs. Seeker, Totem Den (58 to 82), `sStorySteps`:** a second key beside the Badge count, the seals closed.
- **Quests:** about 24 new Next Step rows; "Legends" becomes "The Mending".
- **Boss bands:** Tabitha, Shelly and Matt are built for 18 types and measured (about 16,200 fights each); captains, the rival and Wally's fight take the partial-advice band.
- **Text:** at least 19 scenes and 145 boxes rewritten (`answers/story-lines.md`); about 30 new scenes, my estimate 700 boxes.
- **Flags and saves:** a new game (O132); the trainer limit rises.

## Fights without a Badge, against new Gyms

A Gym needs a Leader with a reason, Gym trainers, and tips and TMs for 18 types. Arc 2's foes are people met before, and none has a Gym's reason. Ten named fights carry 28 levels in steps of 4; Lazarus climbs 10 over five such fights (one fan guide). This is not the dropped "Act 2 with extra Gyms": it adds no Gym.

## Eighteen journeys

Each chapter ends on the player's own type, is led by the type's guardian and read by the type's mentor. Three seals in any order let a type start where it is strongest (Super Emerald's plateaus: its maker's tables, no player's voice). Today's Badge-8 families, 5 to 12 a type, arrive spread over the chapters.

## Left out on purpose

A ninth Badge; new towns, tiles or art; Safari Zone, Navel Rock and the event islands (scripts untested); a doubles League; caps, candies, faster experience; deaths; a branching choice; a plan for the roster of 48 (1,555 to 1,992 trainers).

## Risks

- 28 levels between two Badges: nobody knows how long players wait. The seal count stands in.
- A late second arc: one writer called Insurgence's overlong. Hence healers, shortcuts, no scene twice.
- Eighteen replays of more text: a short form of seen scenes on New Game+, cost not measured.
- Wally's fight is a double with four Pokémon of one type: test per type. BUG-021's cause is put right before any Totem spot.
- Not known: win rates of the changed League (one simulator job after a build: party at the aces' level, 4 and 8 above, bag open and shut); a person's hours; whether readers accept that the seals answer to type; whether the six closed rooms play (never walked).
- `story-4` and `balance-2` had no second reader. From them: plateaus (0 voices), a League too soon after the story (1), the shut bag and an item on every League Pokémon in three hard hacks (one fan site).

**For the owner:**

1. Badge 8: after the storm as in Emerald (usual; 37 levels then follow the last Badge); at the close of arc 2 (fits best); in its middle, at 74.
2. The League's aces: 86 to 90 (the wish as first written); 92 to 96 (fits best); all at 100.
3. The bag in the League: open as today (usual); shut for both sides (fits a six at 100); open, the five without Full Restores.

## If you read nothing else

Direction B leaves Emerald's story and its seven measured Gyms alone and makes the storm the middle: seven new chapters in places the game already has turn the dismissed admins, the guardians, the Totem and the six legendary spots into one second story, and Juan's Badge closes it at level 86. By the model, the story alone brings six to 87 to 91 and everything to 96 to 100 (slow growers last) before a League at 92 to 96, with no new Gym, Badge, tile or faster experience. Nobody knows yet whether that League holds against a team at 100: that takes changed teams, a build and one simulator job on your yes.
