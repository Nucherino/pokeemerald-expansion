# Marks for a phone map: The Fourteen, version 3

*Beside `story-1-campaign-v3.md`. Each line: number; place name; region-map column,row; what happens there; kind.*

- The number is the Badge the place belongs to on the road (1 to 14); 15 is the League; 16 is a later piece.
- Columns and rows are from `app/src/data/region_map/region_map_sections.json`, or from `campaign/variant-b1.md` and `campaign/variant-b2.md` where the file has no square (the new maps; the S.S. Tidal at Lilycove's pier; Terra Cave and Marine Cave, which move between routes and stand here where B1 put them). Navel Rock and Faraway Island are off the region map and have no line.
- A place that holds a new Gym has two lines: its own kind and one of kind new Gym.
- The Weather Institute stands on Route 119, which is column 11, rows 0 to 5 in that file; its row here (1) is not checked.
- Not marked: the three trials (their places differ by type) and the Totem Den (10,6).
- Levels are proposals from `ladder_v3.py`. Place names on new maps are B2's working names.
- Kinds: old Gym, new Gym, villain fight, legendary, closed place opened, new map, League.

```
1; Rustboro; 0,5; Badge 1, Rock, ace 11; old Gym
2; Dewford; 2,14; Badge 2, Fighting, ace 16; old Gym
3; Mauville; 8,6; Badge 3, Electric, ace 25; old Gym
4; Lavaridge; 5,3; Badge 4, Fire, ace 33; old Gym
4; Desert Underpass; 2,0; Magma's tunnel, the second fossil; closed place opened
5; Mirage Tower; 8,2; four floors, then it falls; closed place opened
5; Mirage Tower; 8,2; Badge 5, Ground, ace 41; new Gym
5; Ember Dig; 9,3; the pit under the tower; new map
5; Ember Dig; 9,3; Tabitha 42; villain fight
5; Desert Ruins; 8,3; mark 1, sleeper at 40; legendary
6; Petalburg; 1,9; Badge 6, Normal, ace 46; old Gym
7; Abandoned Ship; 6,14; Badge 7, Poison, ace 50; new Gym
7; Island Cave; 0,10; mark 2, sleeper at 49; legendary
8; Weather Institute; 11,1; Shelly 46; villain fight
8; Fortree; 12,0; Badge 8, Flying, ace 57; old Gym
9; Canopy Camp; 14,1; rope bridges above the trees; new map
9; Canopy Camp; 14,1; Badge 9, Grass, ace 63; new Gym
9; Ancient Tomb; 13,2; mark 3, sleeper at 62; legendary
10; Mt. Pyre; 16,4; Badge 10, Fairy, ace 68; new Gym
10; Mt. Pyre; 16,4; the orbs are taken; villain fight
10; Magma Hideout; 6,3; Maxie 66, Groudon stirs; villain fight
10; Aqua Hideout; 19,3; Matt 65; villain fight
10; Aqua Hideout closed room; 19,3; the submarine's workshop; closed place opened
10; Slipway; 17,5; the submarine's slip; new map
10; Slipway; 17,5; Archie 69, the submarine leaves; villain fight
10; Terra Cave; 0,2; mark 4, loose sleeper, 67; legendary
11; Mossdeep; 24,5; Badge 11, Psychic, ace 76; old Gym
11; Mossdeep Space Center; 24,5; Maxie 78; villain fight
11; Abandoned Ship lower floor; 6,14; Matt 79, Aqua strips it; closed place opened
11; Seafloor Cavern; 24,9; Archie 81 wakes Kyogre; villain fight
11; Marine Cave; 24,10; mark 5, loose sleeper, 80; legendary
12; Holdfast Isle; 17,11; an isle of fallen stones; new map
12; Holdfast Isle; 17,11; Badge 12, Bug, ace 86; new Gym
12; Holdfast Isle; 17,11; Tabitha 87; villain fight
12; Sky Pillar; 19,10; the type's legendary, 85; legendary
13; Sootopolis; 21,7; Badge 13, Water, ace 90; old Gym
13; Cave of Origin closed rooms; 21,7; Aqua's last crew; closed place opened
13; Cave of Origin; 21,7; mark 6, sleeper at 91; legendary
14; Steven's cave; 0,3; opened by Juan's Badge; closed place opened
14; Steven's cave; 0,3; Badge 14, Steel, ace 93; new Gym
14; S.S. Tidal; 18,3; the ship at the pier; closed place opened
14; S.S. Tidal; 18,3; Maxie 95, Archie 96; villain fight
15; Ever Grande; 27,8; League 98 to 100; League
16; Safari Zone east; 16,2; later piece: wild room; closed place opened
16; Wreckers' Cay; 24,12; later piece: a ferry stop; new map
16; Southern Island; 12,14; later piece: a ferry stop; closed place opened
```
