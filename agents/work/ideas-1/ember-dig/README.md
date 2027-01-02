# The Ember Dig: three plans (CAMP-15)

Pictures only. Nothing in the game changed. Every tile and person is already in this repository.
Pick **A, B, C or none**. My pick is **B**.

In all three you go in through a pit where the Mirage Tower stood ([picture](route-111-entrance.png)). Five Magma
grunts and Tabitha are inside; each picture has its key. The mentor waits outside, by the pit (the figure depends
on your type; the picture shows one).

## A. One room (the usual practice)

![Plan A](plan-a.png)

- One Magma digging room, 22 x 17 squares. Measured on the base game's drill room in the Magma Hideout
  (`MagmaHideout_3F_2R`, 24 x 17), with its wall pieces and machines in a room with straight walls.
- **For:** reads as Team Magma at a glance. **Against:** red volcano rock under a yellow desert, and nothing shows
  the lock.
- **To build:** 1 map, 2 doors, 6 people, the scripts for 5 fights and Tabitha's scene, the pit on Route 111.

## B. Two rooms (best fit)

![Plan B](plan-b.png)

- Room 1, 16 x 11: the buried floor of the tower, a fallen wall to walk round, grunts 1 to 3, a ladder down.
- Room 2, 15 x 9: grunts 4 and 5, Tabitha, and a wall of braille stone that did not open.
- Tiles: the Mirage Tower's own sandstone; the braille stone is the kind the Desert Ruins use.
- **For:** it is plainly under the tower, and you see the seal that held. **Against:** no Magma machines: the
  drills exist only in the red tiles.
- **To build:** 2 maps, 4 doors, 6 people, the same scripts, the pit.

## C. A trench under the sky (the other idea)

![Plan C](plan-c.png)

- 15 x 24 squares, open to the desert: three levels of a dig joined by two stone stairs, and at the top an old
  mound with a shut stone door (the Desert Ruins' mound with a closed door tile).
- Tiles: Route 111's own.
- **For:** looks unlike any cave in the game. **Against:** there are no machines, and the door is small to see.
- **To build:** 1 map, 2 doors, 6 people, the same scripts, the pit, and the outdoor settings (weather, Fly, bike).

## The entrance

![Route 111](route-111-entrance.png)

The desert is the game's own after the fall; the dashed outline marks where the pit goes, and its tile (new art) is
drawn only after you pick.

## What was checked

- **By the map check's own code**, run on each sketch (`map_check.py` takes only maps of the game, so `build.py`
  hands it the sketches): doors that lead somewhere, nobody outside the map or in a wall, doors joined on foot.
  0 faults.
- **By `build.py`**, with people standing in the way: every door and every person can be reached, no open square is
  cut off, no one-way ledge.
- **By eye:** the pictures, for walls that join and ladders that stand right.

## Not checked

- Nothing was built or walked in the game: the screen's edges, the ladders and doors in play, the pit during the
  falling scene.
- Where each grunt looks, and which fights can be walked past. That is set when the map is built.
- The braille wall would need a line of text when read.
- The ticket's `check_config.py` and `docs_check.py` were not run.

To draw them again: `uv run --with pillow agents/work/ideas-1/ember-dig/build.py` (the `.txt` files are
`map_sketch.py` plans it writes).
