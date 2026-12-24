# Pokémon Emerald Monotype

A ROM hack of Pokémon Emerald where you pick **one of the 18 types** at the start, and Hoenn reshapes itself around
that choice: your starters, the wild Pokémon, the bosses, your rival, a mentor and your legendary.

![Six screens in the new look on a Water run: the battle menu, the TM shop, the party, the summary screen, the Pokédex and the quest log](showcase/look.png)

Built on [RHH's pokeemerald-expansion](https://github.com/rh-hideout/pokeemerald-expansion) 1.18.1, which is built
on [pret's pokeemerald](https://github.com/pret/pokeemerald).

## What is different

- **One type, the whole way.** Only Pokémon of your type stay in the party. Every type gets three starters, its own
  wild Pokémon on every stretch of the road, a gift Egg and a legendary.
- **Every type can win.** Gym Leaders and the League keep their types, but their teams and levels answer yours. A
  simulator has fought more than 200,000 boss battles to tune them.
- **A story that notices.** A mentor who is a specialist of your type, three trials with guardians, people in every
  town with something to say about your choice, and loose ends of Emerald's plot tied up.
- **No chores.** Field moves need only their Badge, so no Pokémon has to learn an HM. About 100 reusable TMs. Scaled
  experience instead of level caps.
- **Things to do.** A quest log, a Totem Den, Pokédex rewards, exchange aides in every Pokémon Center, daily Gym
  rematches and New Game+ with another type.
- **A new look.** Menus, battles, the Pokédex and the shop redrawn as flat cards in your type's colour.
- **Modern battles** from the expansion: Pokémon and moves up to Generation 9, the Fairy type, the physical/special
  split, Mega Evolution, DexNav, followers and visible wild Pokémon.

What is built and why is in [`docs/DESIGN.md`](docs/DESIGN.md); every story change, in play order, is in [`docs/STORY.md`](docs/STORY.md)
(spoilers).

## Where it stands

Playable from the first step to the Hall of Fame and beyond. AI agents have played every type from the starter to the
Champion and filed what they found; the game's own test suite (about 5,700 tests) and a story check for all 18 types
run before every merge. No patch has been released yet.

## Play it

This repository holds no ROM. You need your own copy of Pokémon Emerald (US).

1. Set up the tools as [`docs/expansion/INSTALL.md`](docs/expansion/INSTALL.md) describes.
2. `make -j$(nproc)` builds `app/pokeemerald.gba`, with the debug menu.
3. `make release -j$(nproc)` builds the release ROM; `python3 app/dev_scripts/make_bps.py` turns it into a `.bps`
   patch for a clean Emerald ROM.

## How it is made

The game is written by a person and an AI working together: the person decides what the game should be, Claude
(Anthropic's AI) builds it, and teams of AI players test it on an emulator and report back.

| Folder | What |
|---|---|
| [`app/`](app/README.md) | the game: everything that is compiled into the ROM and the patch |
| [`tests/`](tests/README.md) | the checks: tests that run inside the game, and scripts that play the built ROM in an emulator |
| [`agents/`](agents/README.md) | the AI teams: their emulator tools, the balance simulator, their briefs and their [tickets](agents/tickets/BOARD.md) |
| [`docs/`](docs/README.md) | design, story, architecture, every command, and the base project's own documentation |
| [`showcase/`](showcase) | a page that presents the hack |

How the parts fit together: [`docs/ARCHITECTURE.md`](docs/ARCHITECTURE.md). The rules the AI works by:
[`CLAUDE.md`](CLAUDE.md).

## Credits

Based off RHH's pokeemerald-expansion 1.18.1 https://github.com/rh-hideout/pokeemerald-expansion/

Thanks to everyone who built pokeemerald and pokeemerald-expansion: see [`docs/expansion/CREDITS.md`](docs/expansion/CREDITS.md). Retypes and
stat changes follow Renegade Platinum and Polished Crystal.

Pokémon is a trademark of Nintendo, Creatures and GAME FREAK. This is a fan project, not for sale, and not
endorsed by them.
