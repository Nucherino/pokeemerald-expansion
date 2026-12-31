# Audit: move animations, part 1 of 2 (Bug, Dark, Dragon, Electric, Fairy, Fighting, Fire, Flying, Ghost)

*Paper of the round `ideas-1`, audit, seat `art.animation-artist`. Handed in on Dec 31, 2026, 13:15 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

Team animation, round ideas-1. No proposal and no ticket; nothing was changed or built.

## What was looked at

- 90 moves, ten a type (Dark, Dragon and Flying as sampled; Fairy has seven): seven moments of each, played once on the built game by `tests/play/anim_sheet.py`. Denser frame strips for about 20 moves.
- Their scripts in `app/data/battle_anim_scripts.s`.
- Uses from `agents/results/moves_r4.md` (126 games, both sides, played before the boss changes of Dec 29).
- These moves cover 10,689 of the 12,587 uses of damaging moves of the nine types in that list.

**Limits.** One user (Dragonite's back), one target (Ampharos), one pale battlefield, the player's side, no sound, no motion. Pictures are every fourth or second frame, so a flash that flickers every frame or a fast shake can be missing. "Hit" is my judgement and partly taste.

## What is there

- Every damaging hit gets the engine's blink, hit sound and HP drain. The player's super effective hits also jolt and tint the field (`app/src/monotype/feel.c`).
- 11 of the 90 have the hack's rework: Thunderbolt, Discharge, Flamethrower, Shadow Ball, Dragon Pulse, Night Slash, Air Slash, Moonblast, Foul Play, Bug Buzz, Spark.
- The owner kept the current Aerial Ace, Brick Break and Knock Off (ANI-012, 019, 027; Dec 26). They are weak to my eye and much used (350, 328, 141), but that is decided.
- None of the 90 shares a script with another move (`anim_sheet.py --list-shared`).

## What is weak

1. **Weight does not follow power** (read). Ground or screen shake: 13 of 90, 10 of them reworked moves. Of 16 moves with power 100 or more, only Eruption and Superpower have it.
2. **Strong moves that look small** (seen): Outrage, High Jump Kick, Dragon Rush, Superpower, Overheat, Zap Cannon (1 use).
3. **The target barely reacts** (read): Dragon Claw shakes only the user; Low Sweep, Brick Break and Assurance have a splat but no target shake.
4. **Nothing reaches the target** (seen): Disarming Voice (`:7503`): noise lines at the user, a pink tint, a 1 px shake.
5. **Type colour or shape missing** (seen, taste in part): Dragon Claw, Breath and Outrage read as fire; Rush, Tail and Twister as rock or leaves. Fighting contact moves are grey paws and fists. Bug Bite and Leech Life have no Bug cue.
6. **Contrast** (seen): Air Cutter, X-Scissor, Dazzling Gleam and Alluring Voice are thin or pale on the pale field.
7. **The "dark" field is hot pink** (seen; palette read in `graphics/battle_anims/backgrounds/dark.png`): Crunch, Dark Pulse, Assurance, Thief, Fell Stinger. Whether it is Emerald's own look is not verified.
8. **Drag** (measured): Eruption 8.0 s, Draining Kiss 5.4, Lunge 5.3, Overheat 5.2, Last Respects 5.1, Parabolic Charge 4.6, Thunder 4.3, Shock Wave 4.2, Night Daze 4.2, Superpower 4.0.

A longer campaign makes drag count for more: the story audit (`story-2-shape.md`) models about 260 more foe Pokémon at party level to reach 90.

## Compared

- **Within a type.** Order reads well in Fire (Ember, Flamethrower, Fire Blast, Eruption), though Heat Wave and Overheat look flat, and mostly in Electric (Thunder is biggest; Zap Cannon is not). It is upside down in Dragon (Outrage 120 and Dragon Rush 100 look smaller than Dragon Pulse 85) and in Fighting (High Jump Kick 130 looks no bigger than Rock Smash 40; Close Combat does read as big). Dark's and Fairy's best middle moves are the reworked ones.
- **Across types** (taste). Best: Ghost (fields and violet or black shapes), Fire, Electric. Weakest: Fighting (6 of 10 judged weak), Dragon, then the thin blades of Flying and Bug.

## Ten with most to gain

Ordered by how often seen and how weak for their power. This says what is lacking, not what to build.

|#|Move|Uses|Why|
|---|---|---|---|
|1|Outrage (120)|166|Looks like a status move: tint, small flames, 2 px shake, no splat|
|2|High Jump Kick (130)|126|A small paw; over in 1.4 s; no ground shake|
|3|Superpower (120)|153|4.0 s, mostly the user glowing; small hit|
|4|Dragon Claw (80)|199|Reads as fire; the target does not shake|
|5|Dark Pulse (80)|150|3.5 s of thin rings, no burst, pink field|
|6|Shock Wave (60)|135|4.2 s, long charge, thin bolt; an early TM|
|7|Shadow Sneak (40)|151|A priority move that takes 3.3 s; the hit reads|
|8|X-Scissor (80)|108|Two hair-thin lines, 0.8 s|
|9|Overheat (130)|73|5.2 s on the user, small hit|
|10|Play Rough (90)|620|Reads, but no weight for the most-seen move here after Crunch and Shadow Ball (taste)|

Next in line: Draining Kiss (99, 5.4 s), Dazzling Gleam (167, faint), Drain Punch (85), Wild Charge (72), Dragon Rush (66).

## Inventory

s = seconds from the animation's start until the health boxes return (measured from the GIFs, about 0.1 s; HP drain follows). 2t = two turns, not comparable. React: T target moves, S ground or screen shake, F field picture changes, C tint or flash (read from scripts; "-" none of these). "var" = power varies.

**Bug**

|Move|Pow|s|Uses|Hit|React|Seen|
|---|---|---|---|---|---|---|
|Pin Missile|25|1.5|1|yes|T|grey needles; 5 s with its repeats|
|Fell Stinger|50|2.1|7|weak|TF|needle small on pink field|
|Bug Bite|70|1.0|164|yes|T|brown crumbs, no Bug colour|
|Signal Beam|75|2.3|168|yes|TC|red and green dots, target tinted|
|Leech Life|80|3.7|8|yes|TC|white and yellow orbs, no Bug cue|
|Lunge|80|5.3|23|weak|T|long bubble on the user|
|X-Scissor|80|0.8|108|weak|TC|two hair-thin lines|
|Bug Buzz|90|1.5|346|yes|TSC|reworked|
|Pollen Puff|90|3.4|29|yes|TC|pale sparks, small puffs|
|First Impression|100|2.3|1|weak|T|target hops, drops, one small splat|

**Dark**

|Move|Pow|s|Uses|Hit|React|Seen|
|---|---|---|---|---|---|---|
|Beat Up|var|0.6|3|yes|T|grey fists|
|Assurance|60|1.6|57|weak|F|one small palm and splat|
|Thief|60|2.2|103|weak|TF|one splat on pink field|
|Knock Off|65|0.7|141|weak|TC|owner kept it|
|Night Slash|70|1.5|215|yes|TSC|reworked|
|Crunch|80|2.3|830|yes|TF|teeth; pink field|
|Dark Pulse|80|3.5|150|weak|TFC|thin rings, no burst; pink field|
|Night Daze|90|4.2|5|weak|TC|ring on the user, target only greys|
|Foul Play|95|1.1|216|yes|TSC|reworked|

**Dragon**

|Move|Pow|s|Uses|Hit|React|Seen|
|---|---|---|---|---|---|---|
|Twister|40|3.2|12|yes|T|leaves and brown bits|
|Breaking Swipe|60|0.8|11|weak|T|one salmon splat|
|Dragon Breath|60|1.5|56|yes|TC|orange fire|
|Dragon Tail|60|0.9|2|yes|T|splat and crumbs|
|Dragon Claw|80|2.3|199|yes|C|dark claws; fire on the user|
|Dragon Pulse|85|1.6|306|yes|TSC|reworked|
|Dragon Hammer|100|3.1|2|yes|TF|space field, target squashed|
|Dragon Rush|100|1.4|66|weak|TC|small red marks, crumbs|
|Outrage|120|2.0|166|weak|TC|olive tint, small flames by the user|

**Electric**

|Move|Pow|s|Uses|Hit|React|Seen|
|---|---|---|---|---|---|---|
|Thunder Shock|40|2.4|97|yes|C|thin bolt|
|Shock Wave|60|4.2|135|weak|TC|long charge, one thin bolt|
|Parabolic Charge|65|4.6|15|yes|TC|violet-edged bolt|
|Spark|65|1.2|93|yes|TSC|reworked|
|Discharge|80|3.1|529|yes|TC|reworked|
|Thunderbolt|90|2.7|472|yes|TSC|reworked|
|Wild Charge|90|3.3|72|weak|TC|orb and yellow flash; small hit|
|Thunder|110|4.3|59|yes|TFC|storm, inverted flashes|
|Zap Cannon|120|1.8|1|weak|T|black ball, small sparks|

**Fairy**

|Move|Pow|s|Uses|Hit|React|Seen|
|---|---|---|---|---|---|---|
|Disarming Voice|40|2.0|65|no|TC|noise lines at the user, pink tint|
|Fairy Wind|40|2.3|44|yes|TC|pale puffs|
|Draining Kiss|50|5.4|99|yes|T|hearts|
|Alluring Voice|80|2.0|21|weak|TSC|one thin ring (1 px shake)|
|Dazzling Gleam|80|2.3|167|weak|TC|faint on the pale field|
|Play Rough|90|2.4|620|yes|T|hearts, ducks, splats; light|
|Moonblast|95|1.6|278|yes|TSC|reworked|

**Fighting**

|Move|Pow|s|Uses|Hit|React|Seen|
|---|---|---|---|---|---|---|
|Rock Smash|40|1.2|134|yes|T|splat, rock bits|
|Storm Throw|60|1.4|4|yes|T|target tumbles|
|Low Sweep|65|0.4|27|weak|-|paw and splat|
|Brick Break|75|2.3|328|weak|C|owner kept it|
|Drain Punch|75|2.9|85|weak|T|orbs; no fist in the sampled pictures|
|Aura Sphere|80|3.3|54|weak|TF|ball, no burst seen|
|Flying Press|100|2.5|54|yes|T|target flattened|
|Close Combat|120|2.7|85|yes|TF|many fists, speed field|
|Superpower|120|4.0|153|weak|TS|user glows white|
|High Jump Kick|130|1.4|126|weak|T|small grey paw|

**Fire**

|Move|Pow|s|Uses|Hit|React|Seen|
|---|---|---|---|---|---|---|
|Ember|40|1.1|143|yes|-|small flames, right for 40|
|Flame Wheel|60|2.8|54|yes|T|ring of fire|
|Incinerate|60|1.6|77|yes|T|fire, red target|
|Mystical Fire|75|3.1|8|yes|FC|striped field, burst|
|Fire Lash|90|2.7|2|weak|T|like Flame Wheel, small lash|
|Flamethrower|90|2.6|316|yes|TSC|reworked|
|Heat Wave|95|2.8|63|weak|T|tint and streaks|
|Fire Blast|110|3.3|34|yes|TC|big fire cross|
|Overheat|130|5.2|73|weak|TC|user red; small white splat|
|Eruption|150|8.0|5|yes|SC|rocks, ground shake|

**Flying**

|Move|Pow|s|Uses|Hit|React|Seen|
|---|---|---|---|---|---|---|
|Aerial Ace|60|0.8|350|weak|TC|owner kept it|
|Air Cutter|60|1.7|76|weak|T|white on white|
|Wing Attack|60|1.5|113|yes|-|grey whirls|
|Chatter|65|2.2|0|weak|-|notes|
|Air Slash|75|1.3|382|yes|TSC|reworked|
|Drill Peck|80|1.4|94|?|T|splats flicker; pictures cannot show them|
|Fly|90|2t|12|yes|T|two turns|
|Hurricane|110|3.6|48|yes|TF|whirls on a blue field|
|Brave Bird|120|2.9|219|yes|TFC|sky field, bird seen briefly|
|Sky Attack|140|2t|20|yes|T|two turns|

**Ghost**

|Move|Pow|s|Uses|Hit|React|Seen|
|---|---|---|---|---|---|---|
|Night Shade|var|3.8|53|yes|TFC|shadow of the user|
|Astonish|30|1.0|76|weak|T|target hops|
|Lick|30|1.2|48|weak|T|tongue|
|Shadow Sneak|40|3.3|151|yes|TC|shadow under the target|
|Last Respects|50|5.1|1|weak|TF|mostly on the user|
|Shadow Punch|60|1.7|14|yes|TF|fist|
|Hex|65|2.2|80|yes|TC|violet flames|
|Shadow Claw|70|2.1|164|yes|TF|dark claws|
|Shadow Ball|80|2.1|703|yes|TSFC|reworked|
|Phantom Force|90|2t|98|?|T|release not judged|

## Open: what a proposal would have to answer

- Is it one rule for weight by power (shake, flash), or move by move? How does it sit with the super effective jolt?
- Which seconds are dead time, and which are the move's character?
- Does the change hold on dark battlefields, on the foe's side and in doubles?
- Before and after at full speed, since pictures lose fast effects.

## For the researcher

1. How do well-liked hacks and newer official games make a strong move feel stronger than a weak one (shake, flash, sound, length)?
2. How long do their attack animations run, what do players say about drag in long or challenge runs, and do they offer faster animations without switching them off?
3. Which of the ten moves above do other hacks redraw or retime, and with which existing pictures?
4. How are Dragon and Fighting given a colour or shape of their own?
5. Is the pink dark field the official Gen 3 look, and do hacks change it?
6. Are there published animation scripts that may be reused (maker, source, licence)?
7. What do players say about flashes and shakes as a comfort problem?

## The findings in one table

| # | what | where | evidence | cases | weight |
|---|---|---|---|---|---|
| 1 | Strong moves mostly carry no more weight than weak ones: ground or screen shake is in 13 of 90 moves, 10 of them among the hack's 11 reworked moves; of 16 moves with power 100 or more only Eruption and Superpower shake the ground | app/data/battle_anim_scripts.s (the gBattleAnimMove_ scripts of the 90 moves) | Read in the scripts with a parser following call and goto; shake commands checked line by line. Every damaging hit still gets the engine's blink and HP drain, and the player's super effective hits get the jolt and tint of app/src/monotype/feel.c | 90 scripts; 16 moves of power 100+ | high |
| 2 | Outrage (120), High Jump Kick (130), Dragon Rush (100), Superpower (120) and Overheat (130) look weak for their power | battle_anim_scripts.s: Outrage L20708, HighJumpKick L25189, DragonRush L1609, Superpower L22414, Overheat L27929 | SAW: olive tint with small flames by the user; a small grey paw; small red marks and crumbs; the user glows white for most of 4.0 s; the user turns red and a small white splat shows. Read: Outrage moves the target 2 px and has no hit splat. Partly taste | 5 moves; 166, 126, 66, 153 and 73 uses in round 4 | high |
| 3 | Dragon moves have no common colour or shape, and Fighting's contact moves are small grey paws and fists on a pale field | Dragon Claw, Dragon Breath, Outrage, Dragon Rush, Twister, Dragon Tail; High Jump Kick, Low Sweep, Rock Smash, Brick Break | SAW: orange fire (Claw, Breath, Outrage), brown crumbs and leaves (Rush, Tail, Twister); only the reworked Dragon Pulse and Dragon Hammer differ. Dragon Claw shakes only the user (read). Taste in part | 6 of 9 Dragon moves seen without a Dragon cue; I judge 6 of 10 Fighting moves weak | normal |
| 4 | Some weak or middling moves drag, and some long ones are used often | Draining Kiss, Shock Wave, Superpower, Overheat, Lunge, Parabolic Charge, Shadow Sneak (a priority move, 3.3 s, with a fixed 'delay 48' at L2043) | Animation seconds measured from the GIFs (from the animation's start until the health boxes return), by my own script, about 0.1 s | 10 moves at 4.0 s or more; uses 99, 135, 153, 73 | normal |
| 5 | Disarming Voice shows nothing reaching the target | battle_anim_scripts.s:7503 | SAW: noise lines at the user and a pink tint. Read: the target's only reaction is ShakeMon2 by 1 px | 1 move; 65 uses in round 4 | normal |
| 6 | The dark field behind Crunch, Dark Pulse, Assurance, Thief and Fell Stinger shows hot pink, not dark | app/graphics/battle_anims/backgrounds/dark.png (BG_DARK) | SAW in the sheets and read the picture's palette (230,57,156 and darker pinks). Whether this is Emerald's own look was not verified; calling it a fault is taste | 5 of the 90 moves; Crunch alone has 830 uses | normal |
| 7 | White or pale effects are hard to see on the pale field | Air Cutter, Dazzling Gleam, Alluring Voice, X-Scissor | SAW; only one battlefield was pictured, so other backgrounds are not judged | 4 moves, 1 battlefield | low |
| 8 | The sheet tool cannot show effects that flicker every frame and can lose fast shakes, so 'not seen' is not 'not there' | tests/play/anim_sheet.py (SHEET_STEP 4, GIF_STEP 2); app/src/battle_anim_normal.c AnimFlashingHitSplat_Step | Read: the flashing splat toggles visibility each frame. SAW: Drill Peck shows nothing on the target in any GIF picture although its script creates such splats and shakes the target | 1 of the 90 moves uses it (Drill Peck); the script file has 26 uses of the flashing-splat macro | normal |

## Not known (as handed in)

- How the moves look in motion to a person at full speed, and whether the drag bothers. Players run with animations off. Could be found by an owner's look at a few GIFs, or a study with human players (the owner's time, no tokens).
- Drill Peck's hit and the fast shakes. Could be found with `uv run tests/play/anim_sheet.py "Drill Peck" --step 1` from the built ROM (one emulator run, then one picture for an inspector).
- The foe's side, double battles and other battlefields (night, cave, Gym backgrounds), where contrast and placement differ. Could be found with `--side foe` sheets (script cost only, then inspector pictures).
- How often the player, not the foe, sees each move: agents/results/moves_r4.md counts both sides. A read-only script over the stored battle text could split them.
- Sound: none of the pictures carries it, and a strong move may carry weight by sound alone. Needs a person listening.
- Whether the pink BG_DARK is Emerald's own look. The researcher can check it against the base games.

## Not reached (as handed in)

- The release half of Phantom Force in pictures (read in the script only: hit splats, a 2 px shake, a purple flash).
- Frame-by-frame looks at most moves judged from the seven-moment sheets alone; dense strips were made for about 20 moves.
- Damaging moves of these nine types outside the sheets, by round 4 use: Bite 524 (reworked, ANI-010), Sucker Punch 141, Hammer Arm 81, Snarl 77, Kowtow Cleave 75, Payback 69, Gust 62, Peck 56, Lava Plume 52, Fire Fang 50.
- The other nine types (part 2 of the audit).
