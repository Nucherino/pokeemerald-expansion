# Normal status moves

*One of the seven tables of [`animation-3-every-other-move.md`](../animation-3-every-other-move.md): one reader on the seat `art.animation-artist`, Dec 31, 2026. Findings, not decisions.*

## In short
- 87 moves: 78 keep, 6 minor polish, 1 timing, 2 redesign. 25 have no picture and were judged from the script alone.
- Most learned: Leer (241), Growl (205), Scary Face (131), Screech (120), Tail Whip (116). All read well.
- Most met on trainers: Protect (55), Double Team, Screech, Supersonic (19), Attract (18). All read well.
- The exception among the much met: Safeguard (54 species, 16 trainer Pokémon) barely shows.
- Stat moves read because the stat tint that follows shows who changed, and on which side.
- Repeats: weak ones leave one side out, so who is helped or copied is not seen.
- Surprise: Court Change is Trick Room's picture; Revival Blessing is Lunar Blessing's.

## The ones with most to gain
| Move | Power | s | Learned by | Class | What is lacking |
|---|---|---|---|---|---|
| Safeguard | 0 | 1.1 | 54, 16 trainer Pokémon | minor polish | A wall or dome with a solid colour that shows on light ground. |
| Odor Sleuth | 0 | 2.4 | 1, 13 trainer Pokémon | minor polish | A sniff at the user and a scent trail to the target. |
| After You | 0 | 0.8 | 21 | redesign | A bow or a beckoning gesture toward the Pokémon that goes next. |
| Entrainment | 0 | 2.8 | 21 | minor polish | The target picks up the same dance, so the passing on shows. |
| Tickle | 0 | 4.7 | 14 | minor polish | Tickling hands or feathers on the target, no black menace. |
| Tearful Look | 0 | 3.6 | 11 | minor polish | Eyes and tears on the user, a reaction on the target. |
| Court Change | 0 | 2.4 | 1 | redesign | Two shapes or arrows trading places across the field. |
| Revival Blessing | 0 | not seen | 2 | minor polish | A rising light toward the party, unlike Lunar Blessing. |
| Doodle | 0 | 6.6 | 1 | timing | A much shorter drawing, then something reaching the user. |

## Looks broken
None seen: no garbage tiles, and no picture stays on screen after its move. Two that can look wrong in still pictures and are meant:
- Conversion: a solid white square hides the user for about a second; its sprite is drawn white and grey.
- Smokescreen: the smoke is switched on and off every frame (`app/src/battle_anim_effects_3.c`), so these pictures miss it.

## Every move

| Move | Type | Power | s | Class | What is seen, and what is weak |
|---|---|---|---|---|---|
| Acupressure | Normal | 0 | 3.9 | keep | Pointing hand presses the user, then stat flames. Clear. |
| After You | Normal | 0 | 0.8 | redesign | Green anger veins drift off the user; reads as irritation, helped Pokémon gets nothing. |
| Assist | Normal | 0 |  | keep | not seen (reason: failed): paw prints race across the screen; borrowing an ally reads. |
| Attract | Normal | 0 |  | keep | not seen (reason: failed): hearts fly over, burst, rise on pink; target blushes. Clear. |
| Baton Pass | Normal | 0 |  | keep | not seen (reason: failed): pink flash and a Poké Ball on the user. |
| Belly Drum | Normal | 0 | 3.6 | keep | Drumming and notes, HP bar drops, big boost flames. Cost and gain read. |
| Block | Normal | 0 | 2.3 | keep | Large red X over the target. Unmistakable. |
| Confide | Normal | 0 | 3.3 | keep | Speech bubble at the bobbing user, then target stat drop. Reads. |
| Conversion | Normal | 0 | 3.1 | keep | White blocks cover the user, then fade. Plain square, but a change reads. |
| Conversion 2 | Normal | 0 |  | keep | not seen (reason: failed): small blocks gather on the user and blend in. |
| Copycat | Normal | 0 |  | keep | not seen (reason: failed): user flashes white, swells, rings close in; the copied move follows. |
| Court Change | Normal | 0 | 2.4 | redesign | Plays Trick Room's grid unchanged; nothing swaps sides between the two Pokémon. |
| Defense Curl | Normal | 0 | 2.9 | keep | User turns grey and curls, then green boost. Reads. |
| Disable | Normal | 0 |  | keep | not seen (reason: failed): sparkle at the user, target swells and greys out. |
| Doodle | Normal | 0 | 6.6 | timing | Pencil redraws the target for over six seconds; the copy is slow. |
| Double Team | Normal | 0 | 4.0 | keep | Afterimages split from the user and rejoin, then boost. Very clear. |
| Encore | Normal | 0 |  | keep | not seen (reason: failed): spotlight and clapping hands, target sways. Clear. |
| Endure | Normal | 0 | 2.0 | keep | User glows red with rising streaks; bracing reads. |
| Entrainment | Normal | 0 | 2.8 | minor polish | User dances side to side, little else seen; no link to the target. |
| Fillet Away | Normal | 0 | 13.6 | keep | Cut slices, white flash, shake; long clip is mostly the stat messages. |
| Flash | Normal | 0 | 2.4 | keep | White screen with dark silhouettes, then target stat drop. Reads. |
| Focus Energy | Normal | 0 | 2.0 | keep | Streaks rise and user pulses bright. Gathering strength reads. |
| Follow Me | Normal | 0 |  | keep | not seen (reason: failed): a wagging finger over the user; drawing attention reads. |
| Glare | Normal | 0 |  | keep | not seen (reason: failed): dark screen, scary eyes, target shakes. Clear. |
| Growl | Normal | 0 | 2.5 | keep | Orange sound marks from the user, target shakes, stat drop. |
| Harden | Normal | 0 | 3.0 | keep | User turns to shining grey metal, then green boost. |
| Heal Bell | Normal | 0 | 4.1 | keep | Bell, notes, rings and sparkles on the user side. Lovely and clear. |
| Helping Hand | Normal | 0 |  | keep | not seen (reason: failed): clapping hands, then the ally shakes and flashes yellow. |
| Howl | Normal | 0 | 3.0 | keep | User rears up with sound marks, then red boost. Reads. |
| Laser Focus | Normal | 0 | 3.0 | keep | Screen dims, a glint at the user's eye. Focus reads. |
| Leer | Normal | 0 | 2.4 | keep | Glint from the user's eye, then target stat drop. Brief, reads. |
| Lock-On | Normal | 0 | 2.7 | keep | Green sight hunts, then turns red on the target. Excellent. |
| Lovely Kiss | Normal | 0 | 12.4 | keep | Lips and heart on the target, then Z letters; sleep reads. |
| Mean Look | Normal | 0 | 2.8 | keep | Black screen, a big eye opens on the target. Menacing, clear. |
| Metronome | Normal | 0 | 11.8 | keep | Waggling finger bubble, then the called move plays. |
| Milk Drink | Normal | 0 |  | keep | not seen (reason: failed): milk bottle tips over the user, ring, healing sparkles. |
| Mimic | Normal | 0 |  | keep | not seen (reason: failed): small copy of the target, an orb flies back, user flashes. |
| Mind Reader | Normal | 0 | 1.8 | keep | An eye in a bubble on the target, rays, screen dims. Reads. |
| Minimize | Normal | 0 | 4.1 | keep | User shrinks to a dot, then boost. Exactly what it does. |
| Morning Sun | Normal | 0 |  | keep | not seen (reason: failed): light beams, white flash and many stars; healing by sunlight. |
| Nature Power | Normal | varies | 13.9 | keep | Message names the called move; Tri Attack plays. Nothing of its own needed. |
| Noble Roar | Normal | 0 | 3.1 | keep | Dimmed screen, sound marks from the user, target stat drop. |
| Odor Sleuth | Normal | 0 | 2.4 | minor polish | Target splits into doubles; reads as its evasion, nobody is seen sniffing. |
| Pain Split | Normal | 0 | 1.6 | keep | Small bursts on both, both reel. The sharing reads. |
| Perish Song | Normal | 0 | 4.3 | keep | Red notes rain, everything turns grey and black. Ominous, affects both. |
| Play Nice | Normal | 0 | 4.2 | keep | A heart drifts to the target, then stat drop. Friendly and clear. |
| Protect | Normal | 0 | 2.0 | keep | Green streaked wall in front of the user for two seconds. |
| Psych Up | Normal | 0 | 2.9 | keep | Spinning disc on the user, yellow flash. Self psyching reads. |
| Recover | Normal | 0 |  | keep | not seen (reason: failed): yellow pulses, orbs drawn in, healing sparkles. |
| Recycle | Normal | 0 |  | keep | not seen (reason: failed): recycling arrows over the user, then a white blink. |
| Reflect Type | Normal | 0 | 2.4 | keep | Coloured rings scan the target, then circle the user. Copying reads. |
| Refresh | Normal | 0 |  | keep | not seen (reason: failed): status wipe on the user, stars and a ring. |
| Revival Blessing | Normal | 0 |  | minor polish | not seen (reason: failed): Lunar Blessing's moon and rings; no ally is shown reviving. |
| Roar | Normal | 0 | 3.0 | keep | Sound marks, target slides off the screen. Perfectly clear. |
| Safeguard | Normal | 0 | 1.1 | minor polish | Thin pale rings and a short blink; guard barely shows on light ground. |
| Scary Face | Normal | 0 | 4.9 | keep | Black screen, glaring eyes and a huge face, then stat drop. |
| Screech | Normal | 0 | 2.5 | keep | Purple rings reach the target, then stat drop. |
| Shed Tail | Normal | 0 |  | keep | not seen (reason: failed): user circles, then turns into the substitute doll. |
| Shell Smash | Normal | 0 | 9.9 | keep | Shell closes on the user and bursts to shards, then stat changes. |
| Simple Beam | Normal | 0 | 2.4 | keep | Dim screen, rings travel to the target and pulse around it. |
| Sing | Normal | 0 | 14.0 | keep | Coloured notes wave over to the target, then Z letters. |
| Sketch | Normal | 0 |  | keep | not seen (reason: failed): a pencil draws a copy of the target, user hops. |
| Slack Off | Normal | 0 |  | keep | not seen (reason: failed): user sags with a yawn, then healing sparkles. |
| Sleep Talk | Normal | 0 |  | keep | not seen (reason: failed): user sways while Z letters rise; the called move follows. |
| Smokescreen | Normal | 0 | 3.3 | keep | Black ball flies, puff, stat drop; the flickering smoke is not captured. |
| Soft-Boiled | Normal | 0 |  | keep | not seen (reason: failed): an egg under the user cracks open, rings spread. |
| Splash | Normal | 0 | 1.9 | keep | User hops and nothing else happens. That is the move. |
| Stockpile | Normal | 0 | 5.5 | keep | Pellets gather, user swells and pales, stockpile message. Reads. |
| Stuff Cheeks | Normal | 0 |  | keep | not seen (reason: never announced): a berry floats in and is bitten. |
| Substitute | Normal | 0 | 1.7 | keep | User leaves, the doll drops in, HP falls. Clear. |
| Supersonic | Normal | 0 | 2.9 | keep | Yellow sound rings to the target, then confusion birds. |
| Swagger | Normal | 0 | 9.7 | keep | Puffing up, target turns angry red, then confusion birds. Reads. |
| Swallow | Normal | 0 |  | keep | not seen (reason: failed): user gulps and deforms, then healing sparkles. |
| Sweet Scent | Normal | 0 | 4.4 | keep | Pink petals blow over, target turns pink, stat drop. |
| Swords Dance | Normal | 0 | 2.6 | keep | Large sword at the user, then red boost flames. Classic. |
| Tail Whip | Normal | 0 | 2.6 | keep | User wags side to side, then target stat drop. |
| Tearful Look | Normal | 0 | 3.6 | minor polish | Staring eye and tears sit on the target; it seems the one crying. |
| Teatime | Normal | 0 |  | keep | not seen (reason: failed): thought bubble and teapot, both allies rock. |
| Teeter Dance | Normal | 0 | 4.5 | keep | User dances with notes, target gets confusion birds. Clear. |
| Tickle | Normal | 0 | 4.7 | minor polish | User turns into a black menacing shape; only later a small rocking. |
| Tidy Up | Normal | 0 | 2.9 | keep | Dust puffs sweep around the user, then boost. |
| Transform | Normal | 0 | 1.8 | keep | User breaks into mosaic blocks and reshapes. Classic. |
| Whirlwind | Normal | 0 | 2.9 | keep | Wind lines carry the target off the screen. Clear. |
| Wish | Normal | 0 | 4.4 | keep | Night sky, a falling star, sparkles on the user. |
| Work Up | Normal | 0 | 3.0 | keep | User flushes red with streaks, then boost. |
| Yawn | Normal | 0 | 3.5 | keep | User inhales, pink cloud drifts over, target yawns too. Excellent. |
| Growth | Normal | 0 | 2.7 | keep | User pulses pale twice, then boost. Modest but reads. |
