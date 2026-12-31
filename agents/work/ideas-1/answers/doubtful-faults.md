# Reported faults, traced in the game's files
*Answer paper of the round `ideas-1`, seat engineering.code-reviewer, Dec 31, 2026, afternoon. Read-only.*
*A second agent checked it: where [`checks.md`](checks.md) in this folder differs, that page is right.*

## In short
- New and serious: a Golisopod at a legendary spot can flee, and the spot then counts as cleared. It happened 3 times in 7 recorded fights. No ticket found by title.
- Sky Pillar "vanished" and the Seafloor Cavern "cut off" are not game faults.
- The green lines are real for 17 of 18 types (TXT-034).
- No level cap. No early experience boost. Your type gets one extra shiny roll.
- Of the rule texts read, one is false: the Den mentor's Bottle Cap line (TXT-035).

## 1. Sky Pillar: Diancie and Landorus

**Misunderstanding.** The first visit is a scene with no battle, so there is nothing to throw at. The legendary cries, flies off to Sootopolis and is removed (`app/data/maps/SkyPillar_Top/scripts.inc`, from `SkyPillar_Top_EventScript_AwakenRayquaza`). `agents/teams/known_not_faults.md` lists it. The reports quoting "set off" (`agents/results/agent_reports.md`, lines 1352 and 1384) predate TXT-022, which changed the words to "is headed for SOOTOPOLIS CITY!". Diancie is Rock's legendary, Landorus is Ground's (`app/src/monotype/data/starters.h`).

The fight comes later, at Lv50 (lines 37 to 70), and still before Juan: as soon as the clash in Sootopolis is calmed the legendary waits on the summit, with no Badge test (corrected after the check):

| End of the fight | What happens |
|---|---|
| Caught | Flag set, gone. Rock also gets the Diancite |
| Party full | Goes to the PC or swaps in; still counts as caught |
| Beaten | Flag set, gone for good, no Diancite (as Emerald treats its own) |
| Player runs | It flies away and is there on the next visit |
| Player loses | Whiteout; it is there again |

Repeat: a Rock or Ground save, third trial done, walk to the top. The quest log then says where it waits (`app/src/monotype/mentor.c`, lines 935 to 941).

### The real fault found beside it
The six spot scripts test only `WON`, `RAN` and `PLAYER_TELEPORTED`. Every other outcome falls through to `setflag FLAG_DEFEATED_*`. A wild foe that leaves by itself gives `B_OUTCOME_MON_TELEPORTED`.

| Who | How it leaves | Seen |
|---|---|---|
| Golisopod (Bug, Marine Cave, Lv55) | Emergency Exit, when HP drops to half or less and it survives | 3 of 7 recorded fights |
| Raging Bolt (Electric, Terra Cave Lv54; Dragon, Ancient Tomb Lv53) | Dragon Tail hits a Pokémon at or below its level | Read, not seen |

Details are under "Ready for a ticket".

## 2. Seafloor Cavern

**Not a game fault.** The fight is `trainerbattle_no_intro TRAINER_ARCHIE` in `SeafloorCavern_Room9_EventScript_ArchieAwakenKyogre` (`app/data/maps/SeafloorCavern_Room9/scripts.inc`).

- **Lose:** `CB2_EndTrainerBattle` (`app/src/battle_setup.c`, lines 1610 to 1678) whites out. The scene does not run.
- **Win:** a win is set only when the foe has no Pokémon left (`Cmd_checkteamslost`, `app/src/battle_script_commands.c`, about line 2090). Then Kyogre wakes and the player is moved to Route 128.

The recorded games show lost, lost, won (`agents/saved_runs/fairy-average-0-r4f/battles.csv`, the Grass r4e run alike). The likely cause of "cut off" is that the players' tool keeps only the last lines of a reply (inferred). Repeat: lose to Archie there, then walk back.

## 3. The green lines

**Real fault.** Only Dragon's legendary is Rayquaza, and none of the lines tests the type.

| Line | Text | Shows when |
|---|---|---|
| `app/data/maps/SootopolisCity/scripts.inc`:1520 | "that green POKéMON" | `VAR_SOOTOPOLIS_CITY_STATE` 5: after the Sky Pillar scene, until Juan is beaten; talk to the boy |
| same file:1564 | "the green one" | Same window, the Black Belt |
| `app/data/text/match_call.inc`:2315 | May: "a giant green POKéMON" | One call, after the Space Center, 250 steps in a town or route (`app/src/field_specials.c`, lines 504 to 525) |
| same file:2329 | Brendan's version | The other rival gender |
| `app/data/maps/MtPyre_Summit/scripts.inc`:635 to 638 | "vivid green" | Old man, after the Sootopolis scene, on YES |
| `app/data/maps/FortreeCity/scripts.inc`:97 | "seemed to squirm" (shape, not colour) | Always, from the first visit |

Six texts in four files; one game can meet five. Two nearby lines that TXT-034 does not name:

- `app/data/maps/SootopolisCity/scripts.inc`:1535, "That flying POKéMON came down from the sky", odd for a ground-bound legendary.
- `app/data/maps/LilycoveCity/scripts.inc`:732, "a DRAGON-type POKéMON flying way up in the sky", shown to all (may not mean Rayquaza, doubtful).

Proof of a fix: `make check -j4 TESTS=Monotype` and a picture of each box.

## 4. Quest log order and the three totals

**Order: by design, not a fault.** `ListEntries` lists ready, then open, then done, with the cursor on the first (`app/src/monotype/quest_log.c`, lines 177 to 196). A waiting reward therefore sits above Next Step.

**Totals: each counts right, the labels do not say of what.**

| Screen | Counts | Out of | Where |
|---|---|---|---|
| Trainer Card | Every species caught, any type | The National Dex, 1025 | `app/src/trainer_card.c`, lines 1102 to 1125 |
| Pokédex header | Caught base forms with your type | All such National Dex numbers, reachable or not (Water 155) | `app/src/pokedex_plus_hgss.c`, lines 1766 to 1795 |
| Quest log, type entry | Families caught (it or an evolution) | Wild picks, rares and three starters; no gifts, exchange-only, guardians or legendaries (Water 42) | `app/src/monotype/monotype.c`, lines 944 to 1004 |

Birch's rewards use a fourth count: all species of any type (`app/src/monotype/mentor.c`, lines 686 to 697).

## 5. Rules a text can state

| Rule | Sentence | Line |
|---|---|---|
| Shiny | A Pokémon of your type that would be yours (wild, gift, legendary) gets one extra shiny roll: about 1 in 2048 instead of 1 in 4096. | `app/src/pokemon.c`, lines 891 to 893 |
| Experience | Foes above a Pokémon's level give it more, foes below give less; nothing boosts it for being early. | `app/include/config/battle.h`:19; `app/src/battle_script_commands.c`, lines 7084 to 7111 |
| Level cap | There is none; any Pokémon can reach Lv100 at any time. | `app/include/config/caps.h`, lines 14 and 15 |

The extra roll adds to Shiny Charm and chain rolls; it does not double them. I found no in-game text about it, only `docs/DESIGN.md`:84.

## 6. The game's words against the rules

| Sentence | Verdict |
|---|---|
| Den mentor: "Once you're CHAMPION, the GYM LEADERS give them for rematches" (`app/dev_scripts/monotype_boss_text.py`:537) | False: rematches open at Badge 8 (`app/data/maps/RustboroCity_Gym/scripts.inc`:6). TXT-035 |
| "That BADGE lets ANY of your POKéMON use CUT" and the HM note | True (`app/src/scrcmd.c`, lines 2322 to 2346) |
| Den sign: three Badges, beat or catch for a gift | Matches (`DEN_BADGES` 3) |
| Rematches: daily, a Bottle Cap a win, a Gold one for all eight | Matches (`app/data/scripts/monotype_trials.inc`:431 to 451); team size of six not checked |
| `docs/DESIGN.md`:85: legendary "at Lv50 before Juan" | True (corrected after the check): from the calm on the summit shows the legendary (`app/data/maps/SkyPillar_Top/scripts.inc`, lines 19 to 35), and Juan's door opens later |
| Captain Stern: you would need a POKéMON that knows DIVE (`app/data/maps/SlateportCity_Harbor/scripts.inc`:482) | Emerald's words, slightly against the rule (doubtful) |

A keyword scan of the mentor's 144 boxes showed no other false promise. A scan of the Trick House scripts found no Monotype text.

## 7. The trial of today

No new game fault among the points I read.

| Point | Verdict |
|---|---|
| Aide's "free POKéMON" against "needs three" | Misunderstanding: the gift is Petalburg's aide only, and the Next Step text names Petalburg (`app/src/monotype/data/quests.h`:43 and 47). The player asked in Rustboro |
| Briney's boat hard to find | Wayfinding; a quest step already names the cottage |
| Fairy start hard (Togepi Lv10 lost to Youngster Allen) | Balance, not a code fault |
| Team of one is thin | Balance |
| Norman shut until four Badges; rival fights without warning | Emerald's own |
| Seen-only Pokédex page empty, area dots without words | Base game behaviour (inferred) |
| "Metal Claw: FIGHTING against ROCK" | A person's words, not a fault |

## 8. The fault table of `agents/work/ideas-1/checks.md`

**Correct in the rows I rechecked, incomplete by one.** It lacks the fleeing Golisopod above. The bad article and the Den line are also in the generated `app/src/monotype/data/boss_text.h` (lines 626 and 653), so the fix is in the script, then regenerate. I found no third place for "A {T}-type", "a {W} type" or "woke the big ones". The rows for Water's mentor and the spot level comment were not rechecked.

## How it was counted
- Spot fights: a script over the 126 `battles.csv` under `agents/saved_runs/`, wild rows on the six spot maps: caught 226, won 149, ran 4, unnamed outcome 3, teleported 1, lost 1. The three unnamed are all Golisopod in Marine Cave (runs `bug-average-1-r4f`, `bug-average-2-r4e`, `bug-average-2-r4f`). Golisopod in all: 7 fights, 3 fled, 2 won, 2 caught. "Unnamed" is `MON_TELEPORTED`, which the players' tool has no word for.
- Ways out: a script compared the 126 legendary species' Gen 9 moves from Lv1 to their level, and their abilities. Trial guardians and the Den are safe: they need caught or won.
- Text scans: keywords only; they miss a claim worded otherwise.
- Nothing was built, run or replayed.

## Not answered

| Open | What would settle it |
|---|---|
| Raging Bolt's Dragon Tail really ends the spot | A unit test or a story-check scene |
| The fleeing Golisopod's body stays on the map until the room reloads (inferred) | The same scene, with a picture |
| The "cut off" Archie fight | Replay the Fairy run's state before the fight |
| Green lines on screen | Story check pictures |
| Rematch teams of six | Read or run `app/src/monotype/teams.c` |

## Ready for a ticket

**Title:** A legendary spot is lost when the wild Pokémon leaves by itself (Golisopod, Raging Bolt)

**What:** end the spot fight on such an outcome as when the player runs. No battle rule and no randomness changes.

**Files and lines:**

| File under `app/data/maps/` | Outcome tests |
|---|---|
| `app/data/maps/TerraCave_End/scripts.inc`, `app/data/maps/MarineCave_End/scripts.inc` | 48 to 50 |
| `app/data/maps/DesertRuins/scripts.inc`, `app/data/maps/AncientTomb/scripts.inc` | 72 to 74 |
| `app/data/maps/IslandCave/scripts.inc` | 105 to 107 |
| `app/data/maps/CaveOfOrigin_B1F/scripts.inc` | 42 to 44 |
| `app/data/maps/SkyPillar_Top/scripts.inc` (for safety) | 56 to 58 |

Also `app/src/monotype/data/legendary_spots.h` (lines 18, 24, 27), `app/src/battle_util.c` (lines 10334 to 10350), `app/data/battle_scripts_1.s` (lines 3265 to 3272).

**What is wrong:** the legendary is neither caught nor beaten, yet its flag is set. It never returns, and it counts towards the three "faced" for Victory Road.

**What should happen:** it flies away and is there on the next visit. Add `goto_if_eq VAR_RESULT, B_OUTCOME_MON_TELEPORTED` (and `B_OUTCOME_MON_FLED`) to the script's "ran from" label. Check that the words there fit a foe that fled.

**Expected outcome:** no legendary is lost without being caught or beaten.

**Accepted when:** after such an outcome the spot's `FLAG_DEFEATED_*` is unset and the fight can be started again.

**Repeat:** Bug, eight Badges, Marine Cave during the storm, beat Archie, start Golisopod, bring it below half without a knock-out. It flees. Leave the room: it is gone and counted.

**Check:** a step in `tests/play/story_check.py` that ends a spot fight this way and reads the flag; it fails today.

**Saves already hit:** they keep the flag; whether to give the legendary back is a question for the owner.

**Owner's yes:** not needed for the script fix (a bug fix).

**Not a new ticket:** add the two lines of part 3 to TXT-034.
