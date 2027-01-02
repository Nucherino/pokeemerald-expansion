# Maps team (tickets `MAP`)

**Goal.** Every place has a look of its own, is easy to find one's way in and is worth walking through: routes,
towns, caves, Gyms, interiors, and the places of the villains, the trials and the legendaries.

**Read, cheapest first**
1. The game's own files, read as data: `app/data/maps/map_groups.json` (every map, by group: 519 maps on Dec 31,
   2026), each map's `map.json` beside it (its connections, warps, people, trainers and signs, its weather and
   music), `app/data/layouts/layouts.json` (its size and tilesets) and `app/src/data/wild_encounters.json` (what
   lives where). One script puts them side by side and draws any of them, at no cost in tokens:
   - `python3 agents/orchestrator/map_table.py --round r4 --out FILE.csv`: one row a map (size, tilesets, music,
     weather, connections, warps, people, things, trainers, items, signs, wild lists and levels) and in how many games
     of the round a tool call of the player ended there. That number is a floor: a map only walked through is not
     recorded, so a low one, or 0, does not say that nobody went there. Without `--round` the column is empty,
     without `--out` the table is printed;
   - `python3 agents/orchestrator/map_table.py --draw MossdeepCity --out FILE.png --with-events`: the map as a
     picture, its warps, signs, people and item balls marked; `--scale 4` makes it a quarter as wide;
   - `python3 agents/orchestrator/map_sketch.py --plan PLAN --out FILE.png`: a map that does not exist yet, drawn
     with the game's own tiles from a plan written as text; `--tiles General Petalburg --out FILE.png` shows two
     tilesets with their numbers, and `--help` holds the plan's form and an example. A sketch for the owner is made
     with it, so that what they see can be built;
   - `python3 agents/orchestrator/map_check.py MAP`: a map's doors, edges, people, things, items and paths, checked from the
     files. Its 64 known oddities of the base game (`--known`) are no tickets.
2. [`docs/STORY.md`](../../docs/STORY.md): what the story uses each place for, in play order.
3. Places as players saw them: `uv run agents/players/album.py --new` puts what the runs saw on sheets. It reads
   the pictures of the runs in `agents/runs/`, which only the machine that played them holds (`agents/saved_runs/`
   keeps only the pictures of reports). Name the sheets and what to look for: the orchestrator starts an `inspector`
   and hands you its list.
4. Where players lost their way: each run's `hints.md`, and the stuck and loop notes in
   `agents/results/agent_reports.md` (the tools team reads the same notes for faults of the tools:
   [tools.md](tools.md)).
5. How other hacks build their routes, towns and dungeons, and what their players say: the team's researcher
   ([research.md](research.md)).

**From a play round** ([the teams' guide](README.md), "The cycle"):
`python3 agents/orchestrator/team_digest.py ROUND --team maps`. It names the maps no game entered and the places
entered; then the answers on the places and on what a player saw, the reports that name the maps team or, naming
no team, hold a maps word, the lines of `hints.md`, and the stops of `stops.log` counted by place. Play can only name a map no game entered, and how a
place looks is for an inspector (item 3 above).

**Propose a ticket for** a place that looks like its neighbour, a route with nothing to find, a dead end without a
reason, a walk back that adds nothing, a place the story needs and the world lacks. A proposal for a new or
changed map says: what it is for, in the story and in play; where it joins the world (which maps, on which sides,
through which warps); what the player needs to get in; its events and trainers; what in it is optional; its look
and the tiles it needs; and what it means for each of the 18 types (what can be caught there).

**A new picture** goes to the owner only after the style kit and a style reviewer: [art-style.md](art-style.md), which has no rules for tiles and maps yet.

**Every new or changed map needs the owner's yes, and so does a changed wild list.** A warp that leads nowhere, a
tile one can walk through, a sign with the wrong name are bugs: hand them to that team; they need no yes.

**Tiles and other art from outside** enter the game only where the rights, read at the source, allow changing them
and passing them on ([research.md](research.md), "Art from outside"), on a ticket with the owner's yes.

**After a change**: the story check, which plays the story's steps for every type, and `docs/STORY.md` where the
story's places changed.
