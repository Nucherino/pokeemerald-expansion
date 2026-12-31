# Audit: move animations, part 3: every other move

*Paper of the round `ideas-1`, audit, seat `art.animation-artist`: seven readers on Dec 31, 2026, afternoon, one for each table in [`animation-3/`](animation-3/1-normal-hits.md); this page was put together from their tables by a script and by the orchestrator. Findings, not decisions.*

## In short

- **571 moves**: every move that some Pokémon learns, is taught or that a trainer's Pokémon has, apart from the 180 of [part 1](animation-1-bug-to-ghost.md) and [part 2](animation-2-grass-to-water.md). With them the inventory the owner asked for is whole. The move table's other 184 entries (Max and Z-moves, and moves that nobody learns in this game, Struggle among them) were not looked at.
- **429 read well and stay (75 of 100).** 142 do not: 43 minor polish, 46 impact, 30 timing, 9 type, 12 redesign, 2 investigate.
- **Few of the weak ones are met often.** In round 4 (126 games by AI players) all 571 together were 3,784 of 28,595 moves used; 41 of the 142 weak ones were used at all, 1,060 times together, and four of them (Scratch, Body Slam, Facade, Hammer Arm) make up 474 of those.
- **Nothing is broken**, in the sense of garbage tiles, wrong colours or a picture left on the screen. Two pictures of the base project read as faults: the grey fist of Hammer Arm and Ice Hammer and the white one of Feint (ANI-034).
- 79 moves have no clip, because they fail in the filming battle (they need a hit first, a sleeping user, an ally): judged from their script alone.

## The table

| Part | Moves | keep | minor polish | impact | timing | type | redesign | investigate |
|---|---|---|---|---|---|---|---|---|
| [Normal moves that hit](animation-3/1-normal-hits.md) | 70 | 48 | 7 | 10 | 4 | 0 | 1 | 0 |
| [Normal status moves](animation-3/2-normal-status.md) | 87 | 78 | 6 | 0 | 1 | 0 | 2 | 0 |
| [Psychic, Fairy, Ghost](animation-3/3-psychic-fairy-ghost.md) | 90 | 70 | 8 | 7 | 4 | 0 | 1 | 0 |
| [Fighting, Rock, Ground, Steel](animation-3/4-fighting-rock-ground-steel.md) | 83 | 60 | 7 | 8 | 4 | 1 | 3 | 0 |
| [Water, Ice, Electric, Flying](animation-3/5-water-ice-electric-flying.md) | 89 | 57 | 7 | 13 | 5 | 5 | 1 | 1 |
| [Grass, Bug, Poison](animation-3/6-grass-bug-poison.md) | 76 | 66 | 2 | 3 | 3 | 0 | 2 | 0 |
| [Fire, Dark, Dragon](animation-3/7-fire-dark-dragon.md) | 76 | 50 | 6 | 5 | 9 | 3 | 2 | 1 |
| All | 571 | 429 | 43 | 46 | 30 | 9 | 12 | 2 |

The classes are the owner's: *impact*, the hit does not read or has no weight for its power; *timing*, too long or too short; *type*, one does not see the type; *redesign*, the whole picture is wrong for the move.

## What repeats

1. **A strong move ends in one small spark.** Body Slam (85), Giga Impact (150), Heavy Slam, Focus Blast (120), Water Spout (150), Psycho Boost (140): the wind-up is there, the blow is not. The same finding as in parts 1 and 2, so it is one piece of work and not many: a larger burst, a shake of the ground and of the target, given by power.
2. **The effect stays on the user.** Facade, Uproar, Petal Dance, Struggle Bug, Covet: the target shows nothing.
3. **Pale marks on the pale field.** Scratch, Cut, Vise Grip, Submission, Clear Smog: white or light lines that a light battlefield swallows. Pictures were taken on one field only; on dark fields they may read.
4. **Long clips for weak moves.** Powder Snow (40 power, 5.8 s), Flame Charge (50, 5.2 s), Charge (6.3 s), Extreme Speed (6.1 s), Bone Rush (10 s). A longer campaign makes this count for more.
5. **The type is missing.** Water as blue stars (Brine, Razor Shell), fire as brown rocks (Heat Crash), electricity as pink hearts (Nuzzle).

## Met most among the weak ones

Ordered by how often a player meets the move: uses in round 4, trainers' Pokémon that have it, species that learn it. This says what is lacking, not what to build.

| Move | Type | Power | s | Uses, games | Species, trainers' Pokémon | Class | What is seen, and what is weak |
|---|---|---|---|---|---|---|---|
| Scratch | Normal | 40 | 1.2 | 186, 27 | 108, 2 | impact | Thin white scratch, nearly invisible on a light field. |
| Body Slam | Normal | 85 | 2.5 | 120, 21 | 56, 14 | impact | User only dips forward; one tiny pale spark, target slides. No slam. |
| Facade | Normal | 70 | 2.1 | 87, 13 | 7, 8 | impact | User squashes, sweats and reddens; the target gets nothing. |
| Feint Attack | Dark | 60 | 4.5 | 0, 0 | 0, 28 | timing | One small splat, then about a second of empty pink with no user. |
| Hammer Arm | Fighting | 100 | 2.9 | 81, 14 | 39, 0 | redesign | Grey striped block drops (side fist sprite); target stays flat. No arm. |
| Lava Plume | Fire | 80 | 2.3 | 52, 7 | 21, 9 | impact | User reddens, small flames fly out; target barely reacts, no burst. |
| Safeguard | Normal | 0 | 1.1 | 0, 0 | 54, 16 | minor polish | Thin pale rings and a short blink; guard barely shows on light ground. |
| Thrash | Normal | 90 or 120 | 2.5 | 52, 14 | 76, 0 | minor polish | User rampages well, but small paw marks for 120 power. |
| Brine | Water | 65 | 2.8 | 67, 8 | 37, 1 | type | Small blue star shapes on target; reads as sparks, not water. |
| Mud-Slap | Ground | 20 | 1.6 | 34, 9 | 57, 5 | minor polish | Grey-brown puffs arc to target; they read as smoke more than mud. |
| Bounce | Flying | 85 | 11.5 | 31, 8 | 39, 3 | impact | User jumps and lands as flat blue oval; no burst. Both turns. |
| Charge | Electric | status | 6.3 | 0, 0 | 58, 8 | timing | Orb gathers on user, then stat rise. Over six seconds. |
| Covet | Normal | 40 or 60 | 3.0 | 38, 10 | 42, 0 | impact | Pink hearts on user, small target shake; no hit is drawn. |
| Flail | Normal | varies | 2.6 | 2, 2 | 90, 2 | impact | User sways; one tiny pale spark, very easy to miss. |
| Waterfall | Water | 80 | 3.5 | 9, 1 | 3, 11 | impact | A few droplets and a small splash; no falling water seen. |
| Odor Sleuth | Normal | 0 | 2.4 | 0, 0 | 1, 13 | minor polish | Target splits into doubles; reads as its evasion, nobody is seen sniffing. |
| Uproar | Normal | 90 | 1.9 | 27, 7 | 50, 0 | impact | Rings and notes on the user; the target never reacts. |
| Vise Grip | Normal | 55 | 1.4 | 33, 5 | 13, 1 | minor polish | Thin pale pincers close; hard to see on a light field. |
| Bind | Normal | 15 | 1.4 | 3, 2 | 28, 6 | minor polish | User sways, target squeezed a little; nothing is drawn around it. |
| Nasty Plot | Dark | 0 | 5.1 | 3, 2 | 69, 1 | minor polish | Big question mark over user reads as puzzled, not scheming. |

## What the next step can take from it

- The two first papers name twenty moves with most to gain, and those are used far more (Play Rough 620 times, Dragon Claw 199, Outrage 166). Of this page only Scratch, Body Slam, Facade and Hammer Arm belong beside them; the rest is polish for a quiet week.
- The strongest single proposal of the three papers is the first point of "What repeats": weight by power, once, for all moves, shown to the owner on five moves before and after.
- A move's class can be looked up in the seven tables before anyone films it again: `uv run tests/play/anim_sheet.py "Body Slam"` (`docs/WORKFLOWS.md`) shows one move.

## How far it holds

- One user (Dragonite's back), one target (Ampharos), one light battlefield, the player's side; seven moments of each clip. A flash of single frames, a fast shake, the sound and the foe's side were not judged. The lengths are those of the whole clip: where a move hits several times, takes two turns or poisons, messages and HP bars are in it.
- **A second look without the readers' words**: forty moves were drawn by lot, twenty of those classed *keep* and twenty of the others, and a reader on the seat `art.visual-qa` classed them without knowing the first word. In 33 of 40 both say the same on the main question, whether the move stays as it is; in 27 of 40 the class is the same too. Of the twenty kept ones one was doubted (Return: no hit is seen). Of the twenty weak ones six were called fine (Tera Blast, Sonic Boom, Electric Terrain, Aqua Step, Decorate, Covet): four of these are *minor polish*, the class to trust least. Of six *impact* moves five were found weak again, of six *minor polish* moves two.
- "What is weak" is a judgement and partly taste; the owner picks from clips.
