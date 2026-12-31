# Audit, docs: the documents the next phase will design from

*Paper of the round `ideas-1`, audit, seat `documentation-architectural`. Handed in on Dec 31, 2026, 13:15 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

*Round `ideas-1`, audit, seat `documentation-architectural`, Dec 31, 2026. Audit only: nothing was changed, built or played. These are findings, not decisions.*

## The answer in short

- DESIGN.md's and STORY.md's numbers mostly hold. The worst error is a rule, not a number: "Boss-side tuning is free".
- The larger gap is *how a thing is done here*. Animation is well covered, menus and rules fairly, scenes and bosses in pieces, maps not at all.
- The page that would help the first week most: one table of **where each thing lives, how it is changed, and what limits it**.

## Kinds of work

| Kind | Says how it is done | True today | Found from docs/README | What is missing |
|---|---|---|---|---|
| Scene, dialogue | WORKFLOWS "Dialogue and scenes"; story.md, text.md | partly: the list of rewritten files is short | yes | which scripts are hand-written; line width; new flags and variables; adding a Next Step row (`quests.h`); story-check scene letters |
| Map | maps.md (reading and proposing only) | what was checked: yes (519 maps) | through the teams guide | how to add or change one; editor; `places.h`, map groups, wild lists, what a new map must register |
| Boss | balance.md, agents/sim/README.md, comments in `bosses.h` | "three pairs" false | indirectly | the team file and its order in one place; the trainer-id limit |
| Sprite, art | WORKFLOWS "The look"; app/README colours; sprites.md; research.md (rights) | not contradicted | yes | how a new picture enters: files, size, colour limits |
| Animation | animation.md; WORKFLOWS; app/README | line numbers it cites are right | yes | little |
| Menu, screen | ui.md; WORKFLOWS "The look"; DESIGN "Look" | file list right | yes | the card style's measures, outside the scripts |
| Rule, system | ARCHITECTURE; app/README (22 of 22 C files, 14 of 14 tables); DESIGN "Core rules" | yes | yes | save, flag and variable room |

There are no notes of the hack's own in `app/src/monotype/` beyond code comments.

## What is false or stale

| File | Words as they are | What the files say |
|---|---|---|
| DESIGN, Standing rules | "Boss-side tuning is free." | CLAUDE.md: balance (levels, teams, moves, stats) needs the owner's yes |
| DESIGN, Standing rules | "A boss's average within 10 points of its target is good enough." | predates the 27 bands (`targets.json`) |
| DESIGN, Gyms | "Three spare pairs per Gym" | Norman, Tate & Liza: 2; Juan: 4; the other five: 3 |
| DESIGN, wild levels | "8 under it for Winona, Tate & Liza and Juan (34, 42, 49…)" | cap 49, Juan's ace 59: 10 under |
| DESIGN, old targets | "kept until the new measurements replace it" | `calibration_bal034/` measures today's game |
| STORY, head | "Dialogue is generated: …" | trials, systems, quests, mentor triggers and nearly all of `monotype_story.inc` hold hand-written text |
| STORY, step 14 | "The guardian has the party's average level" | at least 25, 36, 46 (`trials.c`) |
| WORKFLOWS, Dialogue | "rewrites … lines in the maps" | also `data/text/match_call.inc` and two labels in `monotype_story.inc` |

Stale code comments: `trials.c` ("that Gym's ace" for Den levels that are not the aces; 66 as "the Champion's ace", which is 72), `legendary_spots.h` ("Juan's ace (53)", which is 59), `bosses.h` ("up to three pairs").

## Statements checked against the files

| # | Statement | Result |
|---|---|---|
| 1 | Wild caps 11, 16 before Badges 1 and 2; then 2 under the next ace; 61 after Badge 8 | true |
| 2 | 8 under for Winona, Tate & Liza, Juan | false for Juan |
| 3 | A wild Pokémon is at most 4 levels under the party's best (it only raises) | true |
| 4 | Early wild kinds: 2; 3 for Dragon, Fairy, Ice; 4 for Fire | true |
| 5 | 40% own type, 10 points earlier, 10 rare | true |
| 6 | Shinies 1 in 4096 | true (doubling not checked) |
| 7 | Genesect and Zarude +80 BST | true (680) |
| 8 | Bag: 43 slots | true |
| 9 | About 100 TMs | true (100) |
| 10 | One exchange plus one per Badge | true |
| 11 | Gym team sizes 3/4/4/5/5/6/6/6 | true |
| 12 | Three spare pairs per Gym | false |
| 13 | Gym aces 11, 16, 25, 33, 34, 42, 50, 59 | true |
| 14 | Gym trainers 8-9, 13-14, 21, 27-29, 30, 34-37, 44-45, 47-50 | true |
| 15 | League aces 67, 68, 71, 70, 72 | true |
| 16 | The five League teams by name, key items, Wailord's and Seaking's moves | true |
| 17 | Leader rematches: six, Lv60, ace 62 | true (2 Leaders read, highest levels of 6 seen) |
| 18 | Juan's team, ace 59, Kingdra's Dragon Pulse, all six hold items | true |
| 19 | Route 103 rival Lv3 to 5 by type | true |
| 20 | Route 110 leads: Normal 19, Fighting 18, Ghost 19, Grass 17 | true |
| 21 | Route 119: three fight; Lilycove lead 42; Ever Grande five, Lv64, lead 66 | true |
| 22 | Maxie 51-52, Archie 47-50 (story fights) | true |
| 23 | Terra Cave ace 53, Marine Cave ace 55 | true |
| 24 | Spot levels 50 to 55, in the order STORY gives | true |
| 25 | Spot grunts Lv48 to 54, two per spot | true |
| 26 | Gate: 3 spots and 4 rematches | true |
| 27 | Tate & Liza's shifts; no Leader raised against the named types | true |
| 28 | Who switches out; plain AI for Brawly and the Route 110 rival | true |
| 29 | Field moves by Badge (8 moves) | true |
| 30 | Norman talks with 1 to 3 Badges, fights at 4 | true |
| 31 | Trial guardian levels 25, 36, 46 at least (DESIGN) | true |
| 32 | STORY: "the party's average level" | partly |
| 33 | Ice's second guardian is Abomasnow | true |
| 34 | 18 mentors by name | true |
| 35 | Loss memory variables 0x40F7 to 0x40FF; friendship mechanics on | true |
| 36 | VS screen holders (Leaders, Maxie, Archie in `sVsColors`) | true |
| 37 | Totem Den off Route 118; Lv66 after the credits | true |
| 38 | The type's legendary takes Rayquaza's part | partly: three places still speak of a green Pokémon |

38 rows: 33 true, 2 partly, 3 false or stale (2, 12, and the standing rule above, counted as one).

## Said in two places

DESIGN and STORY both tell: the lost Gym fight, the pre-Gym advice, no money lost, "the one that beat you", the rival heal, exchange aides and gift, trials, Totem Den, quest log, mentor scenes, early wild kinds, and post-Badge-8 and League levels. They agree today apart from row 32. In a longer campaign each change would be written twice.

## The one page

A week of designing asks, for each thing: which file; hand or generated; the order or format inside; the limit; which check; whether it needs the owner's yes. Today the answers are spread over app/README, WORKFLOWS, ten team briefs, `agents/sim/README.md` and code comments, and some are nowhere. `app/README.md` already has the file tables, so it is the natural home. It would have to carry at least: `trainers.party` and its order; maps, map groups, `places.h`, wild lists; hand-written scene scripts against generated ones; Next Step rows and story-check letters; trainer ids 864 of 864; the wild cap table; the text width. A later proposal would have to answer whether this is one page or an extension, and which lines move out of DESIGN and WORKFLOWS so that no fact is doubled.

## Against the Story papers

No disagreement in what was checked. `story-1-plot.md` finding 1 (green Pokémon) is confirmed by search. `story-2-shape.md`'s full trainer flags and Gym aces are confirmed. Their level model and review counts were not re-derived.

## Not checked

Catch counts and the 450 BST floor; most UI statements; whether commands run to the end; DESIGN's dated play figures; WORKFLOWS beyond three sections; docs/ops and docs/learn (process pages, not design pages).

## The findings in one table

| # | what | where | evidence | cases | weight |
|---|---|---|---|---|---|
| 1 | DESIGN.md states a rule that is not the rule: "Boss-side tuning is free. Wild availability, TMs, evolution levels, species stats and move power need approval." | docs/DESIGN.md, "The game", Standing rules | CLAUDE.md "Who decides": the owner says yes first to "balance (levels, teams, moves, stats)". agents/teams/balance.md: "Every balance change needs the owner's yes." The line beside it, "A boss's average within 10 points of its target is good enough", is from before the 27 bands. | 1 line against 2 documents; a designer of bosses reads it first | high |
| 2 | No page says how a map is added or changed, and none names the map editor. Wild lists' file is named only in a team brief. | docs/README.md and what it links; agents/teams/maps.md | A search for 'porymap' in docs/*.md and agents/teams finds nothing (only docs/expansion/INSTALL.md). maps.md says how to read maps and what a proposal states, not how one is built. app/README.md gives one row for data/. | 1 kind of work with no how-to | high |
| 3 | Where boss teams are and how a team entry is ordered (own team up to Party Size, then swap pairs, spares at the end, first two slots swapped by type) is not in the entrance documents. | app/README.md, docs/WORKFLOWS.md, docs/ARCHITECTURE.md | None of the three names app/src/data/trainers.party. DESIGN.md names it once, about VS screen colours. The order is in the comments of app/src/monotype/data/bosses.h; agents/sim/README.md explains pairs for the simulator's switch. | all tailored bosses; 3 documents searched | high |
| 4 | Hard limits a new chapter meets are written in no project document: trainer ids are full; hand-written text has no stated line width. | missing from docs/ and app/README.md | app/include/constants/opponents.h: TRAINERS_COUNT_EMERALD 864 = MAX_TRAINERS_COUNT_EMERALD 864 (also found by story-2-shape.md). The generators wrap at WIDTH = 34 (app/dev_scripts/monotype_boss_text.py). | searched docs/README, ARCHITECTURE, DESIGN, STORY, WORKFLOWS, app/README, tests/README, agents/README | high |
| 5 | STORY.md says "Dialogue is generated: mentors in ...; bosses, the rival, type lines and the rewritten villain scenes in ...". Much scene text is hand-written. WORKFLOWS.md also names too little of what the boss script rewrites. | docs/STORY.md, head; docs/WORKFLOWS.md, "Dialogue and scenes" | .string lines: monotype_trials.inc 113, monotype_story.inc 97, monotype_systems.inc 42, monotype_mentor.inc 35, monotype_quests.inc 10. Of these the script's TEXTS rewrites two Wally labels in monotype_story.inc. It also rewrites data/text/match_call.inc; WORKFLOWS says only "lines in the maps". | 5 script files | normal |
| 6 | "Three spare pairs per Gym" is false. | docs/DESIGN.md, "Bosses and balance", Gyms | trainers.party and bosses.h: Roxanne, Brawly, Wattson, Flannery, Winona have 3 pairs; Norman and Tate & Liza 2; Juan 4 (14 entries, team of 6). The array is pairTypes[4]; its own comment also says "up to three". | 3 of 8 Gyms differ | normal |
| 7 | "or 8 under it for Winona, Tate & Liza and Juan (34, 42, 49, as their aces went up)": for Juan the wild cap is 10 under. | docs/DESIGN.md, "Core rules", wild levels | sNextAces = {13,18,25,33,34,42,50,57,63}; after Badge 7 the cap is 57-8 = 49; Juan's ace is 59. The comment in monotype.c says the same as DESIGN. The three numbers are right. | 1 of 3 Leaders | normal |
| 8 | Old win targets are still printed, "kept until the new measurements replace it"; the measurements exist. A balancer finds two sets of targets. | docs/DESIGN.md, "Win targets before Dec 28" | agents/teams/balance.md calls agents/results/calibration_bal034/ the report on the game as it is; the bands are in agents/sim/calibration/targets.json. The old paragraph also carries 52-game played figures from before the Dec 29 boss changes. | 1 paragraph | normal |
| 9 | The notes inside app/src/monotype carry stale level statements a designer or balancer would copy. | app/src/monotype/trials.c, data/legendary_spots.h, data/bosses.h, monotype.c (comments) | sDenLevels {0,15,19,24,29,31,33,42,46} is commented 'that Gym's ace' (aces 11,16,25,33,34,42,50,59). DEN_CHAMPION_LEVEL 66 'the Champion's ace' (Wallace 72). sSpotLevels 'about Juan's ace (53)' (59). 'up to three pairs' (Juan 4). No app/src/monotype README exists. | 4 comments in 4 files | normal |
| 10 | About 12 topics are told in both DESIGN.md and STORY.md, against 'A fact lives in one document'. A change of balance or story must edit both. | docs/DESIGN.md Systems and Bosses; docs/STORY.md steps | Lost Gym fight and mentor, pre-Gym advice, no money lost, revenge, rival heal, exchange aides and gift, trials, Totem Den, quest log, mentor scenes, early wild kinds, post-Badge-8 and League levels. They agree today, except STORY step 14 omits the guardian's minimum level 25/36/46. | 12 topics by reading both pages once | low |
| 11 | Emerald's green-Pokémon lines are still in the files, while STORY.md says the type's legendary takes Rayquaza's part and lists no exception. Confirms story-1-plot.md finding 1. | app/data/maps/MtPyre_Summit/scripts.inc:635-637; app/data/text/match_call.inc:2315, 2329; app/data/maps/SootopolisCity/scripts.inc:1520 | grep for 'green POKéMON' and 'vivid green'. Read in files, not seen on screen. | 3 places, 17 types | normal |

## Not known (as handed in)

- DESIGN.md's catch counts (39 families on average, 30 to 60, 15 stretch kinds by Badge 4) and 'every final form has 450 BST or more' were not recomputed. A short read-only script over the wild lists and species_info would settle both. story-2-shape.md builds its level-100 roster figure on the 39.
- Whether shinies are doubled for the player's type: only the 1/4096 base was checked (SHINY_ODDS). One more code read.
- Whether the documents' commands run to the end: docs_check.py checks only that paths and options exist. Running them means builds and emulators, which this round forbids.
- Whether a newcomer can do each kind of work from the pages alone. One fresh agent with one task per kind, counting the files it had to hunt for, would show it; it costs tokens and is the orchestrator's or owner's call.
- Whether the green-Pokémon lines show on screen for a non-Dragon type: one story-check scene read by an inspector.
- The dated play figures in DESIGN.md (won first tries, arrival levels, friendship shares) were not recomputed; all predate or describe older boss versions.

## Not reached (as handed in)

- docs/WORKFLOWS.md beyond its headings, Build, 'Dialogue and scenes' and 'The look'
- docs/ops, docs/learn, docs/HANDOFF.md, docs/NEXT_SESSION.md, and the content of docs/expansion
- DESIGN.md's Look section and most of Systems (start menu, Mart, TM pocket, DexNav, New Game+), and its 'Defaults' and 'Open' lists
- STORY.md's scene-by-scene facts for steps 9-12, 17-24, 27 and 36 (mentor gift order, type quests, ruin doors)
- tests/README.md, agents/README.md, agents/sim/README.md (searched only), and the bugs, tools, release and known_not_faults briefs
- Music and sound: whether any page says how they are changed
