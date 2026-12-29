---
id: BAL-015
team: balance
owner_team: balance
title: Several types feel thin or weak early: few catches and few moves of their type
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: hard
seen: 76
found_by: balance lead
evidence: agents/results/balance_all54.md, agents/results/bosses_all54.csv, agents/results/balance_r3x54.md
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 757838
---

## What
Of 166 reviews that say how strong the team felt, 53 say powerful, 79 powerful with a reservation, 34 thin, fragile or weak; 23 of those 34 are in the first 3 hours. Ice (6 of 15 say weak), Steel (4 of 8, no plain yes), Dark (4 of 13), Dragon (4 of 10). Reasons given: few Pokemon of the type to catch early (Dragon, Ice, Steel), no good attack of their own type early (Dark has only Normal moves at first; Fighting's Mienfoo has Normal moves; Bug's Venipede's Poison moves do little to Rock), frail first forms (Diglett, Ekans, Nidorina, Machop, Goomy).

## Proposed change
Options: A leave. B an early TM or level-up move of the type for Dark, Fighting and Dragon. C one or two more early wild Pokemon for Ice, Steel and Dragon. D B and C.
None of these options was simulated or played. Numbers: agents/results/balance_all54.md and bosses_all54.md (54 games, three starters for each of 18 types).


## Log
- Balance round on all54: filed from the digest. Nothing built.
- Round 2 (r2x54), agents/results/balance_r2x54.md: Felt powerful: yes 118, yes but 153, no 20 of 291 (round 1: 53, 79, 34; different reader). No: Dragon 4, Electric, Ground and Ice 3 each, Rock 2. Gym first tries lost, both rounds, of 48: Fairy 24, Fire 24, Grass 23, Dragon 22. 'Few answers' up from 6% to 10% of reviews. Recommendation: option B or C for Dragon and Ice first.
- Round 3 (r3x54), agents/results/balance_r3x54.md: Round 3: 'too few answers' in 32% of reviews (28, 33 before); Dragon's mean score 7.0, lowest (7.7, 7.4 before); Gym first tries lost over three rounds of 72: Fairy 36, Fire 35, Dragon 30. Recommendation: one early TM of the type for Dragon and Fairy.
- Dec 26, the owner's picks from the three-round report: B8 option C: one early TM of their own type for Dragon and Fairy (before Gym 2), and one or two more early wild Pokémon for Dragon, Fairy, Fire and Ice. Also yes to idea I10 (a second exchange before Badge 1 for the thin types). The exact Pokémon, moves and places are drafted for the owner's yes before anything is built.
- Dec 26, the draft (balance lead, read only): Dragon and Fairy already get an own-type TM before Gym 1 (the mentor's
  Breaking Swipe and Draining Kiss), so the new one has to be a stronger second TM. No Dragon, Fire or Ice team of the
  three rounds held an exchanged Pokémon at Roxanne, so a second exchange at the old price would go unused.
- Dec 26, the owner said yes to every line of the draft, and added: none of the new Pokémon may double a legendary, an
  Egg or a guardian. To build:
  - New early wild kinds (Routes 101 to 104, Petalburg Woods, Route 116): Dragon gets Druddigon and Ice gets Sentret
    (each moves up from its type's Dewford stretch, which gets one kind thinner); Fairy gets Swablu; Fire gets Numel and
    Torkoal (those three families are in no table today). `gMonotypeEarlyWildMons` grows from two to four places, with
    empty ones.
  - The mentor's Dragon Claw (Dragon) and Dazzling Gleam (Fairy) come at the Rustboro visit after Badge 1; the held
    item moves to the Slateport visit.
  - The Petalburg gift (idea I10): the exchange aide in Petalburg's Center gives one free pick from the exchange list,
    Lv5, once, before Badge 1, to Dragon, Fairy, Fire, Ice and Steel players. It does not use up the normal exchange.
  - Checked before the build: Druddigon, Swablu/Altaria, Numel/Camerupt, Torkoal and Sentret/Furret are in no starter,
    Egg, guardian, legendary or rare table. The unit test "no family is given twice" must cover the early kinds too.
  - Tried in the simulator together with BAL-006 (Roxanne and Brawly two levels lower); the numbers go to the owner
    before it reaches dev.
- Dec 26, the owner on Ice's early Snover doubling the second guardian Abomasnow: "I would change the early Snover if possible otherwise it's fine." Vanillite moves up in its place; Snover leaves Ice's grass.
- Dec 27, the owner on the swap's side effects (Ice at 29 wild families; Wally without a Mega against Ice): "Put the Snover in somewhere else for both vanillite and Snover available for 30. Wally keeps his Snover and Abomasnow." Snover goes to the Dewford stretch in Vanillite's old place.
- Dec 26, built on `t/BAL-015`. What changed:
  - Early wild kinds: Dragon Druddigon, Fairy Swablu, Fire Numel and Torkoal, Ice Sentret (`MONOTYPE_EARLY_PICKS` 4, empty
    places skipped by every reader). Druddigon and Sentret left the Dewford stretch; no other type's table has any of the
    five, so nothing else moved.
  - "No family is given twice" now covers the early kinds; with Gible in Dragon's row it fails (`EXPECT_EQ(443, 0)`). It found
    one old double: Ice's early Snover and its second guardian Abomasnow. It is named in the test as an exception.
  - Dragon Claw and Dazzling Gleam at Rustboro, Dragon Fang and Fairy Feather at Slateport, with new last lines for both.
  - Petalburg's gift: `DoMonotypeGift`, flag `FLAG_RECEIVED_PETALBURG_GIFT` (0x47, unused before). Next Step tells of it.
  - Gym TMs by the rule, not seen by the owner yet: Fire at Roxanne gets Rock Tomb first, not Metal Claw (too few of the
    team can learn it now; Mud Shot is the last spare), and other TMs at Wattson, Winona, Tate and Liza and Juan; Fairy at
    Brawly gets Aerial Ace first, Psybeam second; spares moved for Dragon (Roxanne) and Fairy. The exchange lists did not change.
  - Dragon has one kind of its own left around Dewford, so each place there shows two of its three early kinds, not all
    three: otherwise every room of Granite Cave would hold the same (a unit test found it; `GetPlacePicks`).
  - Checks: `make check` 5754 passed of 6192, none failed (the rest known or to do); smoke 55/55; story check DRAGON and FIRE
    clean, then again on the last build with WATER for the mentor, the log and the systems, 3/3 clean (new step: Petalburg's
    gift; it fails on a ROM without the gift, and Water is offered none); `check_play`, `check_server`, `check_sets` and
    `docs_check` clean. `check_play` failed once on the first build: a wild Pokémon met on Route 119 stopped its walk; it
    passed on the last one. No boss was simulated.
  - For the owner: the gift offers the whole list, and that holds families the run is given later: Steel's Duraludon (its
    Egg), Aron and Klefki; Fire's Larvesta (Egg) and Salandit; Ice's Arctovish (Egg), Amaura and Snover; Fairy's Mawile
    (Egg) and Ralts; Dragon none. The aides have always offered these for three Pokémon.
- Dec 26, second step, after the review:
  - The mentor's Gym TMs are again those of `dev`, for every type: `monotype_gym_tms.py` does not count the new early kinds
    (`NOT_YET`; Druddigon and Sentret count from where they were wild before). To ask the owner later: with them counted
    the rule picks, as first TM, for Fire Rock Tomb at Roxanne (Metal Claw today), Mud Shot at Wattson (Facade), Facade at
    Winona (Crunch), Crunch at Tate and Liza (Dark Pulse), Stone Edge at Juan (Outrage); for Fairy Aerial Ace at Brawly
    (Psybeam); Dragon only gets another spare at Roxanne. Steven's TMs would not change. This replaces the entry on Gym
    TMs in the Log above.
  - Petalburg's gift leaves out the families the run is given anyway (`IsMonotypeGiftLine`): Steel 16 to choose from, Fire
    20, Ice 18, Fairy 22, Dragon 12. The exchange still has them all. A new unit test holds it; without the filter it fails
    on Ralts (`EXPECT_EQ(280, 0)`). This replaces the note for the owner above.
  - Checks: `make check` 5755 passed of 6193, none failed; smoke 55/55; story check, mentor and systems, DRAGON and FIRE
    clean; `check_sets` and `docs_check` clean. The lists of Fire and Steel were looked at in the game.
- Dec 27, third step, after the owner's word on Ice's old double ("I would change the early Snover if possible"):
  - Vanillite left the Dewford stretch for Snover's place among Ice's early kinds; Snover is in no wild list of Ice's any
    more (the second guardian and the exchange still give the family). Smoochum is alone in the Dewford stretch: the rule
    made for Dragon covers it (two early kinds in each place there), so no other kind had to move.
  - What followed: the first in-game trade asks an Ice run for Vanillite; Wally catches Vanillite; Pryce names Vanillite as
    a learner of Water Pulse (it is one). Wally led with Abomasnow and its Mega Stone; now Vanilluxe leads, which has no
    Mega, so he has one only if a teammate does (in the team looked at, none).
  - Gym TMs are still those of `dev`: Vanillite counts from the Dewford stretch and Snover from the start (`STILL`). By the
    rule alone Ice's first TMs stay; only spares would move (Magical Leaf out for Thief at Roxanne, Giga Drain out for
    Bug Bite at Wattson, Shadow Ball out for Crunch at Tate and Liza). The exchange list did not change.
  - "No family is given twice" has no exception now; with Snover put back it fails (`EXPECT_EQ(459, 0)`).
  - Ice's wild families go from 30 to 29, the fewest of all types; the average is still 39. `docs/DESIGN.md` says so.
  - Checks: `make check` 5755 passed of 6193, none failed; smoke 55/55; story check ICE, all scenes,
    1/1 clean; `check_sets` and `docs_check` clean. No boss was simulated.
- Dec 27, fourth step. The owner: "Put the Snover in somewhere else for both vanillite and Snover available for 30. Wally
  keeps his Snover and Abomasnow." This replaces what the third step says on Snover's wild places, Wally and the count.
  - Snover is wild in Ice's Dewford stretch, beside Smoochum; Vanillite stays early. Ice has 30 wild families again. Snover
    doubling the second guardian's family from there on is the owner's choice (`docs/DESIGN.md`); no early kind doubles any.
  - Wally catches Snover again and leads with Abomasnow and its Mega Stone, as on `dev`. The first in-game trade asks for
    Vanillite, the third for Snover (Vanillite before). Pryce still names Vanillite.
  - Gym TMs are still those of `dev` (`NOT_YET` and `STILL` are both still needed: the two changed places). By the rule
    alone only Ice's spares at Roxanne would move (Thief in, Magical Leaf out).
  - Checks: `make check` 5755 passed of 6193, none failed; smoke 55/55; story check ICE, all scenes, 1/1 clean;
    `check_sets` and `docs_check` clean. No boss was simulated.
