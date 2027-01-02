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

## Second version, Jan 2, 2027, 01:15 UTC: the calendar (this replaces the timing above)

The owner's answer to the table (`ledger.md`, "the late gifts' table, and how they are spread"): the picks stand as
tabled, the Mart is another lever, and "everything is spread out so the player isn't receiving things after every
gym but they still feel like they continue progressing", with "room built in for the 4th evolution idea". The lead's
second report, by reply, read only. **The 54 stones and the four items stand; only when and how they come changes.
From Badge 7 on the mentor hands over two things, not seven.** Where this part and the parts above differ ("Who
gives it", "The items", "The two tickets"), this part holds.

### The calendar

T = in today's game, P = in the plan of The Fourteen, N = new here.

| Badge | Field move | Trial, sleeper, legendary | TMs on sale | Other new goods | Exchange | Aura | Mentor, Den | Room for a fourth stage |
|-|-|-|-|-|-|-|-|-|
| 1 | Cut T | | 33 T | evolution items T | +1 T | | gift T | |
| 2 | Flash T | | 50 T | evolution items T | +1 T | | gift T | |
| 3 | Rock Smash, Fly T | trial 1: guardian, Plate T | 77 T | King's Rock T | +1 T | Expert T | Den opens T | |
| 4 | Strength T | | 85 T | Peat Block T | +1 T | | | |
| 5 | | mark 1, sleeper P | 85 N | evolution items T | +1 T | | | |
| 6 | Surf P | trial 2: guardian, Mega Ring, stone P | 90 N | evolution items T | +1 T | | TM P | |
| 7 | | mark 2, sleeper P | 90 N | last evolution items T; **Focus Sash N** | none N | | | |
| 8 | | none | 98 N | | +1 T | Master P | **stone 1 N**; TM P | |
| 9 | | mark 3, sleeper P | 98 N | **Assault Vest N** | none N | | | |
| 10 | | mark 4, sleeper P | 98 N | **left empty N** | +1 N | | **stone 2, won in the Den N** | **yes: the shelf** |
| 11 | Dive P | trial 3: guardian, Flute; mark 5, sleeper P | 98 N | **Life Orb N** | none N | | | |
| 12 | | the type's legendary P | 100 N | | +1 N | | | spare shelf |
| 13 | Waterfall, Dig P | mark 6, sleeper P | 100 N | **Choice Scarf N** | none N | | | |
| 14 | | none | 100 N | **Choice Band, Specs N** | none N | | **stone 3 N**; Full Restores P | |
| League | | | | | | | nothing new | |

- **TMs:** 22 before Badge 1, then as above. Every one of today's Leaders meets the same shelf as today; in the
  fourteen-Badge game the strong TMs come at Badges 8 and 12 in place of 6 and 7. This column is for the part of the
  story that adds Badges; nothing of it changes today's game.
- **Evolution items** keep today's counts, because the team's levels at Badges 5 to 7 stay close to today's.
- **Exchanges:** ten with the one at the start. A placeholder; the owner sets it with the variety work.

### The spreading rule

1. From Badge 7 on, the mentor gives a power-up only where the plan has no sleeper, trial or legendary. That leaves
   8 and 14.
2. Everything else new is bought or won, never handed over.
3. No Badge from 7 on is without news.

The plan itself fills 5, 7, 9, 10, 11 (twice), 12 and 13.

### The Mart

- **All four items are sold, none is given**, at the Badge counts the owner saw: Focus Sash 7, Assault Vest 9, Life
  Orb 11, Choice Scarf 13. Added: Choice Band and Choice Specs at 14.
- Left out: Expert Belt (Life Orb does more), Rocky Helmet and Weakness Policy (no need yet), Eviolite (it clashes
  with a fourth stage).
- **Prices:** the game's own. Sash, Vest and Orb 50,000 each; Scarf, Band and Specs 100,000 each.
- **Money:** read from the saves of 126 stored games of round 4, each save's Badge count worked out from its flags.
  Median money at 5, 6, 7 and 8 Badges: 96,000, 154,000, 223,000 and 311,000. Those players bought little, so
  people will have less. Past Badge 8 any figure is a guess.
- **One copy each:** an item the player owns (Bag, PC, or held by a Pokémon in the party or a box) is sold out.
  Otherwise six Sashes would be within reach at the League.
- **How the player learns of it:** the mentor's advice before the next Gym names the new item; the clerk's welcome
  says battle items arrive too.
- In code: a criterion beside `ShopCriteria_EvoItemUnlocked` (`app/src/shop_criteria.c`).

### The stones' timing

- **Stone 1, Badge 8:** the mentor, at the next talk.
- **Stone 2, from Badge 10:** the next totem beaten or caught in the Totem Den leaves it in place of the day's item.
  It is earned, at a time the player picks.
- **Stone 3, Badge 14:** the mentor. It is the strongest and serves the ship, the rematches and the League. The four
  Megas of 700 therefore touch no Gym.
- Not Badge 12: the type's legendary stands alone there. The later side places stay free.

### Room for a fourth stage

- **Badge 10's shelf**, as an item the player buys. Lines are finished by about level 45 (Badge 6), and the team is
  near 68 here. Four Gyms, the ship and the League remain to enjoy it.
- Spare: Badge 12's shelf, and the Safari Zone's east (after Badge 9).
- Condition: the new stage must use its line's stone. The Mart's items fit any stage.

### Today's eight-Badge game

A player meets exactly two new things: **the Focus Sash for sale from Badge 7, and the first stone from the mentor
after Badge 8** (Ever Grande, or the Den). TMs and exchanges do not change. The Den's stone is built with the part
that brings the tenth Badge.

### The tickets now

- **BAL-052**, retitled: the mentor gives a Mega Stone after the eighth and the fourteenth Badge (the table also
  holds the stone of Badge 10 for the Den). The mentor gives no battle item.
- **A new ticket:** the Mart sells battle items from the seventh Badge on, one of each. Built after BAL-052,
  because both change `mentor.c`.
- **TLS-320:** its switch gives the stones due, plus the Mart's items the team could afford.

Not checked: what people really spend, and how any fight moves. The lead still expects Juan to get easier today,
because a Sash can be bought before him.
