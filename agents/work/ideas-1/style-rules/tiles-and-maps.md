# Style rules: tiles and maps, from the base game

For the style reviewer. The question is one: does the new tile or map belong beside the game's own?
The standard is the base game's Emerald tilesets and layouts. The `_frlg` tilesets and maps were not measured: do not
use them as examples. A "tile" here is 8x8 pixels, a "square" is a 16x16 metatile.

Measured from: 74 Emerald tilesets (16,112 tiles), about 400 Emerald layouts (56 town, city and route maps, 91 cave
maps, 208 indoor maps, 8 Gyms). Left out: `TotemDen`, `Route118`, `MirageTower_2F` (the hack's) and the people the
hack added. Judgements marked "by eye" are not measurements.

## The tile as a picture

**1. Squares of two layers, built to be reused.** Art is cut on the 16x16 grid. What a person walks behind (a tree
top, a roof edge) sits in the upper layer; the ground is in the lower one.
- A tileset holds at most 512 tiles and 512 squares (primary or secondary).
- The median secondary tileset draws on both layers in about 6 of 10 squares (range 0.08 to 0.89).
- Tiles are mirrored where the shape allows (median about 1 use in 10, left to right; 0.41 at most).
- Shown by: `app/data/tilesets/primary/general/metatiles.bin`, `app/data/tilesets/primary/general/tiles.png`.

**2. Few colours, in shared palettes.** Colour 0 is clear. Each tile uses one palette of 16.
- The primary tileset owns slots 0 to 5. A secondary owns 1 to 6 palettes from slot 6 up (median 4, 64 tilesets) and
  mostly borrows the primary's too (56 of 64).
- One tile: median 4 colours, 92 in 100 tiles use 6 or fewer, almost none more than 9.
- A material has 3 to 5 steps from light to dark, side by side in its palette (by eye).
- Shown by: `app/data/tilesets/primary/general/palettes/02.pal`, `app/data/tilesets/secondary/rustboro/tiles.png`.

**3. No pure black lines. Outlines are a dark colour with a hue.**
- Navy (41,49,90) or slate (66,74,107) on buildings and stone, dark brown (66,57,49) on wood and trunks, dark green
  (57,82,0) on leaves.
- Pure black is under 0.02 in 100 pixels on every one of the 56 town, city and route maps. Indoors, black is the empty
  space outside the room.
- Objects have a 1 pixel dark edge. Flat ground has none (by eye).
- Shown by: `app/data/layouts/PetalburgCity/map.bin`, `app/data/layouts/RustboroCity/map.bin`.

**4. Light from the upper left, in flat bands.**
- Buildings, counters, walls and furniture throw a flat darker shadow to the right and down, often with a slanted
  corner (by eye).
- Tops are lighter than feet. The General tree: top half brightness 140, bottom 109, left and right equal (125, 124);
  its two halves are 90 in 100 mirrored. So round things are lit from above, not from one side.
- Shading is clear steps that follow the form. No soft fade, no checked dithering: 4x4 checker patches are under 1 in
  100 in all 74 tilesets.
- Shown by: `app/data/layouts/RustboroCity/map.bin` (long shadow on the paving), `app/data/layouts/Mart/map.bin`,
  `app/data/layouts/RustboroCity_Gym/map.bin`.

**5. The ground is quiet and tiles with no seam.** Things stand out because the ground does not.
- The most used walkable square of a map has 4 colours or fewer in 141 of 156 cases (mostly 2 or 3).
- Its darkest-to-lightest spread is a median 56 of 255 (a tree: about 150).
- One base colour fills most of it: General grass 86 in 100, dirt path 93, water 92. The rest is a few small flecks
  set so that the repeat does not read as a grid.
- Shown by: `app/data/tilesets/primary/general/tiles.png` (grass, path), `app/data/layouts/OldaleTown/map.bin`.

**6. Two grounds meet through drawn edge squares.** No straight hard cut and no blend.
- Paths, sand and long soil patches have a set of edges and outer and inner corners with a ragged fringe of 1 or 2
  pixels.
- Ponds have a rim of stones or bank, shallow shores a moving foam line, water beside land a darker band.
- Heights are told by rock faces 1 square deep or more, with stairs where one can go up.
- Shown by: `app/data/layouts/PetalburgCity/map.bin`, `app/data/layouts/Route114/map.bin`,
  `app/data/tilesets/primary/general/anim/land_water_edge`.

**7. Only small living things move, slowly and in short loops.**
- General: water 8 frames, sand-water edge 7 drawings in an 8 step loop, land-water edge 4, waterfall 4, flower 3
  drawings in a 4 step loop. One step each 16 game frames (about a quarter of a second).
- Other tilesets: 2 to 16 drawings, median 4 (29 animation folders); one step each 8 or 16 game frames.
- What moves: water, flowers, flags, steam, lava, torches, lamps. Ground, trees and walls stand still.
- Shown by: `app/data/tilesets/primary/general/anim/water`, `app/data/tilesets/primary/general/anim/flower`,
  `app/src/tileset_anims.c`.

## The map as a composition

**8. The sizes are the game's.** A screen is 15 by 10 squares.

| Kind | Size in squares, as measured |
|---|---|
| Town (7) | 20x20 in 6; the water town is 20x40 |
| City (9) | 30x20 to 80x80 |
| Route (33 named routes) | short side 20 or 40 in 29 (also 22, 80); long side 20 to 140, median 60 |
| Cave floor (91) | width 9 to 139, height 7 to 86, median 22x22 |
| Indoor (208) | median 14x10 |
| Pokémon Center / Mart | always 14x9 (16) / always 11x8 (12) |
| House (40) | mostly 10x9 or 8x7 |
| Gym (7 without the room chain) | 10 to 26 wide, 19 to 36 high |

Shown by: `app/data/layouts/layouts.json`, `app/data/layouts/Route102/map.bin`,
`app/data/layouts/PokemonCenter_1F/map.bin`.

**9. Ways are drawn straight, and doors face the player.**
- A drawn dirt path (18 General maps) is 2 squares wide in 42 of 100 path squares, 3 in 27, 1 in 7, wider in the rest.
- Paths run across or down and turn at right angles; slants are stepped.
- All 193 house and building doors on town, city and route maps are entered from below.
- A town's sign stands near its door: median 2 squares, 89 of 112 within 4.
- Shown by: `app/data/layouts/PetalburgCity/map.bin`, `app/data/layouts/LittlerootTown/map.bin`,
  `app/data/maps/OldaleTown/map.json`.

**10. The edge of the world is closed by something one can see.**
- Where no other map joins, the edge is trees, rock or water: median 98 in 100 edge squares blocked on routes, 97 in
  cities. Towns go down to 33, where the tree wall lies just outside the map.
- The border that repeats beyond a route is trees (14), water (13) or rock or sand (6); beyond a cave it is one solid
  square of rock.
- Forest edges are whole trees in ranks, at least one full tree deep, mostly two (by eye). No half trees, no lone
  fence of single squares.
- Shown by: `app/data/layouts/Route102/border.bin`, `app/data/layouts/Route102/map.bin`,
  `app/data/layouts/GraniteCave_B1F/border.bin`.

**11. A route gives its things room and a rhythm.** Measured on the 17 mostly-land named routes:
- Tall grass: median 13 in 100 of the walkable squares, most routes 0 to 38, never above 41. It lies in solid blocks
  with stepped edges, beside a clear way or across it, not as salt and pepper.
- Trainers 0 to 17 (median 10), item balls 0 to 9 (median 3), hidden items 0 to 5, signs 0 to 7.
- 13 of 17 use ledges. Ledges drop south (403 squares), west (131) or east (91), never north; a south ledge runs a
  median 4 squares (1 to 14). A ledge is a short way back or a one-way choice.
- Every named route joins 2 or more maps.
- Items and hidden things sit off the straight way, in nooks and behind grass or water (by eye).
- Water routes (14, at least half water) are broken by small islands and rocks (by eye).
- Shown by: `app/data/layouts/Route102/map.bin`, `app/data/layouts/Route114/map.bin`,
  `app/data/maps/Route110/map.json`.

**12. A Gym is one idea, entered from below, with the Leader at the far end.** All 8 Gyms:
- A 2 square door and mat at the bottom edge.
- Two statues, one each side of the door (centred on it to within half a square), 1 to 4 rows up.
- The guide stands near the door, within 3 squares up and 3 across.
- The Leader stands far from the door, in rows 2 or 3 in six Gyms, and in the door's column (half a square) in six.
- The Leader's place is a raised platform with an emblem on the wall behind it (by eye).
- One floor, one wall family and one puzzle (maze, currents, gates, logs, ice, warps) in one colour mood.
- The room as a whole need not be mirrored (65 to 100 in 100 squares match their mirror).
- Shown by: `app/data/layouts/RustboroCity_Gym/map.bin`, `app/data/layouts/MauvilleCity_Gym/map.bin`,
  `app/data/layouts/SootopolisCity_Gym_1F/map.bin`.

## Common faults in new work

- Black outlines round objects, or no outline at all, beside the game's tinted ones.
- Busy ground: noise, many near colours, gradients, checked dithering (rules 4, 5).
- More than a handful of colours in one tile, or colours that the shared palettes do not hold.
- Light from the right or below; shadows that fall two ways in one picture.
- A texture with a visible repeat, or a seam where two copies meet.
- Hard cuts between grass, sand and water; edges with a missing corner square.
- Half trees, trees cut by a path, roofs whose layers let a person walk over them.
- A map with sizes of its own: a 27x31 town, a 30 wide route, a Pokémon Center of another shape.
- Wide empty fields, or every square filled with props. Both read as unlike the game (by eye).
- Winding one-square paths on a route, or a perfectly straight corridor with nothing to choose.
- A door on a side or back wall; a ledge that drops north.
- Perfect mirror symmetry outdoors, or none at all at a Gym's door.

## Theme

- A bright, friendly, daytime land of nature and small towns: sea, forest, mountain, ash, desert, volcano, and places
  built to fit them (tree houses, floating logs, a crater city).
- Colours are clear and warm; grass is mint green, water bright blue, roofs red, tan or blue. Even caves and hideouts
  stay readable.
- Buildings are small and tidy; one house is about 4 to 6 squares wide. Each town has one thing that names it.
- Interiors are clean and sparse: a few large pieces along the walls, a clear floor, a mat at the way out.
- Old or sacred places are plain stone with a few marks; machine places (hideouts, ships) are flat panels and pipes.
- Detail is what reads at 1x: a window is a frame and two tones, a flower bed a few dots of colour.
- Avoid: gloom and gore, ruin and filth as a mood, photographic or painted texture, real brands or lettering, heavy
  decoration, styles of another game generation.

## What the reviewer should be given

- For a tile or tileset change: the new squares with their numbers (`map_sketch.py --tiles`) beside the same sheet of
  the base tileset they sit in, at 2x; and one screen of a map using them at 1x and 3x.
- For a map: the whole map drawn (`map_table.py --draw`, or `map_sketch.py --plan` for one not built) beside two base
  maps of the same kind and tilesets at the same scale, once with events marked.
- A 15x10 screen crop at 3x of the new place beside one of a base map.
- Numbers: size; colours per new tile; palettes added; pure black outdoors (yes or no); tall grass share; path widths;
  trainers, items, signs; for a Gym the door, statue and Leader places; for an animation the frame count and timing.

## Not measured

- Whether each base file is untouched: the clone is shallow, so `git log` cannot tell the base's files from the
  hack's. Only the three maps named above and the hack's people (by script name) were left out. Three spare squares of
  the Mauville tileset were changed by the hack, so it is not used as an example.
- Outline side by side (lit against shadow), shadow direction and ramp steps: seen in enlarged pictures of a sample,
  not counted.
- Which squares hide a walking person (layer types), and the look while scrolling or animating: no game was run.
- Weather, darkness and time-of-day tints.
- Composition of underwater, secret base and Battle Frontier maps; cave layouts beyond size and border.
- The `_frlg` art.
