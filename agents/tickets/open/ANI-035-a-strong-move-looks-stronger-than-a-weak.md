---
id: ANI-035
team: animation
owner_team: art
title: A strong move looks stronger than a weak one, by one rule
status: proposed
resume: -
priority: high
needs_owner: yes
owner_yes: -
size: normal
seen: 1
found_by: The art lead (ui, sprites, animation), round ideas-1
evidence: agents/results/ideas-1/audit/animation-1-bug-to-ghost.md, findings 1 and 2; agents/results/ideas-1/audit/animation-2-grass-to-water.md, findings 4, 5 and 10; agents/results/ideas-1/audit/animation-3-every-other-move.md, "What repeats"; agents/results/ideas-1/research/animation-weight-and-pace.md, "Weight of a strong move" and "Comfort"; agents/results/ideas-1/checks.md, "animation-2-grass-to-water.md"; docs/DESIGN.md, "Hits you can feel, music that turns"; app/src/monotype/feel.c, its head and MonotypeSuperHit; app/src/battle_move_resolution.c, CancelerHitAnimation; app/src/main.c, line 202; agents/results/ideas-1/review-art.md; agents/results/ideas-1/qa-art-and-player-experience.md
depends_on: -
paths: app/src/monotype/feel.c, app/include/monotype.h, app/src/battle_move_resolution.c, app/data/battle_anim_scripts.s, tests/unit/monotype/, docs/DESIGN.md
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What
Weight does not follow power. In the nine types of the first audit, 13 of 90 moves shake the ground or the screen, and 10 of those are the hack's own redraws; of 16 moves with power 100 or more only Eruption and Superpower do. "Shake" here and below means the field or the whole screen. A shake of the target alone is in nearly every hitting move and tells nothing apart: the scripts of Stone Edge, Iron Tail, Body Slam, Outrage, High Jump Kick, Hydro Pump, Wave Crash, Crabhammer and Tackle each shake the target, and Iron Tail (power 100) does it with the very numbers Tackle (40) uses (3, 0, 6, 1; read in app/data/battle_anim_scripts.s). In the other nine types six strong moves (Stone Edge, Iron Tail, Wood Hammer, Crabhammer, Hydro Pump, Wave Crash) change nothing on the screen beyond the two sprites. Among the other 571 moves the same repeats (Body Slam, Giga Impact, Focus Blast, Water Spout): 46 are classed "impact".
How far this holds: stills of one attacker, one target and one pale field, the player's side, no sound; partly taste. A second reader, without the first one's words, agreed on 33 of 40 moves drawn by lot whether a move stays as it is.
How often these are met (round 4, 126 games, both sides): Stone Edge 369, Outrage 166, Hydro Pump 165, Superpower 153, High Jump Kick 126, Body Slam 120.
It holds under A, B and C: no animation depends on the story, and a longer campaign shows each move more often.
What others do: no hack with a published rule of this kind was found, by the researcher or by the reviewer. One developer's note on hit-stop, not about Pokémon <https://note.com/itchie_tatsumi/n/ne288942a96bc?hl=en>, gives stops of 1, 2 and 3 frames for weak, normal and strong hits and says a shake must start with the impact. A study of action games the reviewer found says a stop at the hit, fitting sound and camera movement may strongly shape how hard a hit feels <https://arxiv.org/abs/2208.06155>. One players' thread on the official games says weight is the target's reaction. That is all the outside evidence. For comfort, a published guideline <https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118> counts more than three flashes a second over about a fifth of the screen as failing.
The recorded rule this touches (docs/DESIGN.md, "Hits you can feel", the owner's pick; the head of feel.c says the same): "nothing waits for it", and "A partner trainer's hits and the foe's have none". The first draft added a stop of 2 to 3 frames and acted on the foe's side without saying that both change this rule.

## Expected outcome
A player sees that a 120-power move of theirs landed harder than a 60-power one, in every type by the same rule. Today Fighting, Dragon, Steel and the strong moves of Water read lightest; one rule lifts them with the rest. In my pick no turn grows by a frame and no recorded rule changes. Whether the foe's strong hits get the same weight, and whether a short stop at the hit is allowed, are the owner's, because each changes a sentence of docs/DESIGN.md.

## Proposed change
Three options. Before the pick each is shown on the same six moves, before and after, as trial builds by the animation artist (the team's brief): Tackle 40, Iron Tail 100, Stone Edge 100, Hydro Pump 110, Outrage 120, High Jump Kick 130, filmed at BATTLE SPEED NORMAL and FAST.
A, the usual practice here so far: move by move. The ten most-met weak strong moves are reworked one at a time with the hack's recipe (darken, squash the target, a colour flash, a platform shake). The best look for each; ten tickets of work, and the other forty and more stay light.
B, my pick: one rule by power band, with no stop, for the player's hits. It acts where the super effective jolt acts today: after the move's own animation, as the target starts to blink (CancelerHitAnimation calls feel.c there). Under 80 nothing. From 80 the target is pushed back, away from the attacker, and eases home in about ten frames: 2 pixels from 80 to 99, 4 from 100 to 119, 6 from 120. From 120 the field also shakes for a few frames, the way the jolt moves it. No flash. These numbers are where the trial starts. Like the jolt it is a task beside the battle: nothing waits for it.
C: B with a stop of 2 to 3 seen frames at the hit from power 100, which the two outside sources speak for. It changes "nothing waits for it"; the stop is counted in seen frames, since FAST runs a battle frame twice and would halve it.
What the push adds to the target shake the scripts already have: another moment and another direction. The script shakes the target from side to side while the move plays; the push is one movement backwards at the blink, as the HP bar begins to fall. Whether that reads as weight or as a second wobble is not known. Iron Tail (the same shake as Tackle) and Hydro Pump (the target already shakes for 37 frames) are in the trial for that reason. If the push does not read on those two, the rule is dropped and A is done for the most-met moves.
Left out, one list, built from the tickets and by a script that reads the move scripts: (1) the 24 moves the hack has redrawn: Earthquake, Thunderbolt, Discharge, Flamethrower, Shadow Ball, Iron Head, Bulldoze, Rock Slide, Bite, Take Down, Dragon Pulse, Water Pulse, Night Slash, Air Slash, Rock Tomb, Moonblast, Psychic, Psybeam, Power Gem, Acrobatics, Zen Headbutt, Foul Play, Bug Buzz and Spark (ANI-002 to ANI-029; the first draft said 22); (2) the four the owner settled: Aerial Ace, Brick Break and Knock Off kept as they are (ANI-012, ANI-019, ANI-027) and Mud Shot declined (ANI-022); (3) every move whose own script already moves the field or the whole screen. A script that shakes only the target leaves no move out.
Which power counts: the power the damage was worked out with. Six moves stand in the table with power 1 because theirs is worked out in the fight (Heavy Slam, Low Kick, Grass Knot, Gyro Ball, Seismic Toss, Night Shade): the first four take the power of that hit, the two with fixed damage get nothing. A move that strikes several times is judged by one strike's power and only on its first strike, as the jolt is (Icicle Spear, 25 a strike, gets nothing). In a double battle a move that hits two targets pushes each.
One order when several things meet on one hit, the same in the proposal on the critical hit: first the jolt and tint of the player's super effective hit, as today and unchanged; then the push; the field shake of the top band runs only when the jolt does not, so the field never moves twice at once; the critical sign is a burst on the target and a sound and moves nothing, so it may run with both. A hit that is super effective, critical and of 120 power shows the jolt, the push and the burst, and that clip is looked at for comfort.
The base already holds a task that shakes a target by the move's power or the damage dealt, used in 27 places of the script file (found by name, not read): a building block, and a sign that the idea is the engine's own.
Why B: the finding is one pattern and not many faults; it serves all 18 types at once; it changes no recorded rule and no turn's length; it is cheap to try and to take out again. A cannot reach the number of moves. C may feel best and bends a rule the owner set.
Cost: normal. One piece of code in feel.c beside the jolt, the list of moves left out, the trial builds.
Risks: the push may not show on top of a script's own shake (the trial on Iron Tail and Hydro Pump answers it); double battles; comfort (a field shake only in the top band, no flash, nothing with BATTLE SCENE off); at FAST the push and the shake last half as long to the eye, as the jolt does today; fast movements cannot be judged on sheets, so the GIFs and `--step 1` are used.
First: nothing from another team for B on the player's side. The owner's look at the six pairs, and the owner's word on the foe's side and on the stop.

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** Review must-fixes are put right (rule changes named, one order of precedence, 24 redrawn moves, the power rule). Move use counts, shake scripts and code references hold. Correct before filing: 'Six moves stand in the table with power 1' is false (moves_info.h has many more, Counter, Night Shade, Flail, Reversal and Return among them), though the stated rule still covers them. Crabhammer also tints the screen briefly. Partly against: my search shows screen shake is a motion-sickness concern outside Pokemon, and some games offer a setting; here only BATTLE SCENE off removes it. Option C and DESIGN's 'nothing waits for it' must change together.

## Accepted when
The test that fails without the change, in tests/unit/monotype.c: the player's 120-power hit starts the push and the field shake and a 40-power hit starts neither; Heavy Slam takes the power of its hit; a move of the left-out list starts nothing; with a super effective hit the field shake does not start beside the jolt; with BATTLE SCENE off nothing starts; the turn takes exactly as many frames as before (in option C: no more than the stop).
The owner has seen the compare sheets and GIFs of the six moves (`uv run tests/play/anim_sheet.py MOVE --before DIR`), at both battle speeds, and with `--side foe` if the foe's side is wanted. The tests "Move Animations don't leak" pass. The frames of each clip before and after are listed.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-art.md.
- 2027-01-01, the orchestrator: paths set to 'app/src/monotype/feel.c, app/include/monotype.h, app/src/battle_move_resolution.c, app/data/battle_anim_scripts.s, tests/unit/monotype/, docs/DESIGN.md' (it was 'app/src/monotype/feel.c, app/include/monotype.h, app/src/battle_move_resolution.c, app/data/battle_anim_scripts.s, tests/unit/monotype.c, docs/DESIGN.md').
