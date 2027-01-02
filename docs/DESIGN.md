# Design: what is built and decided

Short on purpose. The story's changes are in `STORY.md`. New findings and ideas are tickets in `agents/tickets`. The
diaries of every planning session, simulation round and players' round are in git history:
`git show e6375810e8:playtest/FINDINGS.md` and `git show e6375810e8:IDEAS.md`.

## The game
A monotype run of Emerald's Hoenn. The player picks one of 18 types in Birch's speech and the game reshapes itself
around it: starters, wild Pokémon, bosses, the rival, a mentor and the legendary.

**Pillars:** every type is viable; the type shapes the journey; no grinding and no HM slaves; replayable.

**Standing rules**
- Changes apply to all 18 types by one rule. Nothing unexpected for players: no legendary handed over as a
  counter, no stat buffs for one type only.
- Balance (levels, teams, moves, stats), wild lists, story, new maps and new art need the owner's yes first
  (`CLAUDE.md`, "Who decides").
- Story changes: offer short options first, then build.
- The win targets are the bands of `agents/sim/calibration/targets.json` ("Win targets", below).

## Where the game is going (the owner's direction, Dec 31, 2026)
These are wishes and limits for the next version, not what is built. Every proposal answers to them, and each change of
the game still waits for the owner's yes.

- **The core stays.** A monotype run of Emerald's Hoenn: all 18 types viable, each with a journey of its own, no heavy
  grinding, no HM slaves, worth playing again.
- **A much longer main story.** More chapters, places, dungeons and named fights. New Gyms may give new Badges (the owner,
  Jan 1, 2027, who took back the earlier limit that no Gym is added to raise the Badge count).
- **The League closes it.** Its aces stand around level 90 (67 to 72 today); 90, 95 and higher are compared before one
  is chosen. No story follows the Champion. New Game+ stays.
- **Level 100 before the League through play, not grinding.** Two goals, studied apart: a team of six, and nearly every
  Pokémon of the type one can get. No faster experience, and no level cap without the owner's yes. A level-100 team must
  still need good decisions. *Chosen on Dec 31:* the first. The six a player uses get there through the story; the others
  stay lower.
- **Slightly darker and more grown-up, still a Pokémon adventure.** Stakes, motives, consequences and mystery, and
  villains with reasons. No gore, no change of genre.
- **Weighed for all 18 types.** The 27 win targets stay, and difficulty is never moved by a hidden hand.
- **Story, maps and the way to level 100 come first**, because the rest hangs on them.
- **No art from outside without its rights:** maker, source, licence, and whether it may be changed and passed on.
- **An idea dropped before may come back** if the proposal says what is different now.
- *Chosen on Dec 31:* **the next version starts as a new game**; today's saved games need not load, which makes room for
  many more trainers and places.

## Core rules
- Only Pokémon with the player's type stay in the party; others go to the PC, and the game says why. A Pokémon
  that would evolve or change form out of the type is warned about or blocked.
- Field moves need only their Badge; no Pokémon has to learn an HM: Cut 1, Flash 2, Rock Smash and Fly 3, Strength 4,
  Surf 5, Dive 7, Waterfall 8 (with eight, Dig too; Secret Power needs only its gift on Route 111). The HMs are handed
  over where Emerald has them, to teach the move for battle.
- Mega Evolution is the only battle gimmick. The type chart is the official one.
- **Wild levels follow the team**: a wild Pokémon is never more than 2 levels a Badge under the party's
  strongest (2 under before the first Badge and with one, 4 with two, 16 with eight; owner, Jan 2, 2027: the later wild
  ones need not be near the team). The rule raises no higher than a ceiling for the Badges held (`sNextAces`): 11
  before Badge 1, 16 before Badge 2, then 2 under the next Gym's ace (61 after Badge 8); 8 under it for Winona and
  Tate & Liza and 10 under it for Juan (34, 42, 49: their aces went up).
  It only raises, and not past the level before the wild one's own evolution (no Lv30 Zigzagoon); the type's own picks
  evolve instead, as they already did.
  So a catch joins not too far behind the team and there is somewhere to train after a loss.
  The game's first battle, the wild one that chases Prof. Birch, is outside the rule: Lv 2 against the Lv 5 starter.
- No level caps (a cap would hurt players who like to grind): scaled experience is
  the brake, with no early boost (owner, Dec 28: the opening felt too easy). The Exp. Share is a key item, on from the
  Pokédex scene.

## Pokémon and moves
- **Three starters per type**, two early wild kinds per type (Routes 101 to 104, Petalburg Woods, Route 116; three
  for Dragon, Fairy, Ice and Electric, with Druddigon, Swablu, Sentret and Klink, and four for Fire, with Numel and Torkoal), and
  up to six kinds per type for each stretch between Gyms (`gMonotypeSegmentMons`), plus rares and an Egg
  (`app/src/monotype/data/`; `tests/unit/monotype/` checks every table). A run can catch 41 families of its type on average, from
  35 (Ghost) to 59 (Water), 15 of the stretches' kinds by Badge 4 (more choice, earlier; 29 and 8 before).
  Every starter can hurt the first forced trainers: Gastly has Smog and Abra, Hatenna and Solosis have Pound at level 1
  (Route 102's Normal and Dark Pokémon are immune to their only attacks).
- **Every route has its own mix**: each place shows some of its stretch's kinds, three from
  earlier stretches (two around Dewford for Dragon, or its places would be alike) and, from Badge 5, three rares, fixed
  per map so DexNav is right (`sPlaces`, `GetPlacePicks`). A
  stretch's first places show all its kinds between them; grass that needs Surf (Routes 115 and 118, New Mauville)
  and Mirage Tower never hold one alone. 40% of encounters are the player's type (25% before): 10 points are the
  earlier kinds, 10 the rares. The lists are on the showcase page, Part 2.
- **No family is given twice**: starters, Egg, trial guardians, legendary and the six spots are all
  different families, and no wild kind first appears after the run was given its family. No early wild kind is of a
  given family either. A test holds all three. One double is the owner's choice: Ice's Snover is wild from the
  Dewford stretch on, and the second guardian is Abomasnow. Petalburg's gift
  can't be of one either; what a player picks from the exchange aides is not checked against it.
- **Retypes and stats** follow Renegade Platinum and Polished Crystal; every final form has 450 BST or more. A
  retype never drops a type from part of a line; Megas may add a type, never drop one.
- **Six more retypes for Ice and Dragon** (30 families each then, only with precedent in other hacks or
  asked for by fans). Dragon: Serperior Grass/Dragon (Blaze Black 2 Redux), Huntail Water/Dragon (Emerald Seaglass).
  Ice: Sentret and Furret Normal/Ice, Raichu and its Megas Electric/Ice (both Altered Platinum's regional forms),
  Minun Electric/Ice (Dual-Type Emerald), Piplup's line Water/Ice (fans, and a hack; Empoleon loses Steel, so Steel
  had 33 families then). Each has moves of its new type by level, as the STAB rule asks.
- **A second Bug type** (the owner, Jan 1, 2027; BAL-043): Fomantis, Lurantis and its totem Grass/Bug, Zangoose
  Normal/Bug (Norman's rematch fields one), with the Bug attacks they already learn by level. No wild list changed: a
  Bug player finds them in Hoenn's own grass (Routes 110 and 118 for Fomantis, 119 and 120 for Zangoose) and at the
  exchange.
- **Electric variety** (the owner, Jan 1, 2027; BAL-046): the Porygon line is Normal/Electric, the Klink line
  Steel/Electric, Elgyem and Beheeyem Psychic/Electric, each stage with two Electric attacks by level. Klink is an
  early Electric catch and Porygon is in Electric's seventh stretch.
- **Four more retypes for Dragon** (the owner, Jan 1, 2027; BAL-040): Dondozo and Clauncher's line Water/Dragon, Ekans's
  line Poison/Dragon, Tynamo's line and Mega Eelektross Electric/Dragon. Each stage learns two Dragon attacks by level.
  Dragon's wild lists gain Clauncher after Badge 4 and Dondozo after Badge 6; Ekans and Tynamo need no slot.
- **Three lines give up a type to become part Dragon** (the owner, Jan 1, 2027; BAL-038): Aron, Lairon, Aggron and its
  Mega Steel/Dragon (no longer Rock), with Dragon Tail at 15 and Dragon Claw at 34; Lapras and its Gigantamax Ice/Dragon
  (no longer Water), with Dragon Breath at 15 and Dragon Pulse at 35; Tropius Grass/Dragon (no longer Flying), with Dragon
  Breath at 15 before its Outrage at 46. Gyarados stays Water/Flying. Lapras left Water's wild list and stays in Ice's.
  In the Leaders' teams Jumpluff stands in for Tropius (Winona, first fight and rematch) and Empoleon for Lapras (Juan's
  pair against Dragon, both fights); Glacia keeps her Lapras. So that Winona's rematch does not send two Jumpluff, Xatu
  stands in for the Jumpluff of the pair she brings against Ghost, Psychic, Poison and Fighting (with Chatot; the owner,
  Jan 1, 2027). Aggron, Steel's second guardian, gets Iron Head when its own moves leave it without a Steel attack.
  Dragon has 45 families with gifts, guardians and legendaries.
- **Six Water lines are Water/Ice** (the owner, Jan 1, 2027): Remoraid, Buizel, Krabby (its Gigantamax too),
  Oshawott (Hisuian Samurott stays Water/Dark), Finizen (both Palafin forms) and Arrokuda, each stage with two Ice
  attacks by level. In Ice's lists Remoraid and Arrokuda are wild from Badge 2, Finizen from Badge 3 (all three when
  surfing or fishing), and Oshawott is a rare; Buizel and Krabby are in no Ice list (the exchange aides give them). The
  rows of the advice before a Gym that this changes were made again by the script.
- **Steel as a second type** (the owner, Jan 1, 2027; for variety): the Sandshrew, Mudbray and Phanpy lines
  Ground/Steel, and Falinks and its Mega Fighting/Steel (Alolan Sandshrew and Sandslash stay Ice/Steel). Every stage has
  two Steel attacks by level: Sandshrew's line Metal Claw at 12 and Gyro Ball, Mudbray's Iron Head at 28 and Heavy Slam,
  Falinks Smart Strike at 15 and Iron Head at 33, Phanpy's line Metal Claw at 12 and Iron Head at 33. Iron Head comes no
  sooner for Mudbray's line (the owner), so that Ground's first guardian, Mudsdale, still knows Bulldoze at Lv24 to 27.
  Falinks joins Steel's second stretch; the other three are in Hoenn's own wild tables already. A Steel run can now catch
  38 families. The rows of the mentor's advice that this changes were made again by the script. For Ground before
  Roxanne it gives Metal Claw for Drilbur alone: Sandshrew now learns Metal Claw by itself at Lv12, and Oldale's box
  says so (TXT-048).
- **A second Fire type for two lines** (owner, Jan 1, 2027, for variety): Cubone and Marowak Ground/Fire (Flame Wheel
  14, Fire Punch 34), Snubbull and Granbull Fairy/Fire (Fire Punch 30; Fire Fang from level 1). Alolan Marowak keeps
  Fire/Ghost and stays on Fire's exchange list beside Cubone, which Hoenn cannot evolve into it (`KEPT` in
  `app/dev_scripts/monotype_exchange.py`).
- **Nine second types for kinds nobody caught** (owner, Dec 31, 2026; BAL-039), each wild for the new type: Panpour's
  line Water/Fighting, Pansage's Grass/Fighting, Finneon's Water/Ice, Patrat's and Yungoos's Normal/Dark, Basculin
  Water/Dark (Red- and Blue-Striped only: the White-Striped one evolves into Water/Ghost), Cherubi's and Gossifleur's
  Grass/Fairy, Alomomola Water/Fairy. Two attacks of the new type by level on every stage; Watchog and Gumshoos raised
  to 450. Four that had the type joined its list: Flamigo, Hisuian Sneasel and Aqua Tauros (Fighting), Hisuian Sliggoo
  (Steel). Counting gifts, guardians and legendaries too, Fighting and Dark have 52 families, Fairy 48, Ice 46, Steel 46.
- **A second Poison type** (the owner, Jan 1, 2027; BAL-042; for variety): the Shelmet line Bug/Poison and the Tangela
  line Grass/Poison, each stage with two Poison attacks by level (Shelmet Acid Spray 20; Accelgor's two are at level 1,
  by the move reminder; Tangela and Tangrowth Acid Spray 14, Sludge Bomb 36). Shelmet also becomes Accelgor with the
  Linking Cord the TM clerk sells, since a Poison run can't keep a Karrablast. Hoenn's own tables hold Tangela only on
  Mirage Island, so it joins Poison's seventh stretch.
- **A retyped line learns its new type's moves** (the owner, Jan 1, 2027; BAL-050): on every stage and form, each TM and
  tutor move of the new type that at least half of that type's Pokémon learn in the official games, or that the line
  learns by level here. By body shape there is no Dragon Claw for Lapras, Dondozo or Tropius, no Metal Claw for Falinks,
  Mudbray or Mudsdale, no Bug Buzz for Zangoose, and Tynamo takes Dragon Claw alone. The lines that became Dragon get no
  Dragon Dance (the owner); Lapras and Tropius keep theirs. What a held item or a status does by type follows the new
  types by itself. The moves are written into `app/src/data/pokemon/all_learnables.json`: `make clean-teachables` would
  remake that file and lose them.
- **About 100 reusable TMs**, sold by Badge count; a relearner with egg moves after Badge 3; Rock, Bug and Ice
  moves buffed (accuracy and power, listed in git history).
- **Shinies** 1 in 4096, doubled for the player's type. Off-type Pokémon are twice as easy to catch.
- **Legendary** of the type at Lv50 before Juan (table `gMonotypeLegendaries`; Genesect and Zarude +80 BST,
  Diancie comes with Diancite, Normal gets Arceus).

## Systems
- **Mentor**: six scenes with gifts, in this order: an early same-type TM, the type's held item, a strong same-type TM
  (75 power or more), then two TMs against the rival's type (Dragon and Fairy get the strong one, Dragon Claw or
  Dazzling Gleam, second and the item third, because they lost the most before Badge 3). Where each scene plays and what
  is said is in `STORY.md`: [scene 1](STORY.md#before-badge-1), [2 and 3](STORY.md#badges-1-to-4),
  [4 and 5](STORY.md#badges-5-to-7), [6](STORY.md#after-badge-8-the-road-to-the-league).
- **The advice before a Gym** (owner, Dec 28; it was a free TM, and now the mentor hands over nothing): the Leader's
  type, then up to three Pokémon of the type the player can catch by then (one where no other fits: Ground
  before Roxanne), with the place where the grass has them, and
  for each a TM the Mart sells at that Badge count, for the player to buy (1000 to 5000 a TM; Dewford has no Mart, so
  Petalburg's is named, the nearest to Mr. Briney's cottage). Where a TM is not super effective the mentor says so. At
  seven Badges a last box says that the Mart now sells the Focus Sash (the late goods above). Once
  a Gym. One rule for all types in
  `app/dev_scripts/monotype_gym_advice.py`: the type's wild kinds whose places are open (before Roxanne the starters
  too), rated with the damage formula against the team the Leader really sends; no TM the player has for nothing by then, no
  move the Pokémon learns itself; none that takes double or more from the Gym's type where two others can be had
  (TXT-048); super effective TMs first. The table is `app/src/monotype/data/gym_advice.h`; the
  mentor's words are made from it, and Oldale's hand-written box is checked against it.
- **A loss teaches** (owner, Dec 26): the Gym's guide adds "Their strongest is Lv N." before the first try. After a
  lost Gym fight the mentor is in the Center where the player wakes and, after the Nurse, gives the Leader's type and
  strongest level, the Pokémon that felled the most of the player's, and one answer: a super effective move someone in
  the party or PC knows; else that Gym's TM (`app/dev_scripts/monotype_gym_tms.py`; handed over free, or "teach it" if
  it is already in the Bag and someone can still learn it); else train up to the level. Then he offers the way back to
  the Gym's door (`app/src/monotype/loss.c`, lines in `app/data/scripts/monotype_mentor.inc`). The mentor speaks the
  same way after every lost fight against the rival (owner, Dec 27; not Wally or Steven): the rival's type against the
  player's, the level to aim for, the Pokémon that felled the most, and one answer: a super effective move in the party
  or PC; else a TM in the Bag someone in the party can learn; else Birch's aide's exchange (if one can be made now); else
  train up to the level. No way back is offered. The others have no mentor's talk.
  The species that felled the most is kept per Gym until that Leader is beaten (`VAR_MONOTYPE_BEATEN_BY_1` to `_8`,
  0x40F7 to 0x40FE).
- **Friendship helps in battle, and stays** (owner, Dec 27): the base's `B_AFFECTION_MECHANICS` is on. A Pokémon of the
  player's at friendship 255 lands a critical hit about every other attack, has 1 chance in 5 to hang on at 1 HP, 1 in
  10 to dodge and 1 in 5 to shake off a status; from 220 a smaller hang-on and more experience; a Mega gets none. Nearly
  every game has one there before the League (121 of 126 in round 4); in round 5 it was two of five Pokémon in the League and a
  quarter of them at Tate & Liza (`agents/results/real_teams_r5b.md`). It is part of the player feeling powerful, and the
  real games' win rates include it; so do the simulator's, whose teams have it as often.
- **Three trials** (Badges 3, 5, 7): at each, a guardian Pokémon of the player's type waits in a place that fits it,
  and there is a relic and a Master Ball. Beaten or caught, the guardian joins (to the PC when the party is full, and the
  game says so). The relics are the type's Plate, then the guardian's Mega Stone with the Mega Ring, then the Poké Flute.
  A guardian meets the player at the party's average level (25, 36 or 46 at least) with perfect IVs, and joins like that
  (it joins the party, so no high fixed level). Its aura counts only in the battle: +1 to +2 a stat at the first trial,
  +2 to +3 at the second and third (1 or 2 hits felled them before).
- **Trying the Mega** (owner, Dec 26): after the second trial the mentor lends the guardian its stone for one short
  practice fight that costs and gives nothing (`app/src/monotype/practice.c`): the Bag is shut, the foe holds on at 1 HP
  through a first turn without the Mega, the party, money and Pokédex are as before afterwards, and a loss ends it with a
  kind line. A save already past that trial is asked once (yes or no) the next time the mentor is talked to: in a Center,
  at a Gym tip or at the Totem Den.
- **Late gifts: Mega Stones** (owner, Jan 2, 2027): after the eighth Badge, and again after the fourteenth, the mentor
  hands over a Mega Stone for a Pokémon of the player's type, at the next talk: a scene in a Center, the advice before a
  Gym or the Totem Den. The mentor names the Pokémon, says "one Mega Evolution a battle" and, to a player without the
  Mega Ring, that the second trial gives one. Each stone comes once (`VAR_MONOTYPE_POWER_UPS`); with a full Bag it stays
  owed (`app/src/monotype/power_ups.c`). The table (`app/src/monotype/data/power_ups.h`) has three stones a type, of three
  families, none the second guardian's, each to be had by its Badge count. The middle one, from the tenth Badge, is for
  the Totem Den and nothing gives it yet; with eight Gyms today, only the first of the mentor's two can be had. The
  mentor gives no battle item.
- **Late goods: battle items** (owner, Jan 2, 2027): the Marts' TM clerk sells the Focus Sash from 7 Badges, the Assault
  Vest from 9, the Life Orb from 11, the Choice Scarf from 13, and the Choice Band and Choice Specs from 14, at the items'
  own prices (50,000 for the first three, 100,000 for the Choice items). One of each: an item is sold out ("OWNED") while
  the player has it in the Bag, in the PC, or held by a Pokémon in the party, a box, the Day Care
  or the fusion storage (`app/src/shop_criteria.c`). The mentor's advice before a Gym names the item that is new at that Badge count. With eight
  Gyms today only the Focus Sash is ever sold.
- **Start menu:** an icon by each line; QUESTS and CARD (the Trainer Card) are lines of it, and each time it opens the
  cursor is on POKéMON. One tile wider than Emerald's, with its own palette (`app/src/monotype/start_menu.c`).
- **Quest log** (QUESTS in the start menu, or SELECT there): Next Step (a line for each step of the story and after the
  credits, `docs/STORY.md`), the mentor (always the next meeting, from Oldale to the goodbye in Littleroot: who, where,
  when and what for; the order is in `GetMentorMeeting`, `mentor.c`; while a Mega Stone is owed, a waiting talk says
  "and a gift", and with none waiting the entry begins with the Totem Den), Field Moves, the trials (from the first one on),
  rewards to collect and side quests. One full page (`app/src/monotype/quest_log.c`): the list with NEW, REWARD and DONE
  marks, the text of the chosen quest below. Field Moves is there from the start: it names the next Badge's moves first,
  says that the Badge alone is enough, and where the HMs within reach are. A trial's entry says where on the route or in
  the town its guardian stands. With all eight Badges, Legends is listed right under Next Step: the places still open,
  the ruins with their routes, the storm, and, while their doors are shut, how to open the ruins. Until the League's two
  demands are met, Next Step shows both counts and the Leaders still to beat (and, while spots are missing, says to press
  Down for Legends). Inside the League it names the next opponent and counts the Elite Four beaten.
- **Bag:** the Items pocket has 43 slots (30 before). They took the unused room after the bag in the save, so nothing else moved;
  an older save's bag is moved over once when it loads (`UpdateOldBagLayout`, `app/src/item.c`).
- **TM pocket:** the move's type in a box of its colour, and in place of the bag's picture and the disc the whole party:
  in colour who can learn the TM under the cursor, washed out who can't or knows it already
  (`app/src/monotype/tm_facts.c`, shared with the Mart).
- **Mart** (`app/src/shop.c`): a page too. The list on the left, one card on the right: a TM's type, power, accuracy,
  text and who in the party can learn it; other goods show how many are in the Bag. A TM or a late battle item is bought
  one at a time and shows "OWNED" once the player has it. The card wraps every text itself (three lines at most
  for a TM). `uv run tests/play/screens.py OUT cards --run RUN` puts every card on one sheet: look at it after changing a TM or its text.
- **Exchange aides** in every Center: the player picks any line of the type from a list, legendaries
  excepted, for three off-type Pokémon. Lv5, or the evolution level if only the evolved form has the type. One
  exchange from the start and one per Badge, nine in all. Starter lines, pseudo-legendaries and the type's own
  starters open at Badge 5 (sooner if wild sooner), evolved ones with the stretch they are wild in or their level.
  Held items go back to the bag; a shiny or a legendary asks twice. **Petalburg's aide has a gift** for Dragon, Fairy,
  Fire, Ice and Steel, the types with the smallest teams at Roxanne: one Pokémon from the same list, without the families the
  run is given later, for nothing, once, before the first Badge (`DoMonotypeGift`). It is not one of the nine. The list is written by
  `python3 app/dev_scripts/monotype_exchange.py`: rerun it after a change to types, evolutions or the wild tables.
- **Pokédex rewards** every 25 caught, and a Master Ball for all of the
  type's kinds; **in-game trades** stay inside the type.
- **Totem Den**, a small clearing of its own (map `TotemDen`) behind the gap in the trees at Route 118's west end, from
  Badge 3, once a day: a totem Pokémon of the player's type in a ring of flowers and tall grass, at the den's
  own level (Lv66 after the League), and the mentor near the entrance, who does Hyper Training for a Bottle Cap (the list says where each stat stands, MAX or
  its IV out of 31; picking a MAX stat goes back to the list). The den lies in shade, as Petalburg Woods does (the
  owner's pick), and the battle is drawn in tall grass.
- **DexNav** (R on the Pokédex list, on maps with wild
  Pokémon: elsewhere and in search results the hint is gone and R only buzzes; a box with nothing in it says
  "No wild Pokémon here." and the cursor passes over it). The Pokédex's **AREA** page marks the maps
  whose own table has the species and those where the type's picks put it (`IsMonotypePickOfMap`); a pick that
  arrives evolved is marked as the listed kind only. **Visible wild Pokémon** on the map. **Vs. Seeker** with
  Badge 5. **Gym rematches** once a day after Badge 8.
- **New Game+** from Prof. Birch after the credits: Pokédex, finished types, play time and trainer ID carry
  over. A replay skips the moving-in scenes.
- **Options**: battle speed. The Frame setting is gone (one frame).

## Bosses and balance
- **A lost boss fight costs no money** (owner, Dec 26): Leaders, the rival, Wally, the villains' leaders and admins,
  the League (by trainer class, `IsMonotypeBossClass`). Every other loss costs what it does in the base game. The
  rival's Rustboro fight can be had again until won.
- **The rival and Wally heal the team before every fight** (owner, Dec 28; `EventScript_RivalHealsParty`, a jingle, no
  words): each of them is fought at full strength, wherever the road before left the team. Round 5's players had met the Route 110
  rival at 79% HP and won 31% of first tries. The simulator starts those fights at full HP.
- **Gyms** keep their type; team sizes 3/4/4/5/5/6/6/6. Spare pairs stand after each Leader's team (two for Norman
  and for Tate & Liza, four for Juan, three for the other five); the player's type decides which pair fills the first
  two slots (`sMonotypeBosses`). Some whole teams are a level higher against types
  that won over 90%. **Roxanne, Winona and Tate & Liza send their own first two against every type** in the first fight
  (the owner, Dec 29; see below): their pairs are the rematches'.
- **The rival and Wally** are built from the tables a player of their type catches from
  (`app/src/monotype/teams.c`), with per-type level shifts. **The League** has pairs and per-type level shifts too.
- **The second combined measurement is in the game** (the owner, Dec 29, BAL-034): the simulator profile
  `agents/sim/calibration/profiles/combined_2.json` (65,880 fights, `agents/results/lever_combined_2.csv.gz`), boss by
  boss, with two changes: Drake's others stand 2 levels nearer his ace, as `boss_spread=2`, and he keeps easing against
  the types he eased for; and the rival at Ever Grande comes with one Pokémon fewer (`boss_size=-1`, measured in the
  first lever run) in place of holding nothing, which would have cost him his Mega Evolution. The one that goes is
  never the Mega Stone's holder (the switch did not know that rule: this fight is measured again on the new game). First fights only; the rematches are as before.

  | Boss | What changed |
  |---|---|
  | Roxanne, Winona, Tate & Liza | their own first two against every type, no pair |
  | Flannery, Juan, Wallace, Drake | every Pokémon but the ace 2 levels nearer it, never above it (pairs and spares too) |
  | Norman | the same, 1 level |
  | Winona, Tate & Liza, Phoebe, Glacia | the same, 4 levels |
  | Brawly; the rival on Route 110 | plain AI: `Check Bad Move`, and the ace still comes out last |
  | Wally on Victory Road, Sidney, Glacia | sharp AI: also `Smart Switching`, `PP Stall Prevention`, `Weigh Ability Prediction` (`sMonotypeBossAis`) |
  | The rival on Route 119 | without his lowest Pokémon (three fight), the others 2 levels down: 4 under the lead |
  | The rival in Lilycove | without his lowest Pokémon (four fight), the others 1 level down: 3 under the lead |
  | The rival at Ever Grande | without his lowest Pokémon (five fight); he keeps his items and his Mega |

  The level shifts by type, `sMonotypeSwaps` and everyone's level relief are as they were.
  The mentor's advice before a Gym (`app/src/monotype/data/gym_advice.h`) was not made again as a whole: it is what the
  measured teams followed. For the variety batch (Jan 1, 2027; BAL-039 to 041, 043 to 046) the script,
  `app/dev_scripts/monotype_gym_advice.py`, made again the 17 rows that it changes, and for BAL-038 ten more (eight types
  before Winona, Water and Ice before Juan). For TXT-048 (Jan 2, 2027) it made again 14 more, each for a
  Pokémon that the Gym's type hits doubly or a TM for a move learnt by level: Ground and Fairy before Roxanne, whose
  hand-written boxes in Oldale changed with them, and 12 before Gyms 2 to 8 (the list is in the build's report,
  `agents/results/builds/TXT-048.from-10a39702.json`). The rows that had drifted from the script before
  that wait for BAL-048.
- **Win targets (the owner, Dec 28): a band for each of 27 cells**, in `agents/sim/calibration/targets.json`: the
  matchup (strong, neutral, weak: a type 10 points or more above, within 9 of, or 10 or more below that boss's rate
  over all types) by the mentor's advice (all of it, some, none) by the party's median level against the boss's
  highest (at it, 1 to 2 below, 3 to 4 below). The corners: 95 to 100% for strong, all advice, at the level; 0 to 10%
  for weak, no advice, 3 to 4 below. A neutral team at the level: 88 to 95 with all advice, 78 to 88 with some, 60 to
  75 with none. They are bands to land in, not numbers to hit, and only measured fights count; a boss is moved
  toward them by what the game really does (what can be caught, the advice, the boss's team, how it plays, how
  levels come), never by a hidden thumb on the scale. **Strong, neutral and weak are read from the measured fights
  without advice** (the owner, Dec 29): a type's own standing against a boss, every type at the same level, before the
  mentor helps; the classes are kept in `agents/sim/calibration/matchups_measured.csv`. The 50-fight tables had half of
  the pairs otherwise (Flying weak and Normal strong against Brawly). The class follows the measured wins, not the type
  chart: Water reads weak against Flannery, whose team answers it. **A rival or Wally fight has one band, the partial advice's,
  for every advice** (the owner, Dec 29): the mentor advises for the Gyms and the League only, so at such a fight a
  team's advice is the last Gym's and all three advice rows win nearly alike (the rival on Route 110, neutral at his
  level, in `agents/results/calibration_bal034/`: 88, 87 and 89 of 100 with full, partial and no advice). **Every boss from Flannery on has the same one band** (the owner, Dec 29: "one band from Flannery on, 78-88% for a
  neutral type at the bosses level"): full advice against none was worth 23 to 27 points at Roxanne and Brawly and 14
  at Wattson, but 6 to 9 from Flannery to Juan and 0 to 4 in the League (neutral types at the ace's level, measured
  before BAL-034), so no change to a boss puts both rows in bands 24 points apart. In the game as it is
  (`agents/results/calibration_bal034/`) it is 31, 15 and 13, then 2 to 16, and -15 to 7 in the League.
  Roxanne, Brawly and Wattson keep the three bands. The rule is in
  `agents/sim/calibration/targets.json` (`one_band`). No boss is changed before its cells are measured (BAL-026,
  BAL-027). The paragraph below is the targets before these, kept as history: the game as it is was
  measured in `agents/results/calibration_bal034/`.
- **Win targets before Dec 28:** first tries won by real players, for a type with a good / even / bad
  matchup. Gyms 1 to 3 as they were (81 to 91%), one level up for the types the Leader beats; Gyms 4 to 6 75 / 65 / 50; Gyms 7 and 8
  70 / 55 / 40; each Elite Four fight about 80, Wallace 70 to 75 (the Champion is a little harder); the rival and Wally
  in the same band; Magma, Aqua and route trainers easier. A little grinding in particular spots is meant, not everywhere. The sim's teams
  are shaped like real players' and it wins about as often as they do (6 points apart on average, `agents/results/sim_fit_r5b.md`; read it with the
  advice as played); played games set each boss's level (first tries won in the last 52 played games: Route 103 72%, Roxanne 76, Brawly 75, Wattson 95, Flannery 80, Norman 75,
  the rival on Route 119 80, Winona 95, Tate & Liza 85, Juan 94, Drake 10 of 12; players reach the League at about Lv70). `agents/players/grind.py` reads what a loss costs. The owner's measure (Dec 25): about 20 minutes of training between a loss and the win is fine; the aim is slightly difficult but very fun, a player who feels powerful against enemies that are powerful too.
- **A trial guardian always knows an attack of the player's type**: `sGuardianAttacks` in `app/src/monotype/trials.c`.
- **How a boss is eased against a type:** levels first, never more than four down. Past that it
  trades Pokémon: its soft pair, and up to two more (`sMonotypeSwaps`). The ace stays the same Pokémon, but it
  and the others may get other moves against that type. The rival and Wally have no swaps (their teams are
  built from the type tables), so their levels may go further down. `agents/sim/floor.py` moves the levels from
  sim readings.
- **Maxie at the Space Center and Archie in the Seafloor Cavern** stand at the player's own level (team average 52 there): Maxie's team
  Lv51 to 52, Archie's 47 to 50, each with a second held item. At the old levels (ace 44) players won 99% of first tries.
  They stay easier than a Leader: about 85 to 90% of first tries.
- **Levels after Badge 8**: legendary spots 50 to 55 (Cave of Origin 50, Desert Ruins 51, Island Cave 52, Ancient
  Tomb 53, Terra Cave 54, Marine Cave 55), their grunts 48 to 54, Maxie's ace 53, Archie's 55, Leader
  rematches (six Pokémon, one per Leader a day) 60 (ace 62; up four on the owner's word, Dec 27: players arrive at Lv60 to 68), Victory Road 54 to 57, Wally 62 with a Mega, the rival 64 (lead 66), at Lilycove 40 (lead 42), Elite Four aces 67, 68, 71, 70,
  Wallace 72, each with a shift per type (20 of 20 beat Sidney at the first try; best Pokémon there 70, team average 65). The party is healed after each Elite Four room. **Calculated, not played:** by the game's experience formula, before the rematches went up, a team that does the shortest road
  (three spots, four rematches, six grunts) meets Sidney at Lv60 to 61 and Wallace at about 63; one that does
  everything meets Wallace at 66 to 67.
- **The League's per-type shifts were halved and put in order** so that no Elite Four member stood above the next one; 15 of the 18 types meet one or two that do (win rates came first): don't run
  `rival_shift.py` on them again. Results at these levels: `git show e6375810e8:playtest/FINDINGS.md`.
  Glacia is two levels higher (the owner, Dec 27: she was won at the first try by 95% of games) and so stands a level
  above Drake.

- **Gym aces**: 11, 16, 25, 33, 34, 42, 50, 59. Flannery, Norman, Tate &
  Liza went up two and Juan five; players arrived above them. Roxanne and Brawly went down two (played: 65% and 58% of first tries won).
  No Leader is raised against a type that loses to them (Winona against Grass and Dark, Flannery against Dragon, Norman against Ice,
  Juan against Poison), and Tate & Liza are three levels up against Dark, Ghost and Steel and one against Bug, which won 34 of 36.
  The rival's first two fights are a level or two softer
  for the types that lost most there. Route 103 again (a quarter of the players lost it): the one Pokémon there has no
  lead's bonus now: Lv5; Lv4 for Fighting, Ghost, Dragon, Dark, Steel; Lv3 for Fire, Grass, Electric, Ice, Fairy, Rock.
  In Rustboro the team is Lv13 (lead 15). Neither the rival nor Wally in Mauville is raised against a type that lost most there:
  Fighting, Bug and Ghost in Rustboro, Electric and Dark on Route 110, Grass and Dragon in Mauville. Two pairs were still hopeless and
  have levels below the normal team: Fighting in Rustboro two (lead 13), Dark on Route 110 one (lead 19, so that it is still a Riolu:
  as a Lucario, from Lv20, it won nearly every simulated fight).
  Lower again on Route 110 (the owner, Dec 27) for the four types whose players lost it most (first tries: Normal 0 of 7,
  Fighting 1 of 7, Ghost 2 of 6, Grass 2 of 7): Normal two levels (lead 19, a Riolu, as against Dark), Fighting, Ghost and
  Grass one (leads 18, 19, 17). Simulated wins: Normal 6 to 90%, Fighting 40 to 54%, Ghost 46 to 56%, Grass 52 to 69%.
- **Tate & Liza, Wallace, Sidney, Glacia and Wally on Victory Road switch out of bad matchups** (`Smart Switching`);
  Juan does not. `Deep Partner Thinking` was tried on the
  twins: no gain in the simulator, and it can freeze a double battle in this version of the base project (BAL-009).
- **The trainers inside the Gyms** (about 890 played fights, none lost) stand two to five levels under their Leader's ace instead of
  five to sixteen, evolved where the level says so: 8 or 9, 13 or 14, 21, 27 to 29, 30, 34 to 37, 44 or 45, 47 to 50. No trainer was taken out.
- **Wattson against Grass, Dragon and Ground**: Manectric and Electrike bring Bite, Fire Fang and Ice Fang (`sMonotypeSwaps`).
  The first fight only: his rematch lists no spares, and against those types it sends Lanturn, Emolga, Ampharos, Raichu,
  Electivire and Manectric (BUG-027).
- **Flannery's rematch against Steel, Ice, Bug and Grass** sends Camerupt, Coalossal (Rock/Fire, with Flash Fire),
  Arcanine, Magcargo, Turtonator and Torkoal: Coalossal is the second of the pair, where a second Magcargo stood (the
  owner, Jan 1, 2027; BUG-027).
- **Juan**: Gorebyss, Whiscash and Walrein in place of Luvdisc, a weak Whiscash and Sealeo; ace 59; Kingdra has Dragon Pulse, not Double Team.
  Every Pokémon of his own six holds an item (Sitrus Berries, Mystic Water, Leftovers, Kingdra's Chesto Berry).
- **The League fields six Pokémon each**, the sixth just before the Mega ace, most with better moves and held items:
  - Sidney: Mightyena, Shiftry, Cacturne, Crawdaunt (Life Orb), **Houndoom** (Life Orb), Mega Absol.
    Against Psychic, Liepard and Skuntank stand in for Crawdaunt and Houndoom.
  - Phoebe: Dusclops, Sableye, Drifblim, Mismagius, **Dusknoir** (Leftovers), Mega Banette.
  - Glacia: Dewgong, Froslass, Cloyster, Walrein, **Lapras**, Mega Glalie. Her own five have the sets they had; only the Mega holds an item.
  - Drake: Shelgon, Altaria, Flygon, Druddigon, **Dragonite**, Mega Salamence.
  - Wallace: Wailord, Tentacruel, Ludicolo (Life Orb), Whiscash, Milotic, Mega Gyarados, the same six a level higher, every one with an item.
    Wailord brings a Choice Scarf with Water Spout, Surf, Ice Beam and Earthquake; Seaking, who stands in for Whiscash against ten types,
    a Choice Band with Waterfall, Megahorn, Drill Run and Poison Jab.
  - The shifts per type give more relief than before to: Fighting, Poison and Electric (Drake), Fighting, Water and Ice (Wallace), Psychic (Sidney,
    Phoebe), Poison (Glacia); and Flying, Rock, Bug, Ghost, Steel, Ice and Dragon (Juan; Flying, Ice and Ghost gave a level of it back, see the table in `bosses.h`).
- **No unevolved Pokémon in the League's soft pairs**: Shiftry, Cofagrigus, Beartic, Drampa, Appletun and Gorebyss, with mild moves.
- **Steven's thanks in Granite Cave is a TM of the player's type** (`sStevenTms`, written by
  `app/dev_scripts/monotype_gym_tms.py`), one the mentor doesn't give.

**Bosses speak during the fight** (`GetMonotypeSlideLine` in `app/src/monotype/lines.c`; no effect on the fight itself):
they slide in with one box at the player's first super effective hit, with their last Pokémon and before their Mega
Evolution. Leaders, Maxie, Archie, the Elite Four and Wallace have a line per matchup of the player's type with theirs;
a rematch has one for everybody; the rival's go by the fight (none on Route 103). When the hit brings out the last Pokémon, only
that is spoken of. Steven's hits don't count. The balance simulator's bosses keep quiet.

**The one that beat you** (owner, Dec 26; `app/src/monotype/revenge.c`; no effect on the fight itself): a lost fight
against a Leader (the first fight), the rival (after Route 103), Maxie, Archie, the Elite Four or Wallace remembers the
boss's Pokémon that felled the most of the player's. On the next try it is named as it comes out ("TORKOAL. The one that
beat you."; after the boss's last-Pokémon line when it is the last one). When it falls and the player still has a
Pokémon standing: a fanfare (`MUS_SLOTS_WIN`), "REVENGE!" and one line from the boss (`REVENGE` in
`app/dev_scripts/monotype_boss_text.py`), in place of a super effective line the same turn, and the memory is gone. A
win clears it too; a later loss makes a new one. It is found by species, a Mega or other form counting as itself, else
an earlier or later stage, and never while Illusion hides it. The Leaders' memories are the mentor's eight variables
(see "A loss teaches"); the others share `VAR_MONOTYPE_BEATEN_BY_OTHER` (0x40FF: who and which species), so only the
last of them to beat the player is remembered.

## Look
Which look a screen follows (the owner, Jan 2, 2027): a new screen follows the base game's look
([`agents/teams/art-style.md`](../agents/teams/art-style.md), the rules for screens); an addition to a screen the
hack has redrawn matches that screen; no redrawn screen is redone for this, and no screen mixes the two looks.

One style everywhere it was redrawn: white cards on a flat page, dark text, the player's type colour as the
accent (`MonotypeTypeColor`). Drawn by scripts from the original art, so each can be rerun:
`app/dev_scripts/monotype_font.py` (letters one pixel taller; m, w, M and W five pixels wide in every font), `monotype_dex_gfx.py` (Pokédex, DexNav, maps),
`monotype_battle_gfx.py`, `monotype_party_gfx.py`, `monotype_frame_gfx.py` (the one text frame), `monotype_mega_tab_gfx.py`. Recoloured in
code: summary screen (with stat bars), bag, Options, trainer card, PokéNav menu, PC background. In battle the player's
own Pokémon (no one else's) wear a solid one-pixel rim in the team type's colour (`app/src/monotype/rim.c`, colours in
`app/src/monotype/data/rim_colors.h`, off with `MONOTYPE_TEAM_RIM`).

**The aura grows with the Badges** (`app/src/monotype/aura.c`; the owner's pick, off together with the rim). The stage's
name stands on the player's own Trainer Card, to the right of the Badge count (in the header once there are more than
eight Gyms, see below):

| Badges | Name | In battle |
|---|---|---|
| 0 to 2 | <Type> Rookie | the rim |
| 3 to 5 | <Type> Expert | and it flashes white and gold when the Pokémon is sent out, then breathes to a lighter colour and back, about two seconds a time |
| 6 to 8 | <Type> Master | and the type's effect moves behind the Pokémon |

The effects: an aura along the whole outline for Fire (standing flames), Ghost (a veil with curling tails and two little
faces) and Dark (a band of black smoke about as deep as Fire's flames are tall, with little clouds rising off it).
Electric is struck by lightning instead: one and a half times a second a forked bolt comes down on the Pokémon, bursts
where it lands and sends the charge running off along the outline, with static rising all the while, edged in blue.
Loose bits round the upper outline for the others: Normal orbs, Fighting heat lines, Flying wind streaks, Poison
stingers, Ground dust, Rock stones (and as many again down both sides), Bug butterflies, Steel nuts, Water drops, Grass
leaves, Psychic rings, Ice crystals, Dragon scales, Fairy stars and hearts. In a double battle they are lower and
sparser; Electric's bolts are as long there.

Every effect moves all the time: flames flicker, butterflies flap, stones bob and tumble, wind streaks ripple, water
drops wobble, venom drips from the stingers, Dark's clouds curl as they rise, the lightning strikes. The effect goes away
while a move or any other battle animation plays and grows back after it, so an animation has every sprite, tile and
palette it had before; it costs one sprite and 96 tiles for each own Pokémon and one palette for both.

**Hits you can feel, music that turns** (`app/src/monotype/feel.c`; the owner's pick). With BATTLE SCENE off there is
none of it, so the simulator's battles have none either, and nothing waits for it.

- The player's own super effective hit on a foe: as the foe starts to blink, the field and the Pokémon jolt sideways
  and the field (not the Pokémon or the health boxes) is tinted the move's type's colour, for a sixth of a second. A move
  that strikes several times does it on its first strike only. A partner trainer's hits and the foe's have none.
- The player's own critical hit on a foe: as the foe starts to blink, a small gold burst with a white edge stands on it
  for a third of a second (half that at BATTLE SPEED FAST), over whatever the move drew, and a short chime sounds
  (Detect's, twice as fast). No stop, flash or shake, so no turn takes a frame longer. A move that strikes several times
  has it on its first critical strike only; a move that hits both foes has a burst on each one it hits critically, and
  one chime. A super effective critical hit has the jolt as well. A partner trainer's and the foe's critical hits have
  none.
- A boss with one Pokémon left, and that one out (in a double battle it may be out already): the music changes to the
  theme one step above the one the fight had, once. Victory music and the low HP beeping are as ever.

  | Boss | Fought to | The last one |
  |---|---|---|
  | Gym Leaders, rematches too | Gym Leader | Frontier Brain |
  | May or Brendan, Wally, Steven | rival (Wally: trainer) | Elite Four |
  | Maxie, Archie | Aqua and Magma leader | Groudon and Kyogre |
  | Elite Four | Elite Four | Champion |
  | Champion | Champion | FireRed's Champion |

  The admins have none.
- The player's Mega Evolution has one low thud under the burst's explosion (the sound of walking into a wall, louder and
  three semitones down).

While the Mega trigger shows in the move menu, a
START MEGA tab in the style of the L MOVE INFO tab stands on it, so the screen says which button to press; the mark
gets its colours on START. For a double battle's second Pokémon the tab stands beside the mark, to its left, where the
partner's health box leaves room (`app/src/monotype/mega_tab.c`).

The party screen is six cards in two columns of three (`src/monotype/party_grid.c`), the owner's pick: the whole icon with
the level under it, name and gender, type chips with a gap between them, the status at the far right, HP with its numbers,
a thin EXP bar and the held item's name in words. The chosen card is the player's colour, a fainted one pink, an empty place
pale. Up and down stay in a column, left and right change it. A menu opens at the left for a card of the right column, and a message about a card of the
lowest row stands at the top. While a TM, a stone or a choice of three is asked about, ABLE, FIRST and so on replace the HP and EXP. A tag battle
with three Pokémon each has the same six cards: yours in the left column, your partner's in the right one on a paler blue.
Up and down pass an empty place. Before the battle the partner's three slide in. Link and Battle Tower battles of two
half teams use the same screens. A field move in a card's menu is blue where it works and
pale grey where choosing it would only say that it can't be used (`src/monotype/field_moves.c`); choosing it answers
as it did.

**The VS screen** (the engine's mugshot transition with the trainers' own battle pictures) opens the fights with the eight
Leaders and their rematches, the rival (every fight, Route 103 too), Maxie at the Space Center (with Tabitha beside him
and Steven beside the player), Archie in the Seafloor Cavern, the Elite Four and Wallace. Tate and Liza share one
picture. Who has it and in which of the engine's five colours: `sVsColors` in `app/src/monotype/lines.c` (the League's: `trainers.party`).

**Richer colours**, every Pokémon, yours and the foe's, normal and shiny, in battle, the summary and the Pokédex: one
rule (`app/dev_scripts/monotype_rich_palettes.py`): deeper shadows, brighter highlights, fuller colour, cooler greys,
and the black line a very dark tone of the body. No colour ends paler than today: where more light or depth would cost
a shade its strength (the strongest yellows and pinks), it moves less or not at all. Whites are not touched, and a
shade that would merge with another, change places with the darkest or lightest, or move to another hue keeps today's
colour. The PC's icons and the overworld followers keep today's colours (the few followers without a palette of their
own take the richer one).

The PokéNav menu is white cards with the chosen line in the
accent colour (`monotype_pokenav_gfx.py`); the Bag has a picture per pocket and never opens on an empty one
(`monotype_bag_gfx.py`); the summary's labels are centred, a move's text shows at once and arrows mark the nature's
stats (`monotype_summary_gfx.py`); learning a fifth move says what A and B do; the trainer card counts caught out of all
and Badges out of all there are, and an empty Badge slot shows its Gym's type (`monotype_card_gfx.py`,
`app/src/monotype/trainer_card.c`; its layout is described below); the Pokédex list's header says the type's count is of Pokémon caught ("Ground caught 18/78";
a search's results drop the Seen and Own totals if the line would not fit beside the title), and in the list the numbers
of the player's type, seen or not, stand on a filled chip in the type's colour (`app/src/monotype/dex_chip.c`); the town map and the
PokéNav map's full view show the places not visited yet in the FLY map's grey (`CreateRegionMapUnvisitedIcons`,
`app/src/region_map.c`); the quest log's header reads "Badges 5/8"; the PC says "Choose a POKéMON." over an empty slot; a catch with a full party asks "Send X to
the PC?", and No picks who goes instead, with a second question; START, or B held for a second, skips the credits to
THE END (the Hall of Fame is saved before they start); the credits'
Pokémon no longer sit on Emerald's coloured squares, and are shown in the form of the player's type where the species has
one (Galarian Zapdos on a Fighting run); the narrow capital X no longer reads as an N. `uv run tests/play/screens.py OUT --run RUN` takes pictures of all of these from a saved run (`agents/saved_runs/`).

**The Trainer Card goes by the number of Gyms** (`gBadgeFlags`; the owner's pick, Jan 2, 2027: drawing B3a of
`agents/work/ideas-1/trainer-card/`). With eight Gyms, as the game has today, it is one row of Badges, the ID number in the
header and the title beside the count. From nine to fourteen the card is one tile row taller: Hoenn's eight keep their row
and order, the other Gyms' Badges fill a second row in road order, at its left stands the word SEALS over the seal marks
(one place at nine Gyms, six at fourteen). A seal counts as held for each Badge of the second row held, and held ones fill
from the left. The title stands in the header, and the ID number moves to the back, at the left of its header. The back
and a friend's card get the same taller frame.

**Still in Emerald's style:** the PC's box wallpapers and data panel, the naming screen, the PokéNav's
sub-screens, the Frontier Pass, contest and minigame screens, the city pictures in the map's zoom view, the Safari
health box.

## Tools (commands: `WORKFLOWS.md`)
- `make check`: the engine's tests plus `tests/unit/monotype/`.
- `tests/play/smoke.py`: every type and starter through the first battle.
- `tests/play/story_check.py`: every scene in STORY.md for the 18 types, with sheets of the text boxes.
- `agents/sim/sim.py` and the tuning scripts: boss win rates. The sim's player is shaped like the teams real players
  brought to each boss (how many Pokémon and which, their levels, what they hold), with as much of the mentor's advice
  as asked for (`agents/sim/README.md`).
- `agents/players/playthrough.py`: agent runs with the tools in `agents/mcp/play_tools.py` and `agents/mcp/play/`.

## Dropped
Act 2 with extra Gyms, raids, mentors as optional Leaders, past champions, dual-type
and random-type modes, a Nuzlocke mode, Exp. Candy rewards.

## Defaults the orchestrator chose (the owner may overrule any)
- The Cave of Origin is the sixth legendary spot (Emerald's roamer had no place to stand).
- Spot levels follow the place (50 to 55), not the Pokémon.
- Psychic gets Latias and Dragon Latios among their spots.
- Maxie's and Archie's last scenes: each has given up, the old wish speaks once more, and he asks the player to
  beat it out of him.
- The League's reason for its two demands (first-hand knowledge of Hoenn's legends, four Leaders to vouch), told
  by Juan and the official.
- The Desert Underpass opens at Badge 8, with the legendary spots.
- The grunts' lines, and that Maxie and Archie call them back.
- The trade rule (ask for an early catch, give a later one) and the Gym TM rule (best damaging TM the type's
  Pokémon can learn that the Gym does not resist, with a power band that rises Gym by Gym).
- Wild levels: the type's own picks are raised to the team's level and evolve (a Wurmple capped at 6 would not
  help a Bug team at 16); the cap under the evolution level holds for every other wild Pokémon.
- The exchange aides leave out Bloodmoon Ursaluna and Eternal Floette (event Pokémon) and battle-only forms.
- The TM after a lost Gym fight has spares: the mentor gives the first of the five that someone in the party can learn.
- The Cave of Origin's legendary rests at the pit's edge, where Wallace stood (9, 13). It was put inside the pit
  (9, 7), which is a floor lower and can't be walked into: eight agent runs stood before it. The story
  check warped in beside it and so missed that; it now walks from the room's door.
- The old man at the Cave of Origin steps aside at Badge 8 with a new line, and the Weather Institute's scientist
  tells of the storms from Badge 8 (both were still on Emerald's after-the-credits rule and closed the League).
- Seafloor Cavern: Rooms 2 and 5 got a Rock Smash rock for one boulder where one opened tile was not enough.
- The rival's VS screen comes from Route 103 on, not only from Rustboro.
- The battle health box lost its "EXP" label (three pixels high, unreadable); the bar stays.

## Open (carried over from the old notes; none blocks a run)
- **Normal against the rival on Route 119:** her Annihilape is immune to Normal moves; one agent run called it
  unwinnable. The mentor's Mauville TM is meant for this fight. Not changed.
- **Seen once, not reproduced:** "The wild Kecleon protected itself!" stayed on screen until a button press
  (Route 120, sunlight).
- **Slow text or walking** (human testers): not reproduced; `tests/play/lag_survey.py` found no slow map.
  Needs the place, the time of day and the device.
- **Not played by agents:** the legendary's fight on the Sky Pillar after the storm (the tools can't ride the Mach
  Bike over the cracked floors; the story check plays the fight).
