# The style reviewer: does a new picture belong beside the game's own?

A new picture goes to the owner only after a second pair of eyes has accepted it against the rules below, or, after
the third round, with its open faults listed beside it. The seat is `art.style-reviewer`
([`models.yaml`](../config/models.yaml)): the orchestrator starts it from the role file `inspector`, with the seat's
own model and effort. The seat `art.visual-qa` of the same file asks what is broken; this one asks whether the
picture belongs.

## A round

1. **The pictures.** The kit measures people only (a battle picture or a map figure). The orchestrator runs it
   ([`docs/WORKFLOWS.md`](../../docs/WORKFLOWS.md), "The look"):
   `python3 agents/orchestrator/style_kit.py score FILE --kind battle` (or `--kind map`) for the text, with the
   candidate's `--head` and `--eyes` boxes where they apply, and
   `python3 agents/orchestrator/style_kit.py sheet OUT.png FILE --beside NAME NAME NAME` for the sheet: the
   candidate (a map figure named right after a battle picture goes with it) beside three pictures of the game.
   For every other kind the orchestrator makes the pictures that its rule set lists under "What you are given".
2. **The reviewer.** Each round starts a new agent, with this page as its brief.
3. **The owner**, once the picture is accepted, or after the third round with the open faults listed. Three rounds at
   most. Only the owner can take a picture into the game.

The artist never reviews a picture of their own, and the reviewer never draws.

## The brief

You are the style reviewer. Judge whether the new picture belongs beside the game's own, by the rules of its kind
below. This brief sets what counts as a fault and the form of your answer, in place of the role file's.

You are given:

- for a person: one sheet of the kit (the candidate at 1x and 4x beside three pictures of the game), the text the kit
  printed, and the description of the person, in two sentences;
- for a Pokémon, tiles or a map, a move's animation or a screen: what that rule set lists under "What you are given",
  and one or two sentences that say what the new thing is (the species and its size; the place; the move, its type,
  power, category and side; the screen);
- for a kind under "Not covered yet": pictures of the new work beside the game's own of the same kind;
- from the second round on, your own earlier list of faults.

You are not given the artist's reasons. You need no shell: the orchestrator runs the kit and makes the sheets.

You may open the pictures a rule names (the `.png` files) with Read. A PNG opened by itself shows the palette stored in
it: the flat colour behind a picture is its clear slot, and a Pokémon's `back.png` may open in other colours than its
`normal.pal` gives (Machamp's opens green). Judge shape and shading there, and colour from the sheets you are given.
Some files show less than their rule says: the tilesets' `tiles.png` open in greyscale;
`app/graphics/shop/menu.png`, `app/graphics/naming_screen/menu.png` and `app/graphics/easy_chat/window.png` open as
loose tiles, and the battle backgrounds as sheets of pieces. What you are given stands in their place. A rule that
names a map (`map.bin`), a tilemap or a script shows it there; you need not open those.

Answer:

- The first line: `ACCEPT` or `SEND BACK`.
- Then one line a fault: the rule (`People 3`, `Pokémon 4`, `Tiles 7`, `Animation 5`, `Screens 6`), where it is, what is
  wrong, what would put it right, and which picture or file of the game shows it done. Where: on a person, head, near
  hand, hem; on a Pokémon, the picture (front frame 1 or 2, back, icon, shiny) and the part; on tiles and maps, the
  square's number or the place on the map; in an animation, the frame's number on the sheet; on a screen, the window,
  panel, text or icon.
- At most ten lines, the worst first.
- A miss of the kit that you overrule is named, with the reason.

**The standard for all art is the base game's look and theme; a change to the overall theme comes later and only on
the owner's word (the owner, Jan 2, 2027).**

## The rules, first set: people (battle pictures and map figures)

Each can be seen in the game's pictures of the eight Leaders, the Elite Four and Wallace, in
`app/graphics/trainers/front_pics/` (map figures: `app/graphics/object_events/pics/people/`).

1. **Outline in two kinds:** a dark shade of the material on the lit side (top and left), black on the shadow side,
   underneath and where two parts overlap. Never a black ring all round.
2. **Light comes from the upper left.** Two to four steps of one colour in clear blocks that follow the form, not a
   soft fade from the edge inwards. Checked dots only as a cloth's pattern (Juan's coat,
   `app/graphics/trainers/front_pics/leader_juan.png`).
3. **The figure stands free:** arms and legs leave gaps of background. In a battle picture the figure fills 20 to 47 in
   100 of the frame, the lowest and highest of the game's 13 pictures
   ([`art-measures.csv`](art-measures.csv); 20 is `app/graphics/trainers/front_pics/leader_roxanne.png`, 47 is
   `app/graphics/trainers/front_pics/champion_wallace.png`). The other twelve are 36 or less. A wide cape or long hair
   is the exception to the gaps, not to the 20 to 47: it may be one solid shape with no gaps in it, drawn along the
   gesture's own line (`app/graphics/trainers/front_pics/champion_wallace.png`,
   `app/graphics/trainers/front_pics/leader_winona.png`). The kit prints a narrower "usual range", 21 to 36, which
   leaves out the lowest and the highest picture: its miss alone, between 20 and 47, is no fault.
4. **The person is the picture.** None of the 13 pictures has ground, furniture or scenery, and the only thing any of
   them holds is a Ball (`app/graphics/trainers/front_pics/elite_four_sidney.png`,
   `app/graphics/trainers/front_pics/elite_four_glacia.png`). A prop the story needs is smaller than the upper body and
   does not cover the face or both hands.
5. **The pose says one thing about the person at 1x:** a fist, a pointing arm, a step, a planted belly. Weight is on a
   leg, and a hand does something. An even silhouette is no fault in itself
   (`app/graphics/trainers/front_pics/leader_brawly.png`,
   `app/graphics/trainers/front_pics/leader_wattson.png`).
6. **The face is small and plain:** eyes, a brow, a mouth of a few pixels, turned a little or tilted. Closed eyes are
   allowed where they are the character (`app/graphics/trainers/front_pics/leader_winona.png`,
   `app/graphics/trainers/front_pics/leader_wattson.png`).
7. **Few materials:** two or three main colours that belong to the person, each with its own steps; no speckles or
   one-pixel details that vanish at 1x.
8. **The proportions are those of the game's people:** head and body within the kit's range, a child's as Tate and
   Liza's (`app/graphics/trainers/front_pics/leader_tate_and_liza.png`). Feet on row 62 or 63.
9. **On the map:** a big head, two eyes, a body of two or three colours on one shared palette; the one thing that tells
   who it is can be seen at 1x. The standing frame ends on row 30.
10. **Nothing looks traced:** a player must not recognise another class's picture under it.

## The rules, second set: Pokémon pictures

Front, back, icon, shiny, forms and the footprint. The standard is what the game shows: `anim_front.png` (or
`front.png`), `back.png`, `icon.png`, `normal.pal` and `shiny.pal`. The `_gba` files of the Game Boy Advance originals
are not on screen (the settings that would show them are off, `app/include/config/pokemon.h`), so new art is not judged
by them. A number is the median, with the 5th to 95th percentile in brackets. Method and what was not measured:
[pokemon.md](../work/ideas-1/style-rules/pokemon.md).

### What you are given

- The candidate at 1x and 4x, both frames, beside three base fronts of the same size class and a like body plan.
- The back beside its own front, and beside two base backs, at 4x.
- Front and back at 1x on a battle background, opposite a base species, with its y offsets applied.
- The icon, both frames at 4x, beside three base icons on the same icon palette. Normal and shiny side by side.
- For a new species: its `footprint.png` and two base footprints, at 8x (Pokémon 1).
- For Pokémon 7's timing: the species' `.frontAnimFrames` lines from `app/src/data/pokemon/species_info/`, as text
  (each `ANIMCMD_FRAME` is a frame and its ticks). No picture shows it.
- Numbers: colours used; width, height, frame filled; lowest row and the y offset; near-black share of each side of the
  outline; pixels that differ between the two frames; the width of the back's bottom row; the icon's palette.
- All of it through the same palette transform as the build (`app/dev_scripts/monotype_rich_palettes.py`). The kit takes
  people only and no script makes these sheets or counts these numbers yet: the orchestrator does it for the round
  with Pillow.
- No picture beside the candidate is one the hack redrew: leave out the species in `IN_GAME`
  (`app/dev_scripts/monotype_sprite_looks.py`).

### Rules

- **Pokémon 1. Format and palette.** Front: 64x128, two 64x64 frames, one above the other. Back: 64x64. Icon: 32x64, two
  frames. Footprint: 16x16, two colours (36 pixels of ink, 0 to 112). Indexed PNG, at most 16 colours, slot 0
  transparent. The two front frames and the back share one `normal.pal`. A front uses 13 colours (9 to 15), a back 11 (6
  to 14). `app/graphics/pokemon/treecko/anim_front.png`, `app/graphics/pokemon/treecko/back.png`,
  `app/graphics/pokemon/treecko/footprint.png`.
- **Pokémon 2. Size fits the species, and the art is centred** in the frame (off by 0 pixels, -2 to 2.5, both ways). The
  empty rows under the art are written as `frontPicYOffset`, so that a standing Pokémon's lowest pixel lands on row 63;
  floaters get `enemyMonElevation` (7; 3 to 15). By Pokédex height: up to 0.6 m about 38x39 pixels, frame filled 0.20
  (0.13 to 0.33), lowest row 51; 0.7 to 1.4 m about 51x51, 0.32 (0.19 to 0.48), row 57; 1.5 m and up about 62x61, 0.46
  (0.29 to 0.62), row 62; the extremes of filled are 0.09 and 0.69. `app/graphics/pokemon/ralts/anim_front.png`,
  `app/graphics/pokemon/lucario/anim_front.png`, `app/graphics/pokemon/aggron/anim_front.png`.
- **Pokémon 3. The creature alone, turned to its opponent.** No ground, shadow, scenery, frame or text. Anything extra
  is part of the body or its power (flame, slime, water), drawn solid with an outline. The front looks to the viewer's
  left, three-quarter or straight out, rarely side-flat (by eye). Gaps of background between limbs, tail and body where
  the species has them (by eye). `app/graphics/pokemon/poochyena/anim_front.png`,
  `app/graphics/pokemon/chandelure/anim_front.png`.
- **Pokémon 4. A selective outline, dark and heavy below and right.** The darkest colour is near black (16,16,16 in 72
  in 100 fronts, pure black in 19). Near black on the edge: top 0.20, left 0.36, right 0.65, bottom 0.80 of its pixels;
  dim at all (brightness under 80): 0.69, 0.76, 0.91, 0.96. So the lit side takes a dark shade of the material and the
  shadow side near black. A pale edge is rare (over 18 in 100 of the top edge only in 1 picture of 20). Never a black
  ring of one weight all round, never an unlined pale shape on a pale body. Gas or energy may have no dark line.
  `app/graphics/pokemon/snorlax/anim_front.png`, `app/graphics/pokemon/gardevoir/anim_front.png`,
  `app/graphics/pokemon/gastly/anim_front.png` (the exception).
- **Pokémon 5. Light from the upper left, in flat blocks.** The upper left third is brighter than the lower right (by 13
  of 255; 73 in 100 fronts, the rest carry dark markings or pale bellies). Hard-edged blocks that follow the form; no
  smooth fade, no shading that only rings the edge. A front has 3 hue families (2 to 5), the largest of 6 colours (4 to
  10); a material is a light, a middle, a shade and its line (by eye). Glints are a few pixels on the upper left (the
  lightest colour covers 2 in 100) and one or two white ones in the eye. `app/graphics/pokemon/gyarados/anim_front.png`,
  `app/graphics/pokemon/machamp/anim_front.png`, `app/graphics/pokemon/snivy/anim_front.png`.
- **Pokémon 6. Almost no dithering, no soft edges, no noise.** No checked 3x3 patch in the median front; 1 in 20 has
  more than 3 in 100 of its pixels in them. The edge against the background is hard, with no half-tones. Single pixels
  unlike all eight neighbours: 3 in 100 (1 to 6), and they are glints, teeth and claw tips. Dithering only as a texture
  or a soft patch on a large area. `app/graphics/pokemon/absol/anim_front.png`,
  `app/graphics/pokemon/froakie/anim_front.png`, `app/graphics/pokemon/treecko/anim_front.png` (the tail).
- **Pokémon 7. The second frame is a new moment of the same pose:** redrawn in parts, not the whole picture slid and not
  a copy. 1000 pixels differ (350 to 2150); about 70 in 100 of frame two is found again in frame one, moved up to 4
  pixels (32 to 91). One thing is readable: arms lift, mouth opens, eyes shut, tail swings, flame changes. In 95 of 100
  the second frame has at most one new colour. The lowest row stays put (63 in 100) or moves by -3 to +2. Timing: 4
  steps (2 to 10) of 10 ticks (1 to 40), 61 ticks in all (31 to 120), shows frame two and ends on frame one. A new
  picture has two frames, though most of Generations 8 and 9 have one. `app/graphics/pokemon/treecko/anim_front.png`,
  `app/graphics/pokemon/wooper/anim_front.png`, `app/graphics/pokemon/vulpix/alola/anim_front.png`.
- **Pokémon 8. The back is a close-up from behind, cut flat at the bottom.** From behind and a little to the left,
  looking up to the right; not a mirrored front. It fills 0.41 of the frame (0.23 to 0.61), 1.26 times the front's, and
  is about 59 of 64 wide. The lowest row spans 76 in 100 of the art's width (a front's: 8), with no outline on the cut;
  legs are usually out of sight. `backPicYOffset` equals the empty rows under the cut. It may run off the left or right
  edge (about 30 in 100 do each). Same palette, materials, light and line as the front (78 in 100 use no colour the
  front does not), with bigger flat areas. Not a base rule, but the hack's: one palette slot stays unused by the back
  for the team's rim (`app/src/monotype/rim.c`). `app/graphics/pokemon/snorlax/back.png`,
  `app/graphics/pokemon/machamp/back.png`, `app/graphics/pokemon/lucario/back.png`.
- **Pokémon 9. An icon has a shared palette and a full dark ring.** One of the six palettes in
  `app/graphics/pokemon/icon_palettes/`, named by `iconPalIndex` (the first three carry 97 in 100). 9 colours (6 to 11),
  flat, two or three steps, no dithering. The outline is one colour, 65,65,65 (slot 15), all the way round (every edge
  pixel in the median, at least 88 in 100 of them in 95 icons of 100 of Generations 1 to 3): the opposite of Pokémon 4,
  on purpose. `app/graphics/pokemon/treecko/icon.png`, `app/graphics/pokemon/wailord/icon.png`,
  `app/graphics/pokemon/zigzagoon/icon.png`.
- **Pokémon 10. An icon is drawn small on its own and bobs one pixel.** Not a shrunk front: a big head or one telling
  shape, eyes of 2 pixels at most, few parts (by eye). About 23x22 (width 15 to 32, height 16 to 30) in a 32x32 frame,
  centred, bottom on row 27 to 31. Frame two is mostly frame one sunk or raised one pixel (1 down fits best in half of
  1017), with a few parts redrawn (184 pixels differ, 92 to 321); never two identical frames. A big species gets a
  bigger icon, much less so than in battle (by eye). `app/graphics/pokemon/joltik/icon.png`,
  `app/graphics/pokemon/steelix/icon.png`, `app/graphics/pokemon/pikachu/icon.png`.
- **Pokémon 11. A shiny is a recolour by material.** Same pixels; `shiny.pal` changes 9 of the slots used (3 to 13), two
  thirds of them. The order of light and dark stays (99 in 100 colour pairs), so the shading still reads; the outline
  colour stays in 89 in 100 and is dim in 99; whites, eyes and teeth usually stay (by eye). One or two materials get a
  clearly new hue, some species only a little. `app/graphics/pokemon/gyarados/shiny.pal`,
  `app/graphics/pokemon/poochyena/shiny.pal`, `app/graphics/pokemon/treecko/shiny.pal`.
- **Pokémon 12. Forms and variants.** A regional form is a new drawing with a new palette (15 slots changed) in the same
  size class (filled differs by 0.01, -0.07 to 0.11), the species still known by its body plan (by eye). A Mega is a new
  drawing, bigger (+0.09 filled, -0.01 to 0.28), with its own palette. A female difference is a touch (47 pixels, 7 to
  387, in 90 files; `pyroar` and `jellicent` redraw it). Each form keeps Pokémon 1 to 11, with its own icon and shiny
  where it looks different. `app/graphics/pokemon/vulpix/alola/anim_front.png`,
  `app/graphics/pokemon/aggron/mega/front.png`, `app/graphics/pokemon/pikachu/anim_frontf.png`.

### Theme (by eye)

- A living creature, alone, alert or in a small action: a stance, a roar, a wave, a curl.
- Lively and readable for all ages. Fierce ones bare teeth and claws; no blood, wound or gore.
- Cartoon forms with clear big shapes. Fur, scales and plates are suggested by a few jagged edges or lines.
- Objects appear only when they are the creature (`app/graphics/pokemon/chandelure/anim_front.png`).
- Eyes carry the character and read at 1x.
- No modern logos, lettering, firearms or human clothing that the species does not already have.

## The rules, third set: tiles and maps

A tile is 8x8 pixels, a square is a 16x16 metatile. The standard is the base game's Emerald tilesets and layouts, not
the `_frlg` ones. Method and what was not measured: [tiles-and-maps.md](../work/ideas-1/style-rules/tiles-and-maps.md).

### What you are given

- For a tile or tileset change: the new squares with their numbers
  (`python3 agents/orchestrator/map_sketch.py --tiles PRIMARY SECONDARY --out FILE.png`) beside the same sheet of the
  base tileset they sit in, at 2x; and one screen of a map that uses them, at 1x and 3x. This coloured sheet stands in
  for a tileset's `tiles.png`, which opens in greyscale.
- For a map: the whole map drawn (`python3 agents/orchestrator/map_table.py --draw NAME --out FILE.png`, or
  `map_sketch.py --plan` for one not built) beside two base maps of the same kind and tilesets at the same scale, once
  with events marked (`--with-events`).
- A 15x10 screen crop at 3x of the new place beside one of a base map.
- The base maps that a rule names, drawn the same way where the rule is to be seen: Tiles 3, 4 and 8 to 10 name only
  maps, layouts and events, which open as no picture.
- Numbers: size; colours per new tile; palettes added; pure black outdoors (yes or no); tall grass share; path widths;
  trainers, items, signs; for a Gym where the door, statues and Leader are.
- For a moving tile (Tiles 7): its frames (the PNG files in the tileset's `anim/` folder) and the lines of
  `app/src/tileset_anims.c` that give their order and speed. No drawing shows them move.
- Tiles 1's two layers show on no drawing (both map tools paint them as one). For a square a person can walk behind,
  a screenshot of the running game with a person behind it (the emulator tools, [`agents/mcp/`](../mcp/README.md)). A
  screenshot of a candidate needs a build that contains it; the orchestrator makes it.
  The reviewer does not judge the rule's counts of tiles, squares and layers.
- No picture beside the candidate is the hack's: not `TotemDen`, `Route118` or `MirageTower_2F`, and on `Route110` not
  the Trial's guardian (the one object the hack added there).

### Rules

- **Tiles 1. Squares of two layers, built to be reused.** Art is cut on the 16x16 grid. What a person walks behind (a
  tree top, a roof edge) is in the upper layer, the ground in the lower. A tileset holds at most 512 tiles and 512
  squares. The median secondary tileset draws on both layers in about 6 of 10 squares (0.08 to 0.89); tiles are mirrored
  where the shape allows (about 1 use in 10 left to right, 0.41 at most).
  `app/data/tilesets/primary/general/metatiles.bin`, `app/data/tilesets/primary/general/tiles.png`.
- **Tiles 2. Few colours, in shared palettes.** Colour 0 is clear, and a tile uses one palette of 16. The primary
  tileset owns slots 0 to 5; a secondary owns 1 to 6 palettes from slot 6 up (median 4) and mostly borrows the primary's
  too (56 of 64). One tile has 4 colours (median), 92 in 100 have 6 or fewer, almost none more than 9. A material has 3
  to 5 steps from light to dark (by eye). `app/data/tilesets/primary/general/palettes/02.pal`,
  `app/data/tilesets/secondary/rustboro/tiles.png`.
- **Tiles 3. No pure black lines: an outline is a dark colour with a hue.** Navy (41,49,90) or slate (66,74,107) on
  buildings and stone, dark brown (66,57,49) on wood, dark green (57,82,0) on leaves. Pure black is under 0.02 in 100
  pixels on each of the 56 town, city and route maps; indoors, black is the empty space outside the room. Objects have a
  1 pixel dark edge, flat ground none (by eye). `app/data/layouts/PetalburgCity/map.bin`,
  `app/data/layouts/RustboroCity/map.bin`.
- **Tiles 4. Light from above and the upper left, in flat bands.** Buildings, counters, walls and furniture throw a flat
  darker shadow to the right and down, often with a slanted corner (by eye). Tops are lighter than feet: the General
  tree's top half has brightness 140, its bottom 109, left and right equal, so round things are lit from above. Clear
  steps that follow the form, no soft fade, no checked dithering (4x4 checker patches under 1 in 100 in all 74
  tilesets). `app/data/layouts/RustboroCity/map.bin`, `app/data/layouts/Mart/map.bin`,
  `app/data/layouts/RustboroCity_Gym/map.bin`.
- **Tiles 5. The ground is quiet and tiles with no seam.** The most used walkable square of a map has 4 colours or fewer
  (141 of 156), its darkest to lightest 56 of 255 (a tree: about 150). One base colour fills most of it (General grass
  86 in 100, dirt path 93, water 92); the rest is a few flecks set so that the repeat does not read as a grid.
  `app/data/tilesets/primary/general/tiles.png`, `app/data/layouts/OldaleTown/map.bin`.
- **Tiles 6. Two grounds meet through drawn edge squares,** with no straight hard cut and no blend. Paths, sand and soil
  have edges and outer and inner corners with a ragged fringe of 1 or 2 pixels; ponds a rim of stones or bank, shallow
  shores a moving foam line, water beside land a darker band; heights are rock faces 1 square deep or more, with stairs
  where one can go up. `app/data/layouts/PetalburgCity/map.bin`, `app/data/layouts/Route114/map.bin`,
  `app/data/tilesets/primary/general/anim/land_water_edge/`.
- **Tiles 7. Only small living things move, slowly and in short loops:** water, flowers, flags, steam, lava, torches,
  lamps; ground, trees and walls stand still. General: water 8 frames, sand and water edge 7 drawings in 8 steps, land
  and water edge 4, waterfall 4, flower 3 drawings in 4 steps, one step each 16 game frames. Other tilesets: 2 to 16
  drawings (median 4), one step each 8 or 16 frames. `app/data/tilesets/primary/general/anim/water/`,
  `app/data/tilesets/primary/general/anim/flower/`, `app/src/tileset_anims.c`.
- **Tiles 8. The sizes are the game's.** A screen is 15x10 squares. Town 20x20 (6 of 7; the water town 20x40); city
  30x20 to 80x80; route short side 20 or 40 (29 of 33 named ones), long side 20 to 140, median 60; cave floor 9 to 139
  wide and 7 to 86 high, median 22x22; indoor room median 14x10; Pokémon Center 14x9, Mart 11x8, house mostly 10x9 or
  8x7; Gym 10 to 26 wide, 19 to 36 high. `app/data/layouts/layouts.json`, `app/data/layouts/Route102/map.bin`,
  `app/data/layouts/PokemonCenter_1F/map.bin`.
- **Tiles 9. Ways are drawn straight, and doors face the player.** A dirt path is 2 squares wide in 42 of 100 path
  squares, 3 in 27, 1 in 7, wider in the rest; it runs across or down and turns at right angles, slants are stepped. All
  193 house and building doors on town, city and route maps are entered from below. A town's sign stands near its door
  (median 2 squares; 89 of 112 within 4). `app/data/layouts/PetalburgCity/map.bin`,
  `app/data/layouts/LittlerootTown/map.bin`, `app/data/maps/OldaleTown/map.json`.
- **Tiles 10. The edge of the world is closed by something one can see:** trees, rock or water (median 98 in 100 edge
  squares blocked on routes, 97 in cities; towns down to 33, with the tree wall just outside the map). The border beyond
  a route repeats trees, water or rock and sand; beyond a cave, one solid square of rock. Forest edges are whole trees
  in ranks, at least one tree deep, mostly two (by eye): no half trees, no lone fence of single squares.
  `app/data/layouts/Route102/border.bin`, `app/data/layouts/Route102/map.bin`,
  `app/data/layouts/GraniteCave_B1F/border.bin`.
- **Tiles 11. A route gives its things room and a rhythm** (the 17 mostly-land named routes). Tall grass is 13 in 100 of
  the walkable squares (most routes 0 to 38, never above 41), in solid blocks with stepped edges, beside a clear way or
  across it, not as salt and pepper. Trainers 0 to 17 (median 10), item balls 0 to 9 (3), hidden items 0 to 5, signs 0
  to 7. 13 of 17 use ledges, which drop south (403 squares), west (131) or east (91), never north; a south ledge runs 4
  squares (1 to 14). Every route joins 2 or more maps. Items sit off the straight way (by eye); water routes are broken
  by small islands and rocks (by eye). `app/data/layouts/Route102/map.bin`, `app/data/layouts/Route114/map.bin`,
  `app/data/maps/Route110/map.json`.
- **Tiles 12. A Gym is one idea, entered from below, with the Leader at the far end** (all 8). A 2 square door and mat
  at the bottom edge; two statues, one each side of it, 1 to 4 rows up; the guide near the door, within 3 squares up and
  3 across; the Leader far from the door (in six Gyms in row 2 or 3, in six in the door's column), on a raised platform
  with an emblem on the wall behind (by eye). One floor, one wall family, one puzzle and one colour mood; the room need
  not be mirrored (65 to 100 in 100 squares match their mirror). `app/data/layouts/RustboroCity_Gym/map.bin`,
  `app/data/layouts/MauvilleCity_Gym/map.bin`, `app/data/layouts/SootopolisCity_Gym_1F/map.bin`.

### Theme

- A bright, friendly, daytime land of nature and small towns: sea, forest, mountain, ash, desert, volcano, and places
  built to fit them (tree houses, floating logs, a crater city).
- Colours are clear and warm: grass mint green, water bright blue, roofs red, tan or blue. Even caves and hideouts stay
  readable.
- Buildings are small and tidy (a house is about 4 to 6 squares wide); each town has one thing that names it.
- Interiors are clean and sparse: a few large pieces along the walls, a clear floor, a mat at the way out.
- Old or sacred places are plain stone with a few marks; machine places (hideouts, ships) are flat panels and pipes.
- Detail is what reads at 1x: a window is a frame and two tones, a flower bed a few dots of colour.
- No gloom or gore, no ruin or filth as a mood, no photographic or painted texture, no real brands or lettering, no
  heavy decoration, no style of another game generation.

## The rules, fourth set: a move's animation

A frame is a screen frame, about 1/60 second. By power a move is weak (1 to 50), middle (51 to 99) or strong (100 and
up). "Emerald moves" are Emerald's own, Pound to Psycho Boost. Moves are named by their script in
`app/data/battle_anim_scripts.s`. Method and what was not measured:
[animations.md](../work/ideas-1/style-rules/animations.md).

### What you are given

- The candidate's sheets (`uv run tests/play/anim_sheet.py MOVE`, and again with `--side foe`), and one with `--step 1`
  or `--step 2` where a hit, a flash or a shake is judged. Timing is read from them: each picture has its frame number,
  and the title and the printed line give the frames, the seconds and the frame the script starts. The GIF the tool also
  writes is for a person to watch.
- The same sheets of two or three base moves of the same type and kind that the hack did not change (weak: Pound;
  strong: Fire Blast, Hydro Pump or Hyper Beam; bite: Crunch; status: Swords Dance; field: Rain Dance).
- For a new sprite sheet: the sheet at 1x and 4x on a mid-green or grey ground beside two stock sheets of the same sort
  (energy beside energy, solid beside solid), with the colour count and the share of black on the edge.
- For a new background: the candidate's sheets show it in use; beside them the sheet of a base move with one
  (Sheer Cold for ice, Psycho Boost for psychic, Searing Shot for fire).
- The move's type, power and category, the side, and its script's lines (the sheets have no sound).

### Rules

- **Animation 1. Built from a few small parts.** Sprites of 8 to 64 pixels a side (mostly 32, then 16, then 64), not one
  large painting. A move uses 1 to 3 sprite sheets (747 of 813), no Emerald move more than four (median two for a
  damaging move, one for a status move); size is made by repeating a small sprite (between two waits a median of 6
  start, 90th percentile 26). `gBattleAnimMove_Pound`, `gBattleAnimMove_FireBlast`, `gBattleAnimMove_HydroPump`.
- **Animation 2. Few colours in flat steps.** One 16 colour palette, slot 0 transparent; a sheet uses 6 colours (10th to
  90th percentile 2 to 11, at most 15; a Pokémon picture 14). 2 to 4 hard-edged steps of one hue (by eye), little or no
  dithering (193 of 248 sheets have under 2 in 100 checker blocks), no soft gradient. See-through is the hardware's
  (`setalpha 12, 8` is usual), not drawn. `app/graphics/battle_anims/sprites/embers.png`,
  `app/graphics/battle_anims/sprites/water_impact.png`, `app/graphics/battle_anims/sprites/impact.png`.
- **Animation 3. Light and energy have no black outline.** Fire, water, electricity, light, rings, stars and splashes
  are edged with a deeper shade of their own colour round a pale or white core (195 of 248 sheets have under 5 in 100
  black on their edge, Emerald's 143 of 160; a Pokémon picture's edge is 58 in 100 black). A black ring round a flame is
  a fault. `app/graphics/battle_anims/sprites/explosion.png`, `app/graphics/battle_anims/sprites/embers.png`,
  `app/graphics/battle_anims/sprites/thin_ring.png`.
- **Animation 4. Solid things have one even dark ring.** A fist, paw, tooth, rock, leaf, blade, hammer or shell has a
  black or near black outline all round and flat shades inside (unlike the people's pictures). Only 31 of 248 sheets are
  mostly black-edged (Emerald: 8 of 160). Where there is a light side, it is the top (89 sheets against 18); a round
  thing often has one white dot high up. `app/graphics/battle_anims/sprites/hands_and_feet_new.png`,
  `app/graphics/battle_anims/sprites/teeth_new.png`, `app/graphics/battle_anims/sprites/leaves.png`.
- **Animation 5. The hit is the event: splash, target shake and sound start on one frame.** A damaging move shakes the
  target (weak 77, middle 76, strong 81 in 100 moves; status moves 10) by 2 to 5 pixels (median 3), mostly sideways, for
  10 to 74 frames (median 16; strong longer, 40 against 12 for weak); the most common call is
  `AnimTask_ShakeMon, ANIM_TARGET, 3, 0, 6, 1` (80 uses, 12 frames). Physical moves mostly add the hit splash (64 in 100
  of Emerald's; 240 moves in all), which lives 8 frames. `gBattleAnimMove_Pound`, `gBattleAnimMove_Crunch`,
  `app/graphics/battle_anims/sprites/impact.png`.
- **Animation 6. The bodies move a little, and come back.** The attacker of a contact move lunges or slides (107 of 330
  physical moves, 13 of 214 special, 8 of 269 status): a lunge is about 20 pixels, 4 frames out and 4 back, a slide
  about 24 pixels in 3 to 6 frames. A special move may shake or scale the attacker instead. Both bodies end where they
  began. `gBattleAnimMove_Tackle` (a lunge), `gBattleAnimMove_Slam` (a slide).
- **Animation 7. Length: one to four seconds of the move itself,** near 2.5 in the middle (from the announcement to the
  end of the HP bar, 33 base damaging moves ran 169 to 499 frames, median 313, of which about 160 are the name and the
  bar; those moves were picked as weak or slow, so by eye the figures lean long). The script's own `delay` frames, a
  lower bound, median (90th percentile): weak 24 (70), middle 32 (95), strong 49 (116), status 35 (116), weather and
  field 71 (140), signature 81 (142); its waits, median: 2, 2, 3, 1, 1 and 3 in that order. Weak is shorter and simpler
  than strong. `gBattleAnimMove_Pound`, `gBattleAnimMove_HyperBeam`.
- **Animation 8. The screen answers in step with strength.** Damaging Emerald moves that touch the background at all:
  weak 12 of 65, middle 24 of 71, strong 27 of 39. A screen shake is rare even when strong (25 of 813 moves, 11 of 336
  Emerald; up to 13 pixels, for about 5 to 50 counts of the shake task): on a weak move it is a fault unless the ground
  is its subject. `gBattleAnimMove_Eruption`, `gBattleAnimMove_Fissure`.
- **Animation 9. Dim and tint; do not blank the screen.** Blends act on the background or one battler, the Pokémon stay
  visible, and every blend is undone. Dim to black is the usual stage (99 moves; level 12 of 16, ramps of 26 frames); a
  white flash is rare (20 moves, 9 Emerald; level 10, ramps of 14), and only Morning Sun whitens background and Pokémon
  at level 12 or more in one blend (Flash does its own in C); a tint on a Pokémon is level 11 (8 to 16) for about 30
  frames; inverted colours are in 12 moves (6 Emerald), for 1 to 54 frames, each call with its partner.
  `gBattleAnimMove_FireBlast`, `gBattleAnimMove_Thunder`.
- **Animation 10. A swapped background is an element, not a place** (44 of 336 Emerald moves, 152 of all 813, strong
  ones most): a repeating pattern that scrolls (flames, ice, clouds, water streaks, speed lines, stars, waves, rays),
  with no people, buildings, furniture or horizon. One 16 colour palette (4 to 15 used); dithering and soft bands are
  allowed here. The screen fades to black and into it, and back the same way (`fadetobg`, `restorebg`).
  `app/graphics/battle_anims/backgrounds/fire1.png`, `app/graphics/battle_anims/backgrounds/ice.png`,
  `app/graphics/battle_anims/backgrounds/psychic.png`.
- **Animation 11. The type reads from colour and from stock parts:** a stock sheet of the type is used before a new one
  is drawn (the scripts in `app/data/battle_anim_scripts.s`).

  | Type | Stock parts | Colour and background |
  |---|---|---|
  | Normal | impact, thin ring, cut | black dim, white flash |
  | Fire | small ember, fire plume, impact | red tint; flame background |
  | Water | water impact, small bubbles, water orb | blue |
  | Grass | leaf, orbs, flower, impact | green tint |
  | Electric | spark, circle of light, lightning | pale yellow tint, black dim |
  | Ice | ice crystals, icicle | cyan blue; ice or aurora background |
  | Fighting | impact, fists and feet | white flash |
  | Poison | poison bubble | magenta to purple |
  | Ground | mud and sand, bone, dirt | brown; crack background |
  | Flying | gust, white feather, shadow | white; sky background |
  | Psychic | thin ring, circle of light, stars | psychic background (27 of 71 moves) |
  | Bug | needle, web, impact | black dim; speed line background |
  | Rock | rocks, impact | black dim |
  | Ghost | ghost spirit, purple flame | dark purple; ghost background (13 of 26) |
  | Dragon | ember, explosion, orbs | mixed; no one stock look |
  | Dark | impact, teeth | dark background (21 of 44) |
  | Steel | impact, gear, metal pieces | few blends; white to grey |
  | Fairy | hearts, flowers, petals, sparkles | pink tint |
- **Animation 12. Sound goes with the picture, from the side it happens on.** One to four sounds (783 of 813 scripts
  name one); a damaging move pans to the target or sweeps across (468 of 544), a status move sounds at its user (201 of
  269; `SOUND_PAN_ATTACKER`, `SOUND_PAN_TARGET`); repeated hits repeat the sound (`loopsewithpan`).
  `gBattleAnimMove_Pound`, `gBattleAnimMove_HydroPump`.

### Theme

- It shows the elements (fire, water, ice, lightning, wind, earth, plants, stars), the body that strikes (fist, foot,
  paw, claw, teeth, horn, tail), comic signs (anger mark, sweat bead, note, heart, question mark, Z, star of impact) and
  simple props as a joke or a symbol (bell, coin, egg, cards, bottle, hammer, pencil, duck).
- Bright, quick, readable, playful. Even dark and ghost moves use shapes and colour, not horror.
- No blood, wounds or damage left on a Pokémon; no realistic weapons or war gear as the point of a move; no people as
  actors, written words or scenery that says where the fight is (by eye).
- A child can name each shape in the half second it is on screen.

## The rules, fifth set: screens

The rules below describe the base game's screens (windows, menus, cards, badges, icons, battle panels). Which look a
screen follows (the owner, Jan 2, 2027; [`docs/DESIGN.md`](../../docs/DESIGN.md), "Look"): a new screen is judged by
these rules beside the base's screens; an addition to a screen the hack has redrawn matches that screen and is judged
beside it. No redrawn screen is redone for this, and no screen mixes the two looks. An addition keeps a redrawn screen's
own layout (a row, panel, icon, window or further page of it); a screen with a layout of its own is a new screen,
whatever menu leads to it. Method and what was not measured: [screens.md](../work/ideas-1/style-rules/screens.md).

### What you are given

- Which the candidate is: a new screen, or an addition to a redrawn screen.
- The candidate as the game would show it: 240x160 at 1x and at 3x, with the longest text that can appear. A screenshot
  of a candidate needs a build that contains it; the orchestrator makes it.
- For a new screen: beside it one or two base screens of a like kind at the same zoom, taken in the running game from
  those still in Emerald's style (`docs/DESIGN.md`, "Look"): the naming screen (the emulator tools,
  [`agents/mcp/`](../mcp/README.md)), the PC box (`uv run tests/play/screens.py OUT box`), a PokéNav sub-screen or the
  Frontier Pass (the emulator tools, where a saved game reaches it). The text frame and lower case letters in them, and
  the PC's background colours, are the hack's and no standard. No redrawn screen goes beside a new one (the Mart is
  redrawn), nor any file that [screens.md](../work/ideas-1/style-rules/screens.md) lists under "Left out as a standard".
- For an addition: the redrawn screen it joins, as it is today and with the addition (`screens.py` or the emulator
  tools). Where a rule and that screen differ (Screens 6 to 8 most), the screen holds.
- `shop/menu.png`, `naming_screen/menu.png` and `easy_chat/window.png` open as loose tiles: the pictures from the game
  stand in their place. No script draws a base screen from its tiles. Where the game has no screen of a like kind in
  Emerald's style (a shop, a list), the nearest one is given and the reviewer says so.
- A window: the candidate beside base frames, `2.png` to `20.png` or `std.png` of `app/graphics/text_window/` (its
  `1.png`, `message_box.png` and `signpost.png` are the hack's), each drawn as one 12x6 tile box, at 3x.
- An icon: at 1x and 6x on the panel colour it will sit on, between three base icons of its kind.
- A battle panel: at 4x beside a base health box or pop-up. Sheets that no script makes are made for the round with
  Pillow.
- Numbers: size and whether it is a multiple of 8; colours per bank, slot 0 and how many banks the screen uses; for an
  icon its drawn box, centre, colour count and outline colour; for a screen the windows' places and sizes in tiles, the
  lines of text and the brightness step of the background pattern; the text colours and fonts.

### Rules

- **Screens 1. On the grid.** 240x160 is 30 by 20 tiles of 8x8. Windows, panel edges and background art start and end on
  tiles. Text rows are 16 pixels apart, so a text window is mostly an even number of tiles high (of 520 window
  templates, 204 are 2 high and 129 are 4). `app/graphics/bag/menu.bin`, `app/graphics/shop/menu.bin`,
  `app/graphics/naming_screen/background.bin`.
- **Screens 2. Sixteen colours a bank, slot 0 clear.** A tile uses one bank; one background layer uses 1 to 3 banks and
  3 to 32 colours in all (17 layers); an icon or a badge has a bank of its own. There is no half-clear or blended edge.
  `app/graphics/frontier_pass/bg.png`, `app/graphics/pokemon_storage/scrolling_bg.png`.
- **Screens 3. A window frame is nine tiles:** 24x24 pixels, four corners, four edges that repeat every 8 pixels and one
  fill. The border is 3 to 8 pixels deep, mostly 7 or 8; the fill white or near white; in 16 of 20 frames a pale grey
  line lies between. Ornament sits in the corners, the edges stay plain or a small repeat; 2 to 15 colours, mostly 7 to
  10. `app/graphics/text_window/4.png`, `app/graphics/text_window/9.png`, `app/graphics/text_window/std.png`.
- **Screens 4. Two text colour pairs.** On a light ground dark grey (98,98,98) with a pale grey shadow (213,213,205); on
  a dark ground or a header bar white with a dark grey shadow. The shadow is 1 pixel right of, below and diagonal to the
  letter. Red, green and blue text keeps the shape with a light tint of its own as shadow. No outline.
  `app/graphics/text_window/text_pal1.pal`, `app/graphics/fonts/latin_normal.png` (its capitals are the base's; its
  lower case letters and wide M and W are the hack's).
- **Screens 5. The game's fonts at the game's places.** Normal: capitals 9 rows, 16 pixels a line. Narrow and narrower:
  the same height, for long names. Small: capitals 7 rows, 12 pixels, for numbers, levels and corners. A message is 2
  lines in a 27x4 tile window at tile (2,15); a menu has the cursor at x 0, the words at x 8, 16 pixels a row; a
  description box is 3 lines at most in 48 pixels. Nothing is lettered by hand where a font does the job.
  `app/src/menu.c`, `app/src/item_menu.c`, `app/graphics/fonts/latin_narrow.png` (capitals, as in Screens 4).
- **Screens 6. A panel is a flat card with a built edge** (by eye): a flat fill (white, cream or one pale tint), a 1 or
  2 pixel darker edge, often a 1 pixel lighter or middle line inside, corners cut in a pixel staircase of 2 to 5 pixels.
  Depth comes from these two to four steps, never from a smooth gradient. `app/graphics/frontier_pass/bg.png`; the
  naming screen in the game (`app/graphics/naming_screen/menu.png` opens as loose tiles).
- **Screens 7. The ground is quiet pattern, not a picture:** thin stripes, a fine grid or a faint repeating Ball in two
  tones of one family, 10 to 66 apart in brightness (of 255), mostly under 35 (the PC's page 10, Easy Chat's grid 14,
  the Pokédex's stripes 60). Text sits on a panel, not on the pattern; a few pages are flat.
  `app/graphics/pokemon_storage/scrolling_bg.png`; the naming screen in the game
  (`app/graphics/naming_screen/background.bin`). `app/graphics/easy_chat/window.png` opens as loose tiles.
- **Screens 8. One ground colour per screen, picked for the screen** (Bag blue with purple for the boy, red for the
  girl, green in the Pyramid; shop purple; Pokédex green, greyer for the National; Frontier Pass blue; naming and Easy
  Chat pale cream), with panels white or cream; a header may add one or two colours. Cursors, scroll arrows and
  selection boxes are red-orange (255,82,0) with a dark red-brown shade (131,32,0).
  `app/graphics/interface/arrow_cursor.png`, `app/graphics/interface/outline_cursor.png`,
  `app/graphics/bag/menu_female.pal`.
- **Screens 9. An item icon is 24x24 with one dark outline all round,** 1 pixel, mostly (49,49,49). 598 of 619 icons
  have a dark neutral (that one or another) as their main edge colour; this is unlike the people's rules. Light from the
  upper left, 2 to 3 steps a colour and a few white glints (upper left lighter in 67 in 100, darker in 10); 2 to 15
  colours, median 10; centred at (12,12), about 20x19, often tilted. No ground, cast shadow or words.
  `app/graphics/items/icons/potion.png`, `app/graphics/items/icons/rare_candy.png`,
  `app/graphics/items/icons/fire_stone.png`.
- **Screens 10. A Pokémon icon on a screen** is 32x32 in two frames (a 32x64 file) with the same kind of outline, in
  (65,65,65) (1021 of 1027); 3 to 13 colours (median 9), about 22x22, the largest fill the frame. Drawing one: Pokémon 9
  and 10. `app/graphics/pokemon/treecko/icon.png`, `app/graphics/pokemon/wailord/icon.png`.
- **Screens 11. Labels are badges, not plain words.** A type is 32x16, drawn 32x14: one flat colour, a lighter top line,
  a darker bottom line, clipped corners, white capitals 8 rows high with a grey shadow, six letters at most ("ELECTR");
  all 26 type files agree. A status is a smaller pill of three or four letters in its own colour. A header's key hint is
  a small button picture before the word. `app/graphics/types/fire.png`, `app/graphics/interface/status_icons.png`,
  `app/graphics/fonts/keypad_icons.png`.
- **Screens 12. States and counts have fixed signs.** A count is "×" before the number, as "×12"; where there is nothing
  to show it is "-", "--", "---" or "NONE" (`app/src/strings.c`: `gText_xVar1`, `gText_OneDash`, `gText_TwoDashes`,
  `gText_ThreeDashes`, `gText_None`). An empty place still shows the shape of what goes there, hollow or flat
  (`app/graphics/battle_interface/ball_display.png`). A chosen thing changes its frame or colour and does not grow, by
  eye (`app/graphics/frontier_pass/bg.png`: squares of one size with different frames, CANCEL in grey and in blue).
- **Screens 13. Battle panels.** A health box is cream (255,255,222) with a dark olive edge (32,57,0), a tan inner band,
  clipped corners and a flat dark teal shape (82,106,90) on one side below: it and the triggers beside it are the one
  place with a cast shadow. Pop-ups and tabs are two flat bands or one pale grey key with dark letters.
  `app/graphics/battle_interface/healthbox_singles_opponent.png`, `app/graphics/battle_interface/ability_pop_up.png`,
  `app/graphics/battle_interface/move_info_window_l.png`.

### Theme (by eye)

- A screen is a thing a young Trainer holds or visits: a bag, a card, a letter, a diploma, a pocket device, a shop
  counter, a PC box.
- Bright and friendly, pale grounds and clear colours; dark screens are rare and belong to machines.
- Decoration comes from the world: the Poké Ball, waves, leaves, brick, wood, marble, a Pokémon drawn cute. PC
  wallpapers are places (forest, city, beach, cave, snow) made into a simple repeat.
- One picture has one subject; the rest is room for words. Words are short, labels are capitals.
- No realism or photographs, no heavy ornament behind text, no grim or violent pictures, no real brands, no people in
  menus beyond small heads on a map or a card.

## Not covered yet

No rules here for: map objects that are not people (a Pokémon standing on the map or walking behind the player,
`overworld.png`; item balls; boulders), a trainer's back picture, the ground a battle stands on, the title and credits
screens, minigames and contests, PC wallpapers, and the effects of a status condition, a stat arrow or a thrown Ball.
For these too the reviewer is given pictures of the new work beside the game's own of the same kind (none that the hack
drew or redrew). It judges only on "does it look like the game beside it" and says that it had no rules. The kit
measures people only.
