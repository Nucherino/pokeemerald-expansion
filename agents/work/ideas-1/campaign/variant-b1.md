# Direction B, variant B1: the closed doors

*Round `ideas-1`, seat player-experience.lead, Dec 31, 2026. Beside it: `plan-b1.txt`, `sample-b1.md`. Nothing built or played. B's spine stands; here is what differs.*

## The threat

The Holdouts saw one type end the storm, so they trap wild Pokémon of the player's type in frames at six cracked seals and force the seals' power into them: Totems of the winning type that no leader can call off. A seal that breaks loses its old Pokémon for good, its route empties, its frames leave Hoenn by sea; if the sixth breaks, the storm returns. The legendary, caught or left on the Sky Pillar, is one Pokémon in one place; three crews work in one hour, and a frame is opened by hand, not by force.

**What is lost, exactly**

- **Slow** means order, not a clock. Of the first three seals, the one reached third is found broken; the quest log says so beforehand. Its Pokémon is fought in the frame and cannot be caught, its door stays torn open, its camp's four frames are shipped, its route's people stay in the nearest Center past the credits. This loss stays.
- **Losing** a boss fight costs no money or Pokémon: the crew ships one frame before the rematch. The quest log counts frames freed (24 in six camps), Southern Island shows them, Birch's last line names the number. No team needs them: a weak type loses most first tries.
- **After it** the player is not alone: Maxie and Archie each hold a cave mouth in chapter 5, the Leaders five doors in chapter 6.

## Chapters

Each crew has a camp behind a closed door, with the frames, and a seal, with its captain. The rest is B's.

| #, after | Camp; seal (* new to the player) | What happens; boss |
|---|---|---|
| 4b, Flannery | Mirage Tower* | as B; Totem 35 |
| 0, Juan | S.S. Tidal* in Lilycove; Southern Island* | Holdouts load frames; the log names three crews, one hour. Birch asks: the type, or the Trainer? The ferry is won |
| S1, 0 | Desert Underpass*; Desert Ruins | the dig; captain 63 |
| S2, 0 | the wreck's lower floor*; Island Cave | the stripping; captain 68 |
| S3, 0 | Safari's east*; Ancient Tomb | the poaching, with Wally; captain 73 |
| 4, three seals | Aqua room 1* | as B; rival, Matt 79 |
| 5, 4 | Steven's cave*, Terra Cave; Navel Rock*, Marine Cave | as B; Tabitha, Shelly 84 |
| 6, 5 | Mt. Pyre's upper floors*; Cave of Origin's rooms* | as B; Tabitha 88 |
| 7, 6, optional | Faraway Island* | Holdouts who stopped ask for a fair fight |

Matt's Slateport line goes.

## Places new to the player

"Moved": the gate reads the credits' flag today, the story stage then. No place takes an empty square.

| Place | Square | Size; tiles | Way in | Finds | Lacks; why look |
|---|---|---|---|---|---|
| `MirageTower_1F` to `4F` | 8,2 | 21x17; MirageTower | as B | 6 trainers 33, Totem, fossil | trainers; the first crack |
| `SSTidalCorridor`, `SSTidalRooms`, `SSTidalLowerDeck` | 18,3 | 36x18; InsideShip | moved (`LilycoveCity_Harbor/scripts.inc:12`) | 8 Holdouts 59, frames, hidden Leftovers | a docked state; eight cabins |
| `SouthernIsland_Exterior`, `_Interior` | 12,14 | 33x30, 27x24; Rustboro | ferry | the freed Pokémon, mentor, healer | a way there; who came back |
| `DesertUnderpass` | 2,0 | 139x23; Cave | open from Badge 8; new ladder to `Route111` | 14 trainers 61, fossil, wild 35 to 45 | trainers, items; side galleries |
| `AbandonedShip_HiddenFloorRooms` and three more | 6,14 | 44x15; InsideShip | Dive, four locked doors | 12 trainers 66, 4 balls, 4 hidden items | trainers; keys |
| `SafariZone_Northeast`, `_Southeast` | 16,2 | 40x40 each; Lilycove | moved (`hall_of_fame.inc:16`); no Safari game | 14 trainers 71, wild 33 to 40, 2 balls, 4 hidden items | trainers; a pond |
| `AquaHideout_UnusedRubyMap1` | 19,3 | 28x30; Facility | as B | 14 trainers 76, rival, Matt | doors; the workshop |
| `MeteorFalls_StevensCave` | 0,3 | 30x32; MeteorFalls | moved (`MeteorFalls_1F_1R/scripts.inc:11`) | 8 trainers 81, Steven | trainers, items; ledges |
| `NavelRock_*`, 22 maps | none: off the map (`region_map.c:288`) | fork 27x86, 15 rooms 9x8; NavelRock | ferry | 16 trainers 81, frames in eleven rooms down | variety; up or down first |
| `CaveOfOrigin_UnusedRubySapphireMap1` to `3`; `MtPyre_3F` to `6F` | 21,7; 16,4 | 23x23; Cave. 13x13; Facility | as B | 10 trainers 86, the sixth seal | a door; rings down |
| `FarawayIsland_Entrance`, `_Interior` | none: off the map | 34x46, 29x26; Rustboro, Fortree | ferry, after 6 | 12 trainers of five, 89 | a way there; the only jungle |

## Compactness

- New to the player: 49 maps in 12 places (B: 12 in 4, my count).
- Chapters span columns 0 to 24, rows 0 to 14 (map: 28 by 15); camp and seal 1 to 6 squares apart; three places beyond Fly.
- Hours: about 8.4 against B's 6.1 (B's rate, 510 foe Pokémon against 370; an estimate). My guess: 5.4 fighting, 3 walking and looking.

## Levels

`level_curve.py --plan plan-b1.txt`; a boss's arrival is the road row before it.

| Rung | Boss | Medium-fast: all, 3/4, forced | Slow, all |
|---|---|---|---|
| Captains | 63, 68, 73 | 67, 72, 77; 65, 70, 75; 54, 59, 64 | 64, 68, 73 |
| Rival, Matt | 79 | 82, 79, 69 | 78 |
| Tabitha, Shelly | 84 | 90, 87, 76 | 85 |
| Deep seal | 88 | 93, 90, 79 | 88 |
| League's door | Sidney 93 | 100, 96, 83 | 94 |

- B's door: 91, 88, 79. Without Faraway Island: 96, 93, 83. One road trainer in ten blocking: forced 68. Fluctuating: 89.
- Missing to 100: nothing for a medium-fast six that fights everything; 6 levels for a slow six, or 30 more trainers of five at 89.
- The ladder ends in the balance team's League with top ace 100. Their rule points to top 95 when the forced six arrives under about 92: it does (83). At B's levels the door is 98, 5 to 8 above each arc boss (question 2).

## Cost

- Trainer ids 122 (B 90): 23 used again (B's 14, the ferry's 9), 99 new; limit 963.
- Gates moved: B's five and three more. One ladder, three ferry stops. Old event scripts out on three islands.
- Estimates: flags 62, variables 5, text 1,260 boxes (B: 42, 3, 1,070). B's 46 tickets count an earlier plan; B1 adds about 10, four hard: ferry, Safari, Navel Rock, the broken state.
- Bosses for 18 types, layouts, simulator: B's. Drawn: nothing needed (question 3).

## Eighteen journeys

By type: B's three things, the framed Pokémon (the type's wild kinds), the spot Pokémon given up. The same for all: maps, order, the rule of three.

## Losses and risk

One spot Pokémon of six; Ice and Dragon, with 30 families, feel it most. Biggest risk: a loss nobody can prevent reads as unfair; no test has walked the 31 ferry, island and Safari maps.

## Questions

1. **The loss that stays:** one fixed seal for everybody (usual); the seal reached third, told beforehand (fits); none, frames only.
2. **League:** top 95, arc bosses at B's levels (the balance rule); top 100 with this ladder (fits); top 100 and three quarters of each road blocking (forced six 89).
3. **Drawn:** nothing, frames told in words, two islands off the map (heavily recommended); one frame sprite; the sprite and two map dots.

## Map marks

Opened: closed today, or open with no reason to enter.

```
4b; Mirage Tower; 8,2; Totem 35; opened
0; S.S. Tidal; 18,3; Birch's question; opened
R; Southern Island; 12,14; refuge; opened
S1; Desert Underpass; 2,0; camp 61; opened
S1; Desert Ruins; 8,3; captain 63; known
S2; wreck's floor; 6,14; camp 66; opened
S2; Island Cave; 0,10; captain 68; known
S3; Safari's east; 16,2; camp 71; opened
S3; Ancient Tomb; 13,2; captain 73; known
4; Aqua room; 19,3; Matt 79; opened
5; Steven's cave; 0,3; camp 81; opened
5; Terra Cave; 0,2; Tabitha 84; known
5; Navel Rock; none; camp 81; opened
5; Marine Cave; 24,10; Shelly 84; known
6; Mt. Pyre; 16,4; road 86; opened
6; Origin's rooms; 21,7; Tabitha 88; opened
7; Faraway Island; none; 12 fights 89; opened
```

## Not verified

- That the Underpass ends under Route 111 is arithmetic; no ladder tile was looked for.
- Safari maps without the Safari game; the ferry docked; old island scripts; follower sprites as framed Pokémon; room for trainers.
- No win rate. B's counts were not worked again.
