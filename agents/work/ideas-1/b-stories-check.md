**Counts: 31 hold, 8 hold in part, 5 wrong, 2 not settled.** Seat engineering, read only.

## 1. "Read first"
- Holds: aces 11 to 59, League 67 to 72, no Leader or League member for the six types (`trainers.party`).
- In part: Steven is 75 to 78, but only 3 of his 6 are Steel (Skarmory, Aggron, Metagross). A Steel hall needs a new team.
- In part: `docs/DESIGN.md` (line 404) says "mentors as **optional** Leaders". Missed, `DESIGN.md` (line 27 to 28): "A new Gym only where the story needs one, **never to raise the Badge count**." Suggestions 1 and 5 add six Badges.

## 2. Levels of today's fights
Holds. Gyms (Norman 34, Winona 42), Matt 39, Maxie 40, Maxie 52, Archie 50 match.

## 3. Ladder of suggestion 1
- Holds: 3 to 6 above each new Leader; 98, three quarters 96, slow 93, forced 87.
- In part: "126 new trainers". `plan-s1.txt` also has 20 "Storm road raised" trainers on top of today's. Without them: 94, not 98.
- Hall levels match the road. Villain fights do not: the road has 59, 71, 83; the plan has 65, 77, and no third.
- At 98 the six is 8 above Juan (90).

## 4. Places
Holds: every named map exists. The five new squares are empty and match B2. All 194 mark lines match the JSON, B1 or B2 squares.

- **Wrong: Steven's cave before Juan (1, 2, 3).** The way needs Waterfall (`map_check.py MeteorFalls_1F_1R`). Waterfall is Juan's Badge (`field_move.c` (line 119)).
- **Wrong: the wreck's hidden floor in 5, line 6.** It needs Dive, Tate and Liza's Badge (`field_move.c`), five lines later.
- **Wrong: "Island Cave already open".** The three ruins need eight Badges (`braille_puzzles.c` (line 98)). The Desert Underpass too (`Route114_FossilManiacsTunnel/scripts.inc` (line 16)), and the Cave of Origin's door. Suggestions 1 to 5 use some of these before Juan. Moving the gates is not costed.
- All can be built by moving gates or adding doors.
- Not settled: room for a hall. Tent battle rooms are 10x9 and 13x9, and in use today. The hidden floor is six small cabins.

## 5. Engine
- Holds: 69 files (`campaign-facts.md` (line 162)), 29 files (`answer-engineering.md` (line 39)), Magma Emblem is a key item (`items.h` (line 14885)), weather caves move, Wally picks the type, Totem state exists (`settotemboost`).
- In part: "about 750 teams" is A's figure, from Wattson up, with rematch teams.
- **Wrong: lending via `practice.c`.** It swaps the whole party for the guardian alone, against a wild foe that only knows Tackle. Nothing is won. It cannot add a legendary to a trainer fight. That is new work (suggestions 2 and 5).
- **Wrong: "trainer-class pictures, as the mentors have today".** Mentors have only stock map sprites (`mentor.c` (line 54 to 92)) and never battle. Of Bugsy, Clay, Erika, Janine, Valerie, Jasmine, only Erika has a battle picture and map sprite. Five have neither.

## 6. Types
Holds: 0 (Ghost) to 5 (Rock), today 0 to 3, recounted. Steven walls Ice, Rock, Fairy by the chart.
In part: "one mirror". Water meets two, Juan and Wallace.

## 7. Research
Holds: Reborn, Light Platinum, Unbound, Omega Ruby, Black 2/White 2, Rocket Edition, Rejuvenation, Cosmog, Emerald EX, event islands, "praise length".
In part: Scarlet and Violet (`story-6` (line 55)). The legendary cannot join the team until after the credits, apart from the finale. The returned powers are for riding, not battle.

## 8. Owner's words
- Holds: nothing required after the Champion; no leaderless remnants; both kinds of place.
- In part: the legendaries. 5 puts sleepers 4 to 6 on no road line and no mark. 2 has three in a row after Juan. 1 has none before Mossdeep.
- In part, cost: 2 lists "one new named boss" but also has Tabitha 62, Shelly 70, Matt 78, not built by type today (`answer-engineering.md` (line 24)). So "cheapest in bosses" is unproven. 4 omits Maxie's and Archie's hall teams.
- 2's new halls come after the storm, not before. The paper says it answers "another way".

## What the owner's page must not say
1. Not "new Gyms are only blocked by an old Dropped line". Your direction also says a new Gym never raises the Badge count. 1 and 5 do.
2. Not that Steven's cave holds a hall as things stand (1, 2). It needs Waterfall, so its gate or door must change.
3. Not that the legendary spots are open mid-game. Today they need Juan's Badge.
4. Not "lent as a guardian is today". Lending a legendary for a real fight is new work.
5. Not that guest Leaders have art like the mentors. Five of six need battle pictures and map sprites, or stand-ins.
6. Not "Steven, Steel". His team is half Steel.
7. Not "98 with 126 new trainers". It took 146 rows.
8. Not "one new boss" for 2 without the three admins.
