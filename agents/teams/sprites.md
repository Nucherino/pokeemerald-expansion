# Sprite team (tickets `SPR`)

**Goal.** Every sprite and icon sits right and has the right colours, in battle, in menus and on the map.

**Read, cheapest first**
1. `agents/results/album/`: everything the players saw, each thing once (`uv run agents/players/album.py`). Name the sheets and what to look for: the orchestrator starts an `inspector` and hands you its list.
2. The players' reports that name a sprite.

**From a play round** ([the teams' guide](README.md), "The cycle"):
`python3 agents/orchestrator/team_digest.py ROUND --team sprites`. Its lines: the answers on what a player saw
and the reports that hold a sprite word, each as game, file and line with its first words. Play cannot show a
Pokémon no game met, and the pictures go to an inspector: the album's sheets (item 1 above), made on the machine
that played, while it lives.

**What agents are good for here.** Finding faults (misplaced, clipped, wrong palette, a wrong form's sprite) and fixes
a script can make (a recolour, a moved anchor, a rebuilt sheet). Drawing new pixel art is not something they do well:
propose it as a wish with a reference and leave the drawing to the owner or an artist.

**A fault's fix needs no yes. New or changed art does.**

**A new picture** goes to the owner only after a style reviewer (a person's after the style kit too): [art-style.md](art-style.md), rules "Pokémon pictures" or "people".

## Places to look for Pokémon and character sprites

The owner named these on Jan 1, 2027, as places to look for other sprites of Pokémon and of people (the three new
Gym Leaders of the longer game among them):

- [The Cave of Dragonflies, sprite generator](https://www.dragonflycave.com/resources/sprite-generator/)
- [The Spriters Resource, Pokémon](https://www.spriters-resource.com/browse/?name=Pokémon&sect=1)
- [DeviantArt, the tag pokemonsprites](https://www.deviantart.com/tag/pokemonsprites)

None of the three has been read by the team yet, and no piece's rights are verified. A page that can be seen is not
a permission: before a piece is proposed for the game, its own page is read, its maker and terms go into the round's
rights table (maker by the name they publish under, with the link; may it be changed, may it be passed on, what
credit is asked), and the owner sees the piece as a picture and says yes. A piece whose terms cannot be found is
used as a reference for a drawing of our own, never copied in.

