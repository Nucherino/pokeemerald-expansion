# Move animations and battle effects: the base game's rules (TLS-324)

For a style reviewer judging a new animation or a new effect sprite. Written Jan 2027 from the base game's files.

## What was measured

- **Scripts:** `app/data/battle_anim_scripts.s`, 813 base moves, called "all" below. Of these, 336 are Emerald's own
  (Pound to Psycho Boost), called "Emerald". Z-Moves and Max moves are left out.
- **Effect sprite sheets:** 248 sheets used by those 813 moves, 160 of them by Emerald's moves, in
  `app/graphics/battle_anims/sprites/`.
- **Backgrounds:** 19 rendered from `app/graphics/battle_anims/backgrounds/`.
- **Pokémon, for comparison:** 80 pictures (`anim_front.png`, drawn by lot).
- **Left out, because the hack redrew them, retimed them or judged them:** Earthquake, Bulldoze, Thunderbolt,
  Pika Papow, Discharge, Flamethrower, Shadow Ball, Iron Head, Rock Slide, Bite, Take Down, Aerial Ace, Dragon Pulse,
  Water Pulse, Night Slash, Air Slash, Rock Tomb, Moonblast, Psychic, Psybeam, Brick Break, Power Gem, Acrobatics,
  Mud Shot, Zen Headbutt, Foul Play, Knock Off, Bug Buzz, Spark, Shadow Sneak, Icy Wind, Shock Wave, Flash Cannon,
  Draining Kiss. Also Mega Evolution, the auras and the hit feedback in `app/src/monotype/`.
- A "frame" is a screen frame, about 1/60 second. Moves are grouped by power: weak 1 to 50, middle 51 to 99,
  strong 100 and up. Power and type are read from the hack's `app/src/data/moves_info.h`.

## Rules

### 1. Built from a few small parts
An effect is made of small sprites, each 8 to 64 pixels a side (mostly 32, then 16, then 64). It is not one large
painting. A move uses 1 to 3 sprite sheets: 747 of 813 moves use three or fewer. No Emerald move uses more than four.
Median: two for a damaging move, one for a status move. A small sprite is repeated to make size: between two waits a
script starts a median of 6 sprites (90th percentile 26).
- `app/data/battle_anim_scripts.s`: `gBattleAnimMove_Pound`, `gBattleAnimMove_FireBlast`, `gBattleAnimMove_HydroPump`

### 2. Few colours in flat steps
One 16-colour palette, slot 0 transparent. Colours used in a sheet: median 6, 10th to 90th percentile 2 to 11, most
15. Pokémon pictures use a median of 14. Shading is 2 to 4 hard-edged steps of one hue (by eye). Little or no
dithering: 193 of 248 sheets have under 2% checker blocks. No soft gradient. See-through is done by the hardware
    (`setalpha 12, 8`, the usual value), not drawn into the picture. Palettes are often borrowed from another sheet.
- `app/graphics/battle_anims/sprites/embers.png`, `water_impact.png`, `impact.png`

### 3. Light and energy have no black outline
Fire, water, electricity, light, rings, stars, sparkles and hit splashes are edged with a deeper or stronger shade of
their own colour. The core is pale or white. 195 of 248 sheets have under 5% black pixels on their edge (Emerald: 143
of 160). On the Pokémon pictures a median 58% of the edge is black. A black ring round a flame is a fault.
- `app/graphics/battle_anims/sprites/explosion.png`, `embers.png`, `thin_ring.png`

### 4. Solid things have one even dark ring
A fist, paw, tooth, rock, leaf, blade, hammer or shell has a black or near-black outline all the way round, and flat
shades inside. This differs from the people pictures, where the lit side is outlined in a dark shade. Only 31 of 248
sheets are mostly black-edged (Emerald: 8 of 160). Where there is a light side, it is the top: the top edge is lighter
than the bottom edge in 89 sheets, darker in 18. A round thing often has one white dot high up.
- `app/graphics/battle_anims/sprites/hands_and_feet_new.png`, `teeth_new.png`, `leaves.png`

### 5. The hit is the event: splash, target shake and sound together
A damaging move shakes the target (weak 77%, middle 76%, strong 81% of moves; status moves 10%). The shake is 2 to
5 pixels (10th to 90th percentile; median 3), sideways most often, and lasts 10 to 74 frames (median 16). The most
common call is `AnimTask_ShakeMon, ANIM_TARGET, 3, 0, 6, 1` (80 uses, 12 frames). Strong moves shake longer
(median 40 frames, against 12 for weak). Physical moves mostly add a hit splash (`impact.png`, 64% of Emerald's
physical moves, used by 240 moves in all); it lives 8 frames. Splash, shake and sound start on the same frame.
- `gBattleAnimMove_Pound`, `gBattleAnimMove_Crunch`

### 6. The bodies move a little, and come back
The attacker lunges or slides for a contact move: 107 of 330 physical moves, 13 of 214 special, 8 of 269 status.
A lunge is about 20 pixels (16 to 24) over 4 frames out and 4 back. A slide is about 24 pixels (15 to 32) in 3 to 6
frames. A special move may shake or scale the attacker instead. Both end where they began.
- `gBattleAnimMove_Tackle` (a lunge), `gBattleAnimMove_Slam` (a slide)

### 7. Length: one to four seconds of the move itself
Measured on the screen, from the announcement to the end of the HP bar, 33 base damaging moves ran 169 to 499 frames
(median 313; middle half 291 to 367). About 160 frames of that are the name and the HP bar (153 to 175 on five
moves). So the move itself runs about 1 to 4 seconds, near 2.5 in the middle. The figures come from the hack's tickets
`agents/tickets/` ANI-002 to ANI-037 (before their changes), on moves picked as weak or slow, so by eye they lean long.
The script's own `delay` frames, a lower bound only (the waits for sprites add to them):

| Kind | moves | delay frames, median (90th percentile) | waits, median |
|---|---|---|---|
| weak | 111 | 24 (70) | 2 |
| middle | 238 | 32 (95) | 2 |
| strong | 124 | 49 (116) | 3 |
| status | 242 | 35 (116) | 1 |
| weather and field | 26 | 71 (140) | 1 |
| signature (hand list of 35) | 35 | 81 (142) | 3 |

A new move should fall near the base moves of its kind, filmed beside it. Order matters: weak is shorter and simpler
than strong.

### 8. The screen answers in step with strength
Damaging Emerald moves that touch the background at all (dim, tint, swap, invert or shake): weak 12 of 65, middle 24
of 71, strong 27 of 39. A weak move stays on the two battlers. A screen shake is rare even when strong: 25 of 813
moves (11 of 336 Emerald). Where used it is up to 13 pixels, for about 5 to 50 counts of the shake task; some run
longer. A weak move that shakes the screen is a fault unless its subject is the ground.
- `gBattleAnimMove_Eruption`, `gBattleAnimMove_Fissure`

### 9. Dim and tint; do not blank the screen
Blends act on the background or on one battler, so the Pokémon stay visible, and every blend is undone.
- **Dim to black** is the usual stage: 99 moves. Level median 12 of 16; each ramp median 26 frames.
- **White flash** is rare: 20 moves (9 Emerald). Level median 10, ramp median 14 frames. Only one of 813 scripts
  (Morning Sun) whitens the background and the Pokémon in one blend at level 12 or more. Flash (the move) has white
  behind black Pokémon shapes, made in C (`AnimTask_Flash`).
- **Tint on a Pokémon:** level median 11 (8 to 16), about 30 frames.
- **Inverted colours:** 12 moves (6 Emerald), mostly electric and huge fire. Each call has its partner. On for 1 to 54
  scripted frames.
- `gBattleAnimMove_FireBlast` (dim to 8, and back), `gBattleAnimMove_Thunder`

### 10. A swapped background is an element, not a place
Moves that swap the background: 44 of 336 Emerald moves (13%), 152 of 813 (19%). Strong moves do it most. The
pictures are repeating patterns that scroll: flames, ice, clouds, water streaks, speed lines, a starfield, waves,
rays. No people, no buildings, no furniture, no horizon scene. One 16-colour palette (4 to 15 used). Backgrounds do
use dithering and soft bands, unlike sprites. The screen fades to black and into the picture, and back the same way
(`fadetobg`, `restorebg`).
- `app/graphics/battle_anims/backgrounds/fire1.png`, `ice.png`, `psychic.png`

### 11. The type reads from colour and from stock parts
Use the type's stock sheet before drawing a new one. The sheets and colours that type's moves use most:

| Type | Stock sheets | Colour and background |
|---|---|---|
| Normal | impact, thin ring, cut | black dim, white flash |
| Fire | small ember, fire plume, impact | red tint; flame background |
| Water | water impact, small bubbles, water orb | blue |
| Grass | leaf, orbs, flower, impact | green tint |
| Electric | spark, circle of light, lightning | pale yellow tint, black dim |
| Ice | ice crystals, icicle | cyan-blue; ice or aurora background |
| Fighting | impact, fists and feet | white flash |
| Poison | poison bubble | magenta-purple |
| Ground | mud and sand, bone, dirt | brown; crack background |
| Flying | gust, white feather, shadow | white; sky background |
| Psychic | thin ring, circle of light, stars | psychic background (27 of 71 moves) |
| Bug | needle, web, impact | black dim; speed-line background |
| Rock | rocks, impact | black dim |
| Ghost | ghost spirit, purple flame | dark purple; ghost background (13 of 26) |
| Dragon | ember, explosion, orbs | mixed; no one stock look |
| Dark | impact, teeth | dark background (21 of 44) |
| Steel | impact, gear, metal pieces | few blends; white-grey |
| Fairy | hearts, flowers, petals, sparkles | pink tint |

### 12. Sound goes with the picture, from the side it happens on
783 of 813 scripts name a sound (others may leave it to a sound task). A move usually has one to four sounds. A damaging
move pans to the target or sweeps across (468 of 544). A status move sounds at its user (201 of 269). The pan values
are `SOUND_PAN_ATTACKER` and `SOUND_PAN_TARGET`. Repeated hits repeat the sound (`loopsewithpan`).
- `gBattleAnimMove_Pound`, `gBattleAnimMove_HydroPump` (a sweep with `panse`)

## Technical checks before the style is judged
- Every `monbg` has its `clearmonbg`, `setalpha` its `blendoff`, `fadetobg` its `restorebg`; tints return to 0.
- The move animation tests for leaks pass (`agents/teams/animation.md`).
- The engine has 64 sprites and 16 sprite palettes in all, shared with the battle itself.

## Common faults in new work
- A black outline round a flame, a beam, a spark or a ring.
- A soft glow, airbrush gradient or dithering in a sprite. A painted look with 12 or more shades of one hue.
- An effect drawn with the detail of a Pokémon picture, or one large picture where a repeated small part would do.
- A new sheet where a stock sheet of the type exists.
- A colour that says another type (a yellow poison, a blue fire) with no reason in the move.
- A screen shake or flash on a weak or a status move. A strong move that changes nothing but the two sprites.
- A white or one-colour screen that hides both Pokémon.
- The splash, the shake and the sound on different frames, or a hit with no reaction from the target.
- Long stretches where nothing moves (by eye; some base moves have them, and they are not a model).
- Lines one pixel thin that vanish on a pale field (by eye).
- A blend, a background or a moved sprite left behind.

## Theme
- **Depicts:** the elements (fire, water, ice, lightning, wind, earth, plants, stars); the body that strikes (fist,
  foot, paw, claw, teeth, horn, tail); comic signs (anger mark, sweat bead, music note, heart, question mark, Z, star
  of impact); simple props used as a joke or a symbol (bell, coin, egg, cards, bottle, hammer, pencil, duck).
- **Mood:** bright, quick, readable, playful. Even dark and ghost moves use shapes and colour, not horror.
- **Avoids** (by eye): blood, wounds or damage left on a Pokémon; realistic weapons or modern war gear as the point of
  a move; people as actors; written words; scenery that says where the fight is.
- **Level of detail:** a child can name each shape in the half second it is on screen.

## What the reviewer should be given
- The candidate's sheet and GIF: `uv run tests/play/anim_sheet.py MOVE`, and again with `--side foe`. Add `--step 1`
  or `--step 2` round the hit, a flash or a shake (the sheet shows every fourth frame by default).
- The same sheets of two or three base moves of the same type and kind, unchanged by the hack. For example: weak
  Pound; strong Fire Blast, Hydro Pump or Hyper Beam; bite Crunch; status Swords Dance; field Rain Dance.
- The frame count printed for each, and the frame the script starts.
- For a new sprite sheet: the sheet at 1x and 4x on a mid-green or grey ground, beside two stock sheets of the same
  sort (energy beside energy, solid beside solid), with the colour count and the share of black on the edge.
- For a new background: the candidate's sheets show it in use, beside those of a base move with one (Sheer Cold,
  Psycho Boost, Searing Shot). The background files open as sheets of pieces.
- The type, power and category of the move, and whether it is the player's or the foe's side.

## Not measured
- **Screen frames of every move.** No emulator was run. Only 33 damaging moves had a recorded figure, none of them
  status, field or signature moves, and they were chosen for being weak or slow. The tickets count in slightly
  different ways. Delay frames leave out all sprite and task run time.
- **Sprites on screen at once.** "Sprites between two waits" is a count of creations, not of live sprites. Sprites
  that C code makes by itself (rain, some trails) are not counted.
- **Screen effects made in C** (some distortions, Explosion's black-and-white flash, hardware fades) are counted only
  in part, so the shares in rules 8 and 9 are floors.
- **Sound by ear**, and how the moves look in motion: sheets and scripts were read, no clip was watched.
- **Three sheets built from several files** (ice crystals, mud and sand, flower) were not counted.
- **Base or hack:** this copy's history is cut off, so a file's first commit cannot be read. No later commit touches
  `app/graphics/battle_anims/`, and the hack's animation tickets added no art there.
- Contest-only scripts, status conditions, stat arrows, Ball throws and the `masks/` folder were not studied.
- Double battles: not studied.
