# Water, Ice, Electric, Flying

*One of the seven tables of [`animation-3-every-other-move.md`](../animation-3-every-other-move.md): one reader on the seat `art.animation-artist`, Dec 31, 2026. Findings, not decisions.*

## In short
- 89 moves: 57 keep, 7 minor polish, 13 impact, 5 timing, 5 type, 1 redesign, 1 investigate.
- Repeats: strong moves end in one small spark or a few pale pieces on a still target.
- Repeats: long wind-ups or empty waits before a soft hit (Plasma Fists, Origin Pulse, Water Spout).
- Water is often only dots, ovals or star shapes; Electric and most status moves read well.
- Surprise: well known moves are among the weak ones (Waterfall, Water Spout, Origin Pulse).
- Times in the table are whole clips; two-turn moves include the target's turn between.

## The ones with most to gain
| Move | Power | s | Learned by | Class | What is lacking |
|---|---|---|---|---|---|
| Waterfall | 80 | 3.5 | 3 by level, taught, 11 trainer Pokémon | impact | Falling water and a heavy splash on the target. |
| Bounce | 85 | 11.5 | 39, 3 trainer Pokémon | impact | A burst and shake on landing; the oval alone is flat. |
| Water Spout | 150 | 5.3 | 5, 1 trainer Pokémon | impact | A column of water; the strongest move here looks slight. |
| Nuzzle | 20 | 2.9 | 18 | type | Electricity first; hearts on the user read as a charm move. |
| Brine | 65 | 2.8 | 37, 1 trainer Pokémon | type | Water shapes and a splash instead of blue star shapes. |
| Razor Shell | 75 | 1.4 | 14 | type | Any water around the shell. |
| Charge | status | 6.3 | 58, 8 trainer Pokémon | timing | A shorter gathering; it is met often. |
| Powder Snow | 40 | 5.8 | 42 | timing | About half the length for a weak, common move. |
| Origin Pulse | 110 | 7.8 | 1 | impact | A visible pulse or beam and less waiting. |
| Freeze Shock | 140 | 14.2 | 1 | impact | A large strike on the second turn. |

## Looks broken
No garbage tiles or stuck pictures seen. Two doubtful ones:
- Ice Hammer (`app/data/battle_anim_scripts.s`, `app/src/battle_anim_new.c`): a grey striped block (the side fist sprite) drops on the target, then white speckle like static (smoke tiles with another palette). It reads as a fault.
- Fusion Bolt (`app/data/battle_anim_scripts.s`): the script drops a ball on the target after the bolts; the seven moments do not show it. The frame sheet was not opened.

## Every move

| Move | Type | Power | s | Class | What is seen, and what is weak |
|---|---|---|---|---|---|
| Aura Wheel | Electric | 110 |  | keep | not seen (failed in this battle): red and blue sparks circle user, dash, hit, shake. |
| Bolt Beak | Electric | 80 or 85 | 2.8 | impact | Sparks on user, one tiny spark on target. No beak, no jolt. |
| Bolt Strike | Electric | 130 | 4.7 | keep | Black screen, huge lightning burst on target. Reads very well. |
| Charge Beam | Electric | 50 | 5.3 | keep | Gathered orb, zigzag beam, target flashes. Clear, a little long. |
| Electroweb | Electric | 55 | 2.8 | keep | Dimmed field, pale web wraps target, small spark. Reads. |
| Electro Ball | Electric | varies | 3.6 | keep | Glowing ball grows, flies, small spark on hit. |
| Electro Drift | Electric | 100 | 7.2 | impact | Cloud scene, user leaves, thin lines cross target. Long, faint hit. |
| Electro Shot | Electric | 130 | 26.4 | keep | Charge, stat rise, zigzag beam. Clip holds both turns and foe's. |
| Fusion Bolt | Electric | 100 | 5.4 | investigate | Ball leaves, thin blue line; script drops a ball, hit not seen. |
| Nuzzle | Electric | 20 | 2.9 | type | Pink hearts on user, late small spark. Looks like a charm move. |
| Overdrive | Electric | 80 | 2.6 | keep | Yellow flash, rings travel from user to target. Target barely reacts. |
| Plasma Fists | Electric | 100 | 8.1 | timing | Over four seconds of black wind-up before fists and lightning hit. |
| Rising Voltage | Electric | 70 | 4.4 | keep | Orb gathers, purple column erupts under target, yellow flash. Clear. |
| Thunderclap | Electric | 70 |  | keep | not seen (failed in this battle): quick dart, lightning on target, white flash, shake. |
| Thunder Cage | Electric | 80 | 2.8 | keep | Yellow arcs close around target. The cage reads. |
| Thunder Fang | Electric | 65 | 2.8 | keep | Fangs bite inside a lightning strike, screen flashes. Strong. |
| Thunder Punch | Electric | 75 | 2.8 | keep | Lightning strike with screen flashes. Fist not in these moments. |
| Volt Switch | Electric | 70 | 3.2 | minor polish | Spinning orbs hit and return; dull olive, not electric yellow. |
| Wildbolt Storm | Electric | 95 or 100 | 5.0 | keep | Storm sky, whirlwinds and bolts, target turns yellow. Reads well. |
| Zing Zap | Electric | 80 | 2.9 | impact | User dashes, small spark and thin ring. Light for 80 power. |
| Charge | Electric | status | 6.3 | timing | Orb gathers on user, then stat rise. Over six seconds. |
| Eerie Impulse | Electric | status | 3.3 | keep | Rings reach target, then stat drop. Clear. |
| Electric Terrain | Electric | status | 8.4 | minor polish | Yellow tint and message only; no current seen on the ground. |
| Electrify | Electric | status | 2.0 | keep | Sparks travel to target, yellow rings close in. Clear. |
| Magnetic Flux | Electric | status |  | keep | not seen (failed in this battle): user squashes, rings of sparks, pulse. |
| Magnet Rise | Electric | status | 1.1 | minor polish | Sparks around user; the user never seems to float. |
| Thunder Wave | Electric | status |  | keep | not seen (failed in this battle): dimmed field, bolt, electric waves over target. |
| Acrobatics | Flying | 55 | 2.5 | keep | User darts off, sweeping arcs, several bursts on target. |
| Aeroblast | Flying | 100 | 4.4 | keep | Wind background, stream of air rings hits target. Reads. |
| Beak Blast | Flying | 100 or 120 | 3.2 | impact | User glows red, two pale sparks. No beak, very light. |
| Bleakwind Storm | Flying | 95 or 100 | 4.2 | keep | Whirlwinds and ice shards engulf target. Pale but readable. |
| Bounce | Flying | 85 | 11.5 | impact | User jumps and lands as flat blue oval; no burst. Both turns. |
| Dragon Ascent | Flying | 120 | 5.6 | keep | Space sky, green Rayquaza figure (made for Rayquaza), flash on hit. |
| Dual Wingbeat | Flying | 40 | 3.3 | impact | Pale wings and pale sparks fly off the top; no shake. |
| Oblivion Wing | Flying | 80 | 5.0 | minor polish | Flat pink discs beam in from the sky, target turns red. |
| Peck | Flying | 35 | 1.2 | keep | Quick small hit, target blinks. Fits a weak move. |
| Pluck | Flying | 60 | 2.3 | type | Brown lumps circle the target; reads as pebbles, no beak. |
| Defog | Flying | status | 4.6 | keep | White mist washes the field, then stat drop. Clear. |
| Feather Dance | Flying | status | 4.3 | keep | Feathers drift down around target, then stat drop. Clear. |
| Mirror Move | Flying | status |  | keep | not seen (failed in this battle): empty script; the copied move plays. |
| Roost | Flying | status |  | keep | not seen (failed in this battle): feathers fall over the user. |
| Tailwind | Flying | status | 3.4 | keep | Sky background, gusts stream past the user. Clear. |
| Aurora Beam | Ice | 65 | 4.4 | keep | Aurora sky, coloured rings to target. Clear and pretty. |
| Avalanche | Ice | 60 | 3.1 | keep | Blue ice pieces tumble onto target. Reads. |
| Freeze Shock | Ice | 140 | 14.2 | impact | Two turns. Strike is one small blue chunk on black. Very light. |
| Glacial Lance | Ice | 120 or 130 | 4.9 | keep | Huge ice block and lance, shatter into shards. Weighty. |
| Glaciate | Ice | 65 | 4.9 | keep | Ice cave background, shards form on target. Reads. |
| Ice Burn | Ice | 140 | 13.9 | impact | Two turns. Small fire burst and shard on black. Light for 140. |
| Ice Hammer | Ice | 100 | 3.5 | redesign | Grey block (a fist sprite) drops, then white static. No ice hammer. |
| Ice Shard | Ice | 40 | 2.5 | keep | Small white chips, target tints blue. Clear for a quick move. |
| Mountain Gale | Ice | 100 or 120 | 2.4 | impact | Three small pale chunks, no burst or shake. Very light. |
| Powder Snow | Ice | 40 | 5.8 | timing | Snow drifts to target, crystals form. Long for a weak move. |
| Sheer Cold | Ice | varies |  | keep | not seen (failed in this battle): the target is frozen into an ice cube. |
| Aurora Veil | Ice | status |  | keep | not seen (failed in this battle): sliding aurora background, rings on user. |
| Chilly Reception | Ice | status | 5.5 | keep | Snow puff on user, then snowfall. Mood reads; the joke less. |
| Hail | Ice | status | 29.4 | keep | Field dims, few pellets. Clip holds two turns, not the animation alone. |
| Haze | Ice | status | 3.4 | keep | Fog, both Pokémon turn grey. Very clear. |
| Mist | Ice | status | 5.4 | keep | Small white clouds drift over user. Reads, a little long. |
| Snowscape | Ice | status | 3.1 | keep | Snow falls over the whole field. Clear. |
| Aqua Cutter | Water | 70 | 2.5 | keep | Blue blade slashes target, droplets. Small but readable. |
| Aqua Jet | Water | 40 | 2.6 | keep | User vanishes, water jet and bubbles burst on target. |
| Aqua Step | Water | 80 | 4.6 | minor polish | Ring of blue dots, grey paw print. Little sense of water. |
| Brine | Water | 65 | 2.8 | type | Small blue star shapes on target; reads as sparks, not water. |
| Clamp | Water | 35 | 1.2 | keep | Two shell halves close on target. Quick and clear. |
| Dive | Water | 60 or 80 | 12.7 | keep | Splash down, then bubbles burst on target. Includes both turns. |
| Fishious Rend | Water | 80 or 85 | 2.1 | minor polish | A lone blue jaw like a comb sweeps across; few bubbles. |
| Flip Turn | Water | 60 | 3.0 | impact | One small bubble bounces off target. Hardly a hit. |
| Hydro Steam | Water | 80 | 4.3 | keep | Thick water stream, target reddens, steam fills field. Strong. |
| Jet Punch | Water | 60 | 2.3 | keep | Fist strikes, water burst, target tints blue. Quick and clear. |
| Octazooka | Water | 65 | 2.0 | keep | Ink ball flies, splats in grey-brown cloud. Reads as ink. |
| Origin Pulse | Water | 110 | 7.8 | impact | Sea background, long waits, small dots and stars. No great pulse. |
| Razor Shell | Water | 75 | 1.4 | type | Yellow shell slashes target; no water at all. |
| Scald | Water | 80 | 3.0 | keep | Pale water stream, target turns red. Burn reads well. |
| Snipe Shot | Water | 80 or 85 | 2.7 | keep | Black screen, glint, bolt flies, bright burst on target. |
| Sparkling Aria | Water | 90 | 7.0 | timing | Long song on dark screen, then soft bubbles. Slow, gentle hit. |
| Steam Eruption | Water | 110 | 3.5 | type | Red screen, flat pale-blue slabs; reads as ice, not steam. |
| Surging Strikes | Water | 25 | 4.4 | keep | Cyan streaks and bursts, three quick hits. |
| Triple Dive | Water | 30 or 35 | 12.8 | timing | Full splash and dive repeats for each of three weak hits. |
| Waterfall | Water | 80 | 3.5 | impact | A few droplets and a small splash; no falling water seen. |
| Water Shuriken | Water | 15 | 4.0 | minor polish | Thrown blue ovals and star bursts; no shuriken shape. |
| Water Spout | Water | 150 | 5.3 | impact | Small drops rise, blue stars fall; no spout, empty pauses. |
| Whirlpool | Water | 35 | 2.9 | keep | Pale drops circle the target, which turns blue. Reads. |
| Aqua Ring | Water | status | 1.9 | keep | Drops and thin blue rings around user. Clear. |
| Life Dew | Water | status |  | keep | not seen (failed in this battle): drops and sparkling orbs on user and ally. |
| Rain Dance | Water | status | 5.2 | keep | Darkened field with rain. Very clear. |
| Soak | Water | status | 1.8 | keep | Water balls hit, target turns deep blue. Very clear. |
| Water Sport | Water | status | 4.2 | keep | Arcs of blue drops sprayed around. Modest but clear. |
| Withdraw | Water | status | 2.6 | keep | User ducks, then defence rise. No shell, but readable. |
| Gust | Flying | 40 | 2.8 | keep | Small whirlwind sweeps around target. Fits the power. |
