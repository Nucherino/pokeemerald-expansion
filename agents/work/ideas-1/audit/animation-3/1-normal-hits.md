# Normal moves that hit

*One of the seven tables of [`animation-3-every-other-move.md`](../animation-3-every-other-move.md): one reader on the seat `art.animation-artist`, Dec 31, 2026. Findings, not decisions.*

## In short
- 70 moves: 48 keep, 7 minor polish, 10 impact, 4 timing, 1 redesign.
- Met most by trainers: Fake Out (20), Body Slam (14), Fury Swipes (13), Facade (8), Bind and Stomp (6).
- Fake Out, Fury Swipes and Stomp read well; Body Slam and Facade do not; Bind draws nothing.
- Most learned: Scratch (108), Flail (90), Fury Swipes, Thrash, Slam. Scratch and Flail are barely visible.
- Repeats: one small pale spark or thin white slash, faint on the light test field.
- Repeats: the effect stays on the user and the target gets little or nothing (Uproar, Facade, Covet).
- Surprise: Feint's fist graphic reads as a white box with bars, not as a fist.
- Times are whole clips; multi-hit and two-turn moves include messages and HP bars.

## The ones with most to gain
| Move | Power | s | Learned by | Class | What is lacking |
|---|---|---|---|---|---|
| Body Slam | 85 | 2.5 | 56, taught, 14 trainer Pokémon | impact | A leap onto the target, a squash and a large burst. |
| Facade | 70 | 2.1 | 7, taught, 8 trainer Pokémon | impact | Any hit on the target after the user's strain. |
| Scratch | 40 | 1.2 | 108, 2 trainer Pokémon | impact | Darker claw marks that show on a light field. |
| Uproar | 90 | 1.9 | 50 | impact | Rings that reach the target, and a shake there. |
| Flail | varies | 2.6 | 90, 2 trainer Pokémon | impact | A burst that shows, larger when the power is high. |
| Covet | 40 or 60 | 3.0 | 42 | impact | A visible tap or grab on the target. |
| Feint | 30 or 50 | 2.1 | 42 | redesign | A fist that reads as one, or another strike picture. |
| Giga Impact | 150 | 3.1 | 30 | impact | A burst and a hard shake to match the strongest hit. |
| Super Fang | halves HP | 4.2 | 22 | impact | Large fangs; a much shorter red wind-up. |
| Extreme Speed | 80 | 6.1 | 12 | timing | A much shorter run; priority should feel instant. |

## Looks broken
No garbage tiles, and no picture stays on screen after its move. Two doubtful ones:
- Feint (`app/data/battle_anim_scripts.s`, `app/graphics/battle_anims/sprites/feint_punch.png`): the side-view fist is drawn as a black outline with a white fill. On screen it reads as a window or a document icon.
- Blood Moon (`app/data/battle_anim_scripts.s`): the red blast rides a pale bar with a flat lower end that hides the target for about a second. The script means it.

## Every move

| Move | Type | Power | s | Class | What is seen, and what is weak |
|---|---|---|---|---|---|
| Bide | Normal | varies | 1.1 | keep | Use turn: user glows red. Clear. |
| Bind | Normal | 15 | 1.4 | minor polish | User sways, target squeezed a little; nothing is drawn around it. |
| Blood Moon | Normal | 130 or 140 | 3.5 | keep | Black screen, red moon rises, red blast column hits. Strong. |
| Body Slam | Normal | 85 | 2.5 | impact | User only dips forward; one tiny pale spark, target slides. No slam. |
| Boomburst | Normal | 140 | 2.9 | keep | Dark screen, growing rings and bursts. Loud and heavy. |
| Covet | Normal | 40 or 60 | 3.0 | impact | Pink hearts on user, small target shake; no hit is drawn. |
| Crush Claw | Normal | 75 | 1.8 | keep | Dark claw slashes cross the target. Clear. |
| Crush Grip | Normal | 120 | 3.0 | keep | Hand, bursts, target crushed to a sliver. Reads and weighs. |
| Cut | Normal | 50 | 1.5 | impact | One thin pale slash, hardly visible on a light field. |
| Dizzy Punch | Normal | 70 | 2.1 | keep | Fists and a ring of ducks. Very clear. |
| Double Hit | Normal | 35 | 4.0 | keep | Lunge and small pale spark per hit. Plain, fits. |
| Echoed Voice | Normal | 40 | 2.1 | keep | Grey rings travel and pile onto the target. Reads as sound. |
| Endeavor | Normal | varies |  | keep | not seen (move failed): user squishes, sweats, flashes; two sparks on target. |
| Extreme Speed | Normal | 80 | 6.1 | timing | Speed sky, user vanishes, small hits. Six seconds for a quick move. |
| Facade | Normal | 70 | 2.1 | impact | User squashes, sweats and reddens; the target gets nothing. |
| Fake Out | Normal | 40 | 2.2 | keep | Curtains, white flash, target jolts. Reads as a surprise. |
| False Swipe | Normal | 40 | 2.2 | keep | Blue slash streaks and a light tap. Reads as gentle. |
| Feint | Normal | 30 or 50 | 2.1 | redesign | White box with black bars sweeps and zooms; does not read as fist. |
| Flail | Normal | varies | 2.6 | impact | User sways; one tiny pale spark, very easy to miss. |
| Frustration | Normal | varies | 3.9 | keep | User reddens, stamps, hits. Anger is clear. |
| Fury Attack | Normal | 15 | 3.3 | keep | Red jab streak and spark per hit. Clear. |
| Fury Swipes | Normal | 18 | 3.6 | keep | Orange claw streaks cross the target. Clear. |
| Giga Impact | Normal | 150 | 3.1 | impact | Red speed backdrop, but the hit is one small spark, no burst. |
| Guillotine | Normal | one-hit KO |  | keep | not seen (move failed): dark backdrop, two blades close, big spark. |
| Head Charge | Normal | 120 | 2.5 | keep | Red backdrop, user bows and rams, flickering spark. Reads. |
| Hidden Power | Normal | 60 | 3.7 | keep | Red orbs circle the user and burst outward. Reads. |
| Horn Attack | Normal | 65 | 1.7 | keep | User ducks, a horn jab strikes. Short and clear. |
| Horn Drill | Normal | one-hit KO |  | keep | not seen (move failed): drill backdrop, horn charge, shaking and many sparks. |
| Hyper Beam | Normal | 150 | 5.5 | keep | Black screen, long orb beam, target greys. Heavy. |
| Hyper Drill | Normal | 100 or 120 | 4.0 | keep | Spinning yellow spiral, jab and sparks. Reads as drilling. |
| Hyper Fang | Normal | 80 | 2.7 | keep | Fangs, then a bright sunburst. Plenty of weight. |
| Hyper Voice | Normal | 90 | 2.5 | keep | Widening rings and a yellow flash; rings are faint. |
| Judgment | Normal | 100 | 4.9 | keep | White screen, black orb gathers and throws spikes. Dramatic. |
| Mega Kick | Normal | 120 | 3.5 | keep | Black screen, footprint, sunburst. Strong. |
| Mega Punch | Normal | 80 | 3.4 | keep | Black screen, fist, sunburst. Strong; twin of Mega Kick. |
| Multi-Attack | Normal | 90 or 120 | 4.6 | minor polish | Long charge on user, then only two thin pale slashes. |
| Natural Gift | Normal | varies |  | impact | not seen (move failed): stars and orbs on user; nothing on target. |
| Pay Day | Normal | 40 | 2.1 | keep | Coins scatter off the target. Clear. |
| Population Bomb | Normal | 20 | 24.9 | timing | Thin Cut slash and HP drain per hit; about 25 seconds. |
| Present | Normal | varies | 4.1 | keep | Parcel tossed over, then explosions. Reads. |
| Rage | Normal | 20 | 2.0 | keep | User reddens with anger mark, small spark. Fits the power. |
| Raging Bull | Normal | 90 | 4.3 | keep | Anger marks, charge into sunburst. Heavy. |
| Rapid Spin | Normal | 20 or 50 | 2.9 | keep | User spins into a ring and vanishes, small hit. Reads. |
| Relic Song | Normal | 75 | 4.2 | keep | Coloured notes and rings fly over. Reads as song. |
| Retaliate | Normal | 70 | 3.1 | keep | Blue afterimages, black screen, blades, red flash. Reads. |
| Return | Normal | varies | 2.4 | keep | User hops and lunges; small spark, not caught in stills. |
| Revelation Dance | Normal | 90 or 100 | 6.2 | keep | Black screen, lights circle user, then target. Long but showy. |
| Round | Normal | 60 | 2.5 | keep | Coloured notes fly to the target. Reads as song. |
| Scratch | Normal | 40 | 1.2 | impact | Thin white scratch, nearly invisible on a light field. |
| Secret Power | Normal | 70 | 2.5 | keep | User squashes and swells, red dots, spark. Reads. |
| Skull Bash | Normal | 100 or 130 | 21.6 | keep | Two turns: head lowered, then ram. Clip includes the text between. |
| Slam | Normal | 80 | 1.6 | keep | Slash and burst, target knocked sideways. Short and reads. |
| Snore | Normal | 50 |  | keep | not seen (move failed): Z letters, user swells, target and ground shake. |
| Sonic Boom | Normal | 20 damage | 1.5 | minor polish | White arrow blades are faint on a light field. |
| Spit Up | Normal | varies |  | keep | not seen (move failed): user swells, orbs shoot out, flickering sparks. |
| Stomp | Normal | 65 | 1.8 | keep | Big footprint drops on the target. Very clear. |
| Strength | Normal | 80 | 2.5 | keep | User strains and shoves; three sparks, target knocked about. |
| Super Fang | Normal | halves HP | 4.2 | impact | Three seconds of red user, then tiny pale fangs. |
| Swift | Normal | 60 | 2.0 | keep | Yellow stars stream through the target. Very clear. |
| Tail Slap | Normal | 25 | 14.3 | keep | Grey tail swipe per hit; clip includes messages between hits. |
| Techno Blast | Normal | 85 or 120 | 6.2 | timing | Five seconds of white charge, then a brief small hit. |
| Tera Blast | Normal | 80 | 6.4 | timing | Orbs, stream, white burst. Reads, but over six seconds. |
| Tera Starstorm | Normal | 120 | 4.8 | keep | Star sky, light pillar, star stream. Strong. |
| Terrain Pulse | Normal | 50 | 2.8 | minor polish | Plain white ovals and a paling target; little sense of hit. |
| Thrash | Normal | 90 or 120 | 2.5 | minor polish | User rampages well, but small paw marks for 120 power. |
| Tri Attack | Normal | 80 | 5.4 | keep | Triangle, then fire, lightning, ice in turn. Very clear. |
| Uproar | Normal | 90 | 1.9 | impact | Rings and notes on the user; the target never reacts. |
| Vise Grip | Normal | 55 | 1.4 | minor polish | Thin pale pincers close; hard to see on a light field. |
| Weather Ball | Normal | 50 | 3.4 | keep | Ball rises, flash, drops on target. Reads. |
| Wrap | Normal | 15 | 1.4 | minor polish | User circles, target squeezed a little; no coil is drawn. |
