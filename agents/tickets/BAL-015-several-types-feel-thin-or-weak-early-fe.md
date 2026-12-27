---
id: BAL-015
team: balance
title: Several types feel thin or weak early: few catches and few moves of their type
status: approved
needs_owner: yes
size: hard
seen: 76
found_by: balance lead
evidence: agents/results/balance_all54.md, agents/results/bosses_all54.csv, agents/results/balance_r3x54.md
tokens: 253178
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
