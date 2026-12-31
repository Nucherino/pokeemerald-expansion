# What the checkers said of the five answer papers

*Dec 31, 2026, afternoon. Two agents that wrote none of the five papers looked 46 of their statements up in the game's files: 31 hold, 8 hold in part, 3 were
wrong, 4 could not be settled. The writers' papers were corrected afterwards; this page says what was wrong, so that nobody carries an older number on.*

## What to know before you plan with them

- **Every experience figure assumes that all of today's trainers are beaten.** The figures by growth rate agree with
  `agents/orchestrator/level_curve.py` (`--share 1`): to 90 and to 100 erratic 26 and 45, fast 47 and 83, medium-fast 72 and 117, medium-slow 80 and 129, slow 105 and 162, fluctuating 149 and 235.
- **Plan on 16 Rare Candies before the League.** Birch's prizes for many kinds caught lie out of reach for one type.
- **The Vs. Seeker wakes only the 64 trainers who have a team for it**, not every route trainer; a lost League run may be repeated, and each loss costs money.
- **The story's numbers (98, 145 and 543 text boxes) are what cannot stay as it is, not what is to be written.** That of direction A rests on the writer's judgement. A line with a
  type's name exists 18 times, a mentor's scene is 18 texts, and a new chapter is new text.
- **`docs/DESIGN.md` is right about the legendary "at Lv50 before Juan".** The paper on doubtful faults had called the line misleading.
- **The fault behind BUG-021 is real**: 3 of 7 recorded fights with Golisopod ended without a win or a catch, and the script counts any such end as a legendary that is gone. Raging Bolt's Dragon Tail can
  do the same against a target at Lv54 or lower.
- **The forced fights were counted too low at first** (105, at the lowest 70), because the model walked through the bodies of trainers. Counted again with the bodies in the way they are 116, at the lowest 77. The
  truth lies between, as a trainer who has seen the player has left his square; four of them stand face to face with a neighbour and are fought in any case, so about 109 to 116. The second checker looked at the
  recount too: its sums hold, and five sentences were made more exact.

## Statement by statement: what was wrong or only partly right

| Paper | Statement | What is right |
|---|---|---|
| [levels-by-type](levels-by-type.md) | Birch gives candies at 25, 75, 150 and 250 kinds | true, but 250 cannot be reached with one type (the widest roster has 69 families); whether 150 can was not counted |
| levels-by-type | "route trainers again, Vs. Seeker" | only those with a rematch row answer (`GetRematchTrainerIdVSSeeker` in `app/src/vs_seeker.c`) |
| [places-ready](places-ready.md) | 39 unused flags | a list, not the supply: 73 more (`FLAG_UNUSED_0x4A7` to `0x4EF`) are as unused by name |
| places-ready | only Lilycove and Sootopolis change tiles | by their story; Fortree's bridges change tiles in play too (`app/src/field_tasks.c`, lines 473 to 496) |
| [story-lines](story-lines.md) | "at the least" 98 boxes for A | an estimate: its scenes and lines are picked by judgement; three boxes on Rayquaza in Pacifidlog are not in the count |
| [doubtful-faults](doubtful-faults.md) | `docs/DESIGN.md` misleads on the legendary at Lv50 | **wrong**: after the calm in Sootopolis the summit shows the legendary with no Badge test, before Juan's door opens (`app/data/maps/SkyPillar_Top/scripts.inc`, lines 19 to 35) |
| [forced-fights](forced-fights.md) | the list of fights that cannot be avoided; 70 as the lowest possible number | **wrong twice**: trainers were missing (Devan and Clark on Route 116, Kaleb and Alyssa on Route 110); counted again with bodies in the way, eleven names came to it. Tammy on Route 121 blocks only while a walking neighbour stands in the way: named in the paper, not counted |
| forced-fights | the 56 stops are the quest log's steps | a list by hand in the order of the quest log's flags |

## Not settled

- The cells of the table "families by stretch" in levels-by-type (only its sums were compared).
- Whether 34 or 35 variables are unused: one more search over every value decides it.
- The longest walk without an event (433 steps, 431 in the first count): 255 of them were measured a second time.
- Of doubtful-faults the parts 4 to 7 (totals, the extra shiny roll, experience, the level cap, the rule texts) were not looked at by the checker.
- Nothing was played, and no picture of a screen was taken.
