# Audit, animation, part 2 of 2: moves of nine types, and the battle's other feedback

*Paper of the round `ideas-1`, audit, seat `art.animation-artist`. Handed in on Dec 31, 2026, 13:15 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

*Round `ideas-1`, audit, seat `art.animation-artist`, Dec 31, 2026. Findings, not proposals.*

## How far this holds

- One sheet a type, ten moves (Normal: nine), seven moments each, from `tests/play/anim_sheet.py`; plus one picture of 24 weak-looking moves at their fullest frame.
- One scene: a Lv50 Dragonite (the player) hits a Lv50 Ampharos on pale grass. Ground is super effective there, the rest neutral. No critical hit, no miss.
- Stills only: shakes and timing are read from the scripts, not judged by eye. No sound was heard.
- "SAW" = in a picture; "read" = in a file. "(taste)" marks judgement.
- A clip's length runs from the script's start to the HP bar at rest, so it includes the blink and the bar.
- Explosion and Self-Destruct are cut off at the user's faint and are not judged. Dig's 13.8 s holds the foe's turn.

## Inventory

Each move: **power / seconds / seconds with over a quarter of the field changed**. The third number measures "takes over the screen"; it does not register a shake on this flat background.

| Type (median s) | Moves, strongest first |
|---|---|
| Normal (1.5) | Explosion 250/0.5/0.5; Self-Destruct 200/0.5/0.0; Double-Edge 120/3.2/0.5; Take Down 90/1.9/0.9; Slash 70/1.5/0.0; Headbutt 70/1.6/0.0; Tackle 40/1.4/0.0; Quick Attack 40/1.3/0.0; Pound 40/1.3/0.0 |
| Grass (3.5) | Leaf Storm 130/4.1/2.7; Power Whip 120/2.6/1.5; Wood Hammer 120/3.9/0.0; Leaf Blade 90/4.4/0.0; Energy Ball 90/2.3/1.1; Seed Bomb 80/3.2/0.0; Giga Drain 75/4.4/3.1; Trop Kick 70/2.3/0.0; Vine Whip 45/1.2/0.0; Absorb 20/4.0/0.0 |
| Ground (3.3) | Earthquake 100/3.6/2.1; High Horsepower 95/3.6/2.4; Earth Power 90/5.0/3.4; Dig 80/13.8/0.1; Drill Run 80/3.8/2.7; Stomping Tantrum 75/3.3/0.1; Mud Bomb 65/2.6/0.1; Bulldoze 60/2.2/0.7; Mud Shot 55/3.2/0.1; Sand Tomb 35/2.8/0.1 |
| Ice (4.7) | Blizzard 110/7.1/6.0; Ice Beam 90/4.3/3.1; Icicle Crash 85/4.2/3.3; Ice Spinner 80/4.7/0.1; Ice Punch 75/3.9/2.6; Freeze-Dry 70/5.5/4.4; Ice Fang 65/3.9/2.6; Frost Breath 60/4.7/3.8; Icy Wind 55/5.5/4.5; Icicle Spear 25/8.1/0.1 |
| Poison (3.1) | Gunk Shot 120/4.7/3.5; Sludge Wave 95/3.2/1.8; Sludge Bomb 90/3.6/0.0; Poison Jab 80/3.0/0.0; Cross Poison 70/2.4/0.1; Venoshock 65/2.1/0.0; Sludge 65/2.6/0.0; Acid 40/3.1/0.0; Smog 30/5.8/0.0; Poison Sting 15/2.5/0.0 |
| Psychic (3.1) | Future Sight 120/1.9/1.7; Psychic 90/2.4/1.2; Psychic Fangs 85/3.1/2.1; Zen Headbutt 80/2.0/1.1; Psyshock 80/3.1/0.0; Extrasensory 80/3.5/2.5; Psycho Cut 70/4.0/2.5; Psybeam 65/2.0/1.2; Confusion 50/3.1/2.2 |
| Rock (2.7) | Head Smash 150/3.9/1.9; Stone Edge 100/2.8/0.0; Power Gem 80/2.3/1.4; Rock Slide 75/2.6/1.5; Rock Tomb 60/2.4/0.5; Ancient Power 60/2.8/0.0; Smack Down 50/2.7/1.1; Rock Throw 50/2.2/0.0; Salt Cure 40/4.4/0.0; Rollout 30/3.4/0.0 |
| Steel (4.1) | Gigaton Hammer 160/5.8/0.0; Make It Rain 120/5.5/2.7; Iron Tail 100/2.9/0.0; Meteor Mash 90/4.2/3.3; Iron Head 80/2.1/0.3; Flash Cannon 80/6.3/0.3; Steel Wing 70/3.9/0.0; Magnet Bomb 60/4.7/0.0; Metal Claw 50/3.3/0.0; Gear Grind 50/3.6/0.0 |
| Water (2.9) | Wave Crash 120/3.4/0.0; Hydro Pump 110/3.0/0.0; Crabhammer 100/2.4/0.1; Aqua Tail 90/2.8/0.0; Muddy Water 90/3.1/1.7; Surf 90/3.1/1.8; Liquidation 85/2.2/0.0; Bubble Beam 65/4.6/0.0; Water Pulse 60/2.2/1.3; Water Gun 40/2.7/0.0 |

## Type by type (SAW unless said)

| Type | Does the hit read; colour and shape | Strong against weak | Drag |
|---|---|---|---|
| Normal | Small pale marks, hard to see on a yellow target (Tackle, Pound). Take Down and Double-Edge have weight | Take Down clearly above Tackle | Short, none |
| Grass | Seed Bomb and Leaf Storm read; Leaf Blade and Vine Whip are thin lines; Trop Kick shows pink flowers | Wood Hammer (120) has no screen change; Giga Drain (75) has | Absorb, Leaf Blade |
| Ground | Brown, clear; fissures and boulders | Mostly right (taste) | Earth Power 5.0 s |
| Ice | Clearly ice; scenes and blue tint | Icy Wind (55) looks as big as Ice Beam | Worst of the nine |
| Poison | Magenta bubbles, readable but alike | Only Gunk Shot and Sludge Wave stand out; Sludge Bomb and Poison Jab look like middle moves | Smog |
| Psychic | Strong; redrawn ones violet, four older ones a red wavy field | Flat: nearly all are big | Psycho Cut wind-up |
| Rock | Rocks and gems read | Stone Edge (100) is small pebbles, smaller than Power Gem (80) | Salt Cure |
| Steel | The grey shine is on the user; the hit on the target is faint. Gigaton Hammer swings Wood Hammer's brown hammer | Iron Tail (100) reads like a weak move | Flash Cannon, Magnet Bomb |
| Water | White to lavender more than blue; Surf and Muddy Water fill the screen (one wave, also Sludge Wave's) | The three strongest are smaller than Water Pulse (60) | Bubble Beam |

Across types (taste): best Psychic, then Ground and Ice (Ice long); weakest Steel, then Water's strong moves and Poison's middle moves.

**Target and screen.** Every damaging hit is followed by the engine's blink of the target and a shake of its health box (read). Inside their own scripts, nine moves move neither the target nor the screen (read): Blizzard, Icy Wind, Venoshock, Sludge Wave, Steel Wing, Magnet Bomb, Surf, Muddy Water, Salt Cure.

**Shared scripts.** Among these 90 only Ancient Power's script is also another move's (Nature Power's). Looks are shared more widely: one wave, one orange burst (Power Whip, High Horsepower, Head Smash, Make It Rain), one hammer.

**The hack's own redraws** (read and SAW): Take Down, Psychic, Psybeam, Zen Headbutt, Water Pulse, Power Gem, Rock Slide, Rock Tomb. Their recipe (dark field, squash or lift of the target, colour flash, platform shake, rings) is in `app/src/monotype/battle_anim.c` and reads well in 2 to 3 s (taste).

## Ten that would gain most from a small change

Chosen by: high power or often offered, looks small or drags, and the game already has the pieces. "Mentor" counts are occurrences in `app/src/monotype/data/gym_tms.h`; "trainers" in `trainers.party`. Actual use by players was not measured.

| Move | Why | Pieces that exist |
|---|---|---|
| Stone Edge 100 | Pebbles, no screen reaction. Mentor 3, trainers 2 | screen shake, colour flash |
| Iron Tail 100 | Same target shake as Tackle (read); faint mark. Trainers 3 | as above; a stronger splat |
| Wood Hammer 120 | Lacks the screen shake that Gigaton Hammer's script has (read) | `AnimTask_HorizontalShake` |
| Crabhammer 100 | A small blue star. Trainers 3 | field blend, shake values |
| Hydro Pump 110 | Pale stream, field unchanged. Trainers 4 | water tint and flash from Water Pulse |
| Wave Crash 120 | One burst for the strongest Water move here | platform shake, tint |
| Flash Cannon 80 | 6.3 s, mostly charge. Steel's special beam. Mentor 1 | shorter delays; flash |
| Sludge Bomb 90 | Poison's main shot stays local. Mentor 5, trainers 13 | colour flash, platform shake |
| Icy Wind 55 | 5.5 s for a weak move, offered most. Mentor 19 | fewer repeated calls |
| Leaf Blade 90 | 4.4 s of thin leaves, weak hit | shorter delays; splat |

Next in line: Blizzard (7.1 s), Iron Head (mentor 8), Ice Spinner (little seen on the target). Whether a change is wanted is the owner's taste; a proposal would have to show before and after and say what happens to the foe's use of the same move.

## The battle's other feedback (read in files; not seen)

| Event | What the player gets today |
|---|---|
| A damaging hit | Animation, then a sound by effectiveness, blink and health box shake, HP bar |
| Super effective, player's hit | Its own sound, an 11-frame jolt and field tint in the type's colour (first strike only), text, a boss's line the first time. Tint SAW, faint |
| Super effective, foe's hit | Sound and text |
| Not very effective | Sound and text |
| Immune | Text only; no animation, no sound |
| Miss | No animation; pause and text |
| Critical hit | Text only, after the bar; no sound or flash |
| Level up | Sound, flashing health box, fanfare, stat box |
| Faint | Cry, sound, slide down; the same for a boss's last or best |
| Mega Evolution | Three acts, about 3.3 s plus cry (`mega_anim.c`); the player's adds a thud |
| Boss's entrance | VS screen for Leaders, rival, Maxie at the Space Center, Archie, Elite Four, Wallace; lines. Not Wally, Steven, admins, guardians, totems, legendaries |
| Boss's last Pokémon | New music; a line |
| Revenge | Fanfare and a line |

With BATTLE SCENE off the hack's jolt, last-stand music and thud are all absent, by design.

**Where it fails to tell the player something important:** the critical hit (frequent with friendship, per `docs/DESIGN.md`); the foe's super effective hit; the miss and the immunity, where nothing moves; and, less surely, the fall of a boss's ace.

## Open, and what a proposal would have to answer

- Whether it keeps battles no slower, move by move.
- Whether it reads on dark backgrounds and from the foe's side.
- Whether new flashes and shakes are comfortable to watch.
- Whether it changes a shared sprite, wave or burst, and so other moves.

## Questions for the researcher

1. How do newer official games and other hacks mark a critical hit: sound, flash, pause, where the text stands?
2. How do they show a miss and an immunity, and the foe's super effective hit?
3. What do players of hacks say about long animations; do hacks shorten them, add battle speed, or leave it to the scene setting?
4. Which hacks on the expansion strengthened big moves with the engine's own commands; who made those scripts and under what terms may they be used (with links)?
5. Do players want heavier shakes and flashes for high power, and what complaints follow (eyes, flicker)?
6. How do hacks stage a boss's ace coming out and falling?

## The findings in one table

| # | what | where | evidence | cases | weight |
|---|---|---|---|---|---|
| 1 | Critical hit has no sign of its own: only the line 'A critical hit!' after the HP bar has drained. No sound, flash or shake. DESIGN.md says a friendship-255 Pokémon crits about every other attack, so this is a frequent event. | app/src/battle_move_resolution.c (ShouldPrintCritMessage); app/data/battle_scripts_1.s BattleScript_CriticalHitMessage; app/src/monotype/feel.c; docs/DESIGN.md 'Friendship helps in battle' | read in files; not seen in a picture (the sheets use a fixed seed) | one code path, all critical hits | high |
| 2 | The foe's super effective hit on the player gets sound and text only; the field jolt and type tint are for the player's hits alone. The tint, where seen (Ground on Ampharos), is faint on the pale field. | app/src/monotype/feel.c MonotypeSuperHit | rule read in file; faint tint SAW in Earthquake, High Horsepower, Stomping Tantrum, Mud Bomb | 4 moves seen, one background | normal |
| 3 | A miss and an immunity play no move animation and no motion: a pause and a text line. An immunity also has no sound. | app/data/battle_scripts_1.s BattleScript_MoveMissed; app/src/battle_move_resolution.c CancelerEffectivenessSound | read in files; not seen | code paths | normal |
| 4 | Strong moves that look small: the effect stays on the two sprites and the screen does not change. | gBattleAnimMove_StoneEdge, IronTail, WoodHammer, Crabhammer, HydroPump, WaveCrash in app/data/battle_anim_scripts.s | SAW on the sheets; a pixel measure gives 0.0 to 0.1 s with more than a quarter of the field changed | 6 moves (7 with Gigaton Hammer, which shakes the screen) | high |
| 5 | Iron Tail (power 100) shakes the target with the very numbers Tackle and Pound use (ShakeMon ANIM_TARGET, 3, 0, 6, 1) and adds one basic hit mark; the metal shine is on the user. | gBattleAnimMove_IronTail | read in the script; SAW a faint pale mark at its peak | 1 move | high |
| 6 | Nine moves move neither the target nor the screen inside their own script: Blizzard, Icy Wind, Venoshock, Sludge Wave, Steel Wing, Magnet Bomb, Surf, Muddy Water, Salt Cure. The engine's blink follows each. | app/data/battle_anim_scripts.s | read by a script that follows call and goto, checked against the task lists | 9 of 90 | normal |
| 7 | Long clips that do not match power: Icicle Spear 8.1 s (25, multi-hit), Blizzard 7.1, Flash Cannon 6.3, Smog 5.8 (30), Icy Wind 5.5 (55), Freeze-Dry 5.5, Magnet Bomb 4.7, Bubble Beam 4.6, Absorb 4.0 (20). Flash Cannon and Psycho Cut spend most moments winding up. | evidence moves.csv; the scripts named | lengths read in the table (they include blink and HP bar); wind-ups SAW | 9 long moves, 2 wind-ups | normal |
| 8 | Type colour is weak in places: Water Gun, Bubble Beam, Liquidation and Hydro Pump are white to pale lavender; four moves of four types share one orange-yellow burst (Power Whip, High Horsepower, Head Smash, Make It Rain); four older Psychic moves use a red wavy field, unlike the redrawn violet ones. | app/data/battle_anim_scripts.s | SAW; how much it matters is taste | 12 moves | low |
| 9 | Gigaton Hammer (Steel) swings the same brown wooden hammer as Wood Hammer. | gWoodHammerHammerSpriteTemplate in gBattleAnimMove_GigatonHammer | SAW and read | 1 move | low |
| 10 | The hack already has its own recipe (darken, target squash or move, colour flash, platform shake, rings) on Take Down, Psychic, Psybeam, Zen Headbutt, Water Pulse, Power Gem, Rock Slide and Rock Tomb; these read clearly in 2 to 3 s. | app/src/monotype/battle_anim.c; AnimTask_Monotype* in app/data/battle_anim_scripts.s | read; SAW on the sheets (the judgement 'read clearly' is partly taste) | 8 of 90 | normal |
| 11 | Boss entrances: the VS screen does not cover Wally, Steven, the admins, earlier Maxie fights, trial guardians, totems or legendaries. A boss's last Pokémon or ace faints like any other. | docs/DESIGN.md 'The VS screen'; app/src/monotype/lines.c sVsColors; BtlController_HandleFaintAnimation | read in files; not seen | list in the file | low |

## Not known (as handed in)

- How the hits feel in motion and with sound: only stills every 4th frame were looked at. The owner can watch the GIFs that tests/play/anim_sheet.py writes.
- Whether pale effects and horizontal shakes read on other backgrounds or from the foe's side: only Dragonite against Ampharos on grass. anim_sheet.py with --target and --side foe would show it (an emulator run by the orchestrator, no tokens beyond looking).
- Explosion and Self-Destruct: the clip ends at the user's faint (27 frames), so the hit on the target was not captured. A sheet-tool change or a unit of frames past the faint would show it.
- Which of these moves players use most: not counted. Players run with animations off and report nothing about them. A study of stored move choices would cost a script and reading; what players think of the look would need the owner's own play or a new study.
- Critical hit, miss, faint, level up, Mega Evolution, VS screen: read in code only. A picture sheet of these events needs a new capture script (a tool change) and an inspector or one look.
- Whether the owner plays with BATTLE SCENE on and at which text speed: a question for the owner.

## Not reached (as handed in)

- The other nine types (part 1 of this audit).
- Double battles and spread-move versions.
- Stat changes, status conditions, weather, ball throws and send-outs as feedback.
- The GIFs (timing) for any move.
