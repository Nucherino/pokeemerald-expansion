# Architecture

## The four parts

```
app/      the game            C, maps, art → make → pokeemerald.gba → .bps patch
tests/    the checks          unit/  tests inside the game (make check)
                              play/  scripts that play the built ROM in an emulator
agents/   the AI teams        mcp/ players/ sim/   how agents play and measure
                              teams/ tickets/      who looks for what, and what they found
                              orchestrator/ config/  the scripts and settings that keep jobs apart and checked
docs/     the documents       design, story, this file, the commands, the base project's docs
showcase/ the page that presents the hack (its data is read from app/ by a script)
```

Only `app/` ends up in the patch. `tests/` and `agents/` read `app/` and the ROM it builds; nothing in `app/` depends
on them, except that the build compiles `tests/unit` into a separate test ROM (through the link `app/test`).

## How the hack sits in the base game

The base is pokeemerald-expansion 1.18.1 (a decompilation of Emerald with modern battle mechanics), frozen at that
version. The hack's C code is in `app/src/monotype/` (the rules in its `.c` files, the tables they read in `data/`);
its other new files are named `monotype*`. It changes the base where it must.

- **The type** is a save variable (`VAR_MONOTYPE`), picked in Birch's speech. Tables in `app/src/monotype/data/` are
  indexed by it: starters, wild lists per stretch of the road, the legendary. Hooks in the base code ask those tables: wild
  encounters, gift Pokémon, trades, what may stay in the party.
- **Bosses** keep their type. `sMonotypeBosses` swaps two team slots and shifts levels by the player's type;
  `teams.c` builds the rival's and Wally's teams from what a player of that type could have caught.
- **Story**: map scripts in `app/data/maps/*/scripts.inc` and `app/data/scripts/monotype_*.inc` call into
  `mentor.c`, `trials.c`, `lines.c` in `app/src/monotype/`. Dialogue for 18 types is generated: Python scripts in
  `app/dev_scripts/` write headers in `app/src/monotype/data/` and rewrite lines in the map scripts.
- **Badges**: `gBadgeFlags` (`app/src/event_data.c`) lists their flags in road order; a flag's own number says nothing
  about its place. Whatever counts Badges, or looks for the first one missing, reads it, mostly through `CountBadges` and
  `GetFirstMissingBadge` (`app/include/event_data.h`): the two differ when Badges are won out of order. A field move names
  its Badge's place in the list. What asks for one certain Badge (the quest log's steps, map scripts) names its flag.
  One exception: the simulator's start (`app/src/monotype/sim.c`) still sets the first eight flags by number, because
  the evidence check watches that file's bytes; it moves to the list with BUG-031, on the owner's yes, before any
  ticket raises the number of Badges (BUG-029 waits for it).
  A new Gym is a row there, a place in `enum BadgePlace` and one more in `NUM_BADGES`; the build then stops at most
  tables that need a row for it, and `tests/unit/monotype/rules.c` checks those that go by type first.
- **Look**: scripts in `app/dev_scripts/monotype_*_gfx.py` read the original art from git and write the redrawn
  screens, so they can be rerun. The accent colour is the type's (`MonotypeTypeColor`).
- **The simulator** (`app/src/monotype/sim.c`) builds a player team of a given type and level and fights a boss
  inside the ROM, with no player and no tokens. `agents/sim/sim.py` drives it and collects the results.

Generated files are never edited by hand: change the script and run it. `app/README.md` lists the hack's files.

## How the game is checked

| Layer | What it proves | Cost |
|---|---|---|
| `make check` (`tests/unit`) | the rules: a move, an ability, a save layout does what it should | CPU |
| `tests/play/smoke.py` | every type and starter can start a game and win the first battle | CPU |
| `tests/play/story_check.py` | every scene of the hack plays for all 18 types, and prints its text boxes | CPU |
| `agents/sim` | win rates of every type against every boss, at level | CPU |
| players (`agents/players`) | what a person meets: where they get lost, what they grind, what looks wrong | tokens |

Each layer is dearer than the one above, so a question goes to the cheapest layer that can answer it.

The hack's own unit tests are in `tests/unit/monotype/`, one file per area (rules, wild, bosses, story and so on:
[`tests/README.md`](../tests/README.md) says which holds what), so that two tickets rarely change the same file; a new
area gets a new file.

## How a change travels

```mermaid
flowchart TD
    T[A team finds something<br/>scripts first, agents for judgement] --> K[Ticket in agents/tickets]
    K --> O{"Orchestrator checks it:<br/>real? new? whose decision?"}
    O -- "balance, story, wild lists, new maps, new art,<br/>redesigns, anything public, tokens beyond the session,<br/>a change of a rule, a check or the push gate" --> W[Owner says yes or no]
    O -- "bugs, visual and text faults,<br/>tools, documents" --> A[Approved]
    W -- yes --> A
    W -- no --> X[Dropped, with the reason]
    A --> C[A coder builds it on a branch<br/>and runs the checks for what it touched]
    C --> V["A reviewer that did not build it reads it<br/>against its ticket and tries to break it"]
    V --> R[Orchestrator reviews,<br/>runs the full checks for the batch]
    R --> Q["QA, a third agent, checks the merged batch;<br/>a ticket of the game, a check or a tool closes on its word"]
    Q --> M[Merged to dev, then master in batches<br/>documents updated, ticket done, cost recorded]
```

- **Owner**: the person. Decides what the game should be.
- **Orchestrator**: the main Claude session. Owns code quality, the documents and the board; follows `CLAUDE.md`.
- **Teams**: `agents/teams/README.md` says who looks for what, which model each role runs on and what a round costs.

Two branches last: `dev`, where work lands, and `master`. Work happens on short branches and reaches `dev` when the checks for the change pass; `dev` reaches `master` in batches. While GitHub's checks are off, the whole set is run by hand before that (`docs/WORKFLOWS.md`, "The checks on GitHub").
