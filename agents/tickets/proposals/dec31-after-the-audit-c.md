# The orchestrator, Dec 31, after the audit's end: what the first audits of the idea round showed the next session would lack

The owner asked on Dec 31 (12:12 UTC) for the items that let the next session begin with the game and not with tools. The Tools, Story, Balance
and Documents audits of the round `ideas-1` name these four; each is a script that only reads the game, or a page.

## A map can be sketched from a text plan with the game's own tiles
team: tools
owner_team: engineering
priority: high
size: normal
seen: 1
needs_owner: no
evidence: agents/work/ideas-1/audit/tools-making-a-chapter.md, rank 2 ("No way to write or check a map") and section (b): a layout is binary, no sheet shows a tileset's tiles with their numbers, and Totem Den, the one new map so far, left no script behind; the owner's answer of Dec 31, 12:33 UTC: the three campaign directions are shown with a map sketch each
paths: agents/orchestrator/map_sketch.py, agents/orchestrator/tests/test_map_sketch.py
tests: python3 -m unittest discover -s agents/orchestrator/tests -p test_map_sketch.py

### What
The next session shows the owner three directions for a longer campaign, each with a map sketch, and later builds maps. Today
`map_table.py --draw` draws a map that exists. Nothing draws one that does not exist yet, nothing shows which tiles a tileset has,
and nothing turns a drawing into the game's layout file.

### Expected outcome
An agent or a person writes a plan as plain text (which tilesets, which size, what stands where) and gets a picture made of the
game's own tiles in a second or two, and, when asked, the layout file the game would need, outside the game's folder.

### Proposed change
One new script beside `map_table.py`, which uses its reading and drawing code and changes nothing in the game:
- `--tiles PRIMARY SECONDARY --out FILE.png`: every metatile of the two tilesets with its number, and a mark on those one cannot walk on
  as far as the maps that use them show;
- `--plan PLAN --out FILE.png`: the picture of a plan. A plan is a text file: the two tilesets, the size, a legend that gives a sign to a
  metatile, to a small block of metatiles written out, or to a piece copied from a map that exists (map, corner, size), and the rows of
  signs; walls are taken from the metatile's use or from the copied piece;
- `--layout DIR` with a plan: `map.bin` and `border.bin` as the game reads them, in a folder that is refused under `app/`.

### Accepted when
- A plan that copies the whole of a small real map gives, byte for byte, that map's `map.bin` and `border.bin`, and the same picture as
  `map_table.py --draw` (held by a test on real files that are only read).
- A plan with a house copied from one map, a path and trees draws; a sign the legend lacks, a row of another length, a piece that leaves
  its map, an unknown tileset and a folder under `app/` are each refused in one line.
- `git status --short` shows nothing new after a run.
- The guide of the maps team names the commands (the orchestrator writes it at the merge).

## A map's doors, edges and paths are checked without playing it
team: tools
owner_team: engineering
priority: high
size: normal
seen: 1
needs_owner: no
evidence: agents/work/ideas-1/audit/tools-making-a-chapter.md, section (b): "No check looks for a warp to nowhere, a wall that can be walked through, or a spot that cannot be reached. The story check would find it only on a path it walks"; its own scratch script compared 519 maps in seconds
paths: agents/orchestrator/map_check.py, agents/orchestrator/tests/test_map_check.py
tests: python3 -m unittest discover -s agents/orchestrator/tests -p test_map_check.py

### What
A new or changed map can hold a door to nowhere, a person inside a wall, an item nobody can reach or an edge that does not fit its
neighbour, and the first to notice is a player.

### Expected outcome
One command says so in seconds, for one map or for all, before anything is built or played.

### Proposed change
One new script that only reads: for each named map (or all of them) it says which doors lead to a map or a door that does not exist or
stand on a tile that is no door, which connections are not returned by the neighbour or do not fit its size, which people, items, signs and
triggers stand outside the map or, for people and items, on a wall, and which doors, items and edges cannot be reached on foot from any
other door or edge of the map (ledges, water, Cut trees, rocks and bridges counted as passable once the player has the field move, and
named as such). It knows the base game's own oddities on the day it is written as a list with a reason each, so that only new ones are said.
It is not one of the push gate's checks.

### Accepted when
- Made-up maps for each kind of fault are named, and a clean one is not (tests with made-up files).
- Over the game's 519 maps it ends in under a minute, and each line it says is either on its list with a reason or shown to be a real fault
  in the builder's report.
- `git status --short` shows nothing new after a run.

## The level a party reaches can be worked out from the game's own files
team: tools
owner_team: balance
priority: high
size: normal
seen: 1
needs_owner: no
evidence: agents/work/ideas-1/audit/tools-making-a-chapter.md, rank 5 ("The level curve has no single source and no calculator"); audit/story-2-shape.md and audit/balance-1-rosters-and-growth.md each wrote the same sums as a scratch script that is gone; the owner's first focus is "the way to level 100"
paths: agents/orchestrator/level_curve.py, agents/orchestrator/tests/test_level_curve.py
tests: python3 -m unittest discover -s agents/orchestrator/tests -p test_level_curve.py

### What
Every proposal for a longer campaign must say which level a team of six, and which the whole roster, has when it stands before the
League. Two audits of the round `ideas-1` each worked this out with a script of their own, and both are gone.

### Expected outcome
One command gives the level at each Badge from today's trainers, and says what a chapter with so many trainers of such levels would add.

### Proposed change
One new script that only reads the game's files (the growth tables, the species' experience yields, the trainers' parties, the hack's
rules for experience as the code has them): the experience to go from one level to another for each growth rate; what a named trainer or
a made-up one ("10 trainers, 3 Pokémon each, level 70") gives a member of the party, sent out or not, by the game's own formula with its
scaling by level; and the curve of a whole campaign: the stretches between the Badges with their trainers (required ones, and a share of
the others), the level at each boss, for a team of six or for a roster of N. A plan file adds stretches, so that three directions for a
longer campaign can be compared in one table.

### Accepted when
- The formula is tested against numbers worked out by hand from the code (at least four cases: a foe above, at and below the party's level;
  a member that was not sent out).
- With today's trainers the level at each Gym is within three levels of round 4's medians (14, 19, 26, 32, 35, 42, 51, 58, League 71), or
  the report says where it is not and why.
- A plan that adds one stretch changes only what comes after it.

## One page says where each thing of the game is, how it is changed and what limits it
team: docs
owner_team: documentation
priority: high
size: normal
seen: 1
needs_owner: no
evidence: agents/work/ideas-1/audit/docs-for-the-design-phase.md, "The one page" and findings 2 to 4; audit/bugs-engine-room.md and audit/tools-making-a-chapter.md, the tables of limits
paths: app/README.md, docs/README.md
tests: python3 tests/docs_check.py

### What
Whoever changes the game next must know for each thing which file holds it, whether it is written by hand or by a script, in which order its
rows stand, what its limit is, which check looks at it and whether the owner says yes first. Today the answers are spread over eight places,
and some (how a map is added, that every trainer id is taken) stand nowhere.

### Expected outcome
One page answers it, and `docs/README.md` leads to it.

### Proposed change
A section in `app/README.md` ("Changing the game: where each thing is"): one table by kind of work (a scene with text by type; a scene written
by hand; a boss's team and its order in `trainers.party`; a trainer on a route; a map, its layout, doors, people, wild list; a Next Step row; a
sprite of a Pokémon, a person, a trainer; an animation; a menu; a rule), and one of limits (trainer ids, flags, variables, save blocks, maps in a
group, metatiles, text width, the ROM's size), each number with the file it comes from and the day it was counted. What another document
already says is linked, not repeated.

### Accepted when
- Each file, constant and number in it was looked up in the files by the writer, and a sample of at least fifteen again by the reviewer.
- `python3 tests/docs_check.py`: 0 missing paths, 0 stale commands.
