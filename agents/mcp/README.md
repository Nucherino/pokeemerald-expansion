# agents/mcp: the game as tools

| File | What |
|---|---|
| `mcp_server.py` | an MCP server: starts mGBA with the ROM and offers the basic tools (start, press, screenshot, read memory, save states). Declared in `/.mcp.json` as `gba` |
| `play_tools.py` | registers the tools a player uses for a whole game (state, look, go, battle, catch, buy, heal, bug...) on the server |
| `play/` | those tools and what they stand on, one module by job (below), and each run's books |
| `harness.lua` | the script inside mGBA: takes text commands on a socket, reads memory, presses buttons |
| `setup.sh` | downloads mGBA into `mgba/` (once per machine): the release 0.11.0 from the project's GitHub, pinned by its sha256, both written in the script. `cat agents/mcp/mgba/.build` shows which build is installed: the script's `MGBA_SHA256` line is the pinned one. Without that file, or with another sum, the next run replaces the folder; `cloud_setup.sh` is a copy of the cloud environment's setup script |
| `saves/` | the save every new game starts from (Route 101, before the type is picked), and four more for `check_play.py`: Mt. Chimney's cable car station (`cable-car`), Mauville at 2 Badges with the roads the story shuts (`wally`), Victory Road's boulders (`victory-road`) and the League's door (`league`) |
| `convert_saves.py` | turns a saved game of an older build into the same game for a newer one, after the trainer limit was raised ("Renewing the saved games") |

## Renewing the saved games

Raising the trainer limit (`MAX_TRAINERS_COUNT`) moves every flag after the trainers', the Badges among them, and
everything the game saves after the flags. The new game then misreads the files in `saves/` and says nothing:
`check_play.py` fails, and the simulator would measure a game that is not the game. So:

1. Before the change is built, keep the old build's layout: `python3 agents/mcp/convert_saves.py --layout app/pokeemerald.elf > old.json`.
   The members' places come from the headers in `app/include/`, so they must be the ones that build was made from: no
   change to them, no other branch since. The `.elf` confirms only the blocks' sizes, the Badges' flags and eight places
   (the script's head names them); it would not notice two members of one size swapped.
2. Build, then convert into a folder of its own:
   `python3 agents/mcp/convert_saves.py old.json app/pokeemerald.elf OUT agents/mcp/saves/*.sav`. It writes over nothing, and a
   file is written only when every value in it is where the new game reads it; `--check OLD.sav NEW.sav` in the place
   of `OUT ...` compares two files again.
3. Run `check_play.py` in a copy of the checkout that holds the converted files.
4. The files in `saves/` are guarded (`tests/evidence_check.py`): they are replaced only on the owner's yes. The
   simulator counts `route101-bag.sav` into its `config`, so fights from before and after are never added up.

Any other change of the saved blocks (a member gone, new or longer, a flag or variable with a new number) is refused
by name: the script then needs to be taught what the change means. Its check is `tests/play/check_convert_saves.py`.

## play/: the player tools by job

Each module's header says what it holds and what it needs from the others. `play_tools.py` lists the tools in the
order an agent's tool list shows them; a new tool is a function in one of these modules and a line in that list. A new
module that uses `gba` (the server) also goes into `PARTS` there.

| Module | What |
|---|---|
| `common.py` | names and tables from the game's sources, and the `PLAY_*` settings |
| `maps.py` | each map's tiles, people and doors; the route planner; rides; storms. Needs no emulator |
| `game.py` | `Game`, one emulator's memory: the player, people, bag, flags |
| `pokemon.py` | `Game` on Pokémon: party, PC, the battle as it stands, how hard a move hits |
| `screen.py` | `Game` on the screen: text, menus, and running on to the next decision |
| `books.py` | `Game` on the run's books: album, journal, `battles.csv`, `status.json`, the stuck rule. `poll` runs after every tool; `screen.advance` also books a battle where it begins and ends, so that none is missed or merged |
| `story.py` | the quest log's line, the longer hints, what a Gym Leader's rematch needs, and who stands behind a picture the game chooses at run time |
| `replies.py` | what every tool that acts answers, and the news a reply must carry (a Pokémon joined, an item received or handed over, money, a Mega Evolution, counted where a trip has the same one several times; once a run, what to do with the Mega Stone) |
| `menus.py` | battle boxes, START menu, bag, party screen (`party_cursor`: two columns of three, in a tag battle yours on the left and your partner's on the right), PC boxes |
| `walking.py` | `walk_to`, `steps`; field moves, the Mach Bike up muddy slopes, floor switches, rooms with a puzzle |
| `rooms.py` | the way through Fortree's gates and Mossdeep's statues, switches and pads, worked out from the map and memory before a step is taken |
| `travel.py` | `go`, `sweep` |
| `battles.py` | `battle` (`"fight N mega"` Mega Evolves), the automatic battler (Mega Evolves at the first turn it can), new moves |
| `wild.py` | `train`, `catch` |
| `services.py` | `buy`, `heal`, `save`, `fly` |
| `team.py` | `pc`, `lead`, `use_item` (on a Pokémon, or to hold with `hold=True`; `item="take"` takes back) |
| `talking.py` | `interact`, `advance`, `answer`, `keys` |
| `looking.py` | `state`, `look`, `todo`, `type_chart` |
| `notes.py` | `bug`, `hint`, `note`, `notes` |
| `startup.py` | how a playthrough's run begins or goes on |

A trip, `train` or an automatic battle hands back after about 90 seconds (`CALL_SECONDS`), saying to call again:
Claude Code moves a call that takes 2 minutes to the background, and the next ones would hang behind it. This holds
inside a room's search too (`walking.search`, for a room whose way no file tells): the next `go` carries the search on
where it stopped, in the player's next session as well (`states/search.txt` and the snapshots beside it). Fortree's and
Mossdeep's Gyms are not searched: `rooms.py` works their way out, again after every fight, in a second or two. Where
Fortree's gates stand so that nobody can be reached (down the ledges from Winona), `go` leaves by the door and comes in again.
`go`'s handback names the map and tile; the second handback in a row without a step gives the trip up and says whether
the way took too long to work out or a step doesn't get through.

`catch` weakens a wild Pokémon before it throws. Where the one out can't do it safely, it sends in one of yours that can
(`wild.weakener`: half HP or more, awake, from 5 levels under the wild one to 11 over, not weak to its types, with an
attack that dents it and can't knock it out; one a call). Where none can, it throws no Ball and says why, unless the
wild one is 12 or more levels under yours: then it throws at full HP and says so. `catch(weaken=false)` throws at it as
it is. A move whose strength the fight can double (Payback, Venoshock...) is never the weakening one. Where another
battle begins as soon as the Ball has caught (a trainer, a Trial), the reply says caught and shows that battle, at which
nothing is thrown (`wild.fate`: by whether the party or PC holds the one it was after). With no name and no battle on,
it walks only into a wild one of the run's type in view; where there is none, it says who is in view and does nothing.

`go` says what bars a shut road where the tools know it (`maps.SHUT`, `maps.WALLS`): a story door (New Mauville's, and
who has its key), someone who stands
somewhere the map's file doesn't have them (Maxie at the bottom of the Magma Hideout fills the short way out, so from
beside him `heal` and `go` leave by the way that came in), the sealed ruins and the Sealed Chamber's wall, breakable rocks
and trees to Cut before their Badge. `look` marks the tiles `maps.SHUT` closes now with `X` and says who is there. It lists a
legendary, a trial's guardian or a totem of the map however far off it stands (other people only once the game has
spawned them, near you). `go` tries floor switches indoors only, and not where the Gym asked for can be walked to.

The Magma Hideout's door on Jagged Pass is rock until a player with the Magma Emblem steps near it. Jagged Pass's tiles
are never read live: the door is planned (and drawn by `look`) as the map's file has it, open; without the emblem
`maps.SHUT` closes it and says so; with it, `go` first steps onto one of the map's triggers, which opens it.

`heal` flies to or walks to the nearest Center; where that one is shut, it tries the visited ones, the one with the
shortest way there and back first.

A screen that fades, is being set up or is changing reads no button. `keys` waits for that before each press, and no
menu or screen is reported while it fades (`screen.wait_settled`, `advance`), so a press sent right after a reply is
read.

`state`'s "Next:" line is the quest log's, with where the open trial's guardian stands and who has New Mauville's key.

A braille sign is said in ordinary letters, as "(In braille) ...". On the naming screen the reply says so, and the keys
that leave it with the old name.

The game moves its saved data while it loads a map or starts a battle. A command can end in the middle of that, and
the data then reads wrong. So the tools ask `Game.save1()`, `save2()` or `storage()` where it is, and each first
lets the game run while there is no VBlank callback or the screen is `CB2_InitBattle` (`wait_for_save`; 600 frames
at most, 10 s of game time). So even `state` can run the game a few frames before it answers. Where the wait runs
out, the tool answers with an error that the saved game can't be read now. `read_memory` reads memory as it is,
without the wait.

The checks for these files are in `tests/play` (`check_harness.py`, `check_play.py`, `check_server.py`, `check_convert_saves.py`).
