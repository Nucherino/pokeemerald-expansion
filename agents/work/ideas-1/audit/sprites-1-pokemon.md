# Sprite audit, part 1: the Pokémon's own pictures (round ideas-1)

*Paper of the round `ideas-1`, audit, seat `art.sprite-artist`. Handed in on Dec 31, 2026, 13:15 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

This part covers fronts, backs and icons. It proposes nothing.

**How it was looked at.** All 20 sheets (1,390 cells: front, back, icon) once each at 1x. Then four enlarged composites of the game's files (starters and suspects). Then short read-only scripts over `app/graphics/pokemon/` and `app/src/data/pokemon/species_info/`. No build, emulator or player ran, so **nothing here was seen in a battle**. "SAW" means seen in a picture. "File" means read or measured.

## Inventory

| What | Count | Source |
|---|---|---|
| Cells on the sheets | 1,390 | sheets |
| Species and form entries with a front picture | 1,333 (1,329 measured) | file |
| Picture folders: species / Mega / Gigantamax / regional | 1,029 / 93 / 64 / 60 | file |
| Fronts with two frames / one frame | 966 / 363 | file |
| Backs (64x64) | 1,329 | file |
| Reachable through the hack's lists, bosses and wild tables, with evolutions | about 1,050 to 1,130, plus 91 Megas | file, my own closure |
| Looks redrawn and applied / offered and declined | 9 / 24 species | `monotype_sprite_looks.py`, SPR-004 to 012 |

Already built by this team: richer battle colours by one rule (SPR-002), a type-colour rim on the player's Pokémon (SPR-001), and the busted Mimikyu fix (SPR-003). Gigantamax pictures are likely never shown (`B_FLAG_DYNAMAX_BATTLE` is 0).

## What holds up

- **Nothing missing, no wrong form, no clearly wrong colour** (SAW, 1x, normal colours, first frame). Four entries my script could not resolve are built from shared macros (three checked).
- **Placement is sound** (file, default art, first frame). Of 1,089 fronts with no elevation, 1,072 sit exactly where their art ends, 15 within 2 px, 2 off by 3 or more (Smoliv 3 px high, Barraskewda 6 px low). Six backs lose a few rows under the text box, at most 4 px.
- **All 54 starters' backs match their fronts in colour and design** (SAW, 2x). The faults there are about how much a back shows.
- **Boss battles:** no fault found in the opposing fronts, and every one of the 275 species in `trainers.party` has a two-frame front.

## What is weak

### 1. Backs that do not read (SAW; how bad is partly taste)
The player looks at these all game. Rookidee shows no head. Garganacl is three blocks with no face. Rotom Wash is only the top of the machine. Mega Manectric is only mane spikes. Clobbopus is a pale dome. Swinub, Spheal and Solosis are plain domes; Emerald's own art is like this for round species too.

Rotom Wash is the one case a player reported (1 report in 126 games). Its art ends at row 53 and its offset is exactly right, so a placement value will not fix it.

### 2. Art cut flat at the frame's edge (file; several SAW)
19 backs and 17 fronts have 16 px or more on the top, left or right edge (15 and 13 among reachable ones). Named: Conkeldurr's pillars (front), Wyrdeer's antlers, Koraidon, Pheromosa, Greedent, the Mega backs of Aggron, Sableye and Manectric, Raging Bolt (front; file only). The frame is 64x64, so some of this is the engine's limit. On the player's own Pokémon the rim turns a flat edge into a coloured line (read in SPR-001's log, not seen).

### 3. Two manners of front: one frame and two (file)
- 363 of 1,329 entries have one frame.
- Among reachable ones: 185 of 1,044. Generation 9: 75 of 76. Generation 8: 20 of 48. Generations 3 and 4: none.
- Starter lines: 16 of 149 species (the Nacli, Tinkatink, Fidough, Greavard and Hatenna lines, Hisuian Typhlosion, Ursaluna).
- 23 evolution steps change between the two inside a family.
- Wild: 15 of 163 species in the grass and caves of the main-path maps (my own rough map filter).

Not seen in motion: the game still moves a one-frame picture, and how much a player notices is not known.

### 4. Other drawing manners (SAW; taste)
The five Rotom forms have thick coloured outlines. The Mega Tatsugiri are busy with pale patches. Both come with the base. Newer small species are drawn very small, which follows their size. Azurill's back draws the tail as a black star-like outline.

The base has a switch for GBA-style art (`P_GBA_STYLE_SPECIES_GFX`, off). `_gba` files exist only for part of the roster, so turning it on would not by itself give one manner (not checked further).

### 5. Icons
All shapes read at 1x. Pale ones (Togekiss, Tandemaus, Cursola, Silcoon) may be weak on the white party cards (not seen there). Icons keep their own palettes and not the richer colours (`docs/DESIGN.md`).

## The 20 that matter most

Ordered by who sees it, then by how clear the fault is.

| # | Picture | Who meets it | Fault | How known |
|---|---|---|---|---|
| 1 | Rookidee back | Flying starter | no head | SAW |
| 2 | Garganacl back | Rock starter line | does not read | SAW |
| 3 | Rotom Wash back | Electric | only the top shows | SAW, 1 report |
| 4 | Conkeldurr front | Fighting starter line | cut at the sides | SAW, file |
| 5 | One-frame starter lines (16 species) | Rock, Steel, Fairy, Ghost, Psychic and others | no second frame | file |
| 6 | Swinub back | Ice starter | plain dome | SAW, taste |
| 7 | Spheal back | Ice starter, wild | plain dome | SAW, taste |
| 8 | Solosis back | Psychic starter | plain dome | SAW, taste |
| 9 | Mega Manectric back | Electric with the stone | only spikes | SAW |
| 10 | Wyrdeer back | Normal legendary | antlers cut | SAW, file |
| 11 | Koraidon back | Fighting legendary | cut both sides | SAW, file |
| 12 | Pheromosa back | Bug legendary | reads as a hood, cut | SAW, file |
| 13 | Raging Bolt front | Electric, Dragon legendary | flat top | file |
| 14 | Mega Aggron back | Rock, Steel | close-up, cut | SAW |
| 15 | Mega Sableye back | Dark, Ghost | cut at the right | SAW |
| 16 | Clobbopus back | Fighting; wild | pale dome | SAW, taste |
| 17 | Greedent back | Normal | cut, little to see | SAW |
| 18 | Rotom forms' outlines | Electric | another manner | SAW, taste |
| 19 | Mega Tatsugiri (3) | its own types | busy, noisy | SAW, taste |
| 20 | Azurill back | exchange | odd tail | SAW, taste |

**How many does every player meet? None of the 20.** Backs, legendaries and Megas depend on the chosen type. What any run can meet is the mix of one and two frames in wild battles.

## Rights and provenance
`docs/expansion/CREDITS.md` links three community sprite sets (Sugimori palettes, `pokecommunity.com/showthread.php?t=336945`; DS-style Generation VI, `?t=314422`; Generation VII and beyond, `?t=368703`) and says some icons were ripped from Pokémon Gaia (`?t=326118`). No artist is recorded per species, and no licence. None of these pages was opened.

## What a proposal would have to answer
- Which of these the owner has already settled: the 9 applied and 24 declined looks are not reopened without something new.
- Whether a fix is a recolour or small pixel touch (this team can do that) or a new drawing (it needs an artist or a licensed source).
- For art from outside: maker, source, licence, whether it may be changed and passed on in a patch.
- How it works for all 18 types: a list weighted to a few types' starters helps only those.
- ROM size and palette limits for any added frames (not measured here).

## Questions for the researcher
1. For Rookidee, Garganacl, Rotom Wash, Mega Manectric, Swinub, Spheal and Solosis: which public sets have other backs, by whom, on what terms?
2. Is there a public set of second front frames for Generation 8 and 9 in this style? Who made it, may it be changed and redistributed, and what does it cost in ROM space in other hacks?
3. What are the terms of the three sets above, and of Gaia's icons? Does the base project say more?
4. How do Lazarus, Gaia, Unbound, Sors, Emerald Seaglass and Heart & Soul keep one look across generations, and what do their players praise or criticise?
5. What do players of expansion-based hacks say about mixed manners, still sprites and cut-off backs?
6. Do any hacks draw backs larger than 64x64 or lay them out so that large Pokémon are not cut?

## Not known, not reached
- Battle appearance (colours, rim, shadow, text box): posed screenshots and an inspector would show it.
- Whether players notice: a study with players, on the owner's yes.
- Not looked at: shiny, female pictures, second frames, followers, footprints, icons on their screens, rival and Wally teams' frames.
- Whether the sheets use the build's richer colours.

## The findings in one table

| # | what | where | evidence | cases | weight |
|---|---|---|---|---|---|
| 1 | Some back sprites do not read as their Pokémon or show too little of it | app/graphics/pokemon/{rookidee,garganacl,rotom/wash,manectric/mega,clobbopus,pheromosa}/back.png | SAW in the sheets and in enlarged composites: Rookidee has no head; Garganacl is three blocks; Rotom Wash is only the top of the machine; Mega Manectric is only mane spikes. Which of these read badly is partly taste. | 6 named; a floor, judged by eye at 1x for all and 2x-3x for some | high |
| 2 | Starter-line backs that are a plain dome (taste) | app/graphics/pokemon/{swinub,spheal,solosis}/back.png | SAW. Every Ice or Psychic run that picks these watches them from the first fight. Swinub and Spheal are two of Ice's three starters. Emerald's own art is also like this for round species. | 3 of 54 starters, plus Rookidee above | normal |
| 3 | Rotom Wash's back is drawn short; its placement value is not the cause | app/graphics/pokemon/rotom/wash/back.png; agents/results/agent_reports.md (electric-average-1-r4s, 3:23) | SAW and read: the art ends at row 53 and backPicYOffset is 11, exactly the empty rows, so it sits on the text box. A player reported that only its top half shows. | 1 report in 126 games; 1 picture | normal |
| 4 | Art cut flat at the frame's edge; on the player's own Pokémon the type rim draws that cut as a coloured line | conkeldurr front; wyrdeer, koraidon, pheromosa, greedent backs; aggron, sableye, manectric Mega backs; raging_bolt front | Read in files: 19 backs and 17 fronts of 1,329 have 16 px or more on the top, left or right edge (15 and 13 among reachable ones). SAW on Conkeldurr, Wyrdeer, Koraidon, Greedent, Aggron and Sableye. The rim behaviour is read in SPR-001's log, not seen. | 36 pictures over the threshold; 9 named | normal |
| 5 | One-frame fronts beside two-frame fronts, so part of the roster does not change pose on entry | app/graphics/pokemon/*/front.png against anim_front.png | Read in files. Gen 9: 75 of 76 reachable entries have one frame; Gen 8: 20 of 48. Starter lines: 16 of 149 species (Nacli, Tinkatink, Fidough, Greavard, Hatenna and Hisuian Typhlosion, Ursaluna). 23 evolution steps change between the two. No species in trainers.party (275) has one. Not seen in motion. | 363 of 1,329 entries; 185 of 1,044 reachable; 15 of 163 main-path grass and cave species | high |
| 6 | Rotom's forms and the Mega Tatsugiri pictures are drawn in another manner than their neighbours (taste) | app/graphics/pokemon/rotom/*, app/graphics/pokemon/tatsugiri/*mega* | SAW: thick coloured outlines on the five Rotom forms where nearly all others have dark ones; the Mega Tatsugiri are busy, with pale patches. Both come with the base project. | 5 Rotom forms and 3 Mega Tatsugiri | low |
| 7 | Placement values are sound, which should stop a placement ticket being filed on looks alone | app/src/data/pokemon/species_info/ | Read by script, default (not GBA-style) values, first front frame: 1,072 of 1,089 entries with no elevation match exactly, 15 within 2 px, 2 off by 3 or more (Smoliv 3 px high, Barraskewda 6 px low). 6 backs lose a few rows under the box, at most 4 px. Not checked in an emulator. | 1,329 entries | low |
| 8 | No missing picture, wrong form or clearly wrong colour was seen | 20 sheets of app/graphics/pokemon/ | SAW at 1x, normal colours, first frame only. Shiny palettes, female variants, second frames and in-battle palettes were not seen. 4 entries my script could not resolve are macro-built (3 checked by grep). | 1,390 cells | normal |
| 9 | The owner has already decided on 33 species' looks: 9 applied, 24 declined | app/dev_scripts/monotype_sprite_looks.py (IN_GAME); agents/tickets/archive/SPR-004 to SPR-012 | Read. Declined include Emolga, Arbok, Noctowl, Banette, Golem, Noibat and Shuppet. A proposal that redraws one of them has to say what is different now. | 33 species | high |
| 10 | The art has no per-species attribution or licence in the repository | docs/expansion/CREDITS.md, Resources | Read: links to three PokeCommunity sprite threads (t=336945, t=314422, t=368703) and 'Some icons ripped from Pokemon Gaia' (t=326118). The task's app/CREDITS.md does not exist. | all of the base's non-Emerald art | high |

## Not known (as handed in)

- How any of these pictures looks in battle, with the richer colours, the rim, the shadow and the text box. A script that poses the listed species in the built game and makes a sheet for an inspector would answer it. Only the orchestrator starts an emulator; the cost is emulator time and one inspector pass a sheet.
- Whether players notice one-frame fronts or the plain backs. Round 4's players see still pictures and reported one picture. It would take people or a study with players, on the owner's yes.
- Whether Smoliv floats and Barraskewda sinks in battle: two screenshots.
- Whether pale icons (Togekiss, Tandemaus, Cursola, Silcoon) vanish on the white party cards, and how far icon colours differ from the richer battle colours: screenshots of the party screen.
- Who drew which picture and on what terms (base threads and Gaia's icons): the researcher's question.
- Whether the rival's and Wally's built teams use one-frame fronts: a short script over rivals.h.
- Whether the sheets were drawn with the build's richer palettes.

## Not reached (as handed in)

- Shiny palettes and female-specific pictures
- Second animation frames, except for the placement of a few
- Overworld followers and footprints
- Icons as they appear on their own screens
- Front-against-back comparison at more than 1x for anything but the 54 starters and about 40 suspects
- Trainer pictures and other art (part 2 of the audit)
