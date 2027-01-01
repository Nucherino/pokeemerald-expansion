# BAL-050, step 1: what a retyped Pokemon should be able to learn, and what reads a type
Read on `land/variety` at 1ff1f89b on Jan 1, 2027 by the balance analyst, with no build and no emulator.

I changed nothing on that branch. Its worktree has uncommitted edits in `tests/play/check_harness.py` and `tests/play/story_check.py` that are not mine.

## A. Retyped species

29 lines are built (65 species entries). 6 are decided, not built (13 entries).

| Line (forms) | Old -> new | Ticket | State |
|---|---|---|---|
| Ekans, Arbok | Poison -> Poison/Dragon | 040 | built |
| Dondozo | Water -> Water/Dragon | 040 | built |
| Clauncher, Clawitzer | Water -> Water/Dragon | 040 | built |
| Tynamo, Eelektrik, Eelektross (Mega) | Electric -> Electric/Dragon | 040 | built |
| Sandshrew, Sandslash | Ground -> Ground/Steel | 044 | built |
| Phanpy, Donphan | Ground -> Ground/Steel | 044 | built |
| Falinks (Mega) | Fighting -> Fighting/Steel | 044 | built |
| Krabby, Kingler (Gmax) | Water -> Water/Ice | 041 | built |
| Remoraid, Octillery | Water -> Water/Ice | 041 | built |
| Buizel, Floatzel | Water -> Water/Ice | 041 | built |
| Oshawott, Dewott, Samurott | Water -> Water/Ice | 041 | built |
| Arrokuda, Barraskewda | Water -> Water/Ice | 041 | built |
| Finizen, Palafin (both) | Water -> Water/Ice | 041 | built |
| Finneon, Lumineon | Water -> Water/Ice | 039 | built |
| Cubone, Marowak | Ground -> Ground/Fire | 045 | built |
| Snubbull, Granbull | Fairy -> Fairy/Fire | 045 | built |
| Porygon, Porygon2, Porygon-Z | Normal -> Normal/Electric | 046 | built |
| Klink, Klang, Klinklang | Steel -> Steel/Electric | 046 | built |
| Elgyem, Beheeyem | Psychic -> Psychic/Electric | 046 | built |
| Zangoose | Normal -> Normal/Bug | 043 | built |
| Fomantis, Lurantis (totem) | Grass -> Grass/Bug | 043 | built |
| Cherubi, Cherrim (both) | Grass -> Grass/Fairy | 039 | built |
| Gossifleur, Eldegoss | Grass -> Grass/Fairy | 039 | built |
| Alomomola | Water -> Water/Fairy | 039 | built |
| Pansage, Simisage | Grass -> Grass/Fighting | 039 | built |
| Panpour, Simipour | Water -> Water/Fighting | 039 | built |
| Patrat, Watchog | Normal -> Normal/Dark | 039 | built |
| Yungoos, Gumshoos (totem) | Normal -> Normal/Dark | 039 | built |
| Basculin Red, Blue | Water -> Water/Dark | 039 | built |
| Lapras (Gmax) | Water/Ice -> Ice/Dragon | 038 | decided (unreviewed on `claude/build-slot-2`) |
| Aron, Lairon, Aggron (Mega) | Steel/Rock -> Steel/Dragon | 038 | decided (unreviewed on `claude/build-slot-2`) |
| Tropius | Grass/Flying -> Grass/Dragon | 038 | decided |
| Mudbray, Mudsdale | Ground -> Ground/Steel | 044 | decided |
| Tangela, Tangrowth | Grass -> Grass/Poison | 042 | decided (unreviewed on `claude/build-slot-1`) |
| Shelmet, Accelgor | Bug -> Bug/Poison | 042 | decided |

## B. Teachable moves

**Rule:** a retyped line gains, on every stage and form, each TM, HM and tutor move of its new type in this game that at least half of that type's Pokémon can learn in the official games, plus any such move it already learns by level here.

**Exceptions** (the body-part ones are my judgement):
1. No claws: no Dragon Claw for Lapras, Dondozo, Tropius. No Metal Claw for Falinks, Mudbray, Mudsdale.
2. Tynamo takes no TMs in the base game, so it gets only Dragon Claw, which it learns by level.
3. No Bug Buzz for Zangoose (a wing sound).

No HM is added: the only HM of any new type is Rock Smash, and Pansage and Panpour have it.

**The games' habit** (learnsets of that type before the batch; "can learn" by any method in any game, so newer moves are undercounted). `+` passes the half line.

| Type (n) | Share that can learn |
|---|---|
| Dragon (79) | Dragon Pulse 97+, Outrage 96+, Draco Meteor 92+, Breaking Swipe 68+, Dragon Claw 65+, Dragon Dance 51+ |
| Steel (74) | Flash Cannon 90+, Iron Head 85+, Metal Claw 51+, Heavy Slam 51+, Smart Strike 13 |
| Ice (66) | Blizzard 98+, Ice Beam 96+, Icy Wind 93+, Snowscape 65+, Icicle Crash 45, Ice Spinner 42, Ice Fang 39, Ice Punch 34 |
| Fire (90) | Sunny Day 100+, Flamethrower 98+, Fire Blast 98+, Overheat 95+, Will-O-Wisp 92+, Flame Charge 90+, Fire Fang 42, Fire Punch 34 |
| Electric (82) | Thunderbolt 97+, Thunder 96+, Thunder Wave 96+, Volt Switch 90+, Wild Charge 87+, Electric Terrain 85+, Shock Wave 74+, Thunder Punch 40 |
| Bug (91) | Bug Bite 95+, Struggle Bug 86+, Bug Buzz 71+, Leech Life 45, X-Scissor 43, Signal Beam 41, U-turn 34, Fury Cutter 29 |
| Fairy (61) | Dazzling Gleam 88+, Draining Kiss 70+, Play Rough 67+, Misty Terrain 54+, Alluring Voice 24 |
| Fighting (89) | Brick Break 93+, Close Combat 89+, Bulk Up 79+, Focus Blast 79+, Low Sweep 74+, Rock Smash 74+, Drain Punch 59+, Counter 56+, Dynamic Punch 37, Seismic Toss 29, Aura Sphere 23 |
| Dark (86) | Taunt 93+, Dark Pulse 90+, Thief 88+, Snarl 82+, Knock Off 63+, Crunch 52+, Nasty Plot 51+ |
| Poison (90) | Toxic 96+, Sludge Bomb 96+, Venoshock 95+, Poison Jab 74+, Gunk Shot 61+ |

**Balance flag:** Dragon Dance only just passes (41 of 79). It is the strongest addition (Ekans and Eelektross lines, Dondozo, Clauncher line, Aron line). Draco Meteor is the other big one.

**Additions.** "Has" means yes today; "Add" and "Not added" are no today. `*` marks a move taken because the line learns it by level.

| Species | Has | Add | Not added |
|---|---|---|---|
| Ekans, Eelektrik, Aron, Lairon | none | Breaking Swipe, Dragon Claw, Dragon Pulse, Dragon Dance, Outrage, Draco Meteor | none |
| Arbok | Breaking Swipe | Dragon Claw, Dragon Pulse, Dragon Dance, Outrage, Draco Meteor | none |
| Dondozo | Outrage | Breaking Swipe, Dragon Pulse, Dragon Dance, Draco Meteor | Dragon Claw |
| Clauncher, Clawitzer | Dragon Pulse | Breaking Swipe, Dragon Claw, Dragon Dance, Outrage, Draco Meteor | none |
| Tynamo | none | Dragon Claw* | the other five |
| Eelektross, Aggron | Dragon Claw, Dragon Pulse, Outrage | Breaking Swipe, Dragon Dance, Draco Meteor | none |
| Lapras, Tropius | Dragon Pulse, Dragon Dance, Outrage | Breaking Swipe, Draco Meteor | Dragon Claw |
| Sandshrew, Sandslash | Metal Claw | Iron Head, Flash Cannon, Heavy Slam | Smart Strike |
| Phanpy | Iron Head, Heavy Slam | Metal Claw*, Flash Cannon | Smart Strike |
| Donphan | Smart Strike, Iron Head, Heavy Slam | Metal Claw*, Flash Cannon | none |
| Falinks | Smart Strike, Iron Head | Flash Cannon, Heavy Slam | Metal Claw |
| Mudbray, Mudsdale | Iron Head, Heavy Slam | Flash Cannon | Metal Claw, Smart Strike |
| Krabby, Kingler | Icy Wind, Ice Beam, Blizzard | Snowscape, Ice Fang* | Ice Spinner, Ice Punch, Icicle Crash |
| Remoraid, Octillery, Finneon, Lumineon | Icy Wind, Ice Beam, Blizzard | Snowscape | Ice Fang, Ice Spinner, Ice Punch, Icicle Crash |
| Buizel, Floatzel | all but Snowscape, Icicle Crash | Snowscape | Icicle Crash |
| Oshawott, Dewott, Samurott | Icy Wind, Snowscape, Ice Beam, Blizzard | none | Ice Fang, Ice Spinner, Ice Punch, Icicle Crash |
| Arrokuda | Ice Fang | Icy Wind, Snowscape, Ice Beam, Blizzard, Icicle Crash* | Ice Spinner, Ice Punch |
| Barraskewda | Ice Fang, Ice Beam, Blizzard | Icy Wind, Snowscape, Icicle Crash* | Ice Spinner, Ice Punch |
| Finizen | Icy Wind, Ice Beam, Blizzard | Snowscape, Ice Fang*, Ice Punch* | Ice Spinner, Icicle Crash |
| Palafin | Icy Wind, Ice Beam, Blizzard, Ice Punch | Snowscape, Ice Fang* | Ice Spinner, Icicle Crash |
| Cubone, Marowak | Sunny Day, Flamethrower, Fire Blast, Fire Punch | Flame Charge, Will-O-Wisp, Overheat | Fire Fang |
| Snubbull, Granbull | all but Flame Charge, Will-O-Wisp | Flame Charge, Will-O-Wisp | none |
| Porygon, Porygon2, Porygon-Z | Shock Wave, Thunder Wave, Thunderbolt, Thunder | Volt Switch, Electric Terrain, Wild Charge | Thunder Punch |
| Klink, Klang | Shock Wave, Thunder Wave, Volt Switch, Thunderbolt, Wild Charge | Thunder, Electric Terrain | Thunder Punch |
| Klinklang | all but Thunder Punch | none | Thunder Punch |
| Elgyem, Beheeyem | Shock Wave, Thunder Wave, Thunderbolt | Volt Switch, Thunder, Electric Terrain, Wild Charge | Thunder Punch |
| Zangoose | X-Scissor, Fury Cutter | Struggle Bug, Bug Bite | Signal Beam, U-turn, Bug Buzz, Leech Life |
| Fomantis, Lurantis | Bug Bite, Signal Beam, X-Scissor, Fury Cutter, Leech Life | Struggle Bug, Bug Buzz | U-turn |
| Cherubi | Draining Kiss, Dazzling Gleam | Play Rough, Misty Terrain | Alluring Voice |
| Cherrim | Draining Kiss, Dazzling Gleam, Play Rough | Misty Terrain | Alluring Voice |
| Gossifleur, Eldegoss | none | Draining Kiss, Dazzling Gleam*, Play Rough, Misty Terrain | Alluring Voice |
| Alomomola | Alluring Voice, Play Rough, Misty Terrain | Draining Kiss*, Dazzling Gleam | none |
| Pansage, Simisage, Panpour, Simipour | Low Sweep, Brick Break, Rock Smash, Focus Blast | Bulk Up, Drain Punch, Close Combat, Counter | Aura Sphere, Dynamic Punch, Seismic Toss |
| Patrat | Nasty Plot, Crunch | Snarl, Thief, Taunt, Knock Off, Dark Pulse | none |
| Watchog | Knock Off, Nasty Plot, Crunch | Snarl, Thief, Taunt, Dark Pulse | none |
| Yungoos | Thief, Taunt, Crunch | Snarl, Knock Off, Nasty Plot, Dark Pulse | none |
| Gumshoos | Thief, Taunt, Knock Off, Crunch | Snarl, Nasty Plot, Dark Pulse | none |
| Basculin | Taunt, Crunch | Snarl, Thief, Knock Off, Nasty Plot, Dark Pulse | none |
| Tangela | Toxic, Sludge Bomb | Venoshock, Poison Jab, Gunk Shot | none |
| Tangrowth | Toxic, Poison Jab, Sludge Bomb | Venoshock, Gunk Shot | none |
| Shelmet, Accelgor | Venoshock, Toxic, Sludge Bomb | Poison Jab, Gunk Shot | none |

Total: 187 additions (157 for built lines, 30 for decided ones).

**Where to add**
- `app/src/data/pokemon/all_learnables.json`, under the upper-case learnset name (`EKANS`, `PORYGON_Z`, `CHERRIM`, `PALAFIN`, `BASCULIN`), lists kept alphabetical. Mega, Gmax, totem and second forms share the line's list. White-Striped Basculin has its own.
- The build remakes teachable_learnsets.h (in app/src/data/pokemon/, not in git). `app/src/data/pokemon/special_movesets.json` needs no change: its lists apply to every species. No hack script needs new moves.
- Do not run `make clean-teachables`. It deletes the JSON and remakes it from `app/tools/learnset_helpers/porymoves_files/`, losing the additions. A trial remake already differs from the committed file in 278 species.
- Then rerun `app/dev_scripts/monotype_gym_tms.py`. A dry run on scratch copies changes no first-choice TM, only spare TMs: Fighting Gym 8, Electric Gyms 4 and 5, Psychic 8, Ice 6, Dark 8.
- Rival and Wally teams draw TMs from these lists (`app/src/monotype/teams.c`, line 246), so opponents' moves can change. That is unmeasured.

## C. What reads a type

| Place | Keys on | Retyped species |
|---|---|---|
| Black Sludge, `app/src/battle_hold_effects.c` line 1138 (AI: `app/src/battle_ai_main.c` line 5763, `app/src/battle_ai_switch.c` lines 1770 and 1805) | holder is Poison | automatic. Only Tangela and Shelmet lines gain Poison |
| Heavy-Duty Boots with Toxic Spikes, `app/src/battle_util.c` line 9547 | holder not Poison | automatic |
| Ring Target, grounding, `app/src/battle_util.c` lines 8368 and 6063 | Flying | automatic (Tropius becomes grounded) |
| Sandstorm and hail, Safety Goggles, `app/src/battle_end_turn.c` lines 149 and 172 | Rock/Ground/Steel, Ice | automatic |
| Status immunity, including from Toxic and Flame Orb, `app/src/battle_util.c` lines 5407 to 5495 | Poison/Steel, Fire etc. | automatic |
| Net Ball (sold in Mossdeep), `app/src/battle_script_commands.c` line 5561 | wild target Water/Bug | automatic |
| Type-boost items, Plates, gems; trial relics; mentor gifts (`app/src/monotype/mentor.c` line 54); `app/src/monotype/teams.c` line 326 | move type or player's type | nothing needed |
| Party rule: catch, gifts, eggs, evolution, exchange intake, `app/src/monotype/monotype.c` lines 87 to 150 | species table | automatic |
| Wild picks, `app/src/wild_encounter.c` line 1126, `app/src/monotype/teams.c` line 35 | species table | automatic |
| Loss advice, Mega colour, `app/src/monotype/loss.c` line 263, `app/src/monotype/mega_anim.c` line 114 | species table | automatic |
| Wally's fixed picks, `app/src/monotype/monotype.c` line 103 | hand list | still correct |
| Exchange, `app/src/monotype/data/exchange.h` (generated) | hand-run script | built lines done. **MISSED until rerun:** Tropius still under Flying (line 138), Aron under Rock (line 269), Lapras under Water (line 472); Lapras, Aron, Tropius not under Dragon; Tangela, Shelmet not under Poison; Mudbray not under Steel |
| `app/src/monotype/data/wild_lists.h` line 130 | hand list | **MISSED:** remove Lapras from Water (done on `claude/build-slot-2`) |
| `app/src/monotype/data/gym_advice.h` lines 122 and 124 | generated, drifted (BAL-048) | **MISSED:** Water rows name Lapras (moved on `claude/build-slot-2`; keep that at the join) |
| Leader teams, `app/src/data/trainers.party` | hand list | **MISSED, in BAL-038:** Winona's Tropius -> Jumpluff; Juan's Lapras (lines 5945, 16722, 16833) -> Empoleon (`claude/build-slot-2` has Dewgong). Glacia's Lapras and Steven's Aggron stay legal |
| Guardians, `app/src/monotype/trials.c` | hand list | **Pending, decided:** Aggron needs its Iron Head line; Mudsdale relies on Iron Head at 28 |

No other type-keyed item or hack rule turned up that misses a retyped species.

**Building it**
- BAL-050 should depend on BAL-038, BAL-042 and the Mudbray part of BAL-044.
- A Black Sludge test needs Tangela or Shelmet, so it cannot be written before BAL-042 lands.
- The teachable test can walk the existing `sSecondTypes` table in `tests/unit/monotype/rules.c` with `CanLearnTeachableMove`. Add rows for dropped-type lines.

## Not checked
- No build or tests, so the generated lists and item effects are unproven in the game.
- `app/dev_scripts/monotype_gym_advice.py` was not rerun.
- No simulation of the added moves on guardians, rivals or runs.
- Existing saves holding Lapras in Water, Aggron in Rock or Tropius in Flying runs.
- Hand-written dialogue that names a retyped species' old type.
- Egg moves and level-up lists beyond the new type's moves.
- Battle Frontier sets, and abilities that read types.
- No web sources; the games' habit comes from the repository's own learnset data.
