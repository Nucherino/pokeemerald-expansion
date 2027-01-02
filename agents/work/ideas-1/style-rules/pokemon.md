# Style rules: Pokémon pictures (from the base game's art)

For a style reviewer: does a new Pokémon picture belong beside the game's own? Front, back, icon, shiny, forms.

**Which pictures are the standard.** The game shows `anim_front.png` (or `front.png`), `back.png`, `icon.png`,
`normal.pal`, `shiny.pal`. `P_GBA_STYLE_SPECIES_GFX` and `P_GBA_STYLE_SPECIES_ICONS` are off
(`app/include/config/pokemon.h`). So the `*_gba` files are **not on screen**. Do not judge new art by them.

**Sample.** All species folders with a picture: 1377 fronts and backs (1017 base species, 360 forms), 1399 icons,
380 GBA originals, 1016 footprints. Left out: the nine folders whose pictures the hack redrew (`IN_GAME` in
`app/dev_scripts/monotype_sprite_looks.py`), the Egg and the "?".

**Colours.** Numbers are read from the `.pal` files. The hack's build shows battle palettes richer than that
(`app/dev_scripts/monotype_rich_palettes.py`; icons are not changed). Author a new `.pal` as the base's are, and
compare candidate and game pictures through the same transform.

Numbers below are "median (5th to 95th percentile)" unless said otherwise.

## Old and new generations

| Base species | Files | Colours | Share of frame filled | Dim outline pixels | Two frames |
|---|---|---|---|---|---|
| GBA originals (not shown) | 380 | 13 (10-15) | 0.29 (0.14-0.57) | 0.64 | all |
| Gen 1-3, shown | 382 | 13 (9-15) | 0.29 (0.15-0.56) | 0.78 | all but 1 |
| Gen 4-5 | 260 | 14 (10-15) | 0.29 (0.15-0.58) | 0.86 | all |
| Gen 6-7 | 159 | 13 (10-15) | 0.31 (0.15-0.57) | 0.85 | all |
| Gen 8 | 96 | 14 (9-15) | 0.34 (0.15-0.54) | 0.80 | about half |
| Gen 9 | 120 | 15 (12-15) | 0.35 (0.15-0.60) | 0.83 | 3 only |

- The GBA originals differ: paler, more coloured outlines (mean brightness of the left edge 83, against 45-57 in
  the shown sets) and more checked dithering on backs.
- The shown sets agree closely with each other. Gen 8 and 9 use a few more colours and sit a little larger.
- **Follow the shown Gen 1-7 sets.** A new picture then sits beside both old and new species.

## The rules

### 1. Format and palette
- Front: 64x128, two 64x64 frames, one above the other. Back: 64x64. Icon: 32x64, two frames. Footprint: 16x16,
  two colours (ink 36 pixels, 0-112; some are blank).
- Indexed PNG, at most 16 colours, slot 0 is transparent. Front (both frames) and back share one `normal.pal`.
- Front uses 13 colours (9-15), back 11 (6-14). 14 of 1017 base fronts use 8 or fewer.
- Show it: `app/graphics/pokemon/treecko/anim_front.png`, `app/graphics/pokemon/treecko/back.png`,
  `app/graphics/pokemon/treecko/footprint.png`.

### 2. Size fits the species, and the art is centred
- The art is centred in the frame, not stood on its floor: centre off by 0 pixels (-2 to 2.5), both ways.
- The empty rows under the art are written as `frontPicYOffset` (true in 98% of 1293). On screen a standing
  Pokémon's lowest pixel then lands on row 63. Floaters get `enemyMonElevation` (7; 3-15).
- Size classes by the Pokédex height (base species):

| Class | Files | Width x height | Frame filled | Lowest row | Empty rows below |
|---|---|---|---|---|---|
| Small, up to 0.6 m | 344 | 38 x 39 | 0.20 (0.13-0.33) | 51 (46-58) | 12 (4-17) |
| Middle, 0.7-1.4 m | 377 | 51 x 51 | 0.32 (0.19-0.48) | 57 (50-63) | 7 (0-13) |
| Large, 1.5 m and up | 284 | 62 x 61 | 0.46 (0.29-0.62) | 62 (55-63) | 1 (0-8) |

- Extremes: `unown` fills 0.09, `drampa` 0.69.
- Show it: `app/graphics/pokemon/ralts/anim_front.png` (small), `app/graphics/pokemon/lucario/anim_front.png`
  (middle), `app/graphics/pokemon/aggron/anim_front.png` (large).

### 3. The creature alone, turned to its opponent
- No ground, no shadow, no scenery, no frame, no text. The engine draws the enemy's shadow.
- Anything extra is part of the body or its power (flame, slime, water), drawn solid with an outline.
- The front looks to the viewer's left, three-quarter, or straight out (by eye, 24 looked at). Rarely side-flat.
- Gaps of background between limbs, tail and body where the species has them (by eye).
- Show it: `app/graphics/pokemon/poochyena/anim_front.png`, `app/graphics/pokemon/chandelure/anim_front.png`,
  `app/graphics/pokemon/treecko/anim_front.png`.

### 4. A selective outline, dark and heavy below and right
- The darkest colour is near black: 16,16,16 in 72% of fronts, pure black in 19%.
- Share of edge pixels that are near black (1017 base fronts): top 0.20, left 0.36, right 0.65, bottom 0.80.
- Share that are dim at all (brightness under 80): top 0.69, left 0.76, right 0.91, bottom 0.96.
- So the lit side takes a dark shade of the material and the shadow side takes near black. A pale edge is rare
  (median none; above 18% of the top edge only in 1 of 20).
- Never a black ring of one weight all round. Never an open, unlined pale shape on a pale body.
- Bodies of gas or energy may have no dark line: `gastly`, `duosion`, `rotom`.
- Show it: `app/graphics/pokemon/snorlax/anim_front.png`, `app/graphics/pokemon/gardevoir/anim_front.png`,
  `app/graphics/pokemon/gastly/anim_front.png` (the exception).

### 5. Light from the upper left, in flat blocks
- The upper-left third of a body is brighter than the lower-right third (difference 13 of 255; true in 73% of
  fronts, the rest carry dark markings or pale bellies).
- Shading is hard-edged blocks that follow the form: limbs and belly read as round. No smooth fade, no shading
  that only rings the edge inwards.
- Hue families in a front: 3 (2-5). The largest has 6 colours (4-10), its dark line shades counted. By eye: a
  material is a light, a middle, a shade and its line.
- Glints are a few pixels on the upper left and one white pixel or two in the eye. The lightest colour covers 2%.
- Show it: `app/graphics/pokemon/gyarados/anim_front.png`, `app/graphics/pokemon/machamp/anim_front.png`,
  `app/graphics/pokemon/snivy/anim_front.png`.

### 6. Almost no dithering, no soft edges, no noise
- Checked 3x3 patches: none in the median front; 1 in 20 has more than 3% of its pixels in them (`torkoal` 4%).
- No half-tone pixels between outline and background. The edge is hard.
- Single pixels unlike all eight neighbours: 3% (1-6%). They are glints, teeth, claw tips, not grain.
- Dithering only as a texture or a soft patch on a large area.
- Show it: `app/graphics/pokemon/absol/anim_front.png`, `app/graphics/pokemon/froakie/anim_front.png`,
  `app/graphics/pokemon/treecko/anim_front.png` (the dithered tail).

### 7. The second frame is a new moment of the same pose
- It is redrawn in parts, not the whole picture slid, and not a copy. Between the frames 1000 pixels differ
  (350-2150), a count equal to 82% of frame one's opaque pixels. Fewest: `castform` 104. Most: `yveltal` 2829.
- Cut into 8x8 blocks and moved up to 4 pixels, 70% of frame two is found again (32-91%). So most of it is the
  same parts nudged, and the rest is drawn new.
- One thing is readable: arms lift, mouth opens, eyes shut, tail swings, flame changes.
- No new colours (1 at most in 95%). The lowest row stays put in 63%, else moves by -3 to +2.
- Timing, in the 888 species with their own: 4 steps (2-10) of 10 ticks (1-40), 61 ticks in all (31-120). It always shows
  frame two and always ends on frame one. Most Gen 8 and 9 species have one frame; a new picture has two.
- Show it: `app/graphics/pokemon/treecko/anim_front.png`, `app/graphics/pokemon/wooper/anim_front.png`,
  `app/graphics/pokemon/vulpix/alola/anim_front.png`.

### 8. The back is a close-up from behind, cut flat at the bottom
- Drawn from behind and a little to the left, looking up to the right at the foe. Not a mirrored front.
- Larger than the front: fill 0.41 (0.23-0.61), 1.26 times the front's (0.75-1.98). Width 59 of 64.
- The bottom is a flat cut: the lowest row spans 76% of the art's width (35-100%; a front's: 8%). The cut has
  no outline. The legs are usually out of sight.
- `backPicYOffset` equals the empty rows under the cut (true in 94%), so the cut lands on the screen's floor line.
- It may run off the left or right edge (about 30% do each).
- Same palette, same materials, same light and line. In 78% it uses no colour the front does not.
- Detail is lower than the front's: bigger flat areas, 11 colours.
- Hack note, not a base rule: leave one palette slot unused by the back, for the team's rim
  (`app/src/monotype/rim.c`). Only 36 of 1017 base backs use all 15.
- Show it: `app/graphics/pokemon/snorlax/back.png`, `app/graphics/pokemon/machamp/back.png`,
  `app/graphics/pokemon/lucario/back.png`.

### 9. Icons: a shared palette and a full dark ring
- Only the shared palettes in `app/graphics/pokemon/icon_palettes/`, one per icon, named by `iconPalIndex`.
  Six exist. `pal0`, `pal1`, `pal2` carry 97% of base icons (479, 220, 287); `pal3` to `pal5` 31.
- 9 colours (6-11). Flat colour, two or three steps, no dithering (median none).
- The outline is one colour, 65,65,65 (slot 15), all the way round: every edge pixel in the median, at least
  88% in 95 of 100 icons of Gen 1-3 and more in later ones. This is the opposite of rule 4, on purpose.
- Show it: `app/graphics/pokemon/treecko/icon.png`, `app/graphics/pokemon/wailord/icon.png`,
  `app/graphics/pokemon/zigzagoon/icon.png`.

### 10. Icons: drawn small on their own, bobbing one pixel
- A new drawing, not a shrunk front: big head or one telling shape, 2-pixel eyes at most, few parts (by eye).
- Size 23 x 22 (width 15-32, height 16-30) in a 32x32 frame, centred (off by -1 to 1.5), bottom on row 27-31.
- Frame two is mostly frame one sunk or raised by one pixel (best fit 1 down in half of 1017), with a few parts
  redrawn: 184 pixels differ (92-321), 84 after the best shift. Never two identical frames.
- Big species get bigger icons, but much less so than in battle (by eye).
- Show it: `app/graphics/pokemon/joltik/icon.png`, `app/graphics/pokemon/steelix/icon.png`,
  `app/graphics/pokemon/pikachu/icon.png`.

### 11. Shiny is a recolour by material
- Same pixels. `shiny.pal` changes 9 of the slots used (3-13), two thirds of them.
- The order of light and dark stays (99% of colour pairs; 83% at worst in 95 of 100), so the shading still reads.
- The outline colour stays in 89% and is dim in 99%. Whites, eyes and teeth usually stay (by eye).
- One or two materials get a clearly new hue; some species only shift a little (`snorlax`, `froakie`).
- Show it: `app/graphics/pokemon/gyarados/shiny.pal`, `app/graphics/pokemon/poochyena/shiny.pal`,
  `app/graphics/pokemon/treecko/shiny.pal`.

### 12. Forms and variants
- A regional form is a new drawing with a new palette (15 slots changed, as good as every pixel), in the same
  size class (fill differs by 0.01; -0.07 to 0.11). The species stays known by its body plan (by eye).
- A Mega is a new drawing, bigger (fill +0.09; -0.01 to 0.28), with its own palette.
- A female difference is a touch: 47 pixels (7-387) in 90 files. Outliers redraw it (`pyroar`, `jellicent`).
- Each form keeps rules 1-11, and has its own icon and shiny where it looks different.
- Show it: `app/graphics/pokemon/vulpix/alola/anim_front.png`, `app/graphics/pokemon/aggron/mega/front.png`,
  `app/graphics/pokemon/pikachu/anim_frontf.png`.

## Common faults in new work

- More than 15 colours, near-duplicate colours, soft anti-aliased edges.
- Pillow shading (dark rim, light middle), gradients, light from straight above or from the right.
- A black ring of one weight on a battle picture; or no ring on an icon.
- Dithering or speckle used as shading. Thin one-pixel parts that break up at 1x.
- Every species drawn to fill the frame, whatever its size; art stood on row 63 in a frame that is then offset.
- Second frame missing, identical, or the first one slid whole.
- Back made by mirroring the front, showing feet and a round bottom, or outlined along the cut.
- Icon shrunk from the front, with its own colours.
- Shiny made by turning every hue, outline, whites and eyes included.
- Ground, shadow, sparkles or a scene painted in.

## Theme (by eye)

- A living creature, alone, alert or in a small action: a stance, a roar, a wave, a curl.
- Lively and readable for all ages. Fierce ones bare teeth and claws; there is no blood, wound or gore.
- Cartoon forms with clear big shapes. Fur, scales and plates are suggested by a few jagged edges or lines,
  never drawn one by one.
- Objects appear only when they are the creature (`chandelure`, `mimikyu`, `ceruledge`).
- Eyes carry the character and are readable at 1x.
- No modern logos, lettering, firearms or human clothing that the species does not already have.

## What the reviewer should be given

1. The candidate at 1x and 4x, both frames, beside three base fronts of the same size class and a like body plan.
2. The back beside its own front, and beside two base backs, at 4x.
3. Front and back at 1x on a battle background, opposite a base species, with its y offsets applied.
4. The icon, both frames at 4x, beside three base icons on the same icon palette.
5. Normal and shiny side by side.
6. Numbers: colours used; width, height, frame filled; lowest row and the y offset; near-black share of each
   side of the outline; pixels that differ between the two frames; back's bottom-row width; icon's palette.

All pictures through the same palette transform as the build. `style_kit.py` takes people only, so these
sheets must be made for the round.

## Not measured

- Base or hack by file history: this clone is shallow, so `git log --diff-filter=A` names one commit for all.
  The hack's redraws were left out by the script's list instead.
- Facing direction, pose, theme and icon simplification: by eye on about 30 species.
- Colours per material: hue grouping is rough. Read it as a guide, not a limit.
- The animation movements (`frontAnimId`, `backAnimId`) that slide and squash the sprite in battle.
- Overworld followers (`overworld.png`): map art, not covered here.
- Nothing was seen in a running game (no build or emulator in this task).
