# Pokémon Emerald Monotype

A ROM hack of Pokémon Emerald where you pick **one of the 18 types** at the start, and Hoenn reshapes itself around
that choice: your starters, the wild Pokémon, the bosses, your rival, a mentor and your legendary.

![Six screens in the new look on a Water run: the battle menu, the TM shop, the party, the summary screen, the Pokédex and the quest log](showcase/look.png)

## What is different

- **One type, the whole way.** Only Pokémon of your type stay in your party. Every type has three starters, its own
  wild Pokémon on every stretch of the road, a gift Egg and a legendary.
- **Every type can win.** Gym Leaders and the League keep their types, but their teams and levels answer yours. It
  is meant to be hard and fair, with little grinding.
- **A story that notices.** A mentor who is a specialist of your type, three trials, people in every town with
  something to say about your choice, and the loose ends of Emerald's plot tied up.
- **No chores.** Field moves need only their Badge, so no Pokémon has to learn an HM. About 100 reusable TMs. Scaled
  experience instead of level caps.
- **Things to do.** A quest log, a Totem Den, Pokédex rewards, daily Gym rematches, and New Game+ with another type.
- **A new look.** Menus, battles, the Pokédex and the shop redrawn as flat cards in your type's colour.
- **Modern battles.** Pokémon and moves up to Generation 9, the Fairy type, the physical/special split, Mega
  Evolution, DexNav, followers and visible wild Pokémon.

## Words you will meet

| Word | What it is |
|---|---|
| Mentor | a specialist of your type from another region. They meet you along the way with advice and gifts, and phone when a trial opens |
| Trial | three places where a guardian of your type waits. Beat or catch it and it joins you. The trials lead to your legendary |
| Guardian | a boosted Pokémon of your type that guards a trial |
| Exchange aide | someone in every Pokémon Center who takes three Pokémon that are not your type and gives you one that is, from a list |
| Totem Den | a den with one boosted Pokémon of your type a day, and an item to win |
| Quest log | one page in the start menu: your next step, where the next trial waits, and side quests |
| New Game+ | after the credits, start again with another type and keep your Pokédex |

## Play it

The game is playable from the first step to the Hall of Fame and beyond.

1. Download the patch, `Pokemon-Emerald-Monotype-v1.0.bps`, from the
   [latest release](https://github.com/nucherino/pokeemerald-expansion/releases/latest).
2. Apply it to your own copy of Pokémon Emerald (USA, Europe) with [Flips](https://github.com/Alcaro/Flips/releases)
   or an online BPS patcher. The patcher checks that your ROM is the right one (CRC32 `1F1C08FB`).
3. Play the patched ROM in a Game Boy Advance emulator. It is tested in mGBA.

This repository holds no ROM. To build the game yourself instead:

1. Set up the tools as [`docs/expansion/INSTALL.md`](docs/expansion/INSTALL.md) describes.
2. `make -j$(nproc)` builds `app/pokeemerald.gba`.

## How it is made

A person decides what the game should be; teams of AI agents play it, measure it, file what they find and build
the changes. If that is what you came for, start at [`docs/`](docs/README.md).

## Credits

Based off RHH's pokeemerald-expansion 1.18.1 https://github.com/rh-hideout/pokeemerald-expansion/

Built on [pret's pokeemerald](https://github.com/pret/pokeemerald). Thanks to everyone who made both: see
[`docs/expansion/CREDITS.md`](docs/expansion/CREDITS.md). Retypes and stat changes follow Renegade Platinum and
Polished Crystal.

Pokémon is a trademark of Nintendo, Creatures and GAME FREAK. This is a fan project, not for sale, and not endorsed
by them.
