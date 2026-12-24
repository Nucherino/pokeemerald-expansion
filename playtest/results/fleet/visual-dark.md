# Picture faults: DARK STEEL FAIRY games

Look 1 (06:00 UTC, 209 new sheets). Pictures are in `playtest/runs/` on the fleet machine; crops are beside this file.

## Clear
- **Pokédex info page, "Weak to:" on two lines:** the Pokémon's picture is drawn over the first line, which can't be read (the Dec 23 fix does not hold for tall ones). dark-average-2 album/1552 (Cacturne, MagmaHideout_1F), 1848 (Samurott-Hisui, SeafloorCavern_Room1); dark-average-1 album/2446 (Ting-Lu), 2556 (Hydreigon). `visual-dark-dex.png`
- **Party menu, magenta bar** between the sixth row and CANCEL. Six in the party, no message box, only some of the time. dark-average-1 album/1537; dark-average-2 album/1849, 2285; steel-average-1 album/1553, 2314. `visual-dark-magenta.png`
- **TM clerk's teach screen (Mossdeep Mart):** the message box covers the sixth Pokémon, so "Muk is not compatible" shows with no Muk on screen. dark-average-1 album/1778; the fifth row is also clipped in 0982 (Lavaridge Mart). `visual-dark-tm-sixth.png`

## Minor
- Bag: a message ("DAD's advice...") cuts the item name below in half. dark-average-1 album/2528, 2529. `visual-dark-bag.png`
- Party menu with a message: the bottom of the CANCEL Ball pokes out under the box. dark-average-2 album/2287.
- Tag-battle party screen still has Balls behind the icons, which spill over the panels (may be meant). dark-average-1 album/1860.

Look 2 (08:10 UTC, 43 new sheets)
- PP Up, "Boost PP of which move?": no message box, the text sits on the bare party screen (six in the party). EverGrandeCity_PokemonLeague_1F, steel-average-0 album/2512. `visual-dark-ppup.png`
- Quest log at Badge 8 still says "They were headed for MT. CHIMNEY" when the Meteorite was never taken from the machine (`src/monotype_mentor.c` ~335 waits for `FLAG_RECEIVED_METEORITE`). SootopolisCity_Gym_1F, dark-average-0 album/2284-2286. `visual-dark-meteorite.png`

Look 3 (12:25 UTC, new build, 59 sheets)
Still there: Dex "Weak to:" covered (fairy-average-0-sonnet2 album/2426, dark-average-0-sonnet2 album/2235); magenta bar (dark-average-1-sonnet2 1916, fairy-average-0-sonnet2 2064 and 2369, steel-average-0-sonnet2 1832 and 2335); message box hides the sixth Pokémon (dark-average-1-sonnet2 1198); Ball nub under the box (same); Bag item name cut (fairy-average-0-sonnet 2448, old build). PP Up, Meteorite log and tag party screen: not in these pictures.
New:
- Move relearner: the red down arrow covers the last move name. steel-average-0-sonnet2 album/2165 ("Ingrain"), dark-average-0-sonnet2 album/1178. `visual-dark-relearner.png`
- Very minor: "It contained Rock Tomb." box covers part of the TM panel. dark-average-0-sonnet2 album/1112 (may be Emerald's own).
- Unconfirmed: white snow-like flakes inside Magma Hideout. dark-average-1-sonnet2 album/1560-1586. `visual-dark-flakes.png`
