# Audit: the screens (team ui), round `ideas-1`

*Paper of the round `ideas-1`, audit, seat `art.sprite-artist`. Handed in on Dec 31, 2026, 13:15 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

*Seat `art.sprite-artist`. An audit, not a proposal.*

## Basis

- 96 pictures on 11 sheets, made by script from one saved game: **a Water game past the League**, with some values edited to test widths (Lv100, 999/999, a ten-letter name). I looked at each sheet once.
- "SAW" means seen in a picture. "Read" means read in a file. "Taste" is marked.
- Round 4's `ui` reports: 619 entries, 126 games, AI players, before the changes of Dec 29. Counts below are keyword floors and include praise.
- Not pictured: the start menu (the picture named `start` shows the room before the menu opens), dialogue boxes, PokéNav map and Match Call, Fly map, options, VS screen, Hall of Fame, the START MEGA tab, any type but Water.

## Already decided by the owner

A proposal that raises one of these again has to say what is different now.

| Ticket | Asked | Decision |
|---|---|---|
| UI-004 | types in the PC box | not wanted |
| UI-012 | NEW stays on quest rows | NEW stays as is (header changed) |
| UI-018 | labels for bag pockets | keep as is |
| UI-020 | effectiveness on the move menu | keep as is |
| UI-021 | town map shows where to go | keep as is |
| UI-024 | a key to the town map's marks | keep as is |
| UI-026 | Pokédex "Weak to" line crowded | keep as is |

What may now be different: a longer campaign (quest log, map) and a larger roster (box, TM screens).

## The screens

| Screen | Look | At a glance | Weak (SAW or read) | Under a longer game |
|---|---|---|---|---|
| Party, choose, teach | hack's cards | very good | paler ball is the only sign that CANCEL or CONFIRM is chosen (SAW); type names cut to three letters, DAR, GRO (SAW, taste) | holds for 6; Lv100 fits (SAW) |
| Card menu | plain box | good | 8 lines at 8 Badges, half grey indoors (SAW) | grows with each field move |
| Tag-battle party | Emerald's layout | weaker | no type chips, icons over card edges and close to names (SAW) | recurs if more partners fight beside the player |
| Summary, 4 pages | recoloured Emerald | good | fourth page is contest moves (SAW; its worth is taste); "Swampert /Swampert" (SAW, the base's) | 7-digit experience not checked |
| Learn a move | recoloured | good: A REPLACE, B KEEP | descenders cut the red frame (SAW, once) | holds |
| Battle, menus | flat cards | good | type only for the chosen move (SAW); effectiveness an arrow after "PP" (read) | holds |
| Bag, TM pocket | recoloured | good; TM pocket very good | pocket tabs are tiny unlabelled icons (SAW); the bag stays green (SAW) | TM "who can learn" is party only |
| Mart, TM shop | hack's cards | very good | party only (SAW) | a long TM list scrolls 7 rows at a time; L/R pages |
| PC box | Emerald's | busy | no type, item or moves in the panel (SAW) | **breaks early for 20 to 30** |
| Pokédex list, info | expansion's, recoloured | fair | list mostly dashes among 1025 numbers; "Weak to" squeezed between HT/WT and the text (SAW) | holds; totals confuse (below) |
| PokéNav menus | recoloured Emerald | clear | contest and ribbon lines take 2 of 5 (SAW, taste) | no place for a journal or goal |
| Trainer Card | recoloured | good | "Water Master" sits unlabelled beside the Badge count (SAW, taste) | counts Badges only |
| Quest log | hack's page | good | see below | **breaks first** |
| Credits, THE END | Emerald's | | no fault seen | none |

## Does the look hold?

Yes on the party cards, shop, quest log, Pokédex header, move learning and battle boxes. No, as `docs/DESIGN.md` ("Look") already records, on the box, PokéNav sub-screens and tag-battle party; the credits' layout is also Emerald's (SAW). Since Water's colour is near the base's blue, the pictures cannot show which parts follow the type.

## What slows or misleads today

1. **Comparing moves** needs the cursor on each one. 36 entries in 31 games wrote of effectiveness or type on this menu. Decided (UI-020).
2. **"How many have I caught?"** has three answers (SAW): Trainer Card 40/1025, Pokédex header 39/155 Water, quest log 21 of 42 Water kinds Hoenn offers. The numbers come from a filled test save; the three different wholes are real.
3. **Quest log opens on a reward**, when one waits, not on Next Step (SAW; read: order is reward, open, done).
4. **Unvisited rows look new, changed ones do not.** NEW is stored once per entry and never returns when its text changes (read).

## Already a reason to like the hack

The six cards; the TM shop card with type, category, power, accuracy and who can learn it; the TM pocket showing the party in colour or washed out; a quest log that says in words where to go; grey field moves that do not work here. (SAW; "reason to like" is partly taste.)

## Presses for ten common tasks

From a standing player. Counted from `start_menu.c`, `quest_log.c`, `party_menu.c` and `tests/play/screens.py`, not pressed by me. Start menu order: POKéDEX, POKéMON (cursor starts here), BAG, POKéNAV, QUESTS, CARD, SAVE, OPTION.

| Task | Presses | Note |
|---|---|---|
| Use the chosen move | 2 | A, A |
| Throw the last Ball | 1 | R |
| Open the quest log | 2 (+1 to leave) | START, SELECT |
| See a summary | 4 (+3 back) | START, A, A, A |
| Switch in battle | 5 | |
| Save | about 7 | SAVE is 3 up |
| Fly | 6 plus map steps | only through a party card; not from the PokéNav map (read) |
| Potion from the bag | 9 | if the pocket and row are remembered |
| Change the lead | 11 | SWITCH is 3 up in the card menu |
| Teach a TM over an old move | about 14 (estimate) | |

Also estimated: a box-for-party swap takes about 15 presses, after reaching a Center's PC. This is the task a large roster repeats most.

## What a longer campaign and a bigger cast would need answered

- **Quests with chapters.** The list is flat, 5 rows, 4 lines a page; long entries already take 3 pages (SAW, Legends). Next Step is chosen by Badge count, so chapters between Badges are more rows with no visible progress; the header says only "Badges n/8". Ids are kept in the save; the seen marks hold 32, 23 are used (read). A proposal must say how chapters are grouped, how a change is flagged, and what an older save does.
- **A map with goals.** Only unvisited places are greyed (read). Declined once (UI-021).
- **Level 100.** The party card fits it (SAW). Battle box, summary experience and boss messages at 3 digits are not pictured.
- **A roster of 20 or 30.** Exp. Share covers the party (Story paper), the box shows little, TM screens ignore the box, and PC access is at Centers. A proposal must say where the player sees type pair, level, moves and TM fit of a benched Pokémon.
- **A larger cast.** No name box is used; names are typed into the line (read). The engine has a name box (`app/include/config/name_box.h`). No screen lists who the people are; Match Call was not audited.

## Players' words, round 4 (floors, of 126 games)

| Topic | Entries | Games |
|---|---|---|
| NEW tags in the quest log | 35 | 32 |
| Effectiveness or type on the move menu | 36 | 31 |
| Bag pocket icons | 28 | 28 |
| Quest list or text box small | 24 | 23 |
| Box or aide: counts, which types | 24 | 23 |
| Pokédex list's dashes or a filter | 17 | 16 |
| Level on the party icon | 17 | 16 |
| A goal mark on the map | 13 | 13 |
| "Weak to" crowded | 10 | 10 |

Some of these were written after the matter had been decided; none of it is a person's view.

## Questions for the researcher

1. How do long hacks group quests (chapters, areas, a tracked goal), and what do players say about them?
2. Which mark the current goal on the region map, and is it praised or called hand-holding?
3. How do hacks with a large benched roster show and manage it: box panel, TM fit for boxed Pokémon, a PC from anywhere?
4. How do good 240x160 move menus show type, category and effectiveness for all four moves?
5. How do story-heavy GBA hacks present a larger cast: name boxes, portraits, a people page?
6. Which shortcuts (quick swap, quick heal, Fly from the map) do players of long hacks ask for?
7. Which of these exist already in pokeemerald-expansion or as public branches, by whom, and under what terms?

## The findings in one table

| # | what | where | evidence | cases | weight |
|---|---|---|---|---|---|
| 1 | Quest log cannot carry a longer campaign as it is: one flat list, 5 rows, 4 text lines a page, no chapters or areas, header counts only Badges. NEW is set once per entry id and never returns when that entry's text changes (a new Next Step or mentor meeting). The seen marks are two 16-bit variables (32 ids); 23 are in use. | app/src/monotype/quest_log.c (ROWS, PANEL_LINES, IsSeen, SetSeen, DrawHeader); app/include/constants/monotype_quests.h | Read in the code; the list and pages also SAW in the pictures. UI-012: the owner kept NEW as it is. Round 4: NEW tag wishes 35 entries in 32 games, quest list size 24 entries in 23 games (keyword floors, praise not separated). | code read; 10 quest pictures; 32 and 23 of 126 games | high |
| 2 | A roster of 20 to 30 is not served: the Mart card and the TM pocket show only the six in the party who can learn a TM; the PC box panel shows name (twice), gender and level, with no type, item or moves; no sort was seen. | app/src/shop.c, app/src/monotype/tm_facts.c, app/src/pokemon_storage_system.c | SAW (Mart 'No one in your party can learn it'; TM pocket icons; box panel). Types in the PC were declined by the owner (UI-004, 9 runs). | 5 TM shop pictures, 1 TM pocket, 2 box pictures | high |
| 3 | Move menu: type shown only for the chosen move; effectiveness is an arrow drawn after the letters 'PP' for that move only, so comparing four moves takes cursor moves. | app/src/battle_controller_player.c, MoveSelectionDisplayMoveEffectiveness | SAW the menu (neutral case only); arrow read in code. The owner kept it on Dec 26 (UI-020). Round 4: 36 entries in 31 games wrote of effectiveness or type on the move menu (keyword floor). | 31 of 126 games | normal |
| 4 | Three screens count catches three ways: Trainer Card 'POKeDEX 40/1025', Pokedex header 'Water caught 39/155', quest log '21 of the 42 kinds of WATER POKeMON that Hoenn has for you'. The reward counts the 42; the 155 and 1025 do not say what can be reached. | app/src/monotype/trainer_card.c, app/src/pokedex.c header, app/src/monotype/mentor.c | SAW all three. The numerators come from a filled test save; the denominators differ by design of each screen. | 3 screens, 1 save, Water only | normal |
| 5 | The quest log lists rewards to collect first, so with a reward waiting the cursor opens on it and Next Step is second. | app/src/monotype/quest_log.c, ListEntries (order READY, OPEN, DONE) | SAW and read. | 1 picture plus code | low |
| 6 | The tag-battle party screen keeps Emerald's layout: no type chips, ball and icon drawn over the card edges and close against the names; it looks like another game beside the six-card screen. | app/src/monotype/party_grid.c (MonotypePartyGrid excludes the multi layouts) | SAW; recorded as still Emerald's in docs/DESIGN.md, 'Look'. The Space Center tag battle is on the story path (read). | 4 pictures | normal |
| 7 | The party card menu grows to 8 lines at 8 Badges (Summary, Fly, Flash, Dig, Rock Smash, Switch, Item, Cancel), covers two cards' worth of screen, and indoors half of it is grey. | app/src/party_menu.c, SetPartyMonFieldSelectionActions | SAW and read. The grey lines were the owner's pick (UI-010). | 3 pictures | low |
| 8 | Town map and PokeNav map mark unvisited places but no goal; Fly is not reachable from the PokeNav map (the base's OW_FLAG_POKE_RIDER is 0). A longer campaign with more places makes this weigh more. | app/src/region_map.c, app/include/config/overworld.h | Read; no picture of the map was on the sheets except the Pokedex AREA page. The owner kept it on Dec 26 (UI-021, 6 games then). | round 4: 13 entries in 13 games on a goal mark (keyword floor) | normal |
| 9 | A larger cast has no name box in dialogue: the mentor's name is typed into the line ('NAME: ...'); the engine's name box is not used anywhere in app/data. | app/data/scripts/monotype_mentor.inc; app/include/config/name_box.h | Read; no dialogue picture was on the sheets. | search of app/data | normal |
| 10 | Already strong: six party cards (type chips, status, item in words, HP numbers, fainted card pink), TM shop card (type, category, power, accuracy, who can learn), TM pocket showing who can learn, quest log saying where to go, move learning with A REPLACE and B KEEP. Level 100, 999/999 and a ten-letter W name fit the cards. | app/src/monotype/party_grid.c, app/src/shop.c, app/src/monotype/tm_facts.c, quest_log.c | SAW. That it is a reason to like the hack is partly taste. | about 40 pictures | normal |
| 11 | CANCEL and CONFIRM, when the cursor is on them, are shown only by a paler ball, far weaker than the blue frame and fill of a chosen card. | party screen footer, app/dev_scripts/monotype_party_gfx.py | SAW. How much it matters is taste. | 3 pictures | low |
| 12 | Move learning: the descenders of 'Superpower' cut the bottom line of the red selection frame. | the learn-move screen (summary screen) | SAW, one picture, enlarged. Not checked in motion. | 1 | low |

## Not known (as handed in)

- Whether the look holds in other type colours (Dark, Electric, Ice, Normal): every picture is a Water game, where the accent is close to the base's blue. Could be found with tests/play/screens.py on saves of other types (an emulator run, by the orchestrator, no players) and an inspector.
- The start menu, dialogue boxes, the PokeNav map and Match Call, the Fly map, options, naming, save prompt, evolution, Hall of Fame, VS screen, the START MEGA tab and the double-battle target choice: not on the 96 pictures (the picture named 'start' shows the room before any menu opens). Needs the screen script extended, or other sheets.
- Early-game states (few quests, few Badges, small box): the save is past the League.
- Whether Lv100 in the battle box and 7-digit experience on the summary fit: not pictured. A screen-script run with edited values would show it.
- Press counts for teaching a TM, buying and a PC swap are estimates; a scripted input trace would count them.
- Whether a person misses the effectiveness arrow or the goal on the map: round 4's players were AI agents that travel by Fly and read a text state. A study with players would cost a paid round; only if a proposal cannot be judged without it.
- How many round-4 keyword hits are wishes and how many praise: a reading of the entries in agents/results/agent_reports.md, 'Screens and menus'.

## Not reached (as handed in)

- app/src/monotype/mega_tab.c and most of party_grid.c were not read.
- The older rounds' ui reports were not counted, only round 4's.
- The single-screen files were not all opened one by one; the sheets were, plus five enlargements.
