# Sprite team (tickets `SPR`)

**Goal.** Every sprite and icon sits right and has the right colours, in battle, in menus and on the map.

**Read, cheapest first**
1. `agents/results/album/`: everything the players saw, each thing once (`uv run agents/players/album.py`). Name the sheets and what to look for: the orchestrator starts an `inspector` and hands you its list.
2. The players' reports that name a sprite.

**What agents are good for here.** Finding faults (misplaced, clipped, wrong palette, a wrong form's sprite) and fixes
a script can make (a recolour, a moved anchor, a rebuilt sheet). Drawing new pixel art is not something they do well:
propose it as a wish with a reference and leave the drawing to the owner or an artist.

**A fault's fix needs no yes. New or changed art does.**
