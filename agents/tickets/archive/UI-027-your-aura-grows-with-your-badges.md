---
id: UI-027
team: ui
owner_team: art
title: Your aura grows with your Badges
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: hard
seen: 1
found_by: the ideas pass after round 3
evidence: the three-round report, Ideas
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 860771
---

## What
The thin rim round the player's Pokémon is the same from the first fight to the last.

## Proposed change
Idea I7: today's rim up to Badge 2, brighter as you send out from Badge 3, a slow pulse from Badge 6; each step has a name on the Trainer Card, up to 'Master of Fire'. Three versions are drawn for the owner to pick from before it is built.

## Log
- Dec 26, the owner's picks from the three-round report: yes to I7. A new look is the owner's to choose: three versions as pictures first.
- Dec 26: three versions drawn on battle pictures of a Fire team and shown to the owner: A Glow (the same rim; a flash at send-out from Badge 3, a slow red-to-gold pulse from 6; palette only), B Halo (a second ring from Badge 3, light running outward from 6; drawn into the picture with a second palette colour), C Flames (a flare at send-out, standing flames from 6; an extra sprite per own Pokémon and a shape per type). "Master of Electric" and "Master of Fighting" are 18 characters, too long for the card: "<Type> Master" fits every type. Not drawn: dark backgrounds, other types' colours, doubles. Waiting for the owner's pick.
- Dec 26, the owner on the three versions: "I like the flames but maybe toned down, we can do glow for badges 1-5 then the toned down flames for 6-8 but I would need to see how the other types look first. Draw them." A second sheet is being drawn for all 18 types: the rim as today to Badge 2, version A's glow for Badges 3-5, a toned-down effect of the type's own from Badge 6.
- Dec 26: the second sheet, drawn for all 18 types on battle pictures and shown to the owner: soft orbs (Normal), heat lines (Fighting), wind streaks (Flying), stingers (Poison), dust (Ground), floating stones (Rock), fireflies (Bug), wisps (Ghost), nuts (Steel), small flames (Fire), rising drops (Water), leaves (Grass), little bolts (Electric), rings (Psychic), frost crystals (Ice), scales (Dragon), clouds (Dark), stars and hearts (Fairy). Weakest: Steel and Bug; Poison and Dark sit close to a status's look. To build: 4 to 9 small sprites per own Pokémon, 2 to 4 pictures per type, one shared sprite palette, hidden during moves. Not drawn: doubles. Names: "<Type> Rookie / Expert / Master" (15 characters at most). Open with the owner: the size, whether the glow starts at Badge 1 or 3, and the slow glow added to the middle stage.
- Dec 27, the owner on the 18 types: "The look is right beside fire looks lame, make it similar to the original design you showed me, you can also make some of the other types similar but I like a lot of the ones you made currently. Glow should start at badge 3 as drawn. Keep the slow glow in the middle stage." So: today's rim to Badge 2; from Badge 3 the flash at send-out and the slow glow; from Badge 6 the type's effect, with Fire as version C's standing flames. Fire and the few types changed with it are drawn once more and shown before their art goes in; a double battle is shown too.
- Dec 27: six types drawn again (Fire as version C's standing flames; Ghost, Electric and Dragon in the same fuller style; Steel blades; Bug butterflies) with a double battle, and shown. The owner: "Switch dragon and steel back to how they were in the original design, the rest can use the new aura." So Fire, Ghost and Electric are full auras, Bug the larger butterflies, Dragon the scales and Steel the nuts of the 18-type sheet. Being built by a senior coder; a clip from the real game goes to the owner before dev.
- Dec 27, built. `src/monotype/aura.c` (stages, flash, glow, effects), its pictures and colours from `dev_scripts/monotype_aura_gfx.py`; calls from `rim.c`, the battle's main loop, `LaunchBattleAnimation` and `FreeMonSpritesGfx`; the title on the player's own Trainer Card, right of the Badge count. Fire, Ghost and Electric are drawn along each Pokémon's outline by the game, the other types' pictures are placed along it.
  Cost at Badge 6: one sprite (two in hardware), 96 tiles and one palette; in a double battle two sprites, 192 tiles, the same palette. All of it is given back before every battle animation, Mega Evolution and weather included, and the aura grows back after it (about half a second). It also gives way when sprites or palettes run short. Tightest moment filmed: the move menu of a double battle with START MEGA, 78 tiles (70 in a row) and one palette still free. No frame lost in 240 at the action menu, singles (Fire, Electric, Bug, Ghost) and doubles (Fire, Ghost, Electric, Water), in the build with the debug menu.
  Apart from the drawings: doubles keep the full auras, lower; flames under a health box are shorter; Ghost's faces are left off in doubles for the left Pokémon; the effect is away during every animation, the foe's too.
  Checks: `make` ok; `make check` 5763 passed, 0 failed (18 known failing, 18 assumptions, 393 to do), four new tests in `tests/unit/monotype.c`; smoke 55/55; rich palettes, check_server and docs_check ok; check_play stopped once in its first part (the emulator's display was closed) and once in `check_long_text` (a wild fight on the way), after which that part and every later one passed run by themselves. Filmed: send-out at Badges 3 and 6, moves, a switch, Substitute, Fly, Dig, Earthquake, Surf, sun and sandstorm, Mega Evolution, doubles. Not filmed: a Pokémon fainting closely, a tag battle, a link battle, the release build.
- Dec 27, the looks left unchecked, filmed in the game: a faint (Fire, Ghost, Electric, Water, and one of two in a double battle), the backgrounds (all 18 types), a Mega Evolution, a double-battle switch and the release build were right. **Steven's tag battle was not:** no effect at all. Its free sprite tiles are in pieces (350 free, at most 148 in a row) and the canvas was asked for together with the 64 spare ones, 160 in a row. Fixed in `aura.c`: the canvas needs 96 in a row, and 64 more must be free anywhere in a row after it; with one new test in `tests/unit/monotype.c`. Checks: `make` ok; `make check` 5786 passed, 0 failed (18 known failing, 18 assumptions, 393 to do); smoke 55/55; rich palettes ok; the release build built, its smoke test 54/54 (1 skipped, as on every release). Not filmed: a link battle.
