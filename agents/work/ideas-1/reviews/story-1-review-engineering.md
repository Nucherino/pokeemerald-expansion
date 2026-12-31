revise

Paths are under `app/` unless named. "Paper" is `story-1-campaign.md`. Read from code and one read-only tool. Nothing was built or run in the game.

## Must fix

1. **The ruins do not open with mark 1.** The Sealed Chamber needs Dig. The party menu offers Dig to a Pokemon that has not learned it only with Badge 8 (`src/party_menu.c` (line 3186)). Move that gate too.
2. **The storm caves are missing from the gates.** The Weather Institute opens them only at Badge 8 (`data/maps/Route119_WeatherInstitute_1F/scripts.inc` (line 31), 2F line 134). Maxie and Archie sit there before Juan (paper R8, R9).
3. **Two lasting storms cannot be done today.** One variable holds one storm on one route (`include/constants/vars.h` (line 81), `src/field_specials.c` (lines 3511 to 3600)). Weather over two sets of four routes is new code.
4. **"A line or two" is false for two gates** (paper line 42). Safari east needs the Safari game, its step limit and Safari battles switched off. The blocker is `data/scripts/hall_of_fame.inc` (line 16), not line 17. The ferry also needs the ticket (given after the credits, `data/scripts/players_house.inc` (line 451)), the unhidden ship and new stops. `campaign/variant-b1.md` (line 77) calls both "hard". The paper also names no way into Ember Dig or Canopy.
5. **The League gate is left out.** It is three spots and four rematches (`src/monotype/monotype.c` (line 896)), not "eight Badges and six marks" (R14). The spots are now met on the road. Rematches need Badge 8 and top out at 62, after Juan at 92.
6. **The simulator cannot measure a watch Gym as built.** It knows stages by Badge only. At seven Badges it gives the player the type's legendary (`src/monotype/teams.c:30,111`). A class LEADER boss there gets Juan's mentor advice (`src/monotype/sim.c:173,181`). The Gym shift table has eight rows (`data/bosses.h`, `sGymLevelShifts`).
7. **Boss rows are undercounted** (paper lines 151, 183). 21 named fights are new or move far up, not 14: six Leaders, Tabitha, Matt, closed-room Maxie, Maxie Terra, Archie Marine, Shelly, Archie Seafloor, Juan, five League, Wally, rival. At 16,200 fights and 74 to 125 minutes each, that is 26 to 44 machine hours, not 17 to 29. Rematches add more.
8. **Trainer ids and saves.** Free ids: 0 of 864 (`campaign-facts.md` (line 165)). 129 new fights need a higher limit, which breaks every old save. The paper says neither. Its "old save past Mossdeep needs a rule" is wrong: the owner decided old saves need not load (`campaign-facts.md` (line 151)).
9. **Part 1 is not a playable state as written.** Line 167 hands marks out by test script. Line 174 uses a Mossdeep clerk. Without mark 3 there is no Waterfall and no Ever Grande. No part lists its story check steps, unit tests or simulator boss list, though the gates and Waterfall break today's ones.

## Should fix

- **"On arrival" levels are after the Leader fight** (lines 114 to 120). Gym 8 arrival is 59, not 60. Forced-only arrives at 47, so 10 under, not 9.
- **Maps:** line 15 says four new maps. Line 38 and the road mean eight.
- **Koga's map sprite** uses a palette loaded only in the FireRed build (`src/event_object_movement.c` (lines 535 to 551)). By the code it would show wrong colours. The fix is small.
- **Spot grunts:** twelve at 48 to 54 stay beside legendaries at 58 to 88. The two at Island Cave already exist (`GRUNT_SPOT_9`, `10`). The plan counts them as new.
- **Other Badge-7 systems are not named.** The wild level rule stops raising at 49 (`monotype.c:312,343`) until the new steps exist. The Totem Den stays at 42 (`trials.c` (line 257)). Wild Pokemon over 60 are a fifth harder to catch until Juan. The six new Gyms have no Gym TM and no mentor advice, though win targets assume advice.
- **Mirage Tower "as today"** shows at random and falls after the fossil. A fixed scene needs that changed.
- **Cave of Origin:** also gated at `SootopolisCity/scripts.inc` (line 782), `CaveOfOrigin_1F:7` and `B1F:24`.

## What holds

- "25 files read Badge 8" is true: 29 in `app/`, less two flag headers, `debug.inc` and a FireRed script.
- Plan and road match: levels, villain fights and id counts. 129 new and 40 raised add up.
- The tool reproduces every quoted figure (see the arrival note).
- All six picks have both picture files (see Koga). A new LEADER entry gets the title and music. The Frontier entries can stay.
- Obedience does not break: own catches always obey (`include/config/battle.h` (line 398)). Only traded Pokemon over 80 would not. TM shops are complete at seven Badges.
- The Underpass, Steven's cave and Sootopolis lines are right. A fourth unlock kind is right. The Badge alone allows the field move, so Wallace's later HM does no harm.
- About 31 flags fit in 279. Eight maps fit in 18.
