# app/: the game

Everything that is compiled into the ROM, and so into the patch. It is
[pokeemerald-expansion](https://github.com/rh-hideout/pokeemerald-expansion) 1.18.1 with the hack built into it; the
base is frozen at that version.

| Folder | What |
|---|---|
| `src/`, `include/` | C code. The hack's own files are in `src/monotype/` (list below); the rest is the expansion's, changed where the hack needs it |
| `data/` | maps, their scripts and events (`data/maps/NAME/`), battle and field scripts |
| `graphics/`, `sound/` | art and music. Redrawn screens are written by scripts in `dev_scripts/` |
| `dev_scripts/` | scripts that write parts of the game: dialogue, redrawn screens, the exchange lists, the Gym TMs, the Pokémon's colours, the patch |
| `tools/` | the build's own programs (image and map converters, the test runner) |
| `asm/`, `constants/`, `libagbsyscall/`, `*.mk`, `ld_script*.ld` | the rest of the build |
| `test` | a link to [`../tests/unit`](../tests/unit): the build names its tests `test/...` |
| `build/`, `pokeemerald.gba`, `.elf`, `.map` | build output, not in git |

Build from the repository's root: `make -j4` (the ROM), `make check -j4` (the tests), `make release -j4`.

## The hack's own code

| File | What it holds |
|---|---|
| `src/monotype/monotype.c` | the rules of the chosen type: which Pokémon may stay in the party, wild encounters, the bosses' swaps and level shifts, the exchange |
| `src/monotype/teams.c` | the teams a player of a type could have by each Badge: the simulator's player side, and the rival's and Wally's teams |
| `src/monotype/trials.c` | the three trials and their guardians, the totem den, Hyper Training, the Gym rematches |
| `src/monotype/mentor.c` | the mentor's visits and phone calls, the advice before a Gym, the Gym TMs after a loss, and what the quest log's entries say |
| `src/monotype/practice.c` | the practice fight after the second trial: the guardian is lent its Mega Stone, the party comes back as it was |
| `src/monotype/loss.c` | after a lost fight: which foe felled the most, the mentor's corner in the Center (a Gym or the rival), no money lost to a boss |
| `src/monotype/revenge.c` | "the one that beat you": the remembered Pokémon is named on the next try, its fall is "REVENGE!" and a line |
| `src/monotype/lines.c` | what a boss says about the player's type before the battle and, sliding in, during it; who has the VS screen |
| `src/monotype/party_grid.c` | the party screen's two columns of cards: a card's tiles, item name and EXP bar, and the cursor |
| `src/monotype/quest_log.c` | the quest log's page: what to collect, what is open, what is done |
| `src/monotype/start_menu.c` | the start menu's icons and the palette they are drawn in |
| `src/monotype/trainer_card.c` | the Trainer Card's Badge row: the count, each empty slot's Gym type, and the aura's stage as a title (its picture: `dev_scripts/monotype_card_gfx.py`) |
| `src/monotype/tm_facts.c` | a TM's type box and who in the party can learn it, for the TM shop and the Bag |
| `src/monotype/rim.c` | the rim in the team type's colour round the player's own Pokémon in battle, drawn into the loaded back picture |
| `src/monotype/aura.c` | what the Badges add to the rim: the flash and the glow from Badge 3, the type's effect behind the Pokémon from Badge 6, the stage's name |
| `src/monotype/dex_chip.c` | the chip behind a number of the player's type in the Pokédex list |
| `src/monotype/field_moves.c` | whether a field move works where the player stands: the party menu greys it where it doesn't |
| `src/monotype/mega_tab.c` | the START MEGA tab on the Mega trigger in battle |
| `src/monotype/battle_anim.c` | the hack's own battle animation tasks and sprites (Moonblast, Bug Buzz, Foul Play, Spark, Rock Slide, Rock Tomb, Bite, Take Down, Night Slash, Air Slash, Acrobatics, Psychic, Psybeam, Dragon Pulse, Water Pulse, Power Gem, Zen Headbutt) |
| `src/monotype/mega_anim.c` | Mega Evolution in three acts: the charge, the new form shown large before a burst in its type's colour, the landing; and the lines round it, which stand there at once |
| `src/monotype/feel.c` | the jolt and flash of the player's super effective hit, the music for a boss's last Pokémon, the thud under the player's Mega Evolution, the burst and chime of the player's critical hit |
| `src/monotype/sim.c` | the battle simulator inside the ROM, driven by `agents/sim/sim.py` |
| `src/shop_criteria.c`, `data/scripts/tm_shop.inc` | what the shops sell by Badge |
| `data/scripts/monotype*.inc`, `data/maps/*/scripts.inc` | scenes. The rival's, Wally's and field-move lines are rewritten by `dev_scripts/monotype_boss_text.py` |

The tables those files read are in `src/monotype/data/`, included where they are used:

| File in `src/monotype/data/` | Table | Changed by |
|---|---|---|
| `starters.h` | by type: starters, early wild Pokémon, Mr. Stone's Egg, the legendary | hand |
| `places.h` | each map's Gym stretch and its place in it | hand |
| `wild_lists.h` | by type and stretch: the wild picks and the rares | hand |
| `bosses.h` | each boss's swap pairs and single swaps, the Gym and League level shifts | hand and `agents/sim/` |
| `legendary_spots.h` | by type: the six legendaries before the League | hand |
| `rivals.h` | the rival's type, the rival's and Wally's fights and level shifts | hand and `agents/sim/` |
| `rim_colors.h` | by type: the colour of the rim round the player's Pokémon | hand |
| `aura_gfx.h` | the aura's colours by type and its small pictures (leaves, drops, stones...) | `dev_scripts/monotype_aura_gfx.py` |
| `quests.h` | the story's steps (Next Step), the field moves' HMs and the side quests of the quest log | hand |
| `boss_text.h`, `mentor_text.h` | generated dialogue | `dev_scripts/monotype_boss_text.py`, `monotype_mentor_text.py` only |
| `exchange.h`, `gym_tms.h`, `gym_advice.h` | generated lists: the exchange aides', the mentor's TMs after a lost Gym fight, the Pokémon and TMs he advises before a Gym | `dev_scripts/monotype_exchange.py`, `monotype_gym_tms.py`, `monotype_gym_advice.py` only |

## The Pokémon's colours

The `.pal` files in `graphics/pokemon/` are the base project's. The game's copy of each battle palette is made by
`dev_scripts/monotype_rich_palettes.py`, which the build runs instead of `gbagfx` (the lines at the top of
`graphics_file_rules.mk`), so the richer colours are only in `build/assets/` and nothing is committed. All palettes are
made in one run, a few seconds; `make` does it again when the script, a `.pal` or a picture has changed (the rule reads
the pictures too: what is drawn decides the line's tone). The `*_gba.pal` files (for a setting the hack has off), the
icons and the followers' palettes stay as they are.

What the game does and why: [`docs/DESIGN.md`](../docs/DESIGN.md). How a change travels through the tools:
[`docs/ARCHITECTURE.md`](../docs/ARCHITECTURE.md).

## Changing the game: where each thing is

"Yes" means the owner agrees first ([`CLAUDE.md`](../CLAUDE.md), "Who decides"); a fault put right needs none. Every
change also runs the checks in [`WORKFLOWS.md`](../docs/WORKFLOWS.md), "Which checks for which change". Paths are
under `app/` unless they start with `tests/`, `agents/` or `docs/`.

| What | Where, by hand or script | Order of rows | Looked at by | Yes |
|---|---|---|---|---|
| Scene, text by type | `dev_scripts/monotype_mentor_text.py`, `monotype_boss_text.py` write it ([`WORKFLOWS.md`](../docs/WORKFLOWS.md), "Dialogue and scenes"). A person's line by type: add it to `monotype_boss_text.py`, run that, and call it with `typeline LINE_X` in the map's `scripts.inc` | as the script lists it | width tests in `tests/unit/monotype/`; `tests/play/story_check.py` | story: yes |
| Scene written by hand | `data/maps/NAME/scripts.inc`, `data/scripts/monotype*.inc`; then [`STORY.md`](../docs/STORY.md) and `agents/mcp/play/story.py` | by label | a new step in the story check; no test measures text in a map's script | yes |
| Boss's team | `src/data/trainers.party`; swaps and level shifts `src/monotype/data/bosses.h`, by hand and `agents/sim/`; the rival's and Wally's fights: `src/monotype/data/rivals.h` (`src/monotype/teams.c` builds the teams) | own team (`Party Size`; its first two are the ones a pair replaces), then swap pairs, then spares (head of `bosses.h`) | `agents/sim/check_sets.py`, `boss_teams.py`; the simulator; `agents/orchestrator/level_curve.py` (the level a party reaches there); for a Leader, rerun `dev_scripts/monotype_gym_advice.py` | yes |
| Trainer on a route | id in `include/constants/opponents.h` (none free: "Limits" below), team in `src/data/trainers.party`, person in `map.json`, battle in `scripts.inc`; by hand | ids are numbered; a team leads with its first | the build; a played game | yes |
| Map | `data/maps/NAME/map.json` (doors, people) and `scripts.inc`, which `data/event_scripts.s` must include by a line of its own; `data/maps/map_groups.json`; layout in `data/layouts/` (`layouts.json`, binary `map.bin`, `border.bin`); by hand (the usual editor, Porymap, is not part of the repository) | a new map goes last in its group, or saves misread | `agents/orchestrator/map_table.py --draw` draws it; `map_sketch.py` beside it draws one from a text plan and writes its `map.bin`; `map_check.py MAP` finds doors to nowhere, edges that do not fit and places nobody can reach | new map: yes |
| Wild list | the game's tables `src/data/wild_encounters.json`; the type's picks `src/monotype/data/wild_lists.h`; a map's stretch `places.h` beside it; by hand. Then `dev_scripts/monotype_exchange.py`, `monotype_gym_tms.py` and `monotype_gym_advice.py` | picks by type and stretch; one `places.h` row per map | `tests/unit/monotype/`: `rules.c`, `wild.c`, `exchange.c` | yes |
| Next Step row | `src/monotype/data/quests.h` (`sStorySteps`), by hand | grouped by Badges, play order within a group; a new row goes before its group's last one, which always holds | the Next Step test in `tests/unit/monotype/story.c`: add its stage | with its story |
| Pokémon's picture | `graphics/pokemon/`; colours and looks: above and [`WORKFLOWS.md`](../docs/WORKFLOWS.md), "The look" | - | a picture that was looked at | new art: yes |
| Person or trainer picture | `graphics/object_events/pics/people/` with `src/data/object_events/`, `include/constants/event_objects.h`, `spritesheet_rules.mk`; `graphics/trainers/` with `src/data/graphics/trainers.h`; by hand | by constant | a picture that was looked at | new art: yes |
| Animation | `data/battle_anim_scripts.s`, `src/monotype/battle_anim.c`, by hand | by move | `tests/play/anim_sheet.py`: before and after | yes ([`animation.md`](../agents/teams/animation.md)) |
| Menu or screen | its file in `src/monotype/` (above); redrawn art by `dev_scripts/` | - | `tests/play/screens.py` | redesign: yes |
| Rule | `src/monotype/` and its tables (above) | as each table says | a test in the area's file in `tests/unit/monotype/` (a new area gets a new file; [`tests/README.md`](../tests/README.md) says which holds what) or a story check step | balance or story: yes |

### Limits

Counted on Dec 31, 2026 (trainer ids and save block 1 on Jan 2, 2027); the ROM in the build of Dec 30.

| Limit | Now | From |
|---|---|---|
| Trainer ids | 884 of 1,000 (raised once from 864 for the whole new campaign, BAL-055); 6 of the first 864 are named only there and in the team file (2 of them placeholders). Raising it again moves later flags, the Badges among them, and breaks saves; `agents/mcp/convert_saves.py` carries the tools' saved games over | `include/constants/opponents.h`, `flags.h` |
| Lasting flags named UNUSED and nowhere else | 278 (daily ones not counted) | `include/constants/flags.h` |
| Lasting variables with a name and no use | 35, of them 33 town and route states (a use by number would not show) | `include/constants/vars.h` |
| Save block 1 | 15,764 of 15,872 bytes | `tests/unit/save.c`, `include/save.h` |
| Save blocks 2 and 3 | 3,884 of 3,968; 4 of 1,624 bytes | the same |
| Maps in a group | the largest, dungeons, has 109; a map's number is a signed byte (at most 128) | `data/maps/map_groups.json`, `include/global.h` |
| Map size | (width + 15) × (height + 14) at most 10,240 squares | `include/fieldmap.h`, `src/fieldmap.c` |
| Metatiles (a map's building squares) | 512 in each of its two tilesets; General holds 512, Facility 511, Mauville 510, Petalburg 144 | `include/fieldmap.h`, `data/tilesets/*/*/metatiles.bin` |
| Text line | the scripts wrap at 34 characters; the tests allow 208 pixels | `dev_scripts/monotype_mentor_text.py`, `tests/unit/monotype/monotype_test.h` (`TextFits`) |
| ROM | 27,415,956 of 33,554,432 bytes | `ld_script_modern.ld`; `pokeemerald.map` |

The save test compares only the blocks' sizes: a renumbered flag, variable, trainer, quest or map passes it.
