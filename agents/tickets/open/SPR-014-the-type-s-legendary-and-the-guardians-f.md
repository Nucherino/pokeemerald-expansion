---
id: SPR-014
team: sprites
owner_team: art
title: The type's legendary and the guardians fight on a ground in the type's colour
status: proposed
resume: -
priority: normal
needs_owner: yes
owner_yes: -
size: normal
seen: 1
found_by: The art lead (ui, sprites, animation), round ideas-1
evidence: agents/results/ideas-1/audit/sprites-2-people-and-items.md, finding 8 and "Battle backgrounds"; agents/results/ideas-1/research/sprites-faces-and-sets.md, part 5; agents/results/ideas-1/campaign-brief.md, "Threads that wait for an answer"; docs/DESIGN.md, "Look" (the rim and the aura), "Hits you can feel" and the Totem Den's line; app/src/battle_bg.c, lines 909 to 920; app/src/monotype/trials.c, lines 179 and 238; app/src/monotype/data/legendary_spots.h; app/src/monotype/data/starters.h, line 95; agents/results/ideas-1/review-art.md; agents/results/ideas-1/qa-art-and-player-experience.md
depends_on: -
paths: app/src/battle_bg.c, app/src/battle_setup.c, app/src/monotype/trials.c, app/src/monotype/monotype.c, app/graphics/battle_environment, app/dev_scripts, tests/unit/monotype/, docs/DESIGN.md
assignee: -
reviewer: -
tests: -
tokens: 0
---

## What
Emerald gives Groudon, Kyogre and Rayquaza battle backgrounds of their own, and the code still knows only those three species. In this hack the legendary of the player's type on the Sky Pillar is another species for 17 types (Dragon's is Rayquaza), and it takes the background of the ground it stands on: at the top of the Sky Pillar, an outdoor route by its map type, that is the plain one, where Emerald showed the sky. The three trial guardians (54 fights over the types) take the ground's background too. Read in the code only: no battle was seen and no background picture was looked at.
The fights of this kind, one by one, and what each shows today:
- The type's legendary at SkyPillar_Top: the place's ground; Emerald's sky only for Dragon.
- The three guardian fights of the trials: the place's ground.
- The Totem in TotemDen: tall grass. This look is recorded (docs/DESIGN.md: "the battle is drawn in tall grass", with the den's shade as the owner's pick).
- The six legendary spots after Badge 8 (TerraCave_End, MarineCave_End, DesertRuins, IslandCave, AncientTomb, CaveOfOrigin_B1F), six species a type: the place's ground, except that Groudon (Ground's pick in Terra Cave) and Kyogre (Water's in Marine Cave) take Emerald's own.
The campaign brief lists among the threads that wait: a legendary of the type "that is mostly a change of name", three guardians "that appear nowhere of their own", a Totem Den "without a story". In A, B and C alike the story gives these fights more weight, and the rule goes by who is fought and not where, so it holds wherever a direction moves them.
What the first draft did not weigh: in battle the player's own Pokémon wear a rim in the team type's colour, from Badge 3 it flashes and breathes, and from Badge 6 an effect of the type moves behind them (docs/DESIGN.md). The player's super effective hit tints the field in the move's type's colour. A field in the same colour could swallow all three at exactly these fights: the trials come after Badges 3, 5 and 7 and the Sky Pillar after them.
What others do: Pokémon Heart & Soul fixed the battle backgrounds of Hoenn's box legendaries and added a sunrise palette of a background, a change of palette and no new picture <https://github.com/PokemonHnS-Development/pokemonHnS/releases>. Team Aqua's Asset Repo <https://github.com/TeamAquasHideout/Team-Aquas-Asset-Repo> has folders of backgrounds whose own terms were not read: a reference only. No player's praise or complaint was found for a ground in a type's colour, by the researcher or the reviewer; of Emerald Seaglass's backgrounds one player said they do not fit the rest and another liked them.
Not known: which background each guardian's site gives today.

## Expected outcome
When the player meets the legendary of their type or a guardian, the field itself says that this is no wild fight, in a shade of the type's colour, for all 18 types by one script, and the rim, the aura and the tint of a super effective hit still stand out on it. No art from outside. The Totem keeps its tall grass and the six spots keep their grounds unless the owner says otherwise.

## Proposed change
Three options, each as pictures in four types, made with the rim and the aura on (a save with six Badges or more).
A, the usual practice: the type's legendary takes Emerald's own sky at the Sky Pillar, for all 18 types. No new art and no clash with the rim; the guardians get nothing.
B, my pick: one existing background is recoloured by a script into 18 palettes, each a dark shade of the type's colour chosen to keep a set distance from that type's rim colour (app/src/monotype/data/rim_colors.h). The type's legendary on the Sky Pillar and the three guardians use it. One script, 18 palettes, no new picture. The six spots stay as they are, so Groudon and Kyogre keep Emerald's grounds; the Totem keeps its tall grass.
C: B for the legendary alone.
Two looks that B changes or could change, for the owner to say: (1) on the Sky Pillar Dragon's Rayquaza would stand on the Dragon ground like the other 17 and lose Emerald's sky; the other way is that Dragon keeps the sky and is the one type with a different field. (2) The Totem: taking it into the rule would replace its recorded tall grass. I leave it out; it comes in only on the owner's word.
Why B: one rule for 18 types, work a script can do, and it ties the two kinds of fight to the type, which is what the hack is about. It is the researcher's own idea and was seen in no hack, so the pictures come before any yes; if the sheets show the rim or the aura lost in more than a few types, A is the answer.
Cost: normal. The script, the palettes, the choice in battle_bg.c, the pictures.
Risks: a recolour can look cheap; a rim, an aura or a tint that vanishes on its own colour (the test and the sheets below); pale move effects on a coloured field (the animation audit found pale effects weak on a pale field), so three move sheets are made on the new field.
First: a script or screenshots that say which background each site gives today; from the maps team, where these fights stand in the direction the owner picks.

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** Review must-fixes are put right. The environment override, legendary table and trial spots match the code. 'Accepted when' is written for option B only; rewrite it if the owner picks another.

## Accepted when
The tests that fail without the change, in tests/unit/monotype.c: for each of the 18 types the fight with the type's legendary and each guardian fight take the type's background, and a wild fight on the same tile does not; the Totem and the six spots give what they give today; and for each of the 18 palettes every colour of the ground keeps the set distance from that type's rim colour.
A sheet of the 18 backgrounds, each with its type's legendary and one of the player's Pokémon with rim and aura on it, has been looked at. Two clips of a super effective hit by a move of the field's own type (Dragon and Ghost) show whether the tint still reads. Three move sheets on the new field (a pale effect, a dark one, one between) have been looked at.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-art.md.
- 2027-01-01, the orchestrator: paths set to 'app/src/battle_bg.c, app/src/battle_setup.c, app/src/monotype/trials.c, app/src/monotype/monotype.c, app/graphics/battle_environment, app/dev_scripts, tests/unit/monotype/, docs/DESIGN.md' (it was 'app/src/battle_bg.c, app/src/battle_setup.c, app/src/monotype/trials.c, app/src/monotype/monotype.c, app/graphics/battle_environment, app/dev_scripts, tests/unit/monotype.c, docs/DESIGN.md').
