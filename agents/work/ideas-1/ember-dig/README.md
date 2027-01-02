# The Ember Dig: three plans (CAMP-15)

Pictures only. Nothing in the game changed. Every tile and person is already in this repository.

**You picked B, with the grunts unavoidable.** Below: B drawn again, then five looks for the way down (pick one).
The first three plans are kept underneath.

## B again: every grunt must be fought

![Plan B, second drawing](plan-b-v2.png)

- Same two rooms and sizes. **The fallen cross walls are gone:** the grunts' own eyes close the way (purple
  squares). Each of rooms 1 and 2 keeps its one dividing wall.
- Free floor, room 1 / room 2: first drawing 94 / 64; with cross walls 86 / 58; now 94 / 64 again.
- Facing is fixed. Sight, in the game's `map.json` (`trainer_sight_or_berry_tree_id`): grunt 1 "4", grunts 2 and 4
  "1", grunt 3 "6", grunt 5 "7" (all used by the base game). A grunt who sees you from afar walks up and stays
  there until you leave the room.
- **The check** (`build.py`): for every set of beaten grunts, the others' squares count as walls, and the goal is out
  of reach until all are beaten. It also plays every walk with the grunts walking up (2609 and 483 states): no two
  see you at once, and the goal and the way out can always still be reached.
- **A walk in the game must still confirm** that each grunt spots you, also when you run, and never turns.

## The way down (pick one)

[The bare squares, large](pit-tiles.png). The game stores each square in 8 x 8 tiles; those are counted too.

| | Look | New art? | Squares | 8 x 8 tiles | What looks rough |
|-|-|-|-|-|-|
| [A](pit-a.png) | a round hole, sand rim, steps going down (my pick) | yes | 6 | 24 | the steps are small at real size |
| [B](pit-b.png) | Magma's timbered shaft, ladder, red pennant | yes | 6 | 35 | still boxy from afar; the pennant is tiny |
| [C](pit-c.png) | the sunk tower's stone stair | yes | 4 | 17 | looks like a framed panel more than a stair |
| [D](pit-d.png) | the Mirage Tower's own ladder hole (the usual practice) | no | 1 | 4 | small, and its darker sand shows as a square |
| [D2](pit-d2.png) | a cave mouth in a small rock | no | 6 | 0 | a way **in**, not down |

![Pit A](pit-a.png)
![Pit B](pit-b.png)
![Pit C](pit-c.png)
![Pit D](pit-d.png)
![Pit D2](pit-d2.png)

**What each needs in the Mauville tileset** (Route 111's): it has 2 of 512 square places free, 17 empty tile
places and 40 tiles that no square points to.

- **A, B, C:** drawn with General palettes 05 (sand) and 03 (cliffs), B also 02. More squares than are free, so
  unused ones must be reclaimed; engineering has to confirm which are safe. Drawn for the rippled sand there.
- **D:** not usable as it is: it lives in the `mirage_tower` tileset. Copy 1 square and 4 tiles into Mauville,
  with that tileset's palette 6 in Mauville's palette 12 (no Mauville square uses it; engineering to confirm).
  There is room.
- **D2:** usable as it is, all six squares are in the General tileset. No map of the game puts them together this
  way; it stands on the plain sand, two rows lower than the others.
- **Also looked at:** the cracked floor hole (`mirage_tower`, reads as a crack, not a way down), the Desert Ruins'
  mound (already on Route 111, so it would look like a second ruin), and Route 113's tileset (ash hollows and cave
  openings, no sand pit).

Not seen on a real screen. The larger looks are as wide as the tower, so they are hidden until it has fallen.

# The three first plans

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

The desert is the game's own after the fall; the dashed outline marked where the pit would go (looks above).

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
- The grunts in play: facing, sight and walking up are checked on the plan only.
- The braille wall would need a line of text when read.
- The ticket's `check_config.py` and `docs_check.py` were not run.

To draw them again: `uv run --with pillow agents/work/ideas-1/ember-dig/build.py`, then `.../pit_art.py` the same
way (the `.txt` files are `map_sketch.py` plans).
