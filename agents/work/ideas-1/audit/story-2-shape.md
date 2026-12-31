# Audit, story, part 2 of 2: the shape and pace of the campaign

*Paper of the round `ideas-1`, audit, seat `player-experience.playtest-coordinator`. Handed in on Dec 31, 2026, 13:00 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

Round `ideas-1`. Audit only: nothing here is a proposal.

**How to read the numbers.** Levels are the base parties in `app/src/data/trainers.party` and, for the rival and Wally, `app/src/monotype/data/rivals.h`, before the per-type shifts (Gyms -4 to +3, League -4 to +2, rival and Wally -7 to +3). `evidence/trainers.csv` holds placeholder rival and Wally parties and counts swap pairs as team members, so it was not used for those. Hours and player levels are round 4's 126 games: agents with Fly and instant text, played before the boss changes of Dec 29. "Lv x/y" is the median highest and average party level at the first try at that stretch's Gym.

## The campaign in play order

| Stretch | Story steps (`sStorySteps` rows) | Places needed | Required fights (ids without `TRAINER_`) | Optional | h | Players |
|---|---|---|---|---|---|---|
| Start to Badge 1 | rival, Pokédex, Dad, Rustboro, Roxanne (7 rows, 2 are the gift variants) | Routes 101-104, Oldale, Petalburg, Woods, Rustboro | `*_ROUTE_103_*` 5; `GRUNT_PETALBURG_WOODS` 9; `ROXANNE_1` 11 | 21 route trainers (median top 7); Petalburg gift; 3 Gym trainers 8-9 | 0.6 | 14/13 |
| to Badge 2 | theft, goods, PokéNav, boat, Brawly (5) | Rusturf, Rustboro, Route 104 cottage, Dewford | `GRUNT_RUSTURF_TUNNEL` 11; `BRAWLY_1` 16; `*_RUSTBORO_*` lead 15 (can be declined) | 14 trainers (median 9); type quest; 6 Gym trainers 13-14 | 0.5 | 19/17 |
| to Badge 3 | letter, boat, Dock, Stern, Mauville, Wally, Wattson (7) | Granite Cave, Slateport, Museum, Route 110, Mauville | `GRUNT_MUSEUM_1,2` 14-15; `*_ROUTE_110_*` lead 20; `WALLY_MAUVILLE` lead 21; `WATTSON_1` 25 | 39 trainers (median 15); Seashore House; Trick House; 5 Gym trainers 21 | 0.8 | 26/25 |
| to Badge 4 | Fallarbor, Meteor Falls, Mt. Chimney, Lavaridge, Flannery (5) | Routes 111-114, Fiery Path, Fallarbor, Meteor Falls, Mt. Chimney, Jagged Pass, Lavaridge | `GRUNT_MT_CHIMNEY_*` 20, `GRUNT_JAGGED_PASS` 22; `TABITHA_MT_CHIMNEY` 26; `MAXIE_MT_CHIMNEY` 28; `FLANNERY_1` 33 | 59 trainers (median 19); Winstrates; first trial; Totem Den; 8 Gym trainers 27-29 | 1.1 | 32/30.5 |
| to Badge 5 | Norman (1) | Petalburg | `NORMAN_1` 34 | 7 Gym trainers 30 | 0.4 | 35/33 |
| to Badge 6 | Institute, Fortree, Scope, unseen thing, Winona (5) | Routes 118-120, Institute, Fortree | `GRUNT_WEATHER_INST_*` 26-28; `SHELLY_WEATHER_INSTITUTE` 31; `*_ROUTE_119_*` lead 32; `WINONA_1` 42 | Surf routes, New Mauville, Abandoned Ship; second trial; 59 trainers (median 25); 6 Gym trainers 34-37 | 1.3 | 42/39 |
| to Badge 7 | Mt. Pyre, Magma Hideout, Harbor, Aqua Hideout, Mossdeep, twins (6) | Routes 120-124, Mt. Pyre, Jagged Pass again, hideouts, Slateport again, Lilycove, Mossdeep | Pyre, Magma, Aqua grunts 28-32; `TABITHA_MAGMA_HIDEOUT` 38; `MAXIE_MAGMA_HIDEOUT` 40; `MATT` 39; `TATE_AND_LIZA_1` 50 | `*_LILYCOVE_*` lead 42 (29 of 126 fought it); Safari Zone; 57 trainers (median 30); 12 Gym trainers 44-45 | 1.8 | 51/47 |
| to Badge 8 | Space Center to Wallace's door and Juan (14) | Mossdeep, Route 128, Seafloor Cavern, Sootopolis, Cave of Origin, Routes 129-131, Sky Pillar | `GRUNT_SPACE_CENTER_*` 26-32; `MAXIE_MOSSDEEP` 52 with `TABITHA_MOSSDEEP` 40; Seafloor grunts 35-36; `SHELLY_SEAFLOOR_CAVERN` 44; `ARCHIE` 50; `JUAN_1` 59; all three trials | Shoal Cave, Pacifidlog; 70 trainers (median 34); 10 Gym trainers 47-50 | 1.6 | 58/54 |
| Badge 8 to the League | gate (3 spots, 4 rematches), Victory Road, rival (2 rows and the gate counter) | 3 of 6 spots, 4 old Gyms, Victory Road, Ever Grande | grunts 48-54; legends 50-55; `MAXIE_TERRA_CAVE` 53 / `ARCHIE_MARINE_CAVE` 55 if chosen; `<LEADER>_5` 62; VR trainers 54-57; `WALLY_VR_*` lead 64; `*_EVER_GRANDE` lead 66 | other 3 spots and 4 rematches | 2.9 with the League | 71/67 |
| League | challenge (1) | League | `SIDNEY` 67, `PHOEBE` 68, `GLACIA` 71, `DRAKE` 70, `WALLACE` 72 | none | in the above | ends about 74/69 |

"Required" is what the story or a door asks. Which route and Gym trainers are forced by sight lines was not checked.

## Where it is thin or crowded

- **Thin: Badge 4 to 5.** One step, no new place. At Badge 5, 25 of 59 reviews in the story digest scored 6/10 or lower (Badge 6: 9 of 20; Badge 3: 1 of 28). The reviews are about the whole stretch behind them, so this does not prove the cause.
- **Crowded: Badge 7 to 8.** 14 of the story's rows, the whole legendary climax.
- **Errand: after Badge 8.** Juan won to the first try at Sidney took a median 118 game minutes, 31 trainers and 14.5 wild battles (122 games). 80 of the digest's 206 hints were asked at Badge 8 (6: 52; 7: 37).
- **Walking back.** Before Fly: to Littleroot, and Rustboro to Route 104. Later: Route 112 and Mt. Chimney twice, Route 120 to Fortree, Slateport and Sootopolis twice, four old Gyms. In 66 of 126 games at least one review names walking back (keyword count, not read one by one).
- **Jumps.** Gym aces 11, 16, 25, 33, 34, 42, 50, 59; League 67-72. Winona, Tate and Liza and Juan each step up 8 or 9.
- **Drops.** Villain fights sit under the party (round 4: 94-99% first-try wins, on older bosses). Route trainers fall from about 6 to 20 levels under the party average. After Juan most required foes are under Juan's 59.

## Places the story does not use

310 of 519 maps were entered by no game: 115 rooms, 87 facility, link or contest maps, 46 places, 28 closed event islands, 24 secret bases, 10 unused.

- **Never entered:** Safari Zone (6 maps), Mirage Tower (4), Artisan Cave (2), Altering Cave, Mt. Pyre 3F-6F (has trainers 26-32), Abandoned Ship interiors, Shoal Cave lower rooms, Meteor Falls back rooms, Ancient Tomb. (Totem Den too, but the map may be newer than round 4.)
- **Barely entered:** Desert Underpass (1 game), Island Cave (6), Scorched Slab (8), Desert Ruins (13), Abandoned Ship (at most 21), Route 134 (36), New Mauville (37), Route 115 (45).
- **Closed to normal play:** Southern, Faraway, Birth Island, Navel Rock. Their tickets come only from mystery-gift and cable-club scripts.

Some of these are trial places for one or a few types, so "unused by the main line" is not "unused".

## Where a chapter could stand

| Between | What opens the next part today | What to watch |
|---|---|---|
| Badge 2 and Route 110 | `FLAG_DELIVERED_DEVON_GOODS` | early; no Fly yet |
| Badge 4 and Norman | Norman fights at four Badges | the thinnest stretch; no Surf until Norman, so land only; Strength is available |
| Norman and Route 119 | Surf (Badge 5); then `FLAG_HIDE_ROUTE_119_TEAM_AQUA` | Surf opens many unused waters at once |
| Winona and Mossdeep | `FLAG_RECEIVED_RED_OR_BLUE_ORB`, then `FLAG_TEAM_AQUA_ESCAPED_IN_SUBMARINE` (the Wailmer) | the villain plot is already running |
| Twins and the Seafloor | `VAR_MOSSDEEP_CITY_STATE` 3, `FLAG_RECEIVED_HM_DIVE` | plot urgency is high |
| Storm and Juan | `FLAG_SOOTOPOLIS_ARCHIE_MAXIE_LEAVE`, `FLAG_RECEIVED_HM_WATERFALL` | a calm moment |
| **Juan and Victory Road** | `FLAG_LEAGUE_GATE_OPEN`, set by `EverGrandeCity_EventScript_LeagueGate` after `CheckMonotypeLeagueGate` | all field moves, no urgency, the gate already counts deeds; saves that passed it stay open |

Costs that come with any new chapter, and more with a new Badge: rows in `sStorySteps` (grouped by Badge count), the wild level cap (`sNextAces`, 9 entries), Totem Den and Vs. Seeker tiers, per-type level shifts for each new boss, mentor texts for 18 types, story check and hints. Trainer flags are full (864 of 864, `constants/opponents.h`). Field moves hang on the eight Badges.

## The way to 90 and to 100

**The formula.** A foe gives `yield x level / 5`, half to a member that was not sent out, times `((2L+10) / (L+P+10))^2.5` for foe level L and member level P, plus 1. There is no level cap.

**The distance.** From 67 to 90 a medium-fast Pokémon needs 428,000 experience, to 100 it needs 699,000. About 70% of everything from 0 to 100 lies above 67, for every growth rate.

**The model.** Six in the party, each sent out against one foe in six, no friendship bonus, no wild battles. Over every trainer in story order it gives 14, 18, 27, 33, 35, 42, 50, 58, 66 at the stretch ends; round 4's averages were 13, 17, 25, 30.5, 33, 39, 47, 54, 67. It is a model, not a measurement.

| From 67 | gives |
|---|---|
| the 4 unused rematches | to 69 |
| the other 3 spots' grunts | to 68.5 |
| all that a minimum player skips before the gate | to about 71 |

| To reach | Foe Pokémon at party level (medium fast / slow) | 10 levels under | Wild battles at 61 | Days of all 8 rematches |
|---|---|---|---|---|
| 80 | 140 / 170 | not computed | not computed | not computed |
| 90 | 260 / 325 | 350 | 490 | 10 |
| 95 | 330 / 410 | not computed | 670 | 13 |
| 100 | 400 / 500 | 530 | 885 | 17 |

For scale: the trainers from Lilycove to Juan hold about 330 Pokémon, the whole one-time list about 890, and round 4's games beat a median 369 trainers. A rough time, agent hours: 3 to 5 more for a party at 90, 4 to 7 for 100 (two crude methods: foes per hour, and the post-Juan experience rate). A person needs more.

**Repeatable sources are low:** wild 61, Totem Den 46, route rematches a median 31 (maximum 46), Leader rematches 62 once a day.

**Goal B (the whole roster)** is not goal A made longer. Only the party gets experience, and a catch joins at 61 at most. A run can catch 39 families on average: about 30 million experience against 4.2 million for six, about seven times, or some 2,900 par-level foes.

**League aces at 90** mean about 18 levels above Wallace today, and a party arriving about 23 levels higher than now to keep today's relation (average near Sidney's ace). No win rate exists at those levels.

## Not known

Forced against optional trainers; a person's hours; levels on today's bosses; win rates at 90 or 95; the growth mix per type; what friendship and Rare Candies save; room in the save for new trainers.

## Questions for the researcher

1. Which hacks end their League near 80, 90 or 100, how long are they, and what do players say about the last third?
2. How do they pay for those levels without boosted experience: trainer density, repeatable fights, gauntlets, or candies? What do players call grinding?
3. Where do hacks that lengthened Hoenn or another region put the new chapters: between Gyms or between the last Gym and the League? Which placement is praised or called padding?
4. How do they keep a stretch without a Gym alive (villain bases, guardians, tournaments), and how long before players ask for the next Badge?
5. Which of them reused Safari Zone, Abandoned Ship, Mirage Tower or the event islands for story, and how was it received?
6. Do they raise route trainers with the story, scale them, or leave them? What do players prefer?
7. How do monotype or challenge hacks handle the benched roster: Exp. Share to the box, a training facility, level-up services? With what complaints?
8. Which hacks reach 100 before the League and keep it a contest (boss items, teams, doubles, no-item rules)?

## The findings in one table

| # | what | where | evidence | cases | weight |
|---|---|---|---|---|---|
| 1 | Badge 4 to Badge 5 is the emptiest stretch: one story step (fly to Petalburg), no new place, no route trainers, 7 Gym trainers all Lv30 and Norman (ace 34, against 33 for Flannery before it). | sStorySteps rows with badges=4; TRAINER_NORMAN_1; PetalburgCity_Gym | quests.h has exactly one row for badges=4; badges_r4.md gives a median 0.4 h for the stretch against 0.5 to 1.8 h for the others; in r4-story.txt 25 of 59 reviews written at Badge 5 score 6/10 or lower (at Badge 3, 1 of 28; at Badge 8, 7 of 58). | 126 games for hours; 59 reviews (only those holding a story word) | high |
| 2 | Route and dungeon trainers fall further behind the party as the game goes on: the median top level per trainer is 7, 9, 15, 19, 25, 30, 34 for the stretches up to Badges 1 to 8 (none new in the 4 to 5 stretch), while the party averages 13, 17, 25, 30.5, 39, 47, 54 at those Gyms. | agents/work/ideas-1/evidence/trainers.csv, non-Gym non-story trainers grouped by map | Scratch script over trainers.csv (map-to-stretch assignment by hand); party levels from gym_attempts.csv, round 4 first tries. DESIGN.md records that only the Gym trainers were raised. | about 300 trainer entries; 126 games for party levels | high |
| 3 | After Juan (ace 59) the required foes are mostly lower: spot grunts 48-54, legends 50-55, Victory Road 54-57; only rematches (62), Wally (62, lead 64), the rival (64, lead 66) and the League are higher. The stretch is an errand (3 of 6 spots, 4 of 8 rematches) with little story. | EverGrandeCity_EventScript_LeagueGate; CheckMonotypeLeagueGate; data/legendary_spots.h; rivals.h | Levels from trainers.party and rivals.h; round 4: Juan won to first Sidney try median 118 game minutes, 31 trainers, 14.5 wild battles; party average 54.3 to 66.7; 117 of 126 games won exactly 4 rematches. r4-story.txt: 80 of 206 hints at Badge 8. | 122 games for the timing; 126 for rematches | high |
| 4 | A League at 90 or 100 is far past what one-time content gives. From 67, the fights a minimum player skips before the gate (4 rematches, 6 grunts, 3 legends, 1 cave boss) give about +4 levels. 90 needs about 260 more foe Pokemon at party level, 95 about 330, 100 about 400 (slow growth 325, 410, 500; foes 10 levels under: 350 to 90, 530 to 100). | battle_script_commands.c ApplyExperienceMultipliers; experience_tables.h; trainers.party | Own model of the game's scaled-experience formula, six in the party with Exp. Share, each sent out against 1 foe in 6, no friendship bonus, no wild battles. Run over every trainer in story order it gives 14, 18, 27, 33, 35, 42, 50, 58, 66, against round-4 party averages 13, 17, 25, 30.5, 32.7, 39, 47, 54, 66.7. | model; checked at 9 points against 126 games; not a simulator run | high |
| 5 | Level 100 for the whole obtainable roster (goal B) is a different order of size from level 100 for six (goal A): Exp. Share reaches only the party, a late catch joins at 61 at most, and a run can catch 39 families on average (30 to 60). | monotype.c sNextAces (wild cap); DESIGN.md "Pokemon and moves" | Medium-fast: six from 67 to 100 need about 4.2 million experience; 39 Pokemon from 61 to 100 need about 30 million (about 7 times), or some 2,900 par-level foe Pokemon by the same model, over 3 times the game's one-time trainer list (about 890). | arithmetic on the tables; family counts as DESIGN.md states them | high |
| 6 | Repeatable experience before the League tops out low: wild Pokemon at 61 at most, the Totem Den at 46, route Vs. Seeker teams at a median 31 (maximum 46), Gym rematches at 62, once a day each. | sNextAces; trials.c sDenLevels; vs_seeker.c GetGameProgressFlags; trainers.party _3 and _5 teams | From 67 to 90 by the model: about 490 wild battles at 61, or 10 days of all 8 rematches; to 100: about 885 wild battles or 17 days. | code reading plus model; 65 route rematch teams | high |
| 7 | Gym aces jump unevenly: 11, 16, 25, 33, 34, 42, 50, 59, then League 67 to 72. Steps: +5, +9, +8, +1, +8, +8, +9, +8. In round 4 the villain fights were near walkovers (94 to 99% first-try wins) and the dips were Flannery, Winona, Tate and Liza and the Route 110 and 119 rival (59 to 66%). | trainers.party; agents/results/bosses_r4.md | First N of each party (N = Party Size); win rates from round 4, before the Dec 29 boss changes, so they do not describe today's bosses. | 126 games | normal |
| 8 | Players walk back often, partly by design: before Fly (Littleroot, Rustboro to Route 104), Route 112 and Mt. Chimney twice, Route 120 to Fortree, Slateport and Sootopolis twice, and four old Gyms after Badge 8. | sStorySteps texts; STORY.md steps 3, 10, 18, 20, 24-31 | Keyword count over round-4 reviews in agent_reports.md: 66 of 126 games have at least one review naming walking back or backtracking. Crude: matched words, not read one by one; the agents fly. | 1145 reviews from 126 games | normal |
| 9 | Of the 310 maps no round-4 game entered, only 46 are places; 115 are rooms, 87 facility, link or contest maps, 28 closed event islands, 24 secret bases, 10 unused. Real candidates: Safari Zone (6), Mirage Tower (4), Artisan Cave (2), Abandoned Ship interiors, Shoal Cave lower rooms, Mt. Pyre 3F-6F (trainers Lv26-32), Meteor Falls back rooms, and Southern, Faraway, Birth Island and Navel Rock (tickets only from mystery-gift scripts). | places_r4.csv; app/data/maps/*/map.json | Script sorting by map name and map_type (the sorting rule is mine). | 519 maps, 126 games | normal |
| 10 | Trainer flags are full: TRAINERS_COUNT_EMERALD equals MAX_TRAINERS_COUNT_EMERALD (864), and the file's comment says more needs flag space moved or more save space. A new chapter with new trainers depends on that, or on reusing unused ids. | app/include/constants/opponents.h:866-881 | Read the defines and comment. flags.h still names 325 FLAG_UNUSED entries; vars.h names only about 2 unused story variables. Which ids or flags are truly free was not checked. | code reading | high |
| 11 | The evidence table trainers.csv misleads for the rival and Wally (placeholder parties: Ever Grande rival 1 Pokemon Lv50, Wally VR 53-57, Wally Mauville 16) and counts swap pairs and spares as team members. | agents/work/ideas-1/evidence/trainers.csv; app/src/monotype/data/rivals.h; teams.c | Real levels are built in code: rival 5, 13, 18, 30, 40, 64 and Wally 19, 62, lead +2 except Route 103. TRAINER_ROXANNE_1 lists 9 Pokemon and fields 3. | all rival and Wally fights; tailored bosses | normal |
| 12 | DESIGN.md's calculated arrival at Sidney (60-61 on the shortest road) is well under what round 4 played (average 66.7, highest 71). | docs/DESIGN.md, "Levels after Badge 8" | The document itself marks it calculated, not played, and made before the rematches went up. | 126 games | low |

## Not known (as handed in)

- Which route, dungeon and Gym trainers are forced by sight lines and which are optional. Could be found with a script over map.json sight ranges and collision, or from a story-check trace.
- How many hours a person needs. All hours here are agent game-clock hours (Fly, instant text). Needs an owner-approved study with human players.
- What levels players reach on today's game: round 4 predates the Dec 29 boss changes (e.g. Winona was 45, now 42). Needs a player round (paid, on the owner's yes).
- Win rates at a League of 90, 95 or higher for the 18 types, strong, neutral and weak, and a level-100 party against today's League. Needs simulator jobs on the owner's dated yes; no number exists.
- Experience needs per type: the growth-rate mix of each type's catchable roster (slow needs about 25% more than medium fast). A read-only script over the wild lists and species_info would give it.
- How much friendship (x1.2 experience from 220), Lucky Egg and the Rare Candies on the ground (about 18 map lines name one; not verified obtainable) shorten the way to 90 or 100. Script.
- Whether new trainers, maps and flags fit the save and ROM (trainer ids are at the maximum). Engineering to answer.
- Whether the event islands can be opened in this hack and are usable as they stand. Maps team, with pictures.
- Whether the TotemDen map existed at round 4 (git history begins Dec 29), so its 0 of 126 is not read as unused.
- Time lost to walking against time in fights and scenes. Would need a script over stored session logs, which I did not read.

## Not reached (as handed in)

- A per-type view of the campaign: trial places and guardians per type, growth-rate mix per type, which types find which stretch thin.
- The content of the villain, legendary and mentor scenes (whether motives are clear); assumed to be part 1 of this audit.
- agent_reports.md beyond keyword counts, and reading the story digest's 294 reports one by one; no interview answers exist for round 4 (0).
- Post-game content beyond its effect on the level curve.
- Map pictures of the unused places; no emulator or sheet was used.
