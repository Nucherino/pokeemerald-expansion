# Fighting, Rock, Ground, Steel

*One of the seven tables of [`animation-3-every-other-move.md`](../animation-3-every-other-move.md): one reader on the seat `art.animation-artist`, Dec 31, 2026. Findings, not decisions.*

## In short
- 83 moves: 60 keep, 7 minor polish, 8 impact, 4 timing, 1 type, 3 redesign.
- Repeats: heavy hits and throws are a bump or slide with one small spark.
- Repeats: long charges or scenes around a short hit (Bone Rush, Land's Wrath, Thousand Waves).
- Status moves mostly read well: stat rises, hazards, chains, tar, gears.
- Surprise: Hammer Arm, learned by 39, shows the same grey block as Ice Hammer.
- Heavy Slam and Gyro Ball, met often, show neither the slam nor the spin.
- Times are whole clips; multi-hit moves and Sandstorm include repeats or later turns.

## The ones with most to gain
| Move | Power | s | Learned by | Class | What is lacking |
|---|---|---|---|---|---|
| Hammer Arm | 100 | 2.9 | 39 | redesign | An arm or fist that reads as one; a shorter flattened pause (ANI-034). |
| Heavy Slam | varies | 4.1 | 35, taught | impact | A fall onto the target, a ground shake and a larger burst. |
| Gyro Ball | varies | 3.9 | 28 | impact | A visible spin or ball before the hit. |
| Focus Blast | 120 | 6.1 | 1, taught | impact | A burst where the ball lands, and a shorter swelling. |
| Wide Guard | status | 2.8 | 34 | redesign | A wall or shield shape in place of the square block. |
| Final Gambit | varies | 4.6 | 16 | impact | A hit as large as its stake: a big burst and shake. |
| Vital Throw | 70 | 2.7 | 8 | impact | The target lifted and thrown down. |
| Circle Throw | 60 | 3.1 | 6 | impact | The target swung and thrown; rings alone do not show it. |
| Body Press | 80 | 3.9 | 2, 1 trainer Pokémon | impact | An impact burst and shake on landing; less time flattened. |
| Smart Strike | 70 | 3.7 | 3, taught | type | A steel point or gleam, without the long aiming sight. |

## Looks broken
No garbage tiles, and no picture stays on screen after its move. Three doubtful ones:
- Hammer Arm (`app/data/battle_anim_scripts.s`, `app/src/battle_anim_new.c`): the script uses the Ice Hammer punch template. A grey block with three lines and a tab drops on the target. It reads as a paper or a cabinet, not an arm.
- Wide Guard (`app/data/battle_anim_scripts.s`): sixteen blue squares build one hard-edged block over the user, with half-drawn strips, then a solid blue square. The script means it; it looks like a fault.
- Hammer Arm and Body Press: the target stays squashed to a few lines for over a second after the falling object has gone. It can read as a damaged sprite.

## Every move

| Move | Type | Power | s | Class | What is seen, and what is weak |
|---|---|---|---|---|---|
| Arm Thrust | Fighting | 15 | 3.9 | keep | Open palm and small spark for each hit. Clear. |
| Axe Kick | Fighting | 120 | 1.6 | keep | Foot drops from above, spark, target squashes. Short and reads. |
| Body Press | Fighting | 80 | 3.9 | impact | Flat orange oval jumps and lands; no burst, target stays flat long. |
| Circle Throw | Fighting | 60 | 3.1 | impact | User circles, faint spark, cyan rings, small slide. No throw is seen. |
| Collision Course | Fighting | 100 | 7.0 | keep | Flames, sunburst, fiery hit. Strong, though long and reads as Fire. |
| Counter | Fighting | varies |  | keep | not seen (move failed): user circles, lunges, three punches, target shakes. |
| Cross Chop | Fighting | 100 | 2.2 | keep | Two hands cross on target with a flash. Reads. |
| Double Kick | Fighting | 30 | 3.0 | keep | A paw print for each kick. Plain, right for the power. |
| Dynamic Punch | Fighting | 100 | 2.7 | keep | Fist, then a chain of bursts. Good weight. |
| Final Gambit | Fighting | varies | 4.6 | impact | Dark screen, small blue cloud, tiny burst. Weak for the user's whole HP. |
| Focus Blast | Fighting | 120 | 6.1 | impact | White disc swells about 3 s, flies off; only a shake, no burst. |
| Focus Punch | Fighting | 150 | 3.4 | keep | Sunburst background, fist, flash. The background carries the weight. |
| Force Palm | Fighting | 60 | 1.5 | keep | Palm and pink spark. Short, fits the power. |
| Hammer Arm | Fighting | 100 | 2.9 | redesign | Grey striped block drops (side fist sprite); target stays flat. No arm. |
| Low Kick | Fighting | varies | 1.3 | keep | Paw print and spark at the feet. Short and clear. |
| Mach Punch | Fighting | 40 | 2.5 | keep | Speed background, fist trail. Reads as fast. |
| Meteor Assault | Fighting | 150 | 4.0 | keep | Gold charge, white screen, explosions. Heavy; Fighting not seen. |
| Power-Up Punch | Fighting | 40 | 2.1 | minor polish | User grows, one small spark. No fist anywhere. |
| Revenge | Fighting | 60 | 3.1 | keep | User reddens, purple swipes, spark. Reads; purple suggests another type. |
| Reversal | Fighting | varies | 3.5 | keep | Blue orbs circle user; script then punches target (not in stills). |
| Sacred Sword | Fighting | 90 | 2.6 | keep | Pale swords around user, slash on target. Reads. |
| Secret Sword | Fighting | 85 | 2.7 | keep | Black screen, sword, blue slash. Reads. |
| Seismic Toss | Fighting | varies | 4.5 | keep | Rushing background, rocks and spark on target. Reads. |
| Sky Uppercut | Fighting | 85 | 3.9 | keep | Rising background, spark, target lifted. Reads as an uppercut. |
| Submission | Fighting | 80 | 2.9 | minor polish | Small pale sparks as both tumble; barely visible on a light field. |
| Thunderous Kick | Fighting | 90 | 3.6 | keep | Storm sky, paw, white flash. Strong. |
| Triple Arrows | Fighting | 90 | 1.9 | minor polish | A kick, then three arrows; small arrows, no burst where they land. |
| Triple Kick | Fighting | 10 | 4.9 | keep | A paw print for each kick. Clear. |
| Vacuum Wave | Fighting | 40 | 1.3 | keep | Fist and white ring. Faint ring, short, fits. |
| Vital Throw | Fighting | 70 | 2.7 | impact | User sways, target barely slides; no throw, spark hardly seen. |
| Bulk Up | Fighting | status | 3.0 | keep | User swells with puffs, then stat rise. Clear. |
| Detect | Fighting | status | 1.8 | keep | Dim screen, user flashes, blue glint. Reads. |
| No Retreat | Fighting | status | 4.2 | keep | Flames around user, then stat rise. Reads. |
| Octolock | Fighting | status | 1.6 | keep | Tentacle rings squeeze target, target reddens. Reads well. |
| Quick Guard | Fighting | status | 1.2 | keep | Hands, flash and blue sparkles on user. Reads. |
| Victory Dance | Fighting | status | 3.5 | keep | User dances in rings, then stat rise. Reads. |
| Bonemerang | Ground | 50 | 4.6 | keep | Bone flies out and back twice. Clear. |
| Bone Rush | Ground | 25 | 10.4 | timing | Bone and small spark per hit; five hits take over ten seconds. |
| Fissure | Ground | varies | 5.3 | keep | Dust, dark, crack opens under target. Reads well. |
| Headlong Rush | Ground | 120 | 5.3 | keep | Orange speed background, burst, flying rocks. Heavy and clear. |
| Land's Wrath | Ground | 90 | 8.2 | timing | Dark charge, then crack under target. Over eight seconds, little changes. |
| Magnitude | Ground | varies | 5.1 | keep | Screen shake only (flashes when strong); nothing is drawn. |
| Mud-Slap | Ground | 20 | 1.6 | minor polish | Grey-brown puffs arc to target; they read as smoke more than mud. |
| Precipice Blades | Ground | 120 | 5.0 | keep | Crack, red spikes, then a huge spike hits target. Strong. |
| Sandsear Storm | Ground | 100 | 4.3 | keep | Sand whirls and flames around target, target reddens. Reads. |
| Thousand Arrows | Ground | 90 | 9.1 | impact | Long green charge, then thin pale ticks; arrows and hit barely read. |
| Thousand Waves | Ground | 90 | 8.0 | timing | Green shards, then streaks to target. Eight seconds; green reads Grass. |
| Mud Sport | Ground | status | 3.8 | minor polish | Same grey puffs as mud; reads as smoke. User bounces. |
| Rototiller | Ground | status |  | keep | not seen (move failed): brown dimming, dirt mounds, user digs, dirt flies. |
| Shore Up | Ground | status |  | keep | not seen (move failed): sandstorm background, sand crescents circle the user. |
| Spikes | Ground | status | 1.8 | keep | Spikes scatter at target's feet. Clear. |
| Accelerock | Rock | 40 | 1.3 | keep | User dashes with afterimages, small rocks on hit. Fits. |
| Diamond Storm | Rock | 100 | 5.5 | keep | Dark screen, pink gem shards sweep target. Reads. |
| Mighty Cleave | Rock | 95 | 5.9 | timing | Long digging run before a slash and red cross; idle after it. |
| Rock Blast | Rock | 25 | 4.8 | keep | One rock and spark per hit. Clear. |
| Rock Wrecker | Rock | 150 | 8.0 | minor polish | Rock grows, flies, bursts. The boulder is olive green, like moss. |
| Stone Axe | Rock | 65 | 1.8 | keep | Bright slash, stones left around target. Reads. |
| Rock Polish | Rock | status | 5.1 | keep | Dim screen, shine lines and sparkles on user, stat rise. |
| Sandstorm | Rock | status | 30.6 | keep | Sand haze over the field. Clip time includes later turns. |
| Stealth Rock | Rock | status | 1.8 | keep | Stones float over to the target's side. Clear. |
| Tar Shot | Rock | status | 3.1 | keep | Black tar covers target, then stat drop. Very clear. |
| Wide Guard | Rock | status | 2.8 | redesign | Hard-edged blue squares fill over user; looks like a glitch, not guard. |
| Anchor Shot | Steel | 80 | 5.2 | keep | Anchor flies, hits, chains wrap target. Reads well. |
| Bullet Punch | Steel | 40 | 2.0 | keep | Volley of fists. Quick and clear. |
| Doom Desire | Steel | 140 | 1.5 | keep | Use turn: target greys, screen dims. Later beam and explosions not filmed. |
| Double Iron Bash | Steel | 60 | 8.7 | redesign | Shine, wind gusts, a bump. Borrowed wing picture, no iron fists; long. |
| Gyro Ball | Steel | varies | 3.9 | impact | Shine, small sway, bump and spark. No spinning is seen. |
| Heavy Slam | Steel | varies | 4.1 | impact | Shine, short slide, small spark, shake. No weight falls on target. |
| Metal Burst | Steel | varies |  | keep | not seen (move failed): user greys and curls, orbs scatter at target. |
| Smart Strike | Steel | 70 | 3.7 | type | Two seconds of Lock-On sight, then projectile and spark; no steel. |
| Spin Out | Steel | 100 | 5.7 | minor polish | Speed sky, user squeezed to slivers; hit on target is slight. |
| Steel Roller | Steel | 130 |  | keep | not seen (move failed): roller drops on target, squashes it, rocks fly. |
| Sunsteel Strike | Steel | 100 | 6.3 | keep | Black screen, coloured rings, flames on target. Strong. |
| Tachyon Cutter | Steel | 50 | 2.6 | keep | Two pairs of violet blades cross the target. Clear. |
| Autotomize | Steel | status | 2.9 | keep | User sheds fragments with afterimages, then stat rise. Reads. |
| Gear Up | Steel | status |  | keep | not seen (move failed): yellow tint, turning gears and sparks on user. |
| Iron Defense | Steel | status | 3.2 | keep | User turns to metal, then stat rise. Very clear. |
| King's Shield | Steel | status | 2.0 | keep | Protect's shield tinted grey; faint behind user on the pale field. |
| Metal Sound | Steel | status | 2.9 | keep | Metal rings reach target, then stat drop. Clear. |
| Shelter | Steel | status | 2.9 | keep | User shrinks away and returns, then stat rise. Reads. |
| Shift Gear | Steel | status | 3.4 | keep | Two gears turn on user, then stat rise. Very clear. |
| Karate Chop | Fighting | 50 | 1.5 | keep | Hand chops, small spark. Fits the power. |
| Sand Attack | Ground | status | 2.2 | keep | Sand sprays into target, then stat drop. Clear. |
