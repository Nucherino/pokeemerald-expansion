# app/: the game

Everything that is compiled into the ROM, and so into the patch. It is
[pokeemerald-expansion](https://github.com/rh-hideout/pokeemerald-expansion) 1.18.1 with the hack built into it; the
base is frozen at that version.

| Folder | What |
|---|---|
| `src/`, `include/` | C code. The hack's own files start with `monotype` (list below); the rest is the expansion's, changed where the hack needs it |
| `data/` | maps, their scripts and events (`data/maps/NAME/`), battle and field scripts |
| `graphics/`, `sound/` | art and music. Redrawn screens are written by scripts in `dev_scripts/` |
| `dev_scripts/` | scripts that write parts of the game: dialogue, redrawn screens, the exchange lists, the Gym TMs, the patch |
| `tools/` | the build's own programs (image and map converters, the test runner) |
| `asm/`, `constants/`, `libagbsyscall/`, `*.mk`, `ld_script*.ld` | the rest of the build |
| `test` | a link to [`../tests/unit`](../tests/unit): the build names its tests `test/...` |
| `build/`, `pokeemerald.gba`, `.elf`, `.map` | build output, not in git |

Build from the repository's root: `make -j4` (the ROM), `make check -j4` (the tests), `make release -j4`.

## The hack's own code

| File | What it holds |
|---|---|
| `src/monotype.c` | the chosen type: starters, the wild lists, which Pokémon may stay in the party, the bosses' swap pairs and level shifts |
| `src/monotype_teams.c` | the teams a player of a type could have by each Badge: the simulator's player side, and the rival's and Wally's teams |
| `src/monotype_trials.c` | the three trials, their guardians and the legendary |
| `src/monotype_mentor.c` | the mentor's visits and phone calls, and the quest log's next step |
| `src/monotype_lines.c` | what a boss says about the player's type before the battle |
| `src/monotype_quest_log.c` | the quest log's page: what to collect, what is open, what is done |
| `src/monotype_sim.c` | the battle simulator inside the ROM, driven by `agents/sim/sim.py` |
| `src/shop_criteria.c`, `data/scripts/tm_shop.inc` | what the shops sell by Badge |
| `src/data/monotype_*.h` | generated dialogue and lists: change the script in `dev_scripts/`, not these |
| `data/scripts/monotype*.inc`, `data/maps/*/scripts.inc` | scenes. The rival's, Wally's and field-move lines are rewritten by `dev_scripts/monotype_boss_text.py` |

What the game does and why: [`docs/DESIGN.md`](../docs/DESIGN.md). How a change travels through the tools:
[`docs/ARCHITECTURE.md`](../docs/ARCHITECTURE.md).
