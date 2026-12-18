# Monotype Hack: Design Doc

Write ideas here in any form. Claude reads this file at the start of every session.
Move items to "Decided" once we've agreed on them, and to "Done" once they're built.

## Vision
A replayable monotype journey through a remixed Hoenn. You pick one of 18 types at the start, and the game reshapes itself around it: your starters, the wild Pokémon you find, the gym leaders who test you, your rival, a mentor of your type, and the legendary at the end. Every type should be viable, and every run should feel different.

## Pillars
1. **Every type is viable.** No type should be a joke pick or hit an impossible wall.
2. **Your type shapes the journey.** Content follows your type; it isn't just a restriction.
3. **Respect the player's time.** Strong QoL, no grinding needed, no HM slaves.
4. **Replayable.** 18 types plus variant modes, and the game remembers which types you've beaten.

Inspired by Unbound (difficulty, missions, HM system, DexNav, raids, Monotype Frontier tier) and Lazarus (reworked weak mons, new Megas, overworld encounters, randomized gym teams). Retypes and stat buffs follow proven hacks: Renegade Platinum (RP) and Polished Crystal (PC).

## Core rules
- Only Pokémon that have your type (in either slot) can be in the party. Off-type Pokémon go to the PC.
- Pre-evolutions don't count: the Pokémon's *current* type is what matters (no Azurill on a Water run).
- A party Pokémon that evolves out of your type evolves, then goes to the PC. The game warns first ("X will leave your party if it evolves") and B cancels, as in vanilla; evolution stones ask for confirmation. Exception: your last party Pokémon stays, with a message.
- Out-of-battle form changes that would drop your type are blocked: a plate, Rotom appliance or nectar can't be used ("It wouldn't match your type!"). In-battle type changes (Soak, Forecast, Megas) never affect the party rule.
- Field moves (Cut, Surf, Strength, etc.) only need the badge. Any party Pokémon can use them without knowing the move.
- Mega Evolution is the only battle gimmick. No Tera, Z-Moves or Dynamax.
- The type chart stays official (Gen 6+). Weak types are helped through stats, retypes, moves and Megas instead.

## Decided
**Earlier sessions**
- The type is picked once and can't be changed. It's built at Birch's bag on Route 101; S4 moves it into Birch's new-game speech.
- All 3 starters match the chosen type.
- The Sky Pillar legendary (Rayquaza in vanilla) is replaced by a legendary of the chosen type.
- 2 species of the chosen type are mixed into the grass on Routes 101–104, Petalburg Woods and Route 116 (25% of encounters), so they can be caught before Roxanne.

**Overhaul planning, session 1 (2026-12-11)**
- **World:** remixed Hoenn. Keep the Emerald map and story; rework encounters, trainers, gyms and QoL.
- **Difficulty:** one balanced mode (no mode select).
- **Gyms:** leaders keep their type but swap in 1–2 Pokémon picked to test *your* type.
- **Rival:** picks the type that counters yours.
- **Story:** a type mentor NPC for each type gives advice, gifts at milestones, and leads a legendary questline.
- **Availability:** at least 2 new catchable lines of your type between each pair of gyms (~16+ total).
- **Level caps:** none. Scaled EXP (already on in expansion) is the only brake on over-levelling.
- **Systems:** visible overworld encounters, DexNav, totem-style raids (no Dynamax).
- **Off-type catches:** exchange center + Pokédex rewards.
- **Weak types:** new Megas, buffs to weak species, retypes/new forms.
- **Replay:** NG+ with a record of completed types. Optional variant modes: dual-type and random type.
- **QoL:** reusable TMs + move relearner, IV/EV display + Mints/Ability Capsules, speed QoL (auto-run, fast text, big bag, PC from menu), followers.

**Overhaul planning, session 2 (2026-12-11)**: details are in the sections below.
- **Pokémon data:** BST floor for final evolutions, a list of proven retypes, a weather/terrain setter for each type, easier evolutions, Munchlax replaces Eevee.
- **Moves:** ~100 reusable TMs, a STAB guarantee rule, buffs to Rock, Bug and Ice moves.
- **Shinies:** base rate 1/4096, Shiny Charm as a reward, double odds for your type.
- **Bosses:** team sizes 3/4/4/5/5/6/6/6, Megas for the E4, Champion, rival, Wally and admins, smart-but-fair sets.
- **E4 + Champion:** tailored like gyms (theme kept, 1–2 swap-ins).
- **Legendaries:** weak types get upgraded legendaries.
- **Exchange center:** 3 off-type Pokémon for 1 on-type, from a pool that grows with badges.
- **NG+:** carries over the type record, its rewards, and the Pokédex.
- **Mentors:** 18 type specialists who reuse existing trainer sprites. They pair with the optional leaders.
- **EXP Share:** a toggleable key item (`I_EXP_SHARE_ITEM`).
- **Pokédex rewards:** every 25 caught, big milestones (100/200/300) and per-type completion.

**Mon audit, session 3 (2026-12-11)**: details are in the sections below.
- **Added types:** a type gained only by a final form reaches that type's runs through wild evolved forms and the exchange center.
- **Trapinch line** goes back to official typing. RP's Swablu line stays.
- **Starters:** balanced trios (rule and list under Starters). The Hoenn starters join the Fire, Water and Grass trios.
- **Legendary:** Lv50 (was 70), same timing. Normal gets Arceus. The Bug and Grass legendaries get +80 BST, and Diancie comes with Diancite. (S4 changed Ground and Water runs to Landorus and Palkia; see Legendaries.)
- **BST floor:** RP's full stat lines, except Shedinja, Smeargle, Ditto and Wobbuffet.
- **Megas** may add a type, never drop one.
- **Regional forms** appear in the wild.
- **Impossible evolutions** become level-ups.
- **Terrain setters:** Indeedee, Galarian Weezing and Pincurchin go in the wild.
- **Early wild mons:** Wooloo, Drowzee and Nickit replace Skitty, Ralts and Poochyena. Spoink learns Confusion at Lv1.
- **Pseudo-legends** outside Dragon's trio appear after gym 5 as rare finds.
- **Form changes** that would drop your type are blocked.

**Story planning, session 4 (2026-12-11)**: details are under Story.
- Emerald's plot and tone, with a type layer on top. Birch's type-bond study is the in-world reason for the rules.
- The type pick moves into Birch's new-game speech.
- **Rival:** picks your counter type as a friendly test, with a new final fight at Ever Grande.
- **Wally** is a mirror rival who uses your type.
- **Villains:** Magma and Aqua as in Emerald.
- **Your legendary replaces Rayquaza** in the story, shown with its overworld sprite and effects (no new art). Ground and Water runs get Landorus-Therian (no buff) and Palkia.
- **Mentor:** a scene before each rival fight.
- **Bosses:** one templated line each about your type.
- **Side content:** a small quest log.
- **Post-game:** type legendaries in 6 spots (strong regulars where a type runs out) and past champions. The Regi chambers move to post-game, and their Braille asks for two Pokémon of your type.
- **NG+:** same trainer, new type, with skippable long cutscenes.

**Balance & roadmap planning (2026-12-12)**: details under T2 Balance simulator and Roadmap.
- **Target (fair challenge):** in the sim, an average legal team wins 60–75% of boss fights, every type's best team wins 90%+, and no type's average team is under 40%.
- **Levels:** the sim tests the team at 3, 2, 1 and 0 levels below the boss ace. Targets are read at ace −2. Grinding to the ace's level must give the counter-matched type a real chance (Claude's reading: its average team reaches 40%+ there).
- **Bag items stay allowed in every battle** (vanilla). The sim has no bag, so it compares types and the real game is easier than its numbers.
- **Levers:** Claude tunes the boss side freely (levels, teams, sets, swap-ins). Wild availability, TM tiers, evolution levels, species stats and move power are proposed with data and need approval.
- **Route trainers:** not simulated. A static test flags any whose levels sit above the curve for their stretch.
- **Extra gyms and the larger map go after the Champion (Act 2)**, so Hoenn's 8-gym balance stays valid.
- **Later visuals:** new character sprites, Pokémon sprite changes and battle animations, from credited free community assets and recolors (no original art). New cutscenes beyond those in Story are not planned.

**Balance bands (2026-12-12)**: these replace the single "fair challenge" target above. All are sim numbers for an average team 2 levels below the boss ace, at a party size near the boss's.
- **Your type counters the boss:** 70–85%, never above 90%. No auto-wins.
- **Neutral:** 55–70%.
- **The boss counters you** (chosen fights, including the later rival fights): 30–45%, never below 25%. Grinding a level or two past the ace is the intended answer.
- **Early rival fights (1–2):** 55–70%; they teach the matchup.
- **Strong teams** win 85%+ everywhere; weak teams may sit at 15–30% in neutral fights.
- **Curve:** the all-type average drifts from ~70% at Roxanne to ~50% at the Champion.
- **Humans beat the sim** (potions, switching, knowledge) by a guessed 15–25 points; hand-play 3–4 fights to measure it, then shift the bands.
- **Level slope:** 6–10 points per level (measured: ~8). **Party slope:** 8–12 points per Pokémon (measured: ~11).
- **Swap-ins work both ways:** against types that counter the gym, the two swap-ins are anti-counter picks; against types the gym already counters, they are softer or neutral picks. This is the main lever to compress today's 5–100% spread.
- **Sim changes (done 2026-12-12):** level offsets from 3 below to 2 above the ace; party size sampled from one fewer to one more than the boss's.

**First gym pass (2026-12-12)**, from the vanilla baseline (17,022 battles, 8 gyms; `playtest/results/baseline-vanilla-gyms.csv`, not in git):
- **Vanilla gyms, all-type average:** Roxanne 64%, Brawly 93%, Wattson 75%, Flannery 69%, Norman 63%, Winona 49%, Tate & Liza 58%, Juan 72%. Walls: Flying 5% vs Roxanne and 12% vs Wattson, Fire 14% and Grass 16% vs Winona, Steel 15% vs Flannery. Near auto-wins: Fighting and Steel 100% vs Roxanne, Ground 99% vs Wattson, Water 99% vs Flannery, Dark 97% vs Tate & Liza.
- **Gym teams now have the decided sizes** 3/4/4/5/5/6/6/6 (aces still Lv 15/19/24/29/31/33/42/46). Added: Mienfoo (Brawly), Ponyta (Flannery), Kecleon (Norman), Swellow (Winona), Grumpig and Gardevoir (Tate & Liza), Ludicolo (Juan).
- **Brawly buffed:** 4 Pokémon with Fake Out, Knock Off, Force Palm and Low Sweep.
- **Winona softened:** Altaria has Roost instead of Dragon Dance. Altaria is Dragon/Fairy since the RP retype, so her ace is no longer a Flying type: decide in S8 whether to keep it.
- **Swap-in slots built:** a gym's first two Pokémon change with your type. How it works now is under "Gym tuning" below.
- **Overnight run:** `sh playtest/overnight.sh` (8 gyms × 18 types, 240 sampled teams, the 6 best and 6 worst refight 10 times; 51,840 battles, ~7 hours). It uses 8 emulators at low priority: 62% CPU and 2.0 battles/s measured, where 12 emulators reach 100% CPU for 2.5/s. Delete `playtest/results/sim.csv` after any rebuild that changes teams, moves or stats.
- **Overnight result** (round 1, 51,839 battles, teams 2 levels under the ace): gym averages Roxanne 38%, Brawly 58, Wattson 57, Flannery 74, Norman 56, Winona 45, Tate & Liza 34, Juan 63. Level slope 41/52/66/74/83/88% from 3 under to 2 over the ace.

**Gym tuning, rounds 2–13 (2026-12-12 and 13)** (each round's rows are in `playtest/results/r4` … `r13`, not in git). **Done:** after round 13 all 144 type × gym cells are inside 25–90% (lowest 30, highest 87) and the averages are 65/63/70/64/59/61/61/59 against targets 70/67/65/62/60/58/56/54. Class averages: counters 73%, neutral 64%, countered 50% (above its 30–45 band: the soft pairs lift it, accepted because nothing was under 25).
- **Three spare pairs per gym.** They sit in the gym's own `trainers.party` entry, after its team; `Party Size:` marks where the team ends. `sMonotypeBosses` (`src/monotype.c`) lists which types meet which pair, and `GetMonotypeBossParty` swaps them into slots 1–2. The ace never changes. Any boss with a row in that table can be tailored; the old SWAPS trainers are gone, so 9 spare trainer IDs are left.
- **One rule for all 18 types:** a type whose sim win rate is above its band meets the harder pair (the first), one below it the softer pair (the second); the third pair is whatever that gym still needs. Nothing changes on the player's side, and no type gets a special catch or buff.
- **When a gym counts as done:** with sampled teams 1–3 levels under the ace, no type is outside 25–90%, the gym's average is within 6 points of its target (70/67/65/62/60/58/56/54), and over all gyms the class averages sit at about 70–85 (your type counters the gym), 55–70 (neutral) and 30–45 (it counters you).
- **Every gym Pokémon has the gym's type.** Altaria is Dragon/Fairy, so Winona's ace is Swellow (Lv33, Brave Bird: her TM).
- **Every boss move is one its Pokémon can learn:** `python3 playtest/check_sets.py` lists the ones that aren't. Levels are not checked (vanilla bosses ignore them too).
- **What the rounds taught:**
  - Moves that waste the AI's turn (Howl, Leer, Tail Whip, Sonic Boom, Sunny Day) are the gentlest way to soften a team. Taking them off Wattson dropped Steel from 50% to 13%.
  - Rock Tomb on Roxanne's Geodude is worth about 25 points and is what walls Flying.
  - Amaura's Refrigerate turns Take Down into a 108-power Ice STAB. It brings the neutral types into their band, but Dragon won 17% until it got a pair without Amaura.
  - Brave Bird on Winona's Swellow moves the gym's average by about 20 points compared with Aerial Ace.
  - Archen is a cliff, because Defeatist halves its attacks under half HP: against Roxanne's hard pair, Fighting won 92% with it at Lv10 and 22% at Lv13 (Wing Attack). Lv11 gave Steel 92%, and a Solrock in its place gave Rock 15%. It sits at Lv12 (Fighting 65%, Steel 85%).
  - A pair with no attack that hurts the type (Winona's Swablu with Round and Wingull with Water Gun, against Grass) is the softest lever there is.
  - Tune a gym's own team to the neutral band first, then fix the outliers with the pairs.
  - The sim's "stab" and "random" movesets pull every average down; the "coverage" sets are closest to a real player.
- **Tools:** `python3 playtest/gym_round.py ROUND.py` applies a round (teams, pairs, type lists); `python3 playtest/bands.py CSV…` prints every type × boss against the bands; `uv run playtest/boss_teams.py TYPE…` shows the teams the game really builds; `python3 playtest/showcase_data.py CSV… > showcase/data.js` regenerates the showcase's data.

**P5 decisions (2026-12-13).** The user asked for P5 to go ahead without planning questions, so these were decided for them; all are boss-side and easy to change:
- **User decisions, 2026-12-13:** keep the type-based level shifts (−8 to +4) for the rival, Wally and the League; the League's sim floor is **40%** for every type against each member, not 50% (target about 57%), because the sim's player has no healing items and never switches; P6 starts with the type pick in Birch's intro and the 18 mentors (Claude writes the dialogue, the user edits); commit **and push to origin** after each chunk that passes its tests.
- **User decision, 2026-12-14:** the rival should be harder: his win rate may go down to 30%. Route 110, Route 119, Lilycove and Ever Grande now target 40% (band 30–55); Route 103 and Rustboro stay lessons (90, 62).
- **P6 step 1, built 2026-12-14:**
  - **Type pick in Birch's speech** (`src/main_menu.c`, after the name): an 18-type list; `NewGameInitData` stores it in `VAR_MONOTYPE`. The Route 101 menu stays as a fallback when the variable is empty (old saves, the smoke test's save).
  - **Mentors** (`src/monotype_mentor.c`, `data/scripts/monotype_mentor.inc`): one per type (Whitney, Chuck, Falkner, Janine, Clay, Brock, Bugsy, Morty, Jasmine, Blaine, Misty, Erika, Lt. Surge, Sabrina, Pryce, Clair, Karen, Valerie), on existing overworld sprites. They wait in a Pokémon Center before each rival fight: Oldale (gift: early STAB TM), Rustboro after badge 1 (the type's held item), Slateport after badge 2 (75+ STAB TM), Mauville after badge 5 and Lilycove after badge 6 (TMs that beat the rival's type), Ever Grande after badge 8 (3 Full Restores). `VAR_MONOTYPE_MENTOR` counts scenes seen. Ground has no learnable TM against Water, so it gets Rock Slide and Swords Dance.
  - Still open in P6: mentors as optional leaders, Genesect/Zarude buffs.
- **P5 result, 2026-12-14** (confirmation sim, n=30 per type, test player without healing or switching):
  - **League:** Sidney 66, Phoebe 71, Glacia 68, Drake 69, Wallace 70; the lowest of the 90 cells is 47% (floor 40).
  - **Rival:** Rustboro 63, Route 110 50, Route 119 43, Lilycove 48, Ever Grande 40; every cell is 27–80%. Wally: Mauville 71 (Fighting 100 and Normal 97: one level higher drops them to 43 and 30, so they stay easy), Victory Road 59.
  - **Evolution cliffs:** one rival level can flip a cell between about 0% and 80%. `rival_shift.py` now counts a miss below the band double, so such cells stop on the easy side.
  - **Magma and Aqua** (n=20): Maxie Chimney 77, Shelly Weather Institute 78, Matt 82, Tabitha Hideout 79, Shelly Seafloor 84, Archie 80; lowest cell 35%. Easier than the 72 target and left there: they are story fights with one fixed team for all types.
  - **Tightened 2026-12-14:** a fifth Pokémon for the four latest fights: Matt a Lv37 Wailmer, Shelly (Seafloor) a Lv43 Whiscash, Archie a Lv40 Whiscash, Tabitha (Hideout) a Lv37 Cacturne. Sim (`vl-g`, `vl-h`, `vl-i`; only 11 teams a cell, so ±15): Matt 74, Tabitha 68, Shelly 74, Archie 69; lowest cells 27% (Grass against Tabitha), the rest 36% or more. Maxie (Chimney) 77 and Shelly (Weather Institute) 78 are unchanged: each has a 35% cell already. A Whiscash on Matt left him at 64% with Fire, Rock, Psychic and Dragon near 27%. Levels are no lever here: the sim sets the player's levels from the ace's.
  - `sh playtest/tune_loop.sh ROUNDS TAG` runs sim, shift and rebuild unattended (inside tmux; 8 emulators is about 63% CPU, the user's limit is 70%).
- **Story decisions, 2026-12-14 (user chose from options; research: Unbound is praised for trackable quests and criticised for fetch quests, Emerald's Rayquaza is called a deus ex machina because you only meet it):**
  - **Legendary questline = three trials.** The mentor sends you to 3 existing Hoenn places that fit your type (from a shared pool of about 14, mixed differently per type). They open after badges 3, 5 and 7, near the story's path, and are **required**: Sootopolis can't be saved without all three.
  - **Each trial:** a guardian Pokémon of your type, totem style (higher level, boosted stats). Beat or catch it; catching it is the reward of a rare team member.
  - **Relics are useful gear:** trial 1 a strong held item for the type, trial 2 the type's Mega Stone (or a power item where no Mega fits), trial 3 the item that calls the legendary.
  - **Mentors talk true to character** (Whitney bubbly and a sore loser, Surge a loud soldier, Sabrina cold, Karen blunt…), 4–6 text boxes a scene.
  - **Rival = a real rival:** competitive and a bit cocky, wants the title too, gloats on a win; no villainy.
  - **Boss lines:** every boss has 3 lines in their own voice by matchup (you have the advantage, even, they do); the Champion, the rival and Wally get a custom line for each of the 18 types.
  - **Build order:** questline, mentor dialogue, boss lines, then tighten Magma and Aqua.
- **Legendary questline, built 2026-12-14** (`src/monotype_trials.c`, `data/scripts/monotype_trials.inc`, `VAR_MONOTYPE_TRIALS`):
  - Trials open after badges 3, 5 and 7. The mentor phones (`pokenavcall`) after Wattson, Norman and Tate & Liza, or right after a trial if the next is already open, and names the place and the guardian.
  - Guardians are Lv25, 36 and 46 with totem boosts (+1 Def/Sp. Def; then also +1 Atk/Sp. Atk; then all five). Beaten or caught, the guardian joins you. Running leaves it there.
  - Relics: the type's Plate (Normal: a Silk Scarf), then the second guardian's own Mega Stone plus the Mega Ring, then the Poké Flute. The Sky Pillar summit stays silent without all three trials.
  - Sites and guardians (type: trial 1 / 2 / 3):
    - Normal: Route 117 Furfrou / Route 120 Kangaskhan / Mossdeep Snorlax
    - Fighting: Granite Cave Hawlucha / Route 111 Lucario / Magma Hideout Kommo-o
    - Flying: Mt. Chimney Skarmory / Route 119 Pidgeot / Pacifidlog Togekiss
    - Poison: Petalburg Woods Toxicroak / Abandoned Ship Gengar / Seafloor Cavern Dragalge
    - Ground: Rusturf Tunnel Mudsdale / Route 111 Steelix / Magma Hideout Garchomp
    - Rock: Granite Cave Lycanroc / Route 111 Aerodactyl / Shoal Cave Tyranitar
    - Bug: Petalburg Woods Scyther / Route 119 Heracross / Mossdeep Volcarona
    - Ghost: Granite Cave Mimikyu / Mt. Pyre Gengar / Shoal Cave Dragapult
    - Steel: Rusturf Tunnel Klefki / New Mauville Aggron / Mossdeep Metagross
    - Fire: Fiery Path Talonflame / Scorched Slab Charizard (Y) / Magma Hideout Volcarona
    - Water: Meteor Falls Azumarill / Abandoned Ship Blastoise / Seafloor Cavern Greninja
    - Grass: Petalburg Woods Breloom / Route 119 Venusaur / Route 120 Serperior
    - Electric: Route 110 Rotom / New Mauville Ampharos / Mossdeep Magnezone
    - Psychic: Meteor Falls Espeon / Mt. Pyre Alakazam / Mossdeep Reuniclus
    - Ice: Meteor Falls Glaceon / Mt. Pyre Abomasnow / Shoal Cave Baxcalibur
    - Dragon: Meteor Falls Dragonair / Mt. Pyre Garchomp / Pacifidlog Dragapult
    - Dark: Rusturf Tunnel Zoroark / Abandoned Ship Houndoom / Seafloor Cavern Hydreigon
    - Fairy: Route 117 Togetic / Route 120 Gardevoir / Shoal Cave Togekiss
  - Rule (tested): no guardian is immune to its own type's attacks by typing or ability (Houndoom's Flash Fire stalled a Fire run; Altaria is Dragon/Fairy here).
  - **Open:** the player's Mega Stone from badge 5 and the three strong free Pokémon are **not in the balance sim yet**: gyms 6–8 and the League were tuned without them (user, 2026-12-14: leave it, more balance runs come later). The quest log repeats the mentor's call.
- **Story dialogue, built 2026-12-14:**
  - **Mentors speak in character:** six scenes each, 108 in all, written in `dev_scripts/monotype_mentor_text.py` (run it to regenerate `src/data/monotype_mentor_text.h`). Each scene names the gift, the rival's counter type and, in Lilycove, the type's legendary.
  - **The rival is a real rival:** competitive, a bit cocky, after the Champion's seat, a sore but honest loser. All their lines in the six fight maps are rewritten (same words for May and Brendan).
  - **Boss lines:** just before the battle, 17 bosses (8 Gym Leaders, the Elite Four, Maxie, Archie, Tabitha, Shelly, Matt) say one of three lines by matchup (your type has the edge, neither, theirs has), with your type's name in it. Wallace, the rival in Rustboro (their first counter team) and Wally on Victory Road have one line per type. Text in `dev_scripts/monotype_boss_text.py`, code in `src/monotype_lines.c`, hooked in `data/scripts/trainer_battle.inc` (`EventScript_MonotypeBossLine`, uses `VAR_0x800B`).
  - **Starter screen:** the Pokémon in the ball under the hand is drawn in a free corner of the grass (`sStarterHoverCoords` in `src/starter_choose.c`).
  - **Engine fix (upstream bug):** a two-turn move stopped on its second turn by confusion, a flinch or sleep kept its charge, hit at once the next time, then locked the user into "used -!" for the rest of the battle. `CancelMultiTurnMoves` now clears the charge turn; test in `test/battle/two_turn_interrupted.c`.
  - **`uv run playtest/story_check.py`** (about 10 minutes for all 18 types) plays, per type, the six mentor scenes, the three trials, the eight rival and Wally fights and all 21 bosses in the emulator, checks each scene ended and gave its reward and that the type line came up, and writes one sheet of every text box to `playtest/results/story/TYPE.png`. All 18 types pass. Its Pokémon can't lose (it tests scenes, not balance). The guardian spots were all looked at; Route 119's moved out of the long grass. Shoal Cave's guardian stands in shallow water at high tide and is still reachable.
  - **Your legendary in the Rayquaza scenes:** it sleeps on the Sky Pillar (`OBJ_EVENT_GFX_VAR_1`), flies off with its own cry, and arrives over Sootopolis as its sprite; the drawn cutscene plays only when the legendary is Rayquaza (Dragon runs), which also keeps its big sprite. Wallace (Cave of Origin, Sky Pillar), Steven and the "flew off" text name the legendary (`BufferMonotypeLegendary`), and Wallace now mentions the three trials. No white flash: a `fadescreen` from white leaves the storm's colors wrong, so the scene returns to the field the way the drawn one does (`ReloadFieldForMonotypeLegendary`).
  - The story check also plays the summit before the third trial (nothing answers), the waking scene, Sootopolis and the Lv50 battle, and checks the mentor's phone call after Wattson, Norman and Tate & Liza.
  - **Sootopolis arrival, second version (2026-12-15):** no black screen. The legendary slides down out of the storm, cries, Groudon and Kyogre back away one step and blink out, the rain stops, it cries again and flies off. Screen fades are avoided on purpose: under the storm both a white and a black fade came back too dark.
  - **Quest log, built 2026-12-15:** QUESTS in the start menu, from the first Pokémon on. It takes EXIT's row (the menu holds nine entries; B closes it). A scrolling list, open entries first and finished ones ("- Done") below; A shows what to do next. Titles are written like item names (Next Step, Mentor Blaine, Three Trials, Harbor Mail). Three entries are always there: the next Gym, where the mentor waits or which badge they wait for, and the open trial's guardian and place (the way to hear the mentor's call again). **Side quests are collected, as in Unbound:** an entry is added, with a chime and "Added to QUESTS: name", the first time its NPC asks (`startquest QUEST_…` in their script; ids in `include/constants/monotype_quests.h`, flags `FLAG_QUEST_*`). Eleven so far, all vanilla errands: Rusturf Tunnel (Wanda or her boyfriend), Lost Glasses (Route 116), Seashore House, Trick House, Harbor Mail (Mauville), Cozmo's Meteorite (after the Meteor Falls scene), Wattson's Favor, Winstrate Family, Wingull's Letter (Fortree), Stern's Scanner (appears when the Scanner is picked up) and Shell Bell. Some have a second text halfway. Code at the end of `src/monotype_mentor.c`, list in `data/scripts/monotype_quests.inc`; tests check every text in every state fits the box and that a side quest is hidden until given; the story check talks to two quest givers and reads five entries. **Open:** new quests with their own NPCs and rewards (none yet: every quest is an errand the game already had).
  - **Rewards in the log (user, 2026-12-15: one place to look, and quests should say where to collect):** an entry whose reward can be collected reads "Visit X in Y for your reward", gets "- Reward" after its title and is listed first. That covers the Seashore House, Cozmo's Meteorite, Wattson's Favor (generator off), Wingull's Letter, Stern's Scanner, the Shell Bell (four salt and four shells in the Bag), the Winstrates (all four beaten) and the four type quests (the party shows what was asked). The rest pay on the spot. **Pokédex** is a fourth fixed entry once the player has the Pokédex: kinds caught, the next reward and its number; Prof. Birch hands rewards over when talked to (lab, Route 101 or 103: the entry says where he is today), one per 25 kinds caught up to 300 (`sDexRewards` in `src/monotype_mentor.c`, `VAR_MONOTYPE_DEX_REWARDS`): Rare Candy, Adamant Mint, 2 Rare Candy, Ability Patch (100), Modest Mint, 2 Rare Candy, Jolly Mint, Ability Patch (200), Timid Mint, 3 Rare Candy, PP Max, Shiny Charm (300). Not built: a reward for catching every species of a type.
  - **Story pass, decided by the user 2026-12-15** (the main line stays Emerald's; these fix fan complaints):
    - **Wally:** two more short meetings between Mauville and Victory Road, with lines about your type.
    - **Villains:** Maxie and Archie are "wrong but sincere": clearer reasons, they argue with you, and a short apology scene after Sootopolis. Events stay the same.
    - **Gym Leaders in the crisis:** a few leaders and your mentor hold the line in Sootopolis while you climb the Sky Pillar.
    - **Norman and Mom:** a few lines after key badges and after the League, about your type.
    - **Steven:** left as he is. Wallace stays Champion.
    - **Type in ordinary dialogue:** key people (Mom, Birch, Norman, Scott, Wally, Wallace, the first Nurse) and one townsperson in each of the 16 towns. Not route trainers.
    - **After the League:** a short epilogue: a last mentor scene at home and rematches with the rival and Wally. No mentor boss fights.
    - **New quests:** three or four small quests that change by your type, from new NPCs; rewards are ordinary items the game already gives.
    - **Pacing:** forced tutorials get an "I already know" choice. Scott and the villain detours stay.
  - **Story pass, built 2026-12-15:**
    - **`typeline LINE_…`** (script command, `src/monotype_lines.c`) makes the person talking say a line about the player's type; the lines are `STORY` in `dev_scripts/monotype_boss_text.py`: one line, three by matchup against a type (a town's Gym), or one per type. `{T}` is the type, `{M}` the mentor, `{W}` a type that beats `{T}`. Speakers: Mom (one per type before Dad's badge, then one after it and one as Champion, once a visit), Birch (with the Pokédex), Norman (waiting, beaten, Champion), Scott (Petalburg), the first Nurse (`FLAG_NURSE_SAW_TYPE`), and one townsperson in each of the 16 towns (Sootopolis's and Ever Grande's are in the Pokémon Center).
    - **Wally:** a type line in Wanda's house, then he rests in the Fortree Center and later in Mossdeep's until talked to (`data/scripts/monotype_story.inc`, `FLAG_MET_WALLY_*`). No new battles.
    - **Maxie and Archie:** `SCENES` in the same generator rewrites their speeches in the Oceanic Museum, on Mt. Chimney, in the Magma Hideout, the Seafloor Cavern and Sootopolis. At Mt. Pyre, where Emerald had Maxie say "…", both now apologise.
    - **Sootopolis:** Norman, Winona, Flannery, Wattson (lower east shore) and the mentor (outside the Pokémon Center) stand there from the Seafloor Cavern until the legendary has calmed the two (`FLAG_HIDE_SOOTOPOLIS_CITY_LEADERS`). East shore on purpose: the west shore, with the crowd, Steven and both legendaries in view, would pass the 16 objects the game can show.
    - **Epilogue:** after the League the mentor stands between the two houses in Littleroot and says goodbye once (one line per mentor); the rival in Birch's lab offers a rematch with the League-door team, as often as wanted. Wally's rematch on Victory Road was already Emerald's.
    - **Type quests:** four new people at (12,5) in the Rustboro, Mauville, Lilycove and Mossdeep Centers: three different Pokémon of your type (5 Great Balls), a damaging move of another type (5 Sitrus Berries), a Pokémon at Lv40 (5 Lum Berries), six different in the party (a Nugget). `CheckMonotypeTypeQuest` reads the party.
    - **Lesson skip:** before Wally's catching demo the game asks whether to watch.
    - `story_check.py` scene `p` plays all of it for every type.
    - **Not done:** Wallace has no new line (his Champion line and Cave of Origin talk already name the type and the legendary). The rival's rematch reuses the League-door team at its old levels.
  - **Open:** Wallace's Cave of Origin talk is not in the story check (text only). Mentor boxes are wrapped for the worst case (a 7-letter name), so some lines break early.
- **The League is fought in a row,** so no type may win less than 50% against any of the five (average about 65%). The sim's player gains about a level a fight whatever the League's own levels are: 47–49 against Sidney, then 48–50, 49–51, 50–52, and 52–54 against Wallace (`sLeagueLevels` in `src/monotype_sim.c`; for a gym the player is still sampled under the ace). That makes the League's levels a lever. The Elite Four's aces are all Lv50 and the Champion's Lv52 (vanilla 49/51/53/55/58), with the rest of each team 3–5 levels lower.
- **League teams:** 5 Pokémon each and 6 for Wallace, no repeated species, built like the gyms: IVs of 31 but no EVs or natures, only the ace holds an item (its Mega Stone), one Full Restore, STAB-first sets, three spare pairs, and the Mega last (`Ace Pokemon` AI flag): Absol, Banette, Glalie, Salamence, Gyarados. What the sims taught: with full EVs and natures every type lost 88–100%; without them but with an item on every Pokémon, two Full Restores and aces 1–3 levels over the player, Sidney was at 45% and the other four at 4–17%. The losses came with one Pokémon left on the League's side: a Mega above the player's level sweeps a sim team (Mega Salamence 2HKOs everything and takes five neutral hits).
- **League level shifts.** Pairs change two Pokémon out of five, and the Mega decides the fight, so pairs alone left cells like Psychic against Sidney (25%) and Phoebe (15%). The League therefore also uses the rival's rule: `sLeagueLevelShifts` (`src/monotype.c`) moves a member's whole team by −8 to +4 levels for each type, placed by sim win rate with `playtest/rival_shift.py` (target 67%, Champion 65%). Pairs are placed first (90% or more: the harder pair; 30% or less: the softer), then the levels. `CreateNPCTrainerPartyFromTrainer` applies the shift; gyms have none.
- **The rival and Wally have no fixed teams.** `src/monotype_teams.c` builds them from the tables a player of that type catches from (the same code builds the simulator's player), so they exist for all 18 types with no data. The team grows from fight to fight: each fight repeats the earlier fights' picks, then adds new ones from what could be caught by then. The seed is the save file's trainer ID. The lead (the rival's starter, or Wally's Petalburg catch from the S7 list) is 2 levels above the rest, holds the type's item and comes out last.
- **Generated Pokémon must be barred from Dynamax and Tera** like every trainer's (`BLOCK_AI_DYNAMAX`, Tera type `TYPE_MYSTERY`). The first rival sim was lost 97% of the time on Route 103 because the AI Dynamaxed the rival's starter; a test now checks it.
- **The rival's last fight is built:** they stand in front of the League door at Ever Grande, heal your party, fight with 6 Pokémon and a Mega Stone, then walk inside (`FLAG_HIDE_EVER_GRANDE_CITY_RIVAL`, trainers `BRENDAN/MAY_EVER_GRANDE`). The Mega Stone goes to the ace if its species has one, otherwise to the last teammate that has one; Wally's Victory Road team gets one the same way.
- **The fights before the second badge are lessons** (Route 103, Rustboro): the rival's Pokémon know only what they learned by level and hold nothing. From Route 110 on they use TM moves and items like a player would. On Route 103 the starter also holds back every attack that is super effective against your type, even if that leaves it none: with them Fire won 10% of that fight in the sim, and an Abra whose only attack was Confusion beat Poison 3 times in 4.
- **Rival and Wally level shifts.** The rival's type beats yours, and how badly depends on the type: in the first sim Rock won 80% on Route 110 and Flying, Steel, Grass and Water 0–3%. So `sRivalLevelShifts` and `sWallyLevelShifts` (`src/monotype_teams.c`) move their levels by −8 to +4 for each type and fight. It is the gyms' swap-pair rule again, one rule for all 18 types: `python3 playtest/rival_shift.py CSV…` places every cell by that type's sim win rate. Targets: Rustboro 62%, the later rival fights 50%, Wally 70% at Mauville and 55% on Victory Road. The picks don't change with the shift, only levels (and so evolutions and moves).
- **The sim's party size against the rival and Wally** is what the gym sims assume at that point (2–4 at Rustboro, 3–5 before Wattson, 4–6 before Winona, 5–6 after), not the rival's own size ±1.
- **Tested in the emulator (2026-12-13):** the Ever Grande scene from the first line to the rival leaving the doorway, and a loss (white-out, rival still there). Not tested by hand: May's and Brendan's lines for a female player.
- **Rival types:** Normal→Fighting, Fighting→Fairy, Flying→Electric, Poison→Psychic, Ground→Water, Rock→Steel, Bug→Flying, Ghost→Dark, Steel→Fire, Fire→Rock, Water→Grass, Grass→Bug, Electric→Ground, Psychic→Ghost, Ice→Steel, Dragon→Ice, Dark→Fighting, Fairy→Poison.
- **Team Magma and Aqua** get real boss teams of 4 (Numel/Camerupt, Koffing/Weezing, Zubat line, Poochyena line; Carvanha/Sharpedo, Grimer/Muk), levelled just under the next gym's ace. Archie has Mega Sharpedo. Target: about 72%, easier than a gym.
- **Not changed:** wild availability, TM tiers, evolution levels, stats and move power still need the user's approval (a Gligar-for-Pidove swap for Flying was turned down).

## Pokémon data
**Code:** species live in `src/data/pokemon/species_info/gen_N_families.h` (`.types = MON_TYPES(...)`, `.baseHP`, `.abilities`, `.evolutions`). After any change, run `make check`: `test/monotype.c` verifies every type table.

### Retype rule
- **Adding a type to the final evolution is safe**, because nobody evolves out of your type.
- **If a retype removes a type, the whole line changes together**, so evolving never knocks a Pokémon out of your party.
- **A type gained only by the final form** (e.g. Ninetales Fire/Fairy) can't be raised on that type's run, because pre-evolutions don't count. Those runs get the evolved form from wild tables (at evolved levels, in later segments) and the exchange center. Vanilla already does this with wild Golduck and Gyarados.
- **Megas may add a type but never drop one.**
  - An official Mega that only adds a type keeps it: Mega Pinsir Bug/Flying, Mega Audino Normal/Fairy.
  - A Mega that would drop one of its base's types keeps the base's types instead: Mega Gyarados Water/Flying, Mega Aggron Steel/Rock, Mega Glalie Ice/Rock, Mega Feraligatr Water/Dark, Mega Charizard Y Fire/Dragon, Mega Blastoise Water/Steel, Mega Barbaracle Rock/Water, Mega Golisopod Bug/Water, Mega Staraptor Normal/Flying, Mega Garchomp Z Dragon/Ground (S5: kept for now; the alternative was official Mega types, with Mega Evolution blocked only when it drops your run's type).

### Retypes (decided; precedent in brackets)
**Starter finals**
- Meganium Grass/Fairy [PC; official Mega Meganium matches]
- Typhlosion Fire/Ground [PC]
- Feraligatr Water/Dark [PC, RP]
- Charizard Fire/Dragon [PC, RP]
- Blastoise Water/Steel [PC]
- Sceptile Grass/Dragon [RP; official Mega Sceptile matches]

**Final evolution gains a type**
- Milotic Water/Fairy [RP]
- Glalie Ice/Rock [RP]
- Lopunny Normal/Fighting [RP; official Mega Lopunny matches]
- Ampharos Electric/Dragon [PC, RP; official Mega Ampharos matches]
- Ninetales Fire/Fairy [RP; PC uses Fire/Ghost]
- Luxray Electric/Dark [RP]
- Golduck Water/Psychic [PC, RP]
- Butterfree Bug/Psychic [PC]
- Electivire Electric/Fighting [PC, RP]
- Magmortar Fire/Fighting [PC]
- Rapidash Fire/Fairy [PC]
- Bellossom Grass/Fairy [PC]
- Politoed Water/Grass [PC]

**Single-stage Pokémon**
- Volbeat Bug/Electric [RP]
- Illumise Bug/Fairy [RP]
- Seviper Poison/Dark [RP]
- Luvdisc Water/Fairy [RP]
- Farfetch'd Fighting/Flying [RP]

**Whole lines**
- Masquerain Bug/Water [RP]. Fixes Surskit (Bug/Water) evolving out of Water.
- Swablu Fairy/Flying → Altaria Dragon/Fairy [RP; official Mega Altaria matches]. Flying runs lose Swablu at Lv35, just as vanilla Normal runs do.
- Misdreavus and Mismagius Ghost/Fairy [RP]
- Hoothoot and Noctowl Ghost/Flying [PC typing, applied to the whole line; RP uses Psychic/Flying]
- Ledyba and Ledian Bug/Fighting [PC typing, applied to the whole line]
- Spinarak and Ariados Bug/Dark [PC typing, applied to the whole line]
- Dunsparce and Dudunsparce Normal/Ground [PC for Dunsparce. PC's Dudunsparce is Normal/Dragon, which would drop Ground on evolving, so we keep Ground for the whole line.]

**Rejected**
- RP's Trapinch Bug/Ground → Vibrava/Flygon Bug/Dragon. It drops Ground at Lv35, which vanilla doesn't. The line stays official (Ground → Ground/Dragon), but RP's Vibrava/Flygon stats and abilities are kept.

**Knock-on effects for our tables**
- Hoothoot (a Flying early mon) now also counts for Ghost.
- Surskit stays Water when it evolves.
- Swablu becomes an early Fairy option.
- Every "final evolution gains a type" retype needs its evolved form placed for the gained type (see Retype rule). Golduck is already wild in vanilla Hoenn.

### Base stats
- **BST floor:** every final form that appears in the game gets at least 450 BST.
  - Copy RP's **whole** stat line, not just its biggest changes. Partial copies left Beautifly, Dustox, Mawile and Luvdisc under 450.
  - With no precedent, add the missing points to the Pokémon's best stats: Dugtrio (425, +25 over Atk/Spe) and Liepard (446, +4 Spe).
  - Exempt (they rely on gimmicks): Shedinja, Smeargle, Ditto, Wobbuffet.
- **RP stat lines to copy** (BST after):
  - Butterfree: Def 45, SpA 110, SpD 100, Spe 90 (450)
  - Beedrill: Atk 115, SpA 40, SpD 95, Spe 95 (450)
  - Beautifly: Def 60, SpA 125, SpD 60, Spe 75 (450)
  - Dustox: Def 75, SpA 75, SpD 115, Spe 75 (450)
  - Ledian: HP 65, Atk 105, SpA 35 (450)
  - Ariados: Atk 110, SpA 50, Spe 80 (450)
  - Volbeat: Atk 33, SpA 107, Spe 100 (465)
  - Illumise: Atk 33, Def 85, SpA 97, Spe 100 (450)
  - Masquerain: Atk 50, Def 50, SpA 110, SpD 100, Spe 100 (480)
  - Delibird: Atk 85, Def 50, SpA 110, SpD 50, Spe 110 (450)
  - Furret: HP 95, Atk 85, Spe 105 (~450)
  - Linoone: HP 85, Atk 85, Spe 110, Def/SpD per RP (450)
  - Delcatty: Atk 95, SpA 85, Spe 95 (465)
  - Wigglytuff: Atk 80, Def 55, SpA 95, SpD 60, Spe 55 (485)
  - Kecleon: Atk 100 (450)
  - Spinda: all stats 75 (450)
  - Farfetch'd: HP 55, Atk 110, Def 60, Spe 110, SpA/SpD per RP (450)
  - Arbok: Atk 110, Def 70, SpA 55 (455)
  - Sunflora: HP 85, Atk 55, Def 85, SpA 125, SpD 95 (475)
  - Azumarill: HP 110, SpA 80 (450)
  - Quagsire: Atk 95, Def 95 (450)
  - Pelipper: Def 110, SpD 80 (460)
  - Luvdisc: 50/30/75/95/75/125 (450)
  - Corsola: Atk 45, Def 115, SpA 90, SpD 115 (465)
  - Magcargo: Def 150, SpA 110, SpD 100 (500)
  - Plusle: Def 50, SpA 95, SpD 85, Spe 110 (450)
  - Minun: Atk 50, SpA 85, SpD 95, Spe 110 (450)
  - Mawile: Atk 95, Def 115, SpD 85 (450)
  - Sableye: Atk 85, Def 95, SpA 85, SpD 85 (450)
  - Mightyena: Atk 110, Spe 95 (465); Poochyena: Atk 75, Spe 65
  - Glalie: Atk 110, Def 110, SpA 60, SpD 60 (500)
  - Banette: Atk 125, SpA 93 (475)
  - Absol: SpA 85, Spe 85 (485)
  - Tropius: 110/95/95/95/95/45 (535)
  - Vibrava: 60/80/55/90/55/70 (410); Flygon: 90/110/85/130/85/100 (600)
- **PC stat line:** Marowak Spe 70 (450).
- **Dropped:** RP's Dunsparce buff. It assumed Dunsparce was a final form, but Dudunsparce (520) now is.

### Abilities
- **A weather or terrain setter for every type that has one**, on an obtainable line of that type. All are official:
  - Sun (Fire): Drought on Torkoal (wild in Fiery Path); Vulpix and Ninetales have it as a hidden ability.
  - Rain (Water): Drizzle on Pelipper (Wingull lacks it); Politoed has it as a hidden ability.
  - Sand (Rock): Sand Stream on Gigalith (from Roggenrola, the Rock early mon) and Tyranitar.
  - Sand (Ground): Sand Stream on Hippopotas (a Ground starter; also place it in the wild) or Dunsparce [PC, hidden ability].
  - Snow (Ice): Snow Warning on Snover/Abomasnow.
  - Grassy Terrain (Grass): Grassy Surge, the Grookey line's hidden ability.
  - Psychic Terrain: Indeedee (hidden ability), placed in the wild for Psychic runs.
  - Misty Terrain: Galarian Weezing (Poison/Fairy, hidden ability), placed for Fairy and Poison runs.
  - Electric Terrain: Pincurchin (hidden ability), placed for Electric runs.
  - DexNav finds hidden abilities.
- **Proven ability changes to copy:**
  - Abra: Magic Guard [RP]
  - Magnemite line: Levitate [PC]
  - Treecko line: Unburden [RP]
  - Torchic line: Speed Boost [RP]
  - Azurill: Huge Power [RP]
  - Mawile: Huge Power/Intimidate [RP]
  - Swablu line: Cloud Nine/Natural Cure [RP]
  - Glalie: Levitate/Ice Body [RP]
  - Vibrava/Flygon: Compound Eyes/Levitate [RP]
  - Kangaskhan: Parental Bond [PC]
  - Shuckle: Solid Rock [PC]

### Evolutions
**Decided in S5 (2026-12-11).** Levels are a first pass; T2 win rates may move them.
- **Late evolutions:** final forms by ~Lv45; starter lines by ~Lv36–40.
  - Starters: Mienshao 50→36, Volcarona 59→40, Lampent 41→20 (Chandelure: Dusk Stone), Hattrem 32→18 and Hatterene 42→36, Duosion 32→18 and Reuniclus 41→36, Glalie 42→36, Sealeo 32→20 and Walrein 44→38, Dragonite 55→45, Salamence 50→45, Haxorus 48→45.
  - Pseudo-legends: Garchomp 48→45, Tyranitar 55→45, Baxcalibur 54→45, Zweilous 50→35 and Hydreigon 64→45, Drakloak 50→35 and Dragapult 60→45, Sliggoo 40→30 and Goodra 50→45 (no rain needed).
  - Others: Noivern 48→40, Klang 38→30 and Klinklang 49→40, Bisharp 52→38, Braviary 54→40, Mandibuzz 54→40, Vanilluxe 47→40, Dragalge 48→40.
  - Already ≤45, unchanged: Metagross 45, Kommo-o 45, Flygon 45, Golurk 43, Aggron and Rhydon 42.
- **Trade evolutions** (no link trading):
  - Plain trades become levels: Alakazam 36, Gengar 36, Machamp 38, Golem 38, Conkeldurr 38, Gigalith 38, Trevenant 30, Gourgeist 30. The Linking Cord still works.
  - Held-item trades already work by using the item (expansion): Steelix and Scizor (Metal Coat), Politoed and Slowking (King's Rock), Kingdra, Rhyperior, Electivire, Magmortar, Porygon2, Porygon-Z, Milotic (also Beauty), Dusknoir, Huntail, Gorebyss, Aromatisse, Slurpuff.
  - Karrablast and Shelmet: level up with the other in the party (both are Bug).
- **Item and friendship evolutions are easier:**
  - Stones are sold earlier.
  - Friendship: already the Gen 8 threshold (160, `P_FRIENDSHIP_EVO_THRESHOLD`).
  - Time of day is dropped where there's only one result: Lucario, Roselia, Chimecho, Chansey, Gliscor, Weavile, Tyrantrum, Aurorus, Gumshoos, Lurantis, Frosmoth, Houndstone, Ursaluna. It stays where it picks the form: Espeon/Umbreon, Lycanroc.
  - Magnezone, Probopass and Vikavolt already also evolve with a Thunder Stone.
- **Impossible evolutions become level-ups:**
  - Party conditions that the party lock breaks: Mantine Lv20 (needed Remoraid in the party) and Pangoro Lv32 (needed a Dark type).
  - Methods that need content we don't have: Kingambit Lv45 (beat 3 Bisharp holding Leader's Crest), Gholdengo Lv40 (999 Gimmighoul Coins), Runerigus Lv34 (the tablet).
  - Kubfu: expansion already evolves it with the Scroll of Darkness or Scroll of Waters as items. Give both; the player picks the form.
  - Battle-counter methods stay, because expansion tracks them: Annihilape and Wyrdeer (use a move 20 times), Basculegion (recoil damage), Sirfetch'd (3 crits).
  - Check that Alcremie's spin evolution works before placing Milcery.
- **Region-locked evolutions** only happen in their home region (Alolan Raichu, Exeggutor and Marowak; Galarian Weezing and Mr. Mime; Hisuian Typhlosion, Samurott, Decidueye, Lilligant, Braviary, Sliggoo and Avalugg). Place those evolved forms in the wild directly.
- **Ursaluna** is the exception: a Peat Block evolves Ursaring in Hoenn, because Teddiursa is a Normal starter (S5).
- **Munchlax replaces Eevee** as a Normal starter, because every Eeveelution leaves Normal.

### Starters
**Rule:** 3 first stages per type; finals ~480–540 BST; a damaging move at Lv5; none catchable before gym 2. Only Dragon gets pseudo-legends.
- Normal: Munchlax, Lillipup, Teddiursa
- Fighting: Riolu, Timburr, Mienfoo
- Flying: Rookidee, Gligar, Starly (Gligar replaced Fletchling in Dec 2026: Flying was the weakest type in the sim)
- Poison: Bulbasaur, Nidoran♂, Mareanie
- Ground: Drilbur, Hippopotas, Sandile
- Rock: Nacli, Rockruff, Cranidos
- Bug: Venipede, Grubbin, Larvesta
- Ghost: Gastly, Litwick, Greavard (Greavard replaced Sinistea in Dec 2026: Ghost was the strongest type; Sinistea is Mr. Stone's Egg)
- Steel: Tinkatink, Honedge, Magnemite
- Fire: Charmander, Cyndaquil, Torchic
- Water: Squirtle, Totodile, Mudkip
- Grass: Chikorita, Treecko, Grookey
- Electric: Pikachu, Shinx, Mareep
- Psychic: Abra, Hatenna, Solosis
- Ice: Snorunt, Swinub, Spheal
- Dragon: Dratini, Bagon, Axew
- Dark: Houndour, Zorua, Scraggy
- Fairy: Togepi, Flabébé, Fidough

**Notes**
- Abra learns Confusion at Lv1 and leaves Route 116's wild table.
- Each Fire, Water and Grass trio now covers three different second types: Fire/Dragon, Fire/Ground, Fire/Fighting; Water/Steel, Water/Dark, Water/Ground; Grass/Fairy, Grass/Dragon, plain Grass.
- Slightly outside the range: Volcarona 550, Florges 552, Togekiss 545, Dachsbun 477. Pikachu is Pichu's evolution. Munchlax starts at 390 BST, the highest in the trios.
- Former starters move to wild tables: Eevee, Cubone, Phanpy (already in the Safari Zone), Gible, Larvitar, Scyther, Nincada, Dreepy, Fennekin, Froakie, Snivy, Espurr, Natu, Sneasel. Aron stays wild in Granite Cave.
- Pseudo-legends outside Dragon's trio (Gible, Larvitar, Dreepy, Beldum, Deino, Jangmo-o, Frigibax) appear after gym 5 (~Lv30) as rare encounters or DexNav finds, so they can be fully evolved by the E4. Goomy stays a Dragon early mon.

### Early wild Pokémon
2 per type, mixed into Routes 101–104, Petalburg Woods and Route 116 (`gMonotypeEarlyWildMons`).
- **Changes:** Wooloo replaces Skitty (Normal), Drowzee replaces Ralts (Psychic), and Nickit replaces Poochyena (Dark). The old ones are already in vanilla's early grass.
- Spoink learns Confusion at Lv1. Otherwise it knows only Splash until Lv7.

**Moves planning, session 6 (2026-12-11)**: details under Moves.
- 100 TMs sold in every Poké Mart by badge count; STAB rule at 75+ power by gym 4; mentor gifts 1 and 3 are STAB TMs; free reusable tutors with modern moves; egg moves after badge 3; Bug Bite and Struggle Bug buffed; gym TMs upgraded for Wattson, Winona and Juan.

## Moves
**Code:** move data is in `src/data/moves_info.h`, the TM list is in `include/constants/tms_hms.h` (`FOREACH_TM`), and learnsets are in `src/data/pokemon/level_up_learnsets/`.
- **TMs:** about 100 modern, reusable TMs (`I_REUSABLE_TMS`), e.g. U-turn, Scald, Drain Punch, Knock Off.
- **Where coverage comes from:**
  - TM shops that stock more after each badge
  - Mentor gifts (coverage TMs before rival fights)
  - Town move tutors
  - A relearner that also teaches egg moves
- **STAB guarantee:** every line learns a STAB move by about Lv 10, and a 75+ power STAB move by the 4th gym's levels (S6). Add a test that checks this rule for every species in the type tables.
- **Move buffs:**
  - Rock: Rock Slide accuracy 90→100, Stone Edge 80→90, Rock Tomb 95→100.
  - Bug: Bug Bite 60→70, Struggle Bug 50→60, and Signal Beam returns as a TM.
  - Ice: Icicle Crash accuracy 90→100, and Ice Fang/Punch are easier to get.

### S6 decisions (2026-12-11)
- **Audit:** with level-up moves alone, 77 of the 90 table Pokémon (starters + early mons) miss the STAB rule. TMs carry the rule; learnset edits fill the rest.
- **STAB rule:** a STAB move by Lv10 (level-up or a badge-0 TM), and a **75+** power STAB move by gym 4 (level-up by Lv29 or a TM by badge 3). Multi-hit moves count at 3 hits (Dual Wingbeat 80, Rock Blast and Bullet Seed 75). With the list below, every table line passes except the four fixed by learnset edits.
- **100 TMs** (82 attacks, 4–6 per type, plus 18 status moves). The 8 HMs stay. Badge needed to buy:
  - Badge 0: Swift, Low Sweep, Aerial Ace, Venoshock, Mud Shot, Rock Tomb, Struggle Bug, Bug Bite, Hex, Metal Claw, Flame Charge, Water Pulse, Magical Leaf, Shock Wave, Psybeam, Icy Wind, Breaking Swipe, Snarl, Thief, Draining Kiss, Protect, Rest
  - Badge 1: Brick Break, Rock Blast, Shadow Claw, Smart Strike, Fire Fang, Bullet Seed, Ice Fang, Thunder Wave, Will-O-Wisp, Toxic, Taunt
  - Badge 2: Facade, Air Slash, Dig, Rock Slide, Signal Beam, U-turn, Giga Drain, Volt Switch, Knock Off, Swords Dance, Bulk Up, Calm Mind, Nasty Plot, Sunny Day, Rain Dance, Sandstorm, Snowscape
  - Badge 3: Hyper Voice, Ice Beam, Bug Buzz, Body Slam, Drain Punch, Dual Wingbeat, Poison Jab, Sludge Bomb, Power Gem, X-Scissor, Shadow Ball, Iron Head, Flash Cannon, Flamethrower, Scald, Seed Bomb, Energy Ball, Thunderbolt, Zen Headbutt, Psyshock, Ice Spinner, Dragon Claw, Dragon Pulse, Crunch, Dark Pulse, Dazzling Gleam, Alluring Voice
  - Badge 4: Earth Power, Liquidation, Psychic, Play Rough, Substitute, Stealth Rock, Dragon Dance, Trick Room
  - Badge 5: Earthquake, Stone Edge, Phantom Force, Heavy Slam, Fire Blast
  - Badge 6: Close Combat, Brave Bird, Gunk Shot, Poltergeist, Outrage, Hydro Pump, Thunder, Blizzard
  - Badge 7: Overheat, Draco Meteor
- **Shops:** every Poké Mart gets a TM clerk whose stock grows with your badge count. Prices by tier: badge 0–1 1,000; 2–3 2,000; 4–5 3,000; 6–7 5,000.
- **Gym rewards:** Wattson gives Volt Switch, Winona Brave Bird, Juan Hydro Pump; the other five keep Emerald's TM.
- **Mentor gifts:** gift 1 (Route 103) is the type's early STAB TM, gift 3 (Route 110) its 75+ STAB TM. Gifts 2, 4 and 5 are coverage, chosen in S8 with the rival teams.
  - Gift 1: Swift, Low Sweep, Aerial Ace, Venoshock, Mud Shot, Rock Tomb, Bug Bite, Hex, Metal Claw, Flame Charge, Water Pulse, Magical Leaf, Shock Wave, Psybeam, Icy Wind, Breaking Swipe, Snarl, Draining Kiss (type order Normal → Fairy).
  - Gift 3: Body Slam, Drain Punch, Dual Wingbeat, Sludge Bomb, Dig, Rock Slide, Signal Beam, Shadow Ball, Flash Cannon, Flamethrower, Scald, Energy Ball, Thunderbolt, Psyshock, Ice Beam, Dragon Claw, Dark Pulse, Dazzling Gleam. Buneary can't learn Body Slam; Hyper Voice (badge 3) covers it.
- **Tutors:** Emerald's 10 one-time tutors become free and reusable, and teach the moves cut from TMs: Light Screen, Reflect, the 4 terrains, Roost, Sleep Talk, Aura Sphere, Focus Blast, Hurricane, Wild Charge, Leaf Storm, Icicle Crash, Leech Life, and the elemental punches. Spread across towns by progress. Battle Frontier tutors stay.
- **Egg moves** join the summary-screen relearner after badge 3 (`P_FLAG_EGG_MOVES`).
- **Tutor moves** stay off the relearner (P3 answer): revisit the tutor, it's free.
- **Secret Power** is no longer a TM. After the Route 111 gift, any party Pokémon opens a secret base (P3 answer).
- **Learnset edits:** Magnemite Magnet Bomb Lv7 (Sun/Moon), Klink Gear Grind Lv8, Honedge Metal Claw Lv5, Snubbull Draining Kiss Lv5 (the last three without precedent). The P3 test also caught Noibat (Dragon Breath Lv10, like Bagon and Goomy) and Fidough (Draining Kiss Lv5, like Snubbull): the S6 audit had counted TMs that only their evolutions learn.
- **Move buffs:** Bug Bite 60→70, Struggle Bug 50→60, plus the Rock and Ice accuracy buffs above.
- **P3 notes:**
  - The TM pocket holds 64 (`BAG_TMHM_COUNT`); 108 needs about +176 bytes of save space.
  - Dropped TMs still given or sold in 14 places (Return, Hidden Power, Secret Power, Steel Wing, Attract, Double Team…, plus item balls in `map.json`): swap each for a modern TM of a similar tier.
  - The STAB test covers every species in the type tables.

## Shinies and catching
- **Base rate 1/4096:** set `SHINY_ODDS` from 8 to 16 in `include/constants/pokemon.h`.
- **Shiny Charm** (+2 rolls, `I_SHINY_CHARM_ADDITIONAL_ROLLS`) is a Pokédex reward.
- **Your type has double shiny odds:** one extra reroll for on-type species in `ComputePlayerShinyOdds` (`src/pokemon.c`).
- **Hidden abilities:** found through the DexNav search level, and Ability Patches are in the shop. Ability Capsules are available early.
- **Off-type Pokémon are easier to catch:** catch odds ×2 for off-type species (P4, `ComputeCaptureOdds` in `src/battle_script_commands.c`).
- Critical captures stay on.

## Bosses
**Code:** teams are in `src/data/trainers.party`, Showdown format.
- **Gym team sizes:** 3, 4, 4, 5, 5, 6, 6, 6.
- **Tailoring:** gym leaders, the E4 and the Champion keep their type theme. 1–2 slots are swapped in automatically by type effectiveness against your type.
- **Megas:** the E4 each have one (Sidney Mega Absol, Phoebe Mega Banette, Glacia Mega Glalie, Drake Mega Salamence). Wallace, the rival's final team (Ever Grande) and Wally's Victory Road team also have one, and so do Maxie and Archie (Mega Camerupt and Mega Sharpedo). Gym leaders don't.
- **Sets:** smart but fair. Bosses get held items, natures, good moves and smart AI. Full EVs only from the E4 on. Regular trainers stay simpler.
- **Optional leaders:** strong optional trainers from other regions, with unique rewards. They double as the 18 type mentors.
- **Gym rematches** (user, 2026-12-15: singles, six Pokémon, once a day, with a Vs. Seeker for route Trainers). After the League each Leader offers a rematch in their Gym, once a day (`FLAG_DAILY_GYM_REMATCH_1`–`8`, the `gymrematch` script macro), with Emerald's rematch lines. The teams are `TRAINER_x_5` in `trainers.party`: six final forms at Lv50, ace Lv52, then pairs that replace the first two against the same types as the first fight (`rematchId` in `sMonotypeBosses`). They list no moves: `GiveMonotypeRematchMoves` gives each the generator's strongest attack of four types. A win gives a Bottle Cap. Tate and Liza stay a double battle. Not in the balance sim. `uv run playtest/boss_teams.py --moves FIRE ROXANNE_5=8` shows a team.
- **Vs. Seeker:** Norman gives it with the fifth badge (`I_VS_SEEKER_CHARGING` = `FLAG_VS_SEEKER_CHARGING`). Until the player has it, Emerald's phone-call rematches work as before; with it in the bag, route Trainers are re-fought with the Vs. Seeker only.
- **Badge rewards:** each badge also gives a TM picked for *your* type's coverage needs.

## Legendaries
- **Level 50** (was 70), same timing: at the Sky Pillar after the Sootopolis crisis, before Juan. At Lv70 it would carry gym 8 and the E4 (~Lv49–58).
- **It replaces Rayquaza in the story** (S4): you wake it at the Sky Pillar, it calms the Groudon–Kyogre clash in Sootopolis, and then it waits at the Sky Pillar top. Dragon runs keep Rayquaza. In the Sootopolis cutscene it appears as its overworld sprite, with its cry, a flash and a screen shake (no new art).
- **Weak types get stronger legendaries.** Before this, Bug, Grass and Rock had the weakest ones (580–600 BST) while the rest had 660–690.
  - Normal: Arceus (720) instead of Regigigas.
  - Rock: Diancie instead of Regirock, given with Diancite (Mega Diancie is 700).
  - Bug (Genesect) and Grass (Zarude): +80 BST each (S5), HP/Atk/Def/SpA/SpD/Spe:
    - Genesect 71/120/95/120/95/99 → 91/135/100/135/105/114 (680)
    - Zarude 105/120/105/70/95/105 → 115/140/115/70/115/125 (680)
- **Ground and Water runs** get Landorus and Palkia, because Groudon and Kyogre are the ones fighting. Groudon (Terra Cave) and Kyogre (Marine Cave) are post-game catches on those runs.
- **Ground gets Landorus-Therian, with no buff.** It's 600 BST (Groudon is 670), but Intimidate and 145 Atk make it a top competitive pick. T2 checks Ground's win rates.
- **Post-game:** Emerald's other legendary spots hold more legendaries of your type (see Story).
- On Normal runs Arceus can't hold plates (see Core rules: form changes).

| Type | Legendary | Type | Legendary |
|---|---|---|---|
| Normal | Arceus | Fire | Ho-Oh |
| Fighting | Zamazenta | Water | Palkia |
| Flying | Lugia | Grass | Zarude (+80) |
| Poison | Eternatus | Electric | Zekrom |
| Ground | Landorus-T | Psychic | Mewtwo |
| Rock | Diancie + Diancite | Ice | Kyurem |
| Bug | Genesect (+80) | Dragon | Rayquaza |
| Ghost | Giratina | Dark | Yveltal |
| Steel | Dialga | Fairy | Xerneas |

All legendaries are in `gMonotypeLegendaries` in `src/monotype.c`.

## Megas
Expansion already has Legends Z-A Megas for many weak-type Pokémon, so no new art is needed:
- Froslass, Glimmora, Scolipede, Victreebel, Barbaracle, Excadrill, Golurk, Chandelure
- Crabominable, Baxcalibur, Falinks, Golisopod, Staraptor, Skarmory, Clefable, Starmie
- Dragalge, Pyroar, Eelektross, Scrafty, Meganium, Feraligatr, Emboar, Chesnaught, Delphox

Use these before making new Megas (which need sprites). Megas may add a type but never drop one (see Retype rule).

## Systems
- **Visible overworld encounters (Lazarus).** Lets players skip off-type Pokémon and spot shinies. Expansion: `WE_OW_ENCOUNTERS`.
- **DexNav (Unbound/Lazarus).** Hunt your type's Pokémon with hidden abilities, egg moves, better IVs and shiny chains. Expansion: `include/config/dexnav.h`.
  - Done in P4 (2026-12-12): comes with the Pokédex. It lists your type's picks for the map first (and rares from gym 5), at the habitat's levels, with the S7 level rule.
  - Flat chances, no search levels (they'd take 1.5 KB of the 1.6 KB spare save block): every find has a 20% hidden ability (species caught before), 50% egg move (only after badge 3, like the relearner), 7% held item, and 17/16/7% for 1/2/3 perfect IVs.
- **Totem den** (user, 2026-12-15: one den that grows; the boss is your type and catchable; items only, no Mega Stones). A cave in the hill on Route 118's west bank, by Mauville, with a sign; from badge 3. Once a day a totem Pokémon of your type stands there: a random one from your pool (below) at the level of the last Gym's ace (24/29/31/33/42/46 for badges 3–8, 55 after the League), evolved as that level allows, with the trials' auras (+1 Def/Sp. Def; from badge 5 also Atk/Sp. Atk; from badge 7 Speed too). Beat it or catch it for the day's item (a Mint, a PP Up, a Rare Candy or a Bottle Cap, by the day); run and it waits. QUESTS has a Totem Den entry. Not in the balance sim. **Built 2026-12-15** (`src/monotype_trials.c`, the den part; `FLAG_DAILY_TOTEM_DEN`; the totem stands in a cave mouth at (9,6) in the hill on Route 118, with a sign at (10,7) that explains the den and says how it stands today).
- **Hyper Training** (user, 2026-12-15: at the Totem Den; Bottle Caps from the den and Gym rematches). From badge 3 the mentor stands beside the den's sign, at (11,7). For a Bottle Cap the mentor maxes one stat's IV of a party Pokémon (the summary shows it). Without one, the mentor explains. **Built 2026-12-15** (`MonotypeHyperTrain` in `src/monotype_trials.c`, `Common_EventScript_DenMentor`; object `OBJ_EVENT_GFX_VAR_4`, hidden by `FLAG_TEMP_1B`). A Gold Bottle Cap trains all six stats at once; the Gym Leaders give one, once, when all eight have lost a rematch (`CheckMonotypeAllRematches`, `FLAG_RECEIVED_GOLD_BOTTLE_CAP`).
- **Exchange center** (user, 2026-12-15: in every Pokémon Center; a random Pokémon, uncaught kinds first). One of Prof. Birch's aides stands by the PC in each Center. Pick three Pokémon in the PC that are not your type; they go to the lab for good and one of your type comes back at their average level, evolved as that level allows. **The pool** (also the den's): your early Pokémon, the picks of every stretch you have reached, the rares from badge 5, and at eight badges the finals no run can raise (Hakamo-o, Dragonite, Salamence, Tyranitar, Hisuian Goodra, each for the type that can't raise it: Fighting, Flying, Flying, Dark, Steel). **Built 2026-12-15** (`src/monotype.c`, `data/scripts/monotype_systems.inc`): the aide stands at (13,3) in all 16 Centers; the PC's chooser opens on the box and only lets off-type Pokémon be picked (`SELECT_PC_MON_EXCHANGE`); a kind counts as caught when it or an evolution is. No nickname prompt for the Pokémon received. `story_check.py` scene `x` plays the den and a whole exchange.
- **Pokédex rewards:**
  - Every 25 caught: small rewards (Rare Candy, Mints, evolution stones).
  - At 100, 200 and 300 caught: big rewards (Ability Patch, Shiny Charm).
  - Catching every one of your type's picks (starters, early Pokémon, stretch picks and rares; evolutions not needed): a Master Ball from Prof. Birch (user, 2026-12-15). Its own QUESTS entry counts them.
- **NG+ type record.** After the Champion, start again with a new type. The type record, its rewards and the Pokédex carry over.
- **Variant modes** (chosen at the start):
  - Dual-type: pick 2 types; a Pokémon needs at least one of them.
  - Random type: the game picks your type.
- **EXP Share:** a toggleable key item (`I_EXP_SHARE_ITEM`).

## Content
- **Tailored gyms, E4 and Champion.** Each boss keeps a pool of their own type. The swap-in slots are picked automatically by type effectiveness against your type, so the data stays small.
- **Counter rival.** Per-type rival team tables. Early fights are counter-typed but under-levelled, so they teach the matchup instead of walling you.
- **18 type mentors.** One specialist per type (reusing existing trainer sprites), who is also an optional leader. Per-type tables for dialogue and gifts (type-boosting items, coverage TMs before rival fights). The mentor leads the legendary questline, which ends at the Sky Pillar legendary.
- **Per-segment availability.** Extend the early-route injection (`GetMonotypeEarlyWildMon`) into a table per type per gym segment, covering all routes. The tables can hold any stage, so they also carry:
  - evolved forms for types gained only on evolution (Ninetales for Fairy, Charizard for Dragon…), at evolved levels
  - regional forms (Alolan Vulpix and Sandshrew, Galarian Darumaka and Corsola, Hisuian Growlithe, Alolan Diglett…)
  - region-locked evolved forms (Alolan Marowak, Galarian Weezing…)
  - former starters and, after gym 5, pseudo-legends
  - the terrain setters (Indeedee, Galarian Weezing, Pincurchin)
- **Where vanilla Hoenn is thinnest** (lines before the post-game): Dragon 1 (Altaria, after gym 7), Ice 2 (after gym 6), Fighting 3, Ghost 3, Steel 4, Fire 4. Water has 19 and Normal and Flying 11.
- **National supply** (first-stage lines, non-legendary): Dragon 24, Steel 25, Ice 28, Fighting 30. Reaching 16+ lines per type is possible but uses most of them.

### S7 decisions (2026-12-11; fan-favourite additions 2026-12-12)
Review page: https://claude.ai/artifact/HiQev3Uft5WNCxMV2Emwxv (private).
- **Segments** (segment n = after badge n, wild levels): 1 Granite Cave, Rt 115 (Lv 6–12) · 2 Rt 110, 117, 118 (12–14) · 3 Rt 112–114, Fiery Path, Meteor Falls, New Mauville (14–22) · 4 Rt 111 desert, Mirage Tower (19–24) · 5 Rt 119–120 (24–27) · 6 Rt 121–127, Mt. Pyre, Safari Zone, Shoal Cave (25–33) · 7 Sootopolis seas, Seafloor Cavern, Sky Pillar (28–39) · 8 Victory Road (36–44).
- **Spawns:** on segment n's maps, 25% of grass, cave, surf and fishing encounters (and the overworld spawner's) become your type's segment-n picks, by habitat, 1 to 4 per segment, equally likely. Picks marked ~ appear only when surfing or fishing.
- **Rares:** on segment 5–8 maps, 10% of grass and cave encounters are rares (out of the 25%, so 15% stay segment picks; surf and fishing keep 25% picks): your two unpicked starters plus the list below. On Fire, Grass and Water runs that includes every other starter of the type.
- **Level:** the slot's level. Base forms evolve to the stage their level allows (a Lv 25 Pidgey spawns as Pidgeotto); evolved forms are raised to their evolution level.
- **Exchange pool:** your type's picks for segments you've reached, plus evolved forms you can't raise (e.g. Ninetales on Fairy runs). Rates and timing in S10. Dragonite, Salamence, Tyranitar, Hakamo-o and Hisuian Goodra are exchange-only (no legal wild level).
- **Every pick** has your type as compiled, is new to it, keeps it through every evolution, and sits in the same segment on every run that shares it. Exceptions on purpose: Scyther on Flying leaves Flying only with Metal Coat or Black Augurite; Hippopotas is also a Ground starter (wild for its Sand Stream); regional forms next to their family (Diglett/Alolan Diglett, Growlithe/Hisuian Growlithe, Koffing/Galarian Weezing, Goomy/Hisuian Sliggoo, Wooper/Paldean Wooper, Rowlet/Hisuian Decidueye).
- **Vanilla Hoenn lines that leave their type** go to the PC when they evolve: Swablu → Altaria Lv 35 (Flying), Nincada → Ninjask/Shedinja Lv 20 (Ground), Gloom → Bellossom (Poison), Kirlia → Gallade (Fairy).
- **Learnset fixes (P4):** Stantler learns Psyshield Bash at Lv 21 (for Wyrdeer); Dipplin learns Dragon Cheer at Lv 1, so the relearner teaches it (for Hydrapple).
- **Evolution items (P4, done):** the TM counter in every Poké Mart sells them from the badge count where some type first needs them (first available, at a level its gym-ace curve 15/19/24/29/31/33/42/46 allows):
  - 0: Fire, Water, Thunder, Leaf, Moon, Shiny and Dawn Stones, Cracked Pot · 1: Dusk Stone, Tart, Sweet and Syrupy Apples, Whipped Dream, Linking Cord · 2: Ice and Sun Stones · 3: King's Rock · 4: Peat Block
  - 5: Black Augurite, Metal Coat, Razor Claw and Fang, Metal Alloy, Electirizer, Magmarizer · 6: Sachet, Auspicious and Malicious Armor, Reaper Cloth, Protector · 7: Up-Grade, Dubious Disc, Dragon Scale
  - Added to the approved 26 by the same rule: Dawn Stone (Gallade, Froslass), Cracked Pot (Polteageist), Peat Block (Ursaluna), Reaper Cloth (Dusknoir), Protector (Rhyperior), Moon Stone and Dragon Scale (in Hoenn only later). Deep Sea Tooth and Scale stay the Slateport Harbor gift.
- **Fan-favourite review:** sources were the 2019 r/Pokemon survey (52,000 votes, Gens 1–7) and the 2025 Johto Times poll (Galar and Paldea top 10). Additions fill gaps where your type couldn't catch a favourite, or only through the exchange. Eevee was left out because every evolution leaves Normal. Water was then trimmed to 1 pick per segment (20 Hoenn lines → 33, the smallest gain of any type), cutting Shellos, Tympole, Ducklett, Chewtle, Mantyke, Seel, Shellder, Arrokuda and Dondozo.
- **Full wild lists (P4, done):** every place with encounters has 18 different land and 5 different surf Pokémon; a dungeon's floors share one list.
  - The place's own Pokémon keep the common slots. Land rates 10/10/9/9/8/8/7/6/5/5/4/4/3/3/3/2/2/2, surf 35/25/20/12/8.
  - The rest reuse species some type already meets by that gym stretch, picked by habitat, as natural wild forms at legal levels. No type gains a species from reuse.
  - New lines (approved): Clobbopus (Fighting: Rt 118 from badge 2, Meteor Falls, Shoal Cave, Seafloor Cavern), Bramblin (Grass/Ghost: Rt 111 and Mirage Tower from badge 4, Mt. Pyre outside, Desert Underpass), Shieldon (Rock/Steel: Meteor Falls from badge 3, Seafloor Cavern, Victory Road, Meteor Falls basement).
  - Feebas, Wynaut, Dive Pokémon, fossils and gifts stay where they were. Surf lists start at badge 5, when Surf works.
  - DexNav shows all 18 in three rows (the Hidden row is gone: Hoenn has no hidden Pokémon): your picks, then your type, then the rest.
- **Post-game legendaries:** Hoenn's own stays in its spot when it's your type (Groudon, Kyogre, the Regis, Latios or Latias). Zacian (Fairy) and Koraidon (Fighting) are fan-favourite additions.

**Segment picks** (segment n = after badge n; ~ = surf or fishing only; † = fan-favourite addition):
- **Normal:** 1 Starly, Lechonk · 2 Minccino, Audino · 3 Smoliv, Dunsparce · 4 Lickitung, Stufful · 5 Kangaskhan, Zangoose · 6 Stantler, Rufflet · 7 Porygon, Chansey · 8 Galarian Linoone, Hisuian Zorua
- **Fighting:** 1 Mankey, Tyrogue · 2 Meditite, Crabrawler · 3 Scraggy, Croagunk · 4 Pancham, Galarian Farfetch'd · 5 Hawlucha, Lopunny · 6 Breloom, Gallade · 7 Hisuian Lilligant, Electivire · 8 Hisuian Decidueye, Magmortar, Blaziken†, Infernape†
- **Flying:** 1 Murkrow, Hoppip, Noibat† · 2 Drifloon, Wattrel · 3 Pidgey, Pikipek · 4 Vullaby, Yanma · 5 Pidove, Fletchling, Scyther† · 6 Aerodactyl, Rufflet · 7 Togetic, Archen · 8 Hisuian Braviary, Flamigo
- **Poison:** 1 Weedle, Venonat · 2 Foongus, Stunky, Budew† · 3 Bellsprout, Croagunk, Venipede† · 4 Glimmet, Paldean Wooper · 5 Alolan Grimer, ~Qwilfish · 6 Gastly, ~Skrelp, Toxel† · 7 Galarian Weezing, Skorupi · 8 Varoom, Hisuian Sneasel
- **Ground:** 1 Cubone, Mudbray · 2 Alolan Diglett, Hippopotas · 3 Dunsparce, Silicobra · 4 Golett, Stunfisk, Wooper†, Paldean Wooper† · 5 Gligar, Sandygast · 6 Galarian Yamask, ~Gastrodon · 7 Marshtomp, Onix · 8 Typhlosion, Piloswine
- **Rock:** 1 Rolycoly, Klawf · 2 Alolan Geodude, Binacle · 3 Lunatone, Carbink · 4 Hisuian Growlithe, Glimmet, Tyrunt† · 5 ~Drednaw, Dwebble · 6 Aerodactyl, Kleavor · 7 Glalie, Magcargo · 8 Hisuian Avalugg, Amaura, Shuckle†
- **Bug:** 1 Weedle, Cutiefly · 2 Sizzlipede, Snom · 3 Sewaddle, Dewpider, Joltik† · 4 Yanma, Durant · 5 Scyther, Dwebble · 6 Karrablast, Shelmet · 7 Wimpod, Blipbug · 8 Forretress, Shuckle
- **Ghost:** 1 Galarian Corsola, Bramblin · 2 Phantump, Drifloon · 3 Yamask, Misdreavus · 4 Mimikyu, Golett · 5 Pumpkaboo, Sandygast · 6 ~Frillish, Spiritomb, Rotom† · 7 Froslass, Honedge, Ceruledge† · 8 Hisuian Typhlosion, Gimmighoul, Annihilape†
- **Steel:** 1 Bronzor, Galarian Meowth, Skarmory† · 2 Ferroseed, Alolan Diglett · 3 Klefki, Cufant · 4 Alolan Sandshrew, Durant · 5 Galarian Stunfisk, Orthworm · 6 Scizor, Lucario · 7 Steelix, Excadrill, Empoleon† · 8 Blastoise, Varoom, Corviknight†
- **Fire:** 1 Fennekin, Litleo · 2 Sizzlipede, Darumaka · 3 Turtonator, Pansear, Houndour† · 4 Heatmor, Hisuian Growlithe · 5 Magby, Litwick · 6 Ponyta, Charcadet · 7 Alolan Marowak, Flareon · 8 Hisuian Typhlosion, Larvesta
- **Water:** 1 Buizel · 2 Krabby · 3 Froakie · 4 Wooper · 5 ~Lapras · 6 Slowpoke† · 7 Wimpod · 8 Vaporeon
- **Grass:** 1 Snivy, Bounsweet, Applin† · 2 Skiddo, Fomantis · 3 Bellsprout, Cottonee · 4 Toedscool, Maractus · 5 Alolan Exeggutor, Pumpkaboo · 6 Politoed, ~Dhelmise · 7 Tangela, Hisuian Lilligant · 8 Hisuian Decidueye, Leafeon
- **Electric:** 1 Pawmi, Blitzle · 2 Yamper, Tadbulb · 3 Tynamo, Pincurchin · 4 Helioptile, Stunfisk · 5 Elekid, Hisuian Voltorb · 6 Rotom, Toxel · 7 Alolan Raichu, Jolteon · 8 Charjabug, Alolan Graveler
- **Psychic:** 1 Espurr, Gothita · 2 Butterfree, Meditite · 3 Inkay, Lunatone · 4 Sigilyph, Indeedee · 5 Elgyem, Galarian Ponyta · 6 Slowpoke, Exeggcute · 7 Starmie, Espeon · 8 Hisuian Braviary, Delphox
- **Ice:** 1 Vanillite, Smoochum · 2 Snom, Bergmite · 3 Cryogonal, Delibird · 4 Alolan Sandshrew, Galarian Darumaka · 5 Sneasel, ~Lapras · 6 Alolan Vulpix, Cetoddle · 7 Galarian Mr. Mime, ~Cloyster · 8 Glaceon, Hisuian Avalugg
- **Dragon:** 1 Druddigon, Applin · 2 Cyclizar, ~Tatsugiri · 3 Turtonator, Drampa · 4 Tyrunt, Dracozolt · 5 Alolan Exeggutor, Duraludon · 6 Ampharos, Hisuian Sliggoo · 7 Vibrava, ~Kingdra · 8 Charizard, Sceptile
- **Dark:** 1 Galarian Zigzagoon, Murkrow · 2 Impidimp, Stunky · 3 Maschiff, Inkay, Pawniard† · 4 Sandile, Vullaby · 5 Sneasel, Alolan Grimer · 6 Luxray, Spiritomb · 7 Hisuian Samurott, Umbreon · 8 Feraligatr, Incineroar
- **Fairy:** 1 Cutiefly, Swirlix · 2 Tinkatink, Impidimp · 3 Cottonee, Carbink, Misdreavus† · 4 Mimikyu, Bellossom · 5 Ninetales, Comfey · 6 Spritzee, Sylveon · 7 Galarian Weezing, ~Milotic · 8 Rapidash, Meganium, Hatterene†

**Rares from gym 5**, besides your two unpicked starters († = fan-favourite addition):
- Ground: Gible; Rock: Larvitar; Ghost: Dreepy; Steel: Beldum; Fire: Chimchar†, Tepig†, Litten†, Scorbunny†, Fuecoco†; Water: Piplup†, Oshawott†, Popplio†, Sobble†, Quaxly†; Grass: Bulbasaur†, Turtwig†, Rowlet†, Chespin†, Sprigatito†; Psychic: Beldum; Ice: Frigibax; Dragon: Gible, Deino, Jangmo-o, Dreepy†, Frigibax†; Dark: Deino

**Post-game spots** (Terra Cave | Marine Cave | Desert Ruins | Island Cave | Ancient Tomb | Roamer; * = strong regular with perfect IVs):
- Normal: Snorlax* | Terapagos | Regigigas | Silvally | Bloodmoon Ursaluna* | Meloetta
- Fighting: Terrakion | Keldeo | Kubfu (with both scrolls) | Koraidon | Cobalion | Galarian Zapdos
- Flying: Landorus | Articuno | Moltres | Thundurus | Zapdos | Tornadus
- Poison: Okidogi | Nihilego | Iron Moth | Munkidori | Pecharunt | Fezandipiti
- Ground: Groudon | Zygarde | Ting-Lu | Iron Treads | Great Tusk | Sandy Shocks
- Rock: Terrakion | Nihilego | Regirock | Iron Thorns | Stakataka | Iron Boulder
- Bug: Slither Wing | Golisopod* | Buzzwole | Scizor* | Volcarona* | Pheromosa
- Ghost: Marshadow | Flutter Mane | Hoopa | Blacephalon | Pecharunt | Spectrier
- Steel: Heatran | Celesteela | Jirachi | Magearna | Registeel | Cobalion
- Fire: Heatran | Volcanion | Chi-Yu | Moltres | Gouging Fire | Entei
- Water: Walking Wake | Kyogre | Volcanion | Tapu Fini | Manaphy | Suicune
- Grass: Ogerpon | Kartana | Wo-Chien | Tapu Bulu | Celebi | Virizion
- Electric: Raging Bolt | Xurkitree | Regieleki | Tapu Koko | Zeraora | Raikou
- Psychic: Deoxys | Cresselia | Azelf | Uxie | Mesprit | Latios or Latias
- Ice: Glastrier | Iron Bundle | Chien-Pao | Regice | Baxcalibur* | Articuno
- Dragon: Zygarde | Walking Wake | Regidrago | Roaring Moon | Raging Bolt | Latios or Latias
- Dark: Ting-Lu | Chien-Pao | Chi-Yu | Wo-Chien | Darkrai | Galarian Moltres
- Fairy: Diancie | Tapu Fini | Tapu Bulu | Zacian | Tapu Lele | Enamorus

**Sealed Chamber Braille** (first/last): Normal Slaking/Kecleon, Fighting Hariyama/Medicham, Flying Pelipper/Swellow, Poison Swalot/Seviper, Ground Swampert/Claydol, Rock Aggron/Relicanth, Bug Armaldo/Shedinja, Ghost Dusclops/Sableye, Steel Metagross/Mawile, Fire Camerupt/Torkoal, Water Wailord/Relicanth, Grass Tropius/Cradily, Electric Plusle/Minun, Psychic Solrock/Lunatone, Ice Walrein/Glalie, Dragon Flygon/Altaria, Dark Sharpedo/Absol, Fairy Gardevoir/Mawile

**Wally's tutorial:** Normal Buneary, Fighting Makuhita, Flying Hoothoot, Poison Ekans, Ground Sandshrew, Rock Roggenrola, Bug Surskit, Ghost Shuppet, Steel Pawniard, Fire Vulpix, Water Poliwag, Grass Budew, Electric Electrike, Psychic Ralts (as now), Ice Snover, Dragon Goomy, Dark Purrloin, Fairy Ralts (as now)

## Story
**Frame:** Emerald's plot and tone, with tighter dialogue and a type layer on top: mentor, rival, Wally and your legendary. Players may replay the story 18 times, so the main plot stays lean and the variety lives in the type layer.

**Why one type:** Professor Birch studies how Pokémon bond with a trainer who sticks to one type. Off-type catches go to his lab through the PC, which also explains the exchange center.

**Start:** Birch explains the study in the new-game speech, and you pick your type there. His bag on Route 101 then holds three starters of your type.

**Rival (Birch's kid):**
- Picks the type that counters yours, on purpose, to beat you.
- A real rival: competitive and a bit cocky, wants the Champion's seat, gloats before and sulks after. No villainy. The first two fights are still under-levelled lessons.
- 6 fights: Route 103, Rustboro, Route 110, Route 119, Lilycove, and a new final at Ever Grande before the Elite Four, with a full team and a Mega.

**Wally (mirror rival):**
- He admires you and picks your type. His catching tutorial uses one of your type's early mons instead of Ralts.
- He fights you in Mauville and at Victory Road. His Victory Road team, with a Mega, shows other species of your type.

**Villains:** Team Magma and Team Aqua as in Emerald. Maxie and Archie get Megas.

**Your legendary replaces Rayquaza:**
- You wake it at the Sky Pillar, it calms the Groudon–Kyogre clash in Sootopolis, and then it waits at the Sky Pillar top (Lv50, before Juan).
- Dragon runs keep Rayquaza. Ground and Water runs get Landorus-Therian and Palkia.
- **Sootopolis cutscene (built):** the Groudon–Kyogre clash scene stays. Rayquaza's hand-drawn arrival is skipped unless your legendary is Rayquaza; otherwise it appears as its overworld sprite, with its cry, the storm's thunder and a screen shake. No new art.
- Your mentor's questline leads you there.

**Mentor:** a short scene before each rival fight, with advice and a coverage TM. The legendary questline ends at the Sky Pillar; the scene before the Ever Grande fight is a send-off. Details in S9.

**Bosses react to your type:** three lines per boss by matchup, in their own voice, with your type's name filled in; the Champion, the rival and Wally have a line for each type.

**Side quests:** a small quest log (Unbound-lite) with a handful of Hoenn side quests. The quest list comes in S9; the log UI is custom work.

**Post-game:**
- Already decided: gym rematches, optional leaders, raids, Pokédex rewards.
- **Type legendaries:** 6 spots hold legendaries of your type: Terra Cave, Marine Cave, the 3 Regi chambers and the roamer. On Ground runs Terra Cave keeps Groudon, and on Water runs Marine Cave keeps Kyogre.
  - **Thin types:** counting Ultra Beasts and Paradox Pokémon, Bug has only 3 legendaries left after its Sky Pillar one, Normal 4 and Ice 5. Their empty spots hold strong fully evolved Pokémon of the type with perfect IVs, e.g. Golisopod on Bug runs. Rock and Ground have exactly 6.
  - **Regi chambers:** Emerald opens the Sealed Chamber after Dive, before the E4; here it waits for the Hall of Fame. Its Braille ("Wailord first, Relicanth last") names two Pokémon of your type instead, from a per-type table; Water runs keep Wailord and Relicanth. Dig comes from a badge like the HMs.
- **Past champions:** your earlier runs' Hall of Fame teams wait as optional battles.
- The Battle Frontier stays as is; the party lock already makes it monotype.

**NG+:**
- Same trainer, new type: Birch asks you to restart the study with another type.
- Completed types show as marks on the trainer card.
- Long story cutscenes can be skipped; type-specific scenes (mentor, rival, Wally, legendary) always play.

## QoL baseline
- **Config flips in expansion:**
  - `I_REUSABLE_TMS`
  - `P_ENABLE_MOVE_RELEARNERS` and `P_TM_MOVES_RELEARNER`
  - `P_SUMMARY_SCREEN_IV_EV_INFO`
  - `OW_FOLLOWERS_ENABLED`
  - `DEXNAV_ENABLED`
  - `WE_OW_ENCOUNTERS`
  - `I_EXP_SHARE_ITEM`
  - `B_FAST_INTRO_NO_SLIDE` and the other fast battle options
  - P1 turned on all of these except `DEXNAV_ENABLED` and `WE_OW_ENCOUNTERS`, which wait for P4 (the spawner must inject on-type Pokémon first). P4 turned on `DEXNAV_ENABLED` and `WE_OW_ENCOUNTERS` with `WE_VANILLA_RANDOM` off: grass, caves and surfing are visible encounters only, fishing stays random. None spawn before the starter. The Exp. Share uses `FLAG_EXP_SHARE`.
- **Added 2026-12-15, from a look at other Emerald hacks** (user: build suggestions 1–5):
  - `POKEDEX_PLUS_HGSS`: the Pokédex shows stats, abilities, moves and evolutions, since this hack changes them.
  - `B_SHOW_TYPES` always: type icons beside the HP bars while a move is chosen.
  - BATTLE SPEED in the options (NORMAL/FAST, in place of the CANCEL row; B leaves the menu): FAST runs each battle frame twice (`CallCallbacks` in `src/main.c`, `optionsFastBattles`). Music keeps its speed.
  - Hyper Training, Gym rematches and the Vs. Seeker: see Systems and Bosses.
  - Not built from that list: bag sorting, earlier fast travel, a Nuzlocke mode, no low-HP beep.
- **Shops:** Mints, Ability Capsules and Ability Patches.
- **Custom work:** auto-run, PC from the menu, bigger bag.

## How it all meshes (watch these)
1. **Counter rival + tailored bosses + one mode + no caps.** Weak types could hit walls, while grinding can flatten everything.
   - The mentor hands out coverage TMs *before* each rival fight.
   - Early rival fights are under-levelled.
   - Balance every boss against the *worst*-matchup type first.
2. **Retypes must never make a Pokémon evolve out of its type unexpectedly.** Follow the Retype rule, and extend `test/monotype.c` so every evolution line in every type table stays in its type.
3. **Party lock breaks HMs.** Solved by badge-only field moves.
   - `checkfieldmove` (`asm/macros/event.inc`, used in `data/scripts/field_move_scripts.inc`) is the single check point for most field moves.
   - Surf's check is in C.
4. **Overworld encounters need the same injection.** The visible-encounter spawner must also call `GetMonotypeEarlyWildMon`, or on-type Pokémon vanish when `WE_OW_ENCOUNTERS` is on.
5. **Retypes change the type tables.** Re-check per-segment availability after each batch of retypes.
6. **Dual-type / random variants.** The party rule (`IsBoxMonAllowedInParty`), starters, legendary, rival, shiny boost and catch boost must all take a *set* of types. Store the second type in another free var.
7. **18 types means 18× content.** Keep everything table-driven, like `src/monotype.c`.
8. **Shinies.** The on-type boost plus the 1/4096 base rate makes about 1/2048 for your type. Monotype players skip most encounters, so this balances out.
9. **Followers + overworld encounters + DexNav** all use overworld sprites. Check performance and sprite limits together.
10. **No pre-evolutions + "final gains a type" retypes.** Those finals only help the gained type if the evolved form is handed out, through wild tables and the exchange center.
11. **Side doors into the party.** Every path that adds or changes a party Pokémon needs the type check: catches, gifts, eggs, trades, the PC, evolutions, form changes, and Shedinja. All covered since P1.
12. **Legendary at Lv50 before Juan.** Balance Juan, the E4 and the Champion assuming it's on the team.
13. **Post-game legendaries vs. item 12.** Emerald opens the Regi chambers after Dive, before the E4. With type legendaries inside, they must wait for the Hall of Fame, or three extra legendaries arrive before the E4.
14. **Party lock vs. species checks.** The Sealed Chamber checks for Wailord and Relicanth by species and needs Dig, a TM. A grep of the scripts found no other species checks (only egg checks). Badge field moves must still reach the Braille hooks: Rock Smash for Regirock, Flash for Registeel, Dig for the Sealed Chamber. P1 puts Fly and Flash on every Pokémon's menu; Rock Smash and Dig must join that list in P6.
15. **Past champions vs. NG+.** They're built from the Hall of Fame records, so NG+ must keep them. The records have no moves or items, so these teams use level-up moves.

## Roadmap
Three kinds of step, interleaved:
- **S (planning session):** Claude researches, asks questions, and records the answers here.
- **P (build phase):** code plus tests. `make check` must pass.
- **T (playtest milestone):** automated play (see Playtest automation).

Any time a build or test turns up a surprise, run a short planning session before going on.

### Order
1. ✅ S1–S3: overhaul, details, mon audit (2026-12-11)
2. ✅ S4 Story (2026-12-11)
3. ✅ P1 Rules & foundation (2026-12-11)
4. ✅ T1 Playtest harness (2026-12-11)
5. ✅ S5 Pokémon data numbers (2026-12-11)
6. ✅ P2 Pokémon data (2026-12-11)
7. ✅ S6 Moves & TMs (2026-12-11)
8. ✅ P3 Moves (2026-12-11)
9. ✅ S7 Availability tables (2026-12-12)
10. ✅ P4 Availability (2026-12-12)
11. ✅ First playthrough sweep (2026-12-12): see Playtest automation
12. **T2 Balance simulator** (done 2026-12-13: the simulator runs and the eight gyms are tuned)
13. S8 Boss rules (decided 2026-12-13 without a session: see "P5 decisions")
14. **P5 Bosses** ← in progress: gyms done; rival, Wally, Magma/Aqua and the League are being tuned (2026-12-13)
15. S9 Mentors & optional leaders
16. P6 Story
17. T3 Checkpoint smoke runs
18. S10 Systems
19. P7 Systems
20. T4 Full playthroughs, every type
21. S11 Replay
22. P8 Replay
23. Release 1.0 (Hoenn, 8 gyms)
24. Act 2 (after 1.0; planned in its own sessions): a new area and extra gyms after the Champion, with their own T2 pass; new character sprites, Pokémon sprite changes and battle animations from credited community assets and recolors

### Planning sessions
- **S4 Story:** ✅ done; the answers are under Story.
- **S5 Pokémon data numbers:** ✅ done; the answers are under Evolutions, Retype rule and Legendaries. Abilities were already settled in S3. Every type already has 4+ non-legendary Megas in expansion, so no new Megas are needed.
- **S6 Moves & TMs:** ✅ done; the answers are under Moves.
- **S7 Availability:** ✅ done; the answers are under Content (S7 decisions). The plan was 2+ species per type per segment, plus regional forms, evolved forms, pseudo timing, terrain setters and the exchange pool. Also: the 6 post-game legendary spots per type (with strong regulars for Bug, Normal and Ice), the Sealed Chamber's Braille pair per type, and Wally's tutorial Pokémon. Claude re-runs the species audit (types, BST, evolutions, availability per segment) to find gaps.
- **S8 Boss rules:** only what every chunk shares; each boss's actual team is chosen in its chunk.
  - how gym, E4 and Champion pools and swap-in slots work
  - how rival teams follow your type
  - admin Megas
  - the boss level curve, with the Lv50 legendary in mind
  - win-rate targets for T2
- **S9 Mentors & optional leaders:** who the 18 are, where they stand, their dialogue beats and gifts, the optional leaders' teams and rewards, the legendary questline steps, and the quest log's side quests.
- **S10 Systems:** exchange center rates and limits (against farming), the Pokédex reward list, raid dens and rewards, and where past champions wait.
- **S11 Replay:** what NG+ carries over, and the dual-type and random-type rules.

### Build phases
- **P1 Rules & data foundation:** ✅ done (2026-12-11); see Done.
- **P2 Pokémon data:** ✅ done (2026-12-11); see Done.
  - Retypes.
  - BST floor and stat buffs.
  - Weather/terrain abilities and ability changes.
  - Evolution changes (levels, trade evolutions, items, impossible evolutions → levels).
  - Mega types: may add a type, never drop one.
- **P3 Moves:** ✅ done (2026-12-11); see Done.
- **P4 Availability:** per-segment on-type tables for all routes (including the overworld spawner), with regional forms, evolved forms for gained types, former starters, pseudo-legends after gym 5 and terrain setters: the S7 tables, with the two learnset fixes and the evolution items listed there. Remove Abra from Route 116. DexNav and `WE_OW_ENCOUNTERS` on, off-type catch boost.
- **P5 Bosses, in balance chunks (B1–B9):** each chunk covers one stretch between gyms, for all 18 types, and must pass before the next starts. Each chunk's teams and levels set the next chunk's starting point.
  - The stretches:
    - B1: start → Roxanne
    - B2: → Brawly
    - B3: → Wattson
    - B4: → Flannery
    - B5: → Norman
    - B6: → Winona
    - B7: → Tate & Liza
    - B8: → Juan
    - B9: Victory Road → E4 and Champion
  - Each stretch covers the gym plus any rival, Wally, admin or team fights since the previous badge.
  - Steps per chunk:
    1. A short planning step: pick that stretch's boss teams and swap-in pools; Claude asks before deciding.
    2. Build them.
    3. T2: every type's expected team at that point (starter, catches so far, TMs, mentor gifts) against each boss in the stretch.
    4. Tune until every type meets the S8 targets.
    5. Run `make check` and the smoke test, then commit.
    6. Optionally, a playtest agent plays 1–2 types through the stretch.
  - What gets built across the chunks:
    - Team sizes.
    - Tailored slots for gyms, the E4 and the Champion.
    - Counter rival.
    - Boss Megas.
    - Smart-but-fair sets.
    - Badge TMs.
    - Rematches.
- **P6 Story:**
  - 18 mentors / optional leaders, legendary questline, Genesect and Zarude buffs.
  - Birch's study speech, with the type pick moved into the new-game intro.
  - Rival: counter-type dialogue and the new Ever Grande fight.
  - Wally: your-type tutorial Pokémon and mirror teams.
  - Your legendary at the Sky Pillar wake-up and in the Sootopolis cutscene (sprite, cry, flash, shake).
  - Templated boss lines.
  - Quest log.
  - Post-game: type legendaries in the 6 spots, the Sealed Chamber after the Hall of Fame with its per-type Braille pair and badge Dig (add Rock Smash and Dig to `sBadgeFieldMoves` in `src/party_menu.c`), and past champions.
- **P7 Systems:** ✅ built 2026-12-15: exchange center, Pokédex rewards with the type's Master Ball, the totem den (see Systems).
- **P8 Replay:** NG+ (type record, rewards, Pokédex; Birch restarts the study; type marks on the trainer card; skippable long cutscenes; keep the Hall of Fame records), dual-type and random variants. Re-run T2 on a sample of dual-type pairs.
- **Release:** a .bps patch, player docs (types, starters, and RP/PC credits for the retypes), and a final full playthrough of 1–2 types.

## Playtest automation
**Goal:** Claude plays every type through to find balance problems, visual glitches and bugs. There are 4 milestones; the cheap checks come first.

**What already exists**
- `B_FLAG_AI_VS_AI_BATTLE` (`include/config/battle.h`): the battle AI controls your side too. Set it to a free flag to use it.
- Debug menus are on in non-release builds:
  - overworld (R + Start): warp, flags, vars, give Pokémon
  - battle (Select)
  - sprite visualizer (Select on the summary screen)
- `make check` already runs the ROM headless in mGBA (`tools/mgba/mgba-rom-test`), in parallel.
- `pokeemerald.map` gives RAM addresses (`gPlayerParty`, `gSaveBlock1Ptr`…) for reading game state.
- Ubuntu's mGBA 0.10.5 (`apt install mgba-qt`) has Lua scripting but can't load a script at startup. mGBA 0.11 (development builds) can: `mgba-qt --script FILE`. WSLg can show its window.
- Open-source MCP bridges let Claude drive mGBA: buttons, frame advance, memory, screenshots and save states. One example is mcp-mgba (MIT, Node 22+).

**T1 Harness** (after P1)
- **Decided (2026-12-11): our own MCP server**, so several agents can play at once.
  - `playtest/harness.lua` runs inside each mGBA and takes commands over a local socket.
  - `playtest/mcp_server.py` (Python, official MCP SDK v2, run with uv) starts and drives the emulators. Every tool names its emulator, so each agent gets its own.
  - `playtest/check_server.py` is a small MCP client that tests the server the way Claude Code uses it: `uv run playtest/check_server.py`.
  - `.mcp.json` registers the server with Claude Code.
  - mGBA is the 0.11 development build, since 0.10 can't load a script at startup. `playtest/setup.sh` downloads it and uv, with no sudo.
  - **Lockstep:** the game is paused between commands, so a waiting agent costs no CPU. Not yet exactly repeatable: a few frames run before the script takes over, and the game clock follows the PC's. For exact replays (T3): reset on connect and fix the clock.
  - **Both files are commented for learning:** what each part does and why, so you can learn MCP and mGBA scripting from them.
  - Not the ready-made bridge: it needs Node 22, and game-aware tools would mean forking it.
- **Tools:** start and stop an emulator, press buttons, wait, screenshot, status (which screen the game is on), read memory by symbol name (from `pokeemerald.map`), read the party, save and load.
- **Status (2026-12-11):** harness and server built and tested: startup 0.5 s, 600 frames in 0.15 s, two emulators at once.
- **Smoke test passed (2026-12-11):** through the MCP tools, new game → type menu at Birch's bag → Fire gave Cyndaquil, Water gave Totodile (two emulators in parallel, from one shared snapshot) → both won the Zigzagoon fight. `party` read FIRE / WATER correctly. Not measured yet: how many emulators fit at once.
- **Smoke test, after every gameplay change:** `uv run playtest/smoke.py` (`-j N` emulators, or name types: `FIRE WATER`). No AI: it plays from `playtest/saves/route101-bag.sav`, picks each type and starter, fights Zigzagoon with the strongest move that has PP, and reads the result from memory. 54 cases in ~20 s. Checks: the starter matches `gMonotypeStarters` and has the type, the battle is won, the game returns to the overworld; WARN past 10 turns. If a save-layout change breaks the save, migrate it with `playtest/migrate_save.py` (inserts empty space at an offset, fixes checksums), or remake it at the bag with the gba tools.
- **Found by the smoke test (2026-12-11):** Gastly and Sinistea can't win the first battle. Their only attacks are Ghost moves, which can't hit Normal Zigzagoon, and Tackle can't hit them: ~46 turns of stalemate until PP runs out. Fixed: Birch's attacker follows your type (`GetMonotypeFirstBattleMon`): Wurmple for Ghost, Zigzagoon otherwise. Smoke test now 54/54.
- **Tips for playtest agents:**
  - Set Text Speed FAST and Battle Scene OFF in Options first.
  - Tap A (hold 2, release ~60) to advance text; mashing A after a talk ends restarts the talk if you still face the NPC.
  - Littleroot: check the Poké Ball in May's room (2F) to meet the rival, or the north exit stays blocked.
  - Snapshots to skip the intro: copy `runs/<a>/states/X.ss` into `runs/<b>/states/` and `load_state`.
- **Smoke test,** on two emulators at once:
  - Boot a debug build, start a new game and pick a type.
  - Try each starter and win the first battle.
  - Screenshot every screen.
  - Read the party from RAM and check it matches the type.
- **Bug loop (T3, T4):**
  - Playtester agents, one type each, write reports with screenshots and an in-game save that reproduces the bug.
  - A fixer agent, in its own git worktree, reproduces the bug, fixes it, adds a `make check` test and replays.
  - You review the commits.
  - To launch a batch, say "use a workflow". The default is under 5 agents; raise it in `/config`.
- **Catches:**
  - Save states break after a rebuild (they point into the old ROM), so bug repros use in-game saves.
  - Cost grows with agents (5 agents ≈ 5×). Use them for checkpoints and sweeps.
  - This PC (16 cores, 15 GB) should run about 6 emulators alongside builds. T1 measures it.
- **Setup:** run `playtest/setup.sh`, restart Claude Code and approve the `gba` MCP server once.
- A `playtest/` folder holds the scripts, save states and reports.

**First playthrough sweep (2026-12-12)**, Grass run (Grookey) with the debug menu, at 0 and 8 badges:
- **Works:** type pick and starter bag; wild and trainer battles; visible encounters and the follower; DexNav (18 land + 5 surf, your type first); the TM clerk with badge tiers, prices, evolution items and one-time TMs (SOLD OUT); badge field moves (Fly and Flash in any Pokémon's menu); the relearner; IV/EV pages; level-up and move-replace screens.
- **Fixed:** TMs in shops showed only "TM001"; they now show the move name. The summary showed "No000" for non-Hoenn Pokémon; the National Pokédex is now always on (no Hoenn mode).
- **Open (P5):** Fisherman Andrew's Lv10 Tentacool on Route 103 beat a Lv6 starter twice, and Grookey has no Grass move until Lv6. Check early trainers' levels in B1.
- **Cosmetic, vanilla:** the right ball's label box overlaps the starter bag.
- **Not yet checked by hand:** off-type catch to the PC, evolving out of type, the new species (Clobbopus, Bramblin, Shieldon) in game. The tests cover the rules.

**T2 Balance simulator** (after P4, used in every balance chunk of P5). Expect this to take the most time of any phase.
- **Goal:** win-rate data for every type against every big battle: rival fights, Wally, admins, 8 gyms, E4 and Champion.
- **Status (2026-12-12): built and working.** `uv run playtest/sim.py` (`-n` teams per type and boss, `-j` emulators, `--bosses`, `--types`, `--rerun`, `--fights`). Rows are appended to `playtest/results/sim.csv` as battles finish (not in git: too big; `summary.csv` is).
  - **Two passes per type and boss:** a sample of `-n` random teams with one battle each, then the `--rerun` best and worst teams of the sample fight `--fights` more battles with new dice.
  - **Summary** (`playtest/results/summary.csv`, also printed): weak (the worst teams' win rate), average (the sample) and strong (the best teams'), then the sample split by level offset, held items or none, and moveset style, plus the best and worst team.
  - **What the sample varies:** level (3 to 0 below the boss ace), party size 3–6, moveset style (strongest attacks, coverage, coverage plus a status move, or the strongest attack plus three random moves), held items or none.
  - **Held items (assumption):** the type's boosting item on the lead (the planned mentor gift), Oran Berries on the rest (Sitrus from badge 3), Leftovers on one Pokémon from badge 6. No Mega Stones or choice items until S10 decides how the player gets them.
  - **Measured:** 3.0 battles/s on 12 emulators (480 battles, no crashes or timeouts), ~7,300 frames per battle. A stretch (18 types × 3 bosses × 200 teams) takes about 1 hour; all 13 bosses about 4.5 hours.
  - **Code:** `src/monotype_sim.c` (team builder, battle start and result), `gMonotypeSim` (the request and result in RAM), hooked from `ProcessPlayerFieldInput`. `B_FLAG_AI_VS_AI_BATTLE` is `FLAG_UNUSED_0x024`. The simulated player uses `AI_FLAG_SMART_TRAINER`.
  - **Bosses so far:** the 8 gym leaders, the E4 and Wallace, as they are in vanilla (`BOSSES` in `sim.py`). S8 adds the rival, Wally and admins.
  - **Not built yet:** fishing/Rock Smash/gift Pokémon in the pool, moves kept from earlier stages, tutor moves, Mega Stones, and the per-species and per-move report.
  - **Not exactly repeatable:** the same seed builds the same team, but the battle's dice differ between runs.
  - **Struct padding:** the game's compiler pads every struct to 4 bytes; `sim.py`'s `HEADER` and `SLOT` formats must match `struct MonotypeSim`.
  - **Upstream AI-vs-AI bugs fixed on the way** (single battles crashed): the AI player's switch-in read the partner's empty party (`battle_controller_player_partner.c`), and the "sent out" message read a missing partner name (`battle_message.c`). The player's side needs `gPartnerTrainerId` set to a partner ID.
  - **Harness:** `harness.lua` gained `write`, `until` (run until a byte has a value, tapping a button) and a crash report (pc, lr and the return addresses on the stack) instead of hanging.
  - **First numbers (vanilla bosses, 20 teams each, small sample):** Fire 30% and Ghost 45% against Roxanne; Steel 10% against Flannery; every tested type under 35% against Drake. A Fire Stone at badge 0 gives Arcanine before Roxanne.
- **Design (2026-12-12): a sim mode inside the debug ROM.**
  - The ROM reads a small spec from RAM: type, badges, level offset (−3 to 0 from the boss ace), party size (3–6), moveset style, seed, trainer. It builds a legal team, runs the fight AI-vs-AI with animations and text skipped (the test runner's headless path, made a runtime switch), writes the outcome, turns and HP left, and waits for the next spec. No reboot between battles.
  - **The ROM builds the teams**, so no data is copied into Python: species your type can own by that segment (starter line, early mons, segment picks, on-type wild species on reached maps, the legendary once owned), evolved as far as the level allows; moves from the level-up set at that level plus TMs sold at that badge count, plus egg moves after badge 3. Styles: best STAB only, and STAB plus coverage. Held items: none, or what shops sell by then. `make check` tests the generator.
  - **Harness:** a `write` command in `harness.lua`, and `playtest/sim.py`, which feeds 6 emulators and appends rows to `playtest/results/*.csv`. The same seed gives the same team and fight.
  - **Sampling:** ~200 random teams per type × boss, one fight each; then the best and worst 10 again with 20 seeds each.
  - **Speed:** to measure first (guess: ~1 s per battle per emulator, ~30 min per stretch). If too slow, run the same sim mode on `mgba-rom-test` (no window, all 16 cores), with specs patched into the ROM and results printed.
- **Output:** per boss: win rate by type at each level offset, the best and worst teams with movesets, and the win rate with and without each species and move (these point at the levers).
- **Lever order,** cheapest first: boss levels and swap-ins → boss sets → wild availability (move a pick earlier) → TM tier → evolution level → species stats or move power (these touch every type, so last).
- **Targets:** see Decided (balance planning).
- **What it can't tell:** the AI doesn't play like a human (switching, setup, item use), so it compares types with each other; it doesn't measure real difficulty. Check outliers by hand with the gba tools.
- **Feeds P5:** each B-chunk re-runs T2 for its stretch after every tuning change.

**T3 Checkpoint smoke runs** (after P6)
- Make save states at each badge for each type with the debug menu (team, badges, flags, warp).
- **Visual sweep:** every table species' battle sprites, icon, summary, follower and overworld sprite, plus menus and new messages. Claude reviews the screenshots.
- **Bug sweep:** fight each boss with AI-vs-AI on, and watch for:
  - softlocks (the screen stays frozen while buttons are pressed)
  - crashes
  - party-lock holes (read the party from RAM after every event)

**T4 Full playthroughs** (after P7)
- Claude plays a whole run for each type through the harness, saving a state at each badge so a crash only costs one segment.
- **Speed-ups:** AI-vs-AI for routine trainers, auto-run, instant text, and Repels or visible encounters to skip wild battles.
- **Report:** each run writes `playtest/<type>.md` with:
  - the team and levels at each boss
  - losses and grinding needed
  - items used
  - bugs, with screenshots
- **Order:** start with one weak type (Bug) to measure time and cost, then the rest weakest-first (Ice, Rock, Grass, Normal…) as background sessions.

## Loop audit (2026-12-15)
User: tie the features together, no boss Pokémon shared between features, nothing reachable early, no loose ends.
- **Overlaps fixed:** the den's totem is never from the line of one of the type's three trial guardians (`LineReaches` in `src/monotype_trials.c`); Juan's rematch team no longer repeats Glacia's Lapras and Walrein (Politoed and Gorebyss instead). Left as they are: trial guardians that are also wild picks or a starter (the trial hands you the Mega user on purpose), and Emerald's own repeats (Juan and Wallace, Winona's and Drake's Altaria).
- **Gates checked:** den, its mentor and its quest entry from badge 3; Vs. Seeker from badge 5; Gym and rival rematches, the Gold Bottle Cap and the den's Lv55 after the League; no Mega Stone before the second trial's Mega Ring; the debug menu is off in `make release` builds only: ship that build.
- **Regi chambers** (was item 13 above): the Sealed Chamber opens for a Champion with two Pokémon in the party (`CheckRelicanthWailord`), since no one-type party can hold Wailord and Relicanth. After the League every Pokémon's menu also offers Dig and Rock Smash, which the chambers ask for. A Pacifidlog villager gives the hint. Before the League nobody can open it.
- **Tie-ins:** the mentor's first trial call (badge 3) also tells of the den, Hyper Training and QUESTS; the mentor's goodbye after the League tells of the Gym rematches, Bottle Caps and the rival; QUESTS' Next Step becomes the rematch count after the League; the Totem Den entry names the mentor's training.
- **Still open:** Emerald's phone-call rematches work until Norman's Vs. Seeker, which then replaces them (his line says so); rematch teams and den rewards are not in the balance sim.

## Story audit (2026-12-15)
User: finish the story; dialogue must mesh, no plot holes, every line in character; research what was overlooked.
- **Answers:** Prof. Birch closes his study in the lab after the League (no mentor in the scene, no battle); Wally names the Pokémon he really caught.
- **Research:** fans' main complaints about Hoenn's rival are that the rival is friendly, has no ambition and stops mattering after Lilycove. The competitive rival and the League-door fight already answered that, but every line outside the six fights was still Emerald's friendly one.
- **Rival, one voice everywhere** (`RIVAL` and `TEXTS` in `dev_scripts/monotype_boss_text.py`): first meeting upstairs, Pokédex and Poké Balls in the lab, Oldale, the Route 104 Match Call battle, Lavaridge's Go-Goggles, the Champion's room, the room and lab after the League, and all 15 phone calls. May and Brendan share the text.
- **Wally:** `special BufferMonotypeWallyMon` puts his first Pokémon in `{STR_VAR_1}` (Mauville, Wanda's house, Fortree); type lines get it from `wally()` in the generator (`{WM}`). Later lines say "my first POKéMON has evolved" instead of KIRLIA and GARDEVOIR. His Fortree type line no longer compares his type to yours: it is the same type.
- **Field moves:** Norman, the Cutter, the Flash hiker, Wallace's Waterfall hand-over, Scott in the school and the Route 118 fisherman said a Pokémon must learn the HM. They now say the Badge is enough.
- **Petalburg Center:** the woman explained types with Treecko, Torchic or Mudkip; she now uses your type and a type that beats it (`LINE_PETALBURG_TYPES`).
- **Birch's study** (`EventScript_BirchClosesStudy`, `FLAG_BIRCH_CLOSED_STUDY`, `LINE_BIRCH_STUDY`): once, to the Champion: one finding per type and a nod to starting again with another type.
- **Left:** in-game trade NPCs still ask for Pokémon of any type, which most runs cannot hold in the party. Battle Frontier, contest and FRLG-map text was not read. Route trainers' lines are Emerald's.

## Agent playthroughs (T4, decided 2026-12-15)
User: final balancing. Agents of different knowledge levels play the whole game, every optional battle taken, to get win rates with real parties and playtime (a proxy for enjoyment).
- **Answers:** 9 runs per type (novice, average, expert × the 3 starters); Sonnet for all, the knowledge level is the prompt and the tools; agents catch and level like a normal player and use items; a run is stopped and recorded as stuck after 5 losses to one boss or 2 game-hours without progress.
- **Order:** all 9 Fire runs first, then one type after the other, so a type's win rates can be tuned as soon as its runs finish.
- **Crash-proof:** every run must pick up where it left off after a PC crash.
- **Plan:** the harness walks and the agent decides. (1) Lua compound commands, built; (2) game-aware MCP tools that return text: `state`, `go_to`, `battle`, `todo` (unbeaten trainers on the map), `checkpoint`; (3) `playtest/playthrough.py` launches headless Sonnet sessions in tmux, resumes them, and writes one CSV row per boss attempt plus playtime totals; (4) pilot: Fire to badge 1, to measure tokens and time before the 9 runs.
- **Lua commands (built):** `path POSITION STEPS [CONDITION…]` walks a route and says why it stopped; `untilany MAX BUTTONS CONDITION…` runs until one of several memory conditions; `watch` and `eventlog` write a line with the frame number whenever watched bytes change (battles, badges, map), flushed at once; `autostate PATH FRAMES` saves a snapshot to two files in turn, so a crash mid-write leaves one whole. Places can follow a pointer (`*ADDRESS+OFFSET`), for the save data. `uv run playtest/check_harness.py` tests them.
- **MCP tools (built, `playtest/play_tools.py`):** `state` (party, bag, money, the quest log's next step), `look` (the map as a text grid with people, doors, exits and the wild Pokémon in view, by name and type), `go` (travel by name across maps: a map, the nearest Pokémon Center, Mart or Gym, a trainer, a wild Pokémon; it plans doors, ledges, stairs, Surf, Cut, Rock Smash, Dive and Waterfall by the Badges held), `walk_to`, `steps`, `interact`, `advance` (reads on, pressing A only where text waits, and stops at every decision), `battle` (fight N with repeat, ball, item, switch, run, double-battle targets), `heal`, `buy`, `save`, `use_item`, `keys` (a row of presses and a picture, for other menus), `type_chart`, `todo` (trainers not beaten), `note` and `notes`. All input goes through the buttons; nothing writes the game's memory. `start(resume=True)` goes back to the last snapshot. `uv run playtest/check_play.py` tests them.
- **Books, kept by the tools** in `playtest/runs/NAME/`: `battles.csv` (every battle: opponent, both parties, result, the game's play time), `status.json` (badges, play time, done or stuck by the stuck rule), `journal.md` (the agent's notes, plus lines the tools write themselves for a badge, a catch and a loss). After 20 game-minutes without progress the tools tell the agent so.
- **Launcher (built):** `uv run playtest/playthrough.py FIRE` runs a type's nine runs, three at a time, as headless Sonnet sessions that see only the gba tools (experts may also read the repo). A session ends after 250 tool calls (`--turns`) and a fresh one takes over from the journal, because a long session re-reads its whole history at every call. It restarts a session that ends or stalls, and after a crash the same command resumes every unfinished run. `--until N` ends runs at N badges, `--report` prints the table and writes `playtest/results/playthrough_runs.csv` and `playthrough_battles.csv`.
- **Decided while building:** runs start from the save at Birch's bag (the intro before it has no gameplay); default Options (no fast battles, animations on), so play time is what a player would see; a run ends at the Hall of Fame; the catch nickname question is answered No by the tools.
- **Trial (2026-12-15), one average Fire run to Badge 1:** sessions 1 and 2 with the first tools: 32 game-minutes for $2.77, most calls spent walking and in menus. Sessions 3 and 4 with `go` and the errand tools: 43 game-minutes for $1.73, Badge 1 at 1:15 of play after 4 losses to Roxanne (solo Charmander/Charmeleon; it won at Lv19 with Super Potions). Rough projection: $40 to $70 a full run.
- **Plan changed (user, 2026-12-15): win rates come from the simulator, agents only play for playtime and bugs.** One Sonnet run costs about 15% of a 5-hour usage window per hour and 5–6% of a week (6–8 million tokens read per game-hour after cutting sessions to 80 calls and adding `train`, `lead`, live Gym barriers); nine at once is out of reach, and Haiku could not play (stuck in Oldale for an hour, 0 badges). So: the simulator fights every boss for all 18 types with many sampled parties at three skills, and three Sonnet runs per type (one per starter) give the timeline and the bugs. Their parties and levels at each boss should be fed back into the simulator's sampling (not built).
- **Simulator skills (2026-12-15):** `skill` in the request: weak = avoids useless moves only, average = route-trainer AI, strong = boss AI with switching; 2, 3 or 4 healing items (Potion before badge 2, Super to 4, Hyper to 7, Full Restore at the League), and bosses now use their items too. Every earlier sim's player in single battles had played with the *boss's* AI flags (`BattleAI_SetupFlags` overwrote battler 0): earlier numbers are in `playtest/results/sim-before-skills.csv` and are not comparable. First trial (Fire and Water against Roxanne, Flannery, Wallace, 240 battles a skill): weak 33%, average 64%, strong 64%. The long run is `sh playtest/overnight.sh`: 29 bosses x 18 types x 120 teams x 3 skills plus reruns, about 213,000 battles, about 35 hours.
- **Simulator teams (2026-12-15, user: add both):** the trial guardians join from badges 3, 5 and 7 at their trial levels (half the teams take them all, the rest may have one like any catch), the second guardian holds its Mega Stone or power item when the team uses items, and the bag has the Mega Ring from badge 5. A third of the teams have the `carry` shape the agent runs showed: one Pokémon 5 levels over, the rest at two thirds of the level. The open point above (Mega Stone and gifts not in the sim) is closed by this.
- **Same run on to Badge 2 (sessions 5 to 7, 150 calls each):** Badge 2 at 2:41 of play, $7.41 in all, 144 battles, 5 caught, 8 trainer losses (4 to Roxanne, 4 to Brawly, both won by one over-levelled Charmeleon with Super Potions; the catches stayed at Lv8 to 12). Sessions 5 to 7 cost $2.91 for 1:26 of play, about $2 a game-hour, so a 25 to 40 hour run is roughly $50 to $80.
- **Not built:** a fixed clock and seed (runs are not exactly repeatable); Strength boulders, the cable car, boats and other story transport are not planned by `go` (the agent does them by hand).

## Open questions
- **Act 2:** how big is the new area, how many gyms, and what is the story hook after the Champion?
- **Visuals:** which characters and Pokémon get new sprites, and which move animations change?
- **Raids:** where are the raid dens, and what are the reward tables?
- **Mentors:** which 18 specialists? What are the quest beats per type?
- **Optional leaders:** what are their rewards?
- **Quest log:** which side quests? (S9)
- **DexNav level bonus:** expansion gives DexNav finds a 4% chance of +10 levels. Keep it or turn it off?
- **Dual-type mode:** how do starters and the legendary work (which type's tables are used)?

## Implementation notes
- The party lock check is `IsBoxMonAllowedInParty()` in `src/monotype.c`. It's called from:
  - `GiveCapturedMonToPlayer` and `GiveScriptedMonToPlayer` (`src/pokemon.c`)
  - the catch swap prompt
  - daycare eggs
  - in-game trades
  - the PC storage screen
- Not covered: link trades with another cartridge.
- **P1 hooks:**
  - Evolutions: `GetMonotypeEvolutionResult` decides; the warning, the PC message and the move are in `Task_EvolutionScene` (`src/evolution_scene.c`). `SendPartyMonToPC` also shifts `gTriedEvolving` and `gLeveledUpInBattle`, which the battle, overworld and script evolution loops use.
  - Off-type Shedinja goes to the PC in `CreateShedinja`.
  - Stones ask first in `ItemUseCB_EvolutionStone` (`src/party_menu.c`).
  - Form changes: `IsPartyFormChangeBlocked` in `TryFormChange` and `TryBoxMonFormChange` (outside battle only). Items that would change the form are refused when given (`IsHeldItemBlockedByMonotype`).
  - Badge field moves: `ScrCmd_checkfieldmove` (`src/scrcmd.c`) falls back to the first Pokémon, `PartyHasMonWithSurf` accepts the badge, and `sBadgeFieldMoves` in `SetPartyMonFieldSelectionActions` adds Fly and Flash to every menu.
  - Diancite is given after the Sky Pillar catch on Rock runs, not held in battle, so the player sees it and a smart wild AI (`WE_SMART_WILD_AI_FLAG`) could never Mega Evolve Diancie.
- Held-item form changes (Arceus plates etc.) are `FORM_CHANGE_ITEM_HOLD` entries in `src/data/pokemon/form_change_tables.h`.
- Per-type tables (starters, early wild mons, legendaries) are in `src/monotype.c`. The player's type is `VAR_MONOTYPE`.
- **Story hooks (S4):**
  - Sootopolis cutscene: `special Script_DoRayquazaScene` in `data/maps/SootopolisCity/scripts.inc`. With `VAR_0x8004 = FALSE` it plays only the Groudon–Kyogre clash; with `TRUE` it adds Rayquaza's drawn scenes (`src/rayquaza_scene.c`, `graphics/rayquaza_scene/`). The scene also uses the Rayquaza object `LOCALID_SOOTOPOLIS_RAYQUAZA` and `playmoncry SPECIES_RAYQUAZA`.
  - `SetMonotypeLegendaryGfx` already swaps the Sky Pillar top sprite.
  - Regi puzzles (`src/braille_puzzles.c`): `CheckRelicanthWailord` checks for Wailord first and Relicanth last. The Dig, Rock Smash and Flash hooks are in `src/fldeff_dig.c`, `src/fldeff_rocksmash.c` and `src/fldeff_flash.c`.
  - Wally's tutorial Pokémon: `CreateMaleMon(..., SPECIES_RALTS, 5)` in `src/battle_setup.c`.
  - The new-game speech is the `Task_NewGameBirchSpeech_*` chain in `src/main_menu.c`.
  - Hall of Fame records: `struct HallofFameMon` (`include/hall_of_fame.h`) holds species, level, personality, shininess and nickname.
  - The roamer starts in `data/scripts/players_house.inc` (`special InitRoamer`).
- **Move hooks (P3):**
  - TM shop tiers: `gTMsForSaleByBadges` and `ShopCriteria_TMUnlocked` in `src/shop_criteria.c`; every TM item has it as `.shopCriteriaFunc`. TMs are numbered in unlock order, so reordering `FOREACH_TM` moves them between tiers.
  - The TM clerk is `Common_EventScript_TMClerk` (`data/scripts/tm_shop.inc`), placed at (1,2) behind each mart counter.
  - Shop TM names: `BuyMenuSetListEntry` (`src/shop.c`) prints the move name for `POCKET_TM_HM` items.
- **National Pokédex:** `IsNationalPokedexEnabled()` (`src/event_data.c`) always returns TRUE; `src/pokedex.c` forces National mode and the search menu has only the National option.
  - Tutor menus: `MoveTutor_EventScript_PushMove` in `data/scripts/move_tutors.inc`. `make_tutors.py` finds tutor moves only by `setvar VAR_0x8005` lines (or `move_tutor`), even in comments.
  - Dynamic menus return `MULTI_B_PRESSED` (127, also `MOVE_WATERFALL`) on B.
  - SaveBlock1 has 128 bytes left (15744 of 15872).
  - A build may regenerate `src/data/pokemon/all_learnables.json` with different content; restore it with `git checkout`.

## Done
- Party lock. Off-type Pokémon go to the PC from catches, gifts, daycare eggs and in-game trades, and the PC won't let you move them into the party ("It doesn't match your type!"). Eggs count by their species. If the PC is full, the Pokémon goes to the party rather than being lost.
- Type pick, type starters, early wild mons, type legendary. All tables are in `src/monotype.c`.
- **P1 (2026-12-11):**
  - New starter trios and early mons; Abra and Spoink know Confusion at Lv1.
  - Legendary at Lv50: Arceus (Normal), Diancie + Diancite (Rock), Landorus-Therian (Ground), Palkia (Water).
  - Evolving out of your type sends the Pokémon to the PC. A warning comes first (hold B to stop), stones ask first, and your last Pokémon able to battle stays. A full PC keeps it in the party.
  - Shedinja follows the party lock.
  - Form changes that would drop your type are blocked outside battle, and items that would cause one can't be given.
  - HMs need only the badge.
  - QoL: reusable TMs, move relearner, IV/EV screen, followers, no battle intro slide, Exp. Share key item.
  - Shinies: 1/4096 base, double for your type.
  - `test/monotype.c` checks each whole evolution line keeps its type, that starters (Lv5) and early mons (Lv2) know a damaging move, that no starter is an early mon, and the evolution, form and badge rules.
- **P2 (2026-12-11):** four commits, each with `make check` and the smoke test (54/54):
  - Retypes: 38 species and 10 Megas that keep their base form's types. Gigantamax forms keep official types (Dynamax is off).
  - Base stats: 36 RP stat lines, Polished Crystal's Marowak, Dugtrio and Liepard to 450, Genesect (all Drives) and Zarude (both forms) +80. Every final form in Hoenn and our tables is now at 450+ except the exempt four. Illumise ended at 465 (RP's listed values; IDEAS had said 450).
  - Megas of stat-buffed species get the same buffs, so each stays +100 over its new base: Beedrill, Glalie, Banette, Absol (both Megas), Mawile and Sableye.
  - Abilities: the RP and PC changes under Abilities. Azurill already had Huge Power.
  - Evolutions: all of S5, plus Obstagoon's time-of-day condition dropped (same rule).
  - Expansion tests that used changed species as plain examples now use unchanged ones, or set the old ability. Four test groups skip themselves with `ASSUME` while our data differs: Clangorous Soul (Mega Charizard Y), one AI damage test (Typhlosion), Leek crits (Farfetch'd Speed) and the Leader's Crest tracker (Kingambit).
- **P3 (2026-12-11):** four commits, each with `make check` and the smoke test (54/54):
  - 100 TMs (TM001–TM100) numbered in the order shops unlock them, priced by tier. The TM pocket holds 108, which grew SaveBlock1 by 176 bytes: **old saves don't load**; `playtest/migrate_save.py` converts them.
  - Every Poké Mart has a TM clerk whose stock grows with badges. Lilycove 4F sells attacking TMs (left) and status TMs (right), filtered the same way.
  - Gym TMs: Wattson Volt Switch, Winona Brave Bird, Juan Hydro Pump. Dropped TMs given elsewhere became modern ones (Steven Smart Strike, Cozmo Body Slam, item balls, Game Corner, Trainer Hill…).
  - Tutors are free and reusable. Seven gained menus: Slateport punches; Mauville screens; Verdanturf Leech Life and terrains; Lavaridge Wild Charge and Icicle Crash; Fortree Roost and Hurricane; Lilycove Leaf Storm; Mossdeep Aura Sphere and Focus Blast. Each keeps its old move.
  - Relearner: egg moves after badge 3, TM moves on, tutor moves off.
  - Move buffs and the six learnset edits from S6.
  - Tests: TM shop tiers and prices, Secret Power, the relearner and the STAB rule. Upstream tests that relied on Rock Tomb's and Rock Slide's old accuracy now use Rock Throw; the Swarm test skips itself (Bug Bite 70).

## Sources
- **Renegade Platinum (RP):**
  - [Pokémon changes](https://www.emulatorhacks.com/2021/03/pokemon-renegade-platinum-pokemon.html)
  - [Changelog](https://fredericdlugi.github.io/platinum-renegade-wiki/changelog)
- **Polished Crystal (PC):** [type, ability and stat changes](https://github-wiki-see.page/m/Rangi42/polishedcrystal/wiki/Pokemon-Type%2C-Evolution%2C-Ability%2C-and-Stat-Changes)
- **Unbound:**
  - [PokéCommunity thread](https://www.pokecommunity.com/threads/pokemon-unbound-completed.382178/)
  - [GameBrew](https://www.gamebrew.org/wiki/Pokemon_Unbound_GBA)
  - [Shiny Charm](https://unboundwiki.com/items/key-items/shiny-charm/)
- **Lazarus:** [2.0 update](https://retrohandhelds.gg/pokemon-lazarus-gets-its-biggest-update-since-launch/)
- **Emerald Imperium:** [game info](https://emeraldimperium.pages.dev/game-info.html)
- **Seaglass:** [cheat codes](https://www.pokemoncoders.com/pokemon-emerald-seaglass-cheats/)
- **Story research (S4):**
  - [Unbound player reviews](https://www.backloggd.com/reviews/everyone/week/recent:asc/pokemon-unbound/)
  - [Unbound on TV Tropes](https://www.tvtropes.org/pmwiki/pmwiki.php/VideoGame/PokemonUnbound)
  - [Epoch Emerald 2.0](https://www.generationamiga.com/2026/08/20/pokemon-epoch-emerald-2-0-expands-the-classic-with-new-pokemon-gyms-and-battles/)
- **Elite Redux:** [PokéCommunity thread](https://www.pokecommunity.com/threads/499227/)
- **Radical Red:** [GameBrew](https://www.gamebrew.org/wiki/Pokemon_Radical_Red_GBA)
- **Smogon monotype:**
  - [Not All Types Are Equal](https://www.smogon.com/articles/monotype-not-equal-types)
  - [Lesser Used Monotypes](https://smogon.com/articles/lesser-used-monotypes)
- **Monotype challenge rules:** [PokéCommunity](https://www.pokecommunity.com/threads/the-monotype-challenge-v8-tera-edition.489918/)

## Built Dec 16 (after the first long sim: 73,000 battles, Gyms 1-8 and Sidney, Phoebe, Glacia)
- **Exp. Share with the Pokédex.** Prof. Birch gives it with the Pokédex, already switched on, so every catch grows with the team from the start and nobody has to grind a bench (the agents spent 5 game-hours on it before Brawly).
- **Mr. Stone's reward is an Egg** (it was the Exp. Share): a strong Pokémon of your type. Normal Tauros, Fighting Heracross, Flying Archen, Poison Varoom, Ground Swinub, Rock Kabuto, Bug Heracross, Ghost Sinistea, Steel Duraludon, Fire Larvesta, Water Tirtouga, Grass Capsakid, Electric Arctozolt, Psychic Flittle, Ice Arctovish, Dragon Jangmo-o, Dark Deino, Fairy Mawile (`gMonotypeEggMons`). The sim's teams may hold it from Badge 2.
- **Flying up** (51% mean, 28% against Roxanne, 30% against Wattson): Gligar is a starter in Fletchling's place, Hawlucha is in the first grass in Pidove's place; Pidove and Fletchling moved to segment 5.
- **Steel up** (56% mean, 33% against Brawly, 31% against Juan): Skarmory joins segment 1 (Flying moves for Brawly); the Egg is Duraludon, which resists Water and Electric. (Bronzor in the first grass failed the STAB-by-Lv10 test.)
- **Ghost slightly down** (78% mean): Greavard is a starter in Sinistea's place, Honedge moved from segment 1 to 7, Galarian Corsola and Bramblin fill segment 1.
- **Starter gaps:** none over 15 points once grouped by starter line, so no other starter changed.
- **Bosses:** unchanged on purpose. Tate and Liza 43%, Juan 51%, Norman 52%, Winona 71% for an average player; read again after the next sim, since the Exp. Share raises levels (each level is worth about 10 points).
- **Quest log:** "Next Step" names the rival on Route 103 before the Pokédex and the four story steps between Badges 6 and 7.
- **Small fixes:** the Escape Rope is a priced item again (as a key item the Marts sold it for ¥0); the rich kids on Route 104 carry a Super Potion, not a Full Restore.
- **Sim:** the simulated player's Pokémon no longer attack each other in double battles (the flag was missing: weak players won 1% against Tate and Liza). The long run is cut to average hands on every team and weak hands on a third: 84,000 battles.

## Decided Dec 16, evening (after the round 2 sim, 83,500 battles)
- **Balance bands are read at level** (the player's team at the boss's ace level; the sim samples −1 to +1),
  with targets 5 points over the old ones: 75% at Roxanne falling to 60% at the Champion (Brawly 72, Wattson 70,
  Flannery 67, Norman 65, Winona 63, Tate and Liza 61, Juan 59, the Elite Four 62, Wallace 60).
- **Gyms:** Roxanne, Brawly, Wattson, Tate and Liza unchanged. Flannery, Norman and Juan one level up, Winona two:
  the whole team. The sim keeps the player at the old ace level (where the Fire agent arrived for Badges 1–5).
- **League:** the per-type level-shift tool, with the new targets, two or three rounds.
- **Good enough (user, Dec 17):** a boss's average within ±10 points of its target is fine; tuning stops once
  every Gym and League member is there. Then low-cost agent playthroughs look for gameplay bugs.
- **Cells over 90% (user, Dec 17):** Roxanne's whole team is a level higher against Ice, Steel and Poison,
  Brawly's against Flying, Fairy, Bug and Psychic (first fights only: `levelUpTypes` in sMonotypeBosses). Juan
  meets Dragon with a pair of its own, Azumarill (Play Rough) and Lapras (Ice Beam), in the first fight and the
  rematch (Dragon won 93%: it resists Water).
- **QUESTS' story steps (user, Dec 17):** while fewer than three trials are done, the Sky Pillar step says "Pass the
  THREE TRIALS first. Then climb the SKY PILLAR..."; after Badge 1, from the Devon goods' theft until they're back:
  "TEAM AQUA stole DEVON's GOODS. Chase the thief east along ROUTE 116." (no tunnel name: user's cut). Agent runs
  waited hours at the Sootopolis Gym and at Mr. Briney's boat.
  Two more, kept vague on purpose ("not a walkthrough", user, Dec 17): after Badge 2 until the goods are delivered,
  "CAPT. STERN in SLATEPORT CITY is still waiting for DEVON's GOODS."; after Badge 3, "TEAM MAGMA was seen on the
  roads north of MAUVILLE CITY." until Meteor Falls, then "TEAM MAGMA is up to something on MT. CHIMNEY. LAVARIDGE
  TOWN lies below it." until Maxie is beaten there.
- **QUESTS' story steps, part 2 (user, Dec 17: "do the two gameplay fixes"):** after Badge 5, until the Weather Institute
  is cleared, Next Step reads "TEAM AQUA has taken over the WEATHER INSTITUTE on ROUTE 119." Between Badges 6 and 7
  the steps now come in the game's order: Mt. Pyre's summit, Team Magma's hideout on Jagged Pass, then Capt. Stern at
  the Harbor (the Harbor scene only opens after the hideout; the old order sent a run to the Harbor for hours).
- **Pikachu starts with Quick Attack (user, Dec 17)** in place of Growl (`CB2_GiveStarter`). Gen 9's Lv5 Pikachu
  drops it from its first four, and Electric's rival leads with a Ground starter on Route 103: no Poké Balls yet, so
  Pikachu alone couldn't touch it until Feint at Lv16 (a Haiku run lost 4 times). The smoke test checks it.
- **Field moves need only their Badge, and the game says so (user, Dec 17: "put it in both places").** The HM's
  "teach" list says NOT ABLE for most of a monotype party, which misled an agent for two hours. After any HM is
  received: "Field moves need only their BADGE. / No POKéMON has to learn this HM." (`EventScript_TryMonotypeHMNote`,
  only once a type is picked). Each mentor's Rustboro scene (badge 1) says it in their own voice, second box.
- **The rival and the villains stay as they are**, except: the Ever Grande rival is 2 levels lower against
  Normal and Poison (33% and 35% at level). **Bug moves to Flannery's softer swap pair** (38% at level).
- **Seafloor Cavern:** the boulder that can jam is a Rock Smash rock instead.
- **Hints:** the Mossdeep Gym guide explains the switches in one line; each type's mentor names an answer to
  Roxanne and the Rustboro TM for it before the first Gym.
- **Escape Rope:** stays single-use and bought.
- **Sim tonight:** every fight, average players, −1 to +1 levels; then the League shift rounds.
- **Playthroughs:** Fire 1 parked at 7 badges; Fire 2 starts over on the new ROM.
- **Human testers' notes (user, Dec 17), built:**
  - A catch that isn't your type says why it skips the party: "ZIGZAGOON isn't a FLYING type, so it was sent to
    someone's PC, in box "BOX1."" (two battle strings, `B_MSG_OFFTYPE_*`).
  - Exchange center: the three picks are made in one visit to the box. A pick fades and the box says "1 of 3 picked.
    Pick two more."; the screen closes after the third (`MENU_SELECT` in `src/pokemon_storage_system.c`).
  - Strong and weak moves: the move menu shows a green up arrow (two for x4), a red down arrow (two for x1/4) or a
    red X (no effect) after "PP", for every foe (`B_SHOW_EFFECTIVENESS` is ALWAYS now: types already show by the HP
    bars). The old signs were a circle and triangles, and only for species seen before.
  - Slow text and walking: not reproduced. `uv run playtest/lag_survey.py` (from playtest/) warps to every town,
    route and cave and counts dropped frames: none over 3% on average, only hitches of about 8 frames when a map
    loads. Open: ask the testers where, at what time of day, and on which emulator or device.
  - Start menu clutter: seven rows now (user, Dec 17: "Do both of the fixes for seven rows"). QUESTS has no row:
    SELECT on the start menu opens it, and a small window in the top left corner says so. The DexNav has no row:
    R on the POKéDEX list opens it (same rule as before: not on maps without wild Pokémon), and B there goes back
    to the start menu. Open: the POKéDEX screen doesn't say "R: DEXNAV" yet; that goes in with its new look.
  - POKéDEX new look (user, Dec 17: "overhaul the Pokédex UI to be modern and user friendly"). Picked: design A
    (list with a card), colour scheme 4 (the player's type), "Weak to" added, the other new facts dropped ("Best
    level", "Lives in", the my-type filter). Also asked: a more modern text font at the same size, the DexNav keeps
    its rows (5 water, 3 x 6 land), and the map in the same style.
    - Built (Dec 17): the graph paper is gone, cards are white with grey outlines on a flat page, and every red is
      the player's type's colour (`sMonotypeDexColors` in `src/pokedex_plus_hgss.c`; the list, info, stats,
      evolutions, forms, cry and size pages). "Weak to: ..." sits under the picture on the info page (x4 types
      first, marked). "R DEXNAV" is written under the list; R beeps where the DexNav can't open.
    - The DexNav has the same page, grey outlines and type-coloured headers; its layout is unchanged.
    - The Hoenn map (Town Map, Fly, PokéNav, the area page) is flat: one sea, one land, sand routes, two blues.
    - Font: the small letters are one pixel taller in all nine fonts; widths are unchanged, so no text moved.
    - All of it is drawn by `dev_scripts/monotype_dex_gfx.py` and `dev_scripts/monotype_font.py` from the
      original files in git, so both can be rerun or tuned.
    - Design A's list (user, Dec 17: "Go to the full design A list layout, then do the search screen, then the
      font. Finally make sure the map is updated everywhere"), built: a header bar (title; Seen, Own and the
      type's own count as text), the list in a card on the left (numbers of the player's type in the type's
      colour), a detail card on the right (one picture, the name, type chips, "Weak to" on two lines), button hints
      along the bottom. Gone from the list: the stat bars (the stats page has them), the logo, the spinning Ball,
      the scroll arrows. Not built: icons in the rows (rows are 16 pixels high, icons 32), and the card's
      number and category line (no room beside the weaknesses).
    - Search screen: no graph paper, slate bar, grey labels; the chosen button, label and box in the type's colour.
    - Font, second pass: capital I has narrow serifs. The other capitals and the digits were plain already.
    - Map: Kanto's and the Sevii Islands' maps got the same flat colours; the PokéNav's map uses Hoenn's and was
      checked on screen (its 2x zoom view still shows big pixels: the drawing is 1x). The Fly map was checked.
    - Type colours were darkened for Normal, Ground, Rock, Bug, Grass, Electric, Ice and Fairy so the white header
      text reads; only Flying was looked at on screen.
    - Open: the PokéNav's own green frame, the Frontier Pass map and the city pictures in the zoom view are as
      they were.
  - BATTLE SPEED FAST hung the battle after a thrown Poké Ball (and after any trip to the bag): fixed. The fade that
    brings the battle screen back counted its end with `++` on a 1-bit field; run twice a frame it wrapped to 0
    and never ended (`UpdateHardwarePaletteFade` in `src/palette.c`, now `= TRUE`).


## For discussion after the Dec 18 runs (user, Dec 18; nothing decided or built yet)

1. **All text as legible as the text boxes.** The new font is in the dialogue boxes, but not everywhere: Pokémon
   names and HP on the battle cards and the POKéMON party menu still use the old one. Goal: every piece of text
   as readable as the text-box text.
   - To find out: a list of every screen still on an old font (battle health boxes, party menu, bag, summary,
     shop, PC, naming, options, save, trainer card, PokéNav, Fly map labels), and which of them draw text from
     tile graphics and not from a font (those need new art, not a font switch).
2. **Modern party menu and battle menu**, in the style already used for the Pokédex and map. Wanted: a few
   different ideas, shown as design options, for each UI part that still looks dated.
   - To find out: which parts those are (party menu, battle action and move menus, health boxes, bag, summary
     screen, start menu, shop, PC boxes), and what each redesign costs in tiles, palettes and code.
3. **The Champion is the last boss of the whole game.** Move the other legendary catches and the "post game"
   to before the Champion. Scale up the League and the later Gyms to fit: the Champion's team around levels
   70 to 75, and the player has by then seen every legendary on the map, so their team is strong. The story
   and quest line need adjusting to this longer loop, maybe with more Gyms or bosses. The game should not get
   very long, but it should use the whole map and all the available Pokémon, so that at the end the player
   feels powerful and has seen everything.
   - To research: how Radical Red reaches its higher-level Elite Four (level curve, level caps, what sits
     between Gym 8 and the League), and how other hacks do it.
   - To work out: what counts as post game here today (legendaries, trials, Sky Pillar, rematches, anything
     gated on the Hall of Fame flag) and what each needs to move earlier; a level curve from Gym 5 to the
     Champion; where extra bosses could stand without adding much length; what happens after the credits.
   - Measured, for the curve: in the Dec 17 runs the agents' best Pokémon was already 11 to 17 levels above
     the League's aces (teams at 60 to 69 against aces at 49 to 54), see `playtest/FINDINGS.md`.

### Research for the three ideas (Dec 18; nothing built yet)
**1. Text.** Measured on the font sheets: the text-box font (`FONT_NORMAL`) has capitals 9 rows high and
lower-case 7; `FONT_SMALL` has 7 and 6. The battle health boxes (name, level, HP numbers) and the party menu
(name, level, HP) are the screens still on `FONT_SMALL`; the bag, trainer card, START menu and move menu
already use the tall fonts. `FONT_NARROW` has the text box's heights at `FONT_SMALL`'s widths ("Blastoise":
43 px against 44), so the words fit sideways, but not in height: the health box leaves 8 rows for HP numbers
that need 9, and the party rows hold name and level 9 rows apart. Both boxes need new art, so this is done
together with idea 2.

**2. Party and battle menus.** Design options drawn with the game's fonts at GBA size
(`playtest/results/dex/mock.py`, sheets in `playtest/results/dex/ui/options-*.png`): party A rows, B grid,
C today's layout flat; battle A white cards and coloured buttons, B slim dark bars, C today's boxes with
bigger text; move menu A buttons in the move's type colour, B list with a type chip. The user picks.

**3. Champion last.**
- What is post game here today: Gym and rival rematches, the den's level 55, the Gold Bottle Cap, the Sealed
  Chamber (`CheckRelicanthWailord` asks for the Hall of Fame), the weather caves (the Weather Institute
  scientist), the ferry, Trainer Hill, the Battle Frontier, Steven at Meteor Falls.
- **The six spots still hold Emerald's own Pokémon** (Terra Cave is `setwildbattle SPECIES_GROUDON, 70`): the
  type legendaries of the table under Content were planned and never built. The roamer can't be a spot a
  player must see; Southern Island could take its place.
- Levels today (aces): Tate & Liza 43, Juan 47, Elite Four 50, Champion 52. The agents arrived at the League
  with teams at 60 to 69.
- Radical Red 4.1 (level caps, normal mode): Gyms 15, 27, 34, 44, 59, 68, 76, 81, League 85. Only 4 levels lie
  between Gym 8 and the League; the climb is spread over the whole game and filled with required fights
  between Gyms: Rocket bosses (Giovanni three times, at 47, 57 and 80), rivals, and rematches with the first
  three Leaders at 59 before Gym 6. Caps rise with each Badge.
  [level caps](https://radicalredtracker.com/level-caps), [bosses](https://radicalredtracker.com/bosses)
- Unbound: the level cap with eight Badges is 66 on its normal setting and 75 on the hard ones.
  [guide](https://www.pokemoncoders.com/level-caps-in-pokemon-unbound/)
- Not found: how either hack feeds the levels (candies, Exp. Share); Inclement Emerald and Seaglass.

### Decided (user, Dec 18)
- **Party menu: design A**, six full-width rows (icon, big name, level, HP bar, HP numbers on one line).
- **Battle screen: design A**, white cards with big names, and FIGHT / BAG / POKéMON / RUN as four coloured
  buttons. **Move menu: design B**, a list with PP, a type chip and the strong/weak arrow in a side panel.
- **League gate: three of the six legendary spots.** The spots open after Gym 8 and hold legendaries of the
  player's type; the quest log leads to all six, Victory Road opens after any three.
- **Level curve: the climb comes after Gym 8.** Gyms stay as tuned; legendaries at 52 to 62, Elite Four 64 to
  70, Champion about 73.
- **Extra bosses: Maxie and Archie** (a last try for a legendary at Terra Cave and Marine Cave) **and the Gym
  Leader rematches before the League**, with four of the eight rematches required ("make it work with the
  story").
- **After the credits: Battle Frontier, Trainer Hill, daily rematches and NG+ only.** No new boss.
- **Lower the League, no new rewards** (user, Dec 18, 15:50, after the first build): the fights on the new
  stretch carry a team from Lv47 at Juan to about Lv58 at Sidney, by the game's experience formula
  (`playtest/results/dex/exp.py`). The offered alternatives were Exp. Candy rewards for spots and rematches, or
  keeping 64 to 73 and letting players grind. So the curve follows the fights, and the Champion is not at 70.

### Built Dec 18 (ideas 1 to 3)
- **Battle screen and party menu** (designs A, A and B): `dev_scripts/monotype_battle_gfx.py` and
  `dev_scripts/monotype_party_gfx.py` redraw the art; the code is in `src/battle_interface.c`,
  `src/battle_controller_player.c`, `src/party_menu.c`. Still in the old style: the battle Yes/No and level-up
  boxes, the party's SUMMARY/SWITCH menu frame, multi-battle party layouts, the Safari health box, the summary
  screen.
- **Champion last.** After Badge 8 Juan says what the League now asks; QUESTS shows the counts in Next Step
  and a new entry, Legends, hints at the spots still open.
  - **Six spots** (`sSpotLegendaries` in `src/monotype.c`, the table under Content with the Cave of Origin in
    the roamer's column): Cave of Origin Lv50, Desert Ruins 51, Island Cave 52, Ancient Tomb 53, Terra Cave 54,
    Marine Cave 55. A spot counts once its Pokémon is caught or beaten; running leaves it there. Regular
    Pokémon in the table get perfect IVs. Kubfu holds one scroll and the other is given after the catch.
    My choice, not asked: Psychic gets Latias and Dragon Latios.
  - **Opened at Badge 8** (were Hall of Fame): the Weather Institute's storms, the Sealed Chamber (two Pokémon
    in the party), Dig and Rock Smash as badge moves, the Desert Underpass, the Gym Leaders' daily rematches.
  - **Maxie and Archie** stand in Terra Cave and Marine Cave before the legendary and see the player coming
    (six Pokémon, aces 51 and 53, Mega Camerupt and Mega Sharpedo, built like their earlier teams: IVs 22,
    two Hyper Potions). Story (my wording, to review): both have
    given up their plans; the old wish spoke once more, and each asks the player to beat it out of him, then
    leaves the legendary to the player.
  - **The gate**: a League official by Victory Road's door in Ever Grande turns the player back until three
    spots are cleared and four Leaders have lost a rematch (`CheckMonotypeLeagueGate`). His reason: since the
    storm over Sootopolis the League wants challengers to know Hoenn's legends first-hand, and four Leaders
    must vouch for them. A Leader says how many vouch after each rematch.
  - **Levels** (lowered the same day, see Decided): Leader rematches 50 (ace 52), Victory Road's trainers 52
    to 55, Wally 53, the rival 52 (lead 54), Elite Four aces 57, 58, 59, 60, Champion 62. The Gyms are
    unchanged. The den's totem after the credits is 62. The first build had 54 to 56, 56 to 59, 58, 60, 64 to
    70 and 73.
  - **After the credits**: the Battle Frontier, Trainer Hill, the ferry, the rival's rematch in the lab, the
    Leaders' daily rematches and the Gold Bottle Cap, Steven at Meteor Falls (Emerald's own). NG+ is not built.
  - Checked: `playtest/story_check.py --scenes l` plays the gate (closed, closed without Leaders, open), all six
    spots and both cave bosses for the 18 types. **Not simmed yet**: the League's level shifts were tuned at
    the old levels, and the sim's teams don't hold the spots' legendaries.

### Decided (user, Dec 18, 16:30) — the finishing list

Goal for the session (user): story complete, every feature finished, every noted bug fixed, all UI modern, all
text legible, everything tested with each type. After it only agent bug hunting and difficulty tuning remain.

- **Files:** IDEAS.md and FINDINGS.md are emptied at the end; what is built and decided goes into a short
  DESIGN.md, every story change against Emerald into STORY.md (play order; the agents' tools are checked
  against it).
- **Dropped:** Act 2, raid dens, optional leaders, new character sprites and move animations, dual-type and
  random-type modes, Nuzlocke mode. DexNav's +10 level chance and skipping Brawly stay as they are.
- **UI:** party menu A, battle screen A, move menu B confirmed. The rest (summary, bag, PC boxes, shop, options,
  save, trainer card, Yes/No and level-up boxes) gets the chosen style without mock-ups first; pictures after.
  Summary screen: the same three pages, redrawn. One modern text frame everywhere; the Frame option goes.
  Font: the crossbars of "t" and "f" sit too high, lower them. Battle: the HP bar is squished (a gap after
  "HP"), the HP numbers overflow it (smaller digits); the move menu's highlight starts on the same pixel as
  the move's name (pad it).
- **Mentor's counter TM:** the first talk with the mentor in each Gym city's Pokémon Center gives a TM picked
  per type and Gym by a script (hits the Gym's type hard, most of the type can learn it; else a strong neutral
  move; power grows with the Badges). On top of the TMs before the rival fights.
- **Master Balls:** each of the type's three trials adds one (4 with Emerald's).
- **Trainers at the six spots:** Magma and Aqua members who did not give up when their bosses did; two per
  spot, about 12, teams of four or five. Maxie and Archie call them off. League then about Elite Four 61 to 64,
  Champion 66 (estimates from the experience formula, to be recalculated).
- **Seafloor Cavern:** widen the boulder rooms so no boulder can be jammed.
- **In-game trades:** each asks for a common Pokémon of the player's type and gives a rarer one of the type.
- **Small:** Mossdeep's Gym guide explains the switches in a line; the low-HP alarm plays once.
- **QoL:** bag sorting, Fly from Badge 3, long cutscenes skippable on a replay.
- **New Game+ (simple):** after the credits Birch offers a new study; the Pokédex, the finished types (on the
  trainer card), play time and trainer ID carry over, the rest starts fresh.
- **Saves:** testers start fresh; the save layout may change.
- **Agents:** one short Haiku trial (about three sessions) on the stretch from Badge 8 to the Champion is
  allowed at the end. **Patch:** a `make release` build, smoke-tested, as .bps, sent to the user.
