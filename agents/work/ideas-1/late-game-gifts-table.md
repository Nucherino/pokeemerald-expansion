# The mentor's late gifts: Mega Stones and battle items by Badge count

*By the Balance lead, Jan 2, 2027, 00:56 UTC, on the owner's word of Jan 2 ("Just implement option 1";
`ledger.md`, last section; the study is `late-game-power-ups.md`). The lead reported by reply, having no tool to
write; the orchestrator wrote this paper from its report. Read from code and data only: nothing was built, played,
simulated or changed.*

## The rule, as a player would be told

"From your seventh Badge on, your mentor has something for you after every Badge: a battle item after an odd one, a
Mega Stone for a Pokémon of your type after an even one. One Pokémon may Mega Evolve per battle, so a new stone is a
new choice. If you walked past the mentor, it is kept for you." The last gift comes at Badge 13.

## Who gives it, and where

**The mentor, at any talk.** One new script is called beside the Mega practice offer, in the same three places
(`Common_EventScript_GymTip` and `Common_EventScript_Mentor` in `app/data/scripts/monotype_mentor.inc`;
`Common_EventScript_DenMentor` in `monotype_trials.inc`). One variable counts the gifts handed over, so a skipped
visit or a full Bag loses nothing.

- **Today:** the Badge 7 item comes in Sootopolis's Center, the Badge 8 stone at Ever Grande. Both can be had sooner
  at the Totem Den.
- **Later:** each new Gym needs its mentor visit, which the plan tables again anyway. The gifts need no new code.
- Not the Leaders (every new Gym script would need its own line) and not the shop (a gift would become a purchase).

## The stones

All 54 were checked by script: the item exists and the Mega form is in the species data; base and Mega both have the
player's type; the family is not the second guardian's; the family is among the type's own sources by that Badge:
starter, early grass ("early"), wild from Badge N ("wN"), rare from Badge 5 ("rare"), the Egg, or a trial guardian
("T1", "T3"). No Mega in the data drops a type its base has.

| Type | Badge 8 | Badge 10 | Badge 12 | Why these; the alternative |
|-|-|-|-|-|
| Normal | Drampanite, Drampa, w3 | Pyroarite, Pyroar, w1 | Lopunnite, Lopunny, early | slow special, fast special, fast physical that hits Ghosts; Staraptite |
| Fighting | Heracronite, Heracross, Egg | Scraftinite, Scrafty, w3 | Lucarionite, Lucario, starter | breaker, Dark wall before the Psychic Gym, fast mixed; Galladite |
| Flying | Skarmorite, Skarmory, T1 | Staraptite, Staraptor, starter | Aerodactylite, Aerodactyl, w6 | Steel, Contrary, speed; Hawluchanite. Dragonite and Salamence (700) left out |
| Poison | Dragalgite, Dragalge, w6/T3 | Beedrillite, Beedrill, w1 | Glimmoranite, Glimmora, w4 | special wall, Bug before the Psychic Gym, special breaker; Venusaurite |
| Ground | Golurkite, Golurk, w4 | Swampertite, Swampert, w7 | Garchompite, Garchomp, rare/T3 | Ghost, Water, Dragon; Excadrite |
| Rock | Barbaracite, Barbaracle, w2 | Glimmoranite, Glimmora, w4 | Tyranitarite, Tyranitar, rare/T3 | physical, special, bulk. **Doubtful:** Diancite also comes at 12; Glalitite is milder |
| Bug | Beedrillite, Beedrill, w1 | Heracronite, Heracross, Egg | Scizorite, Scizor, w5 | fast and frail, breaker, Steel priority; Golisopite |
| Ghost | Banettite, Banette, early | Golurkite, Golurk, w4 | Gengarite, Gengar, starter | physical, bulky, fast special; Chandelurite |
| Steel | Skarmorite, Skarmory, w1 | Lucarionite, Lucario, w6 | Metagrossite, Metagross, rare/T3 | Flying, mixed, all-round. **Doubtful:** a strong type with a 700 Mega; Scizorite |
| Fire | Cameruptite, Camerupt, early | Houndoominite, Houndoom, w3 | Charizardite Y, Charizard, starter | slow, Dark before the Psychic Gym, sun before Juan; Blazikenite |
| Water | Slowbronite, Slowbro, w6 | Golisopite, Golisopod, w7 | Greninjite, Greninja, w3/T3 | special wall, physical wall, speed; Swampertite |
| Grass | Scovillainite, Scovillain, Egg | Abomasite, Abomasnow, w3 | Sceptilite, Sceptile, starter | Fire, Ice, fast Dragon; Chesnaughtite |
| Electric | Manectite, Manectric, early | Raichunite X, Raichu, starter | Ampharosite, Ampharos, starter | only three families; X because the other two are special; Raichunite Y |
| Psychic | Malamarite, Malamar, w3 | Alakazite, Alakazam, starter | Starminite, Starmie, w7 | Dark-proof, fast special, Huge Power; Metagrossite |
| Ice | Crabominite, Crabominable, w3 | Froslassite, Froslass, starter | Baxcalibrite, Baxcalibur, rare | Fighting, fast Ghost, Dragon; Glalitite |
| Dragon | Dragalgite, Dragalge, T1 | Sceptilite, Sceptile, w8 | Charizardite X, Charizard, w8 | wall, speed, Fire before Steven. The 700s are left out on purpose; Ampharosite |
| Dark | Malamarite, Malamar, w3 | Houndoominite, Houndoom, starter | Greninjite, Greninja, T3 | Psychic, Fire, speed; Feraligite |
| Fairy | Clefablite, Clefable, early | Altarianite, Altaria, early | Mawilite, Mawile, Egg | only three families; Huge Power last |

- A starter the player did not pick is a rare wild Pokémon from Badge 5.
- Four types get a Mega of 700 base stats at Badge 12: Ground, Rock, Steel and Ice. None can appear before the game
  has twelve Badges, so they can be measured first.

## The items: one copy each, the same for every type

| Badge | Item | Why here |
|-|-|-|
| 7 | Focus Sash | survives one hit from full HP; helps weak matchups most |
| 9 | Assault Vest | makes a tank of an attacker, at the price of status moves |
| 11 | Life Orb | raw power at a cost |
| 13 | Choice Scarf | speed for slow types, locked into one move; the strongest here |

Each asks a different decision. One copy keeps it a choice beside the type item. Nothing is used up: items other
than Berries return after a battle (`B_RESTORE_HELD_BATTLE_ITEMS`).

**What a player can get today.** All eleven items looked at exist in the engine. No source before the League (map
scripts, hidden items, marts, wild held items and Pickup were searched): Life Orb, Choice Band, Specs and Scarf,
Focus Sash, Assault Vest, Eviolite, Rocky Helmet, Expert Belt, Weakness Policy. Leftovers can be had (Pickup, and
held by wild Snorlax and Munchlax), so it is not among the four; it is the alternative for 13.

**Bosses use:** Life Orb (Sidney, Wallace), Choice Scarf and Band (Wallace), Leftovers (Juan, Phoebe, Wallace and
every rematch). None uses Sash, Vest, Helmet, Belt or Policy.

## What it does to the bosses (by reading)

Measured today, neutral types at the ace's level with partial advice, against the band of 78 to 88
(`agents/results/calibration_bal034/report.csv`): Juan 88, Wally on Victory Road 87, the rival at Ever Grande 78,
Sidney 88, Phoebe 86, Glacia 90, Drake 72, Wallace 81.

- **Expected to go over the band in today's game:** Juan (the Sash), Wally, Sidney and Glacia. Drake and Ever Grande
  have room.
- Phoebe wins too often against her weak types (50, band 60 to 75). Malamar should help Psychic there.
- Later: no Leader has a Mega today. Tate and Liza are the likeliest to tip, because Scrafty, Beedrill, Houndoom and
  Malamar answer Psychic. Then Juan against Fire, and Steven against Dragon.
- The simulator's player never holds these gifts. Its results stay valid as "without"; "with" needs a switch (the
  second ticket below).

To queue once the switch exists, on the owner's dated yes: the eight fights from Juan to Wallace with the switch on,
about 1.3 hours on each of ten machines; again as each later Badge lands.

## The two tickets

1. **The mentor gives a battle item or a Mega Stone after every Badge from the seventh on** (balance, normal, on the
   owner's words of Jan 2). A table of the four items and 18 rows of three stones; one variable for the gifts given;
   the script beside the Mega practice offer in its three places; words that name the Pokémon a stone is for and say
   "one Mega Evolution a battle"; the quest log says "and a gift" when one is owed. A unit test for all 18 types and
   each stone (a Mega Stone its species can use; base and Mega have the type; three different families, none the
   second guardian's; reachable by that count), and for the count (nothing due at 6 Badges, one at 7, two at 8,
   seven at 13; a second talk gives nothing; a full Bag keeps the gift owed). The story check takes the gift of 7
   in Sootopolis's Center and the gift of 8 at Ever Grande. It counts Badges with the game's one counter, so it is
   built after BUG-025.
2. **The simulator's player can hold the mentor's late gifts** (tools, normal): a switch that is off by default and
   gives the same team as before; on, the team holds what is due at its Badges, one stone at most.

## A later fourth stage

- **The stone moves up.** A line's new last stage must use the same stone: its own row in the form-change table, its
  own Mega form, and the player's type kept (a Mega of three types keeps all three). Otherwise evolving would take
  the Mega away. The unit test then grows: every evolution of a species with a Mega can use its stone. Today no
  species with a Mega evolves further.
- **That means two drawings** for such a line, the stage and its Mega. New stages could first go to lines without a
  Mega.
- **The four items fit any stage.** Eviolite does not: every third stage with a fourth would suddenly profit. One
  more reason not to give it.

## Not checked

- How far any fight moves, or whether the stone families are really in players' teams by then.
- How the newest Mega Evolutions look in the game. Before a release an inspector should see one sheet of the 43
  different Megas used here, front and back.
- The wild lists of a fourteen-Badge game: today's eight stretches were used; the unit test catches a later clash.
- `VAR_UNUSED_0x40E5`, the variable proposed for the count, is also listed as free for the campaign
  (`agents/work/ideas-1/answers/places-ready.md`, line 106).
- Not yet seen by the owner: the mentor as giver, the four items, and the four Megas of 700 at Badge 12.
