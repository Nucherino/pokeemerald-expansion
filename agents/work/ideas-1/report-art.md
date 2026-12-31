# The art lead's report (round ideas-1, step proposals, Dec 31, 2026)

The agent's own words, as it handed them in with its proposals file ([`proposals-art.md`](proposals-art.md)).

## Report

ART LEAD, round ideas-1 (teams sprites, animation, ui). I wrote no file and started nothing; the only commands were reads and searches of the tickets. Eight proposals, strongest first, in the proposals file. Each holds under campaign directions A, B and C and says why.

SPRITES
1. Read: both audits (1,390 picture cells; the cast, backgrounds, items), the research paper, their parts of checks.md and open.md; SPR-001 to SPR-013 searched. Nobody in this round saw a sprite in the running game, and I opened no picture.
2. Strongest finding: the mentor, the one companion of every run, has no face. All 18 wear a stock sprite that 9 to 53 other map people wear; Fire's mentor is the exchange aide's twin in the same room. Read in files and seen in picture files only.
3. Proposal 2: one person you can pick out for each type, and the three admins. Three whole options; my pick is the one made by script from art the repository holds, the same rule for all 18.
4. Proposal 7: a battle ground in the type's colour for the type's legendary, the guardians and the Totem. Read in code only; no background was looked at.
5. Corrections of checks.md taken: six mentor Centers, not five; the land swimmer is not built into this game; "bosses have two-frame fronts" covers trainers.party only.
6. Not proposed: backs that do not read (Rookidee, Garganacl, Rotom Wash, Mega Manectric; 1 report in 126 games) and one-frame fronts (185 of 1,044 reachable). Both need drawing; the researcher found no replacement and no set. A wish for the owner or an artist.
7. No outside art is proposed for use. Every set found is a reference only: no row of rights.csv allows passing on.
8. For an inspector, after an emulator run by the orchestrator: one screenshot each of a mentor's Center scene for Water, Fire, Ground and Fairy (is the mentor told from the others in the room?), and the party screen with Togekiss, Tandemaus, Cursola and Silcoon (do pale icons vanish on the white cards?).
9. Needs the owner: known character or only a recognisable person; which way to the faces; the background. Next: a sheet of the 18 mentors beside their rooms' people, by script. Cost: one script, two inspector passes.

ANIMATION
1. Read: the three audits (661 moves; 180 in detail), the research paper, checks.md, open.md; ANI-001 to ANI-034 searched. All verdicts come from stills of one attacker, one target and one pale field, with no sound; partly taste.
2. Strongest finding: weight does not follow power. Of 16 moves with power 100 or more in nine types only two shake the ground; Iron Tail (100) shakes its target with Tackle's numbers; 46 more moves are classed "impact". One pattern, so proposal 3 is one rule by power band and not ten redraws.
3. Proposal 5: the critical hit has no sign but a late line of text, and at full friendship it comes every other attack (BUG-013 was rejected, so that stays).
4. Proposal 6: pace. BATTLE SPEED FAST exists and nobody ran it this round; another hack's same option needed guards for cries and the capture fanfare. Check it, tell the player of it, then cut the clips still longest.
5. Corrections taken: use counts exist (agents/results/moves_r4.md); Earthquake, Bulldoze and Iron Head are redrawn already. Not touched, as decided: ANI-012, ANI-019, ANI-027 (kept), ANI-022 (declined).
6. Not proposed: the pink dark field (its use is Emerald's own, its colours were not compared; 25 loads), type colour for Dragon and Fighting, boss entrances. Taste, with no outside evidence.
7. Outside evidence is thin everywhere: no hack with a weight rule or a critical sign was found; player voices are one or two a point.
8. For an inspector, once trial builds exist: `uv run tests/play/anim_sheet.py "Stone Edge" "Outrage" "High Jump Kick" "Hydro Pump" "Body Slam" "Tackle"`, again with `--side foe`, and `"Drill Peck" --step 1`. Look for: does the hit read, does the target react, how many frames.
9. Needs the owner: every change here is taste; one trial build (five moves) by the animation artist before the pick; the owner's own ear for the critical sound. No question for players: they see no motion.

UI
1. Read: the audit (96 pictures of one Water save past the League), both research papers, checks.md, open.md; UI-001 to UI-031 searched. The evening paper (ui-2-look-and-comfort.md) has no second check yet; I give its voice counts where I use it.
2. Strongest finding: the quest log breaks first under a longer game (flat list, 5 rows, header counts only Badges, Next Step chosen by Badge count). Proposal 1, three looks.
3. Proposal 4: a bench of 20 to 30 of one type. The TM screens count only the party, and a swap is about 15 presses after a walk to a Center. The base holds an unused Box Link. Where it opens is balance's answer.
4. Proposal 8: the screens still in Emerald's manner, the tag-battle party first (it is on the story path).
5. Not proposed again, as decided: UI-004, UI-012, UI-018, UI-020, UI-021, UI-024, UI-026. The research argues what a longer game changes for UI-021 and UI-004; I leave both.
6. Held back, a ninth: three screens count catches against three wholes (40/1025, 39/155, 21 of 42). A label fault near UI-014; see "seen again".
7. What this game already has ahead of the three hacks read: field moves by Badge alone, the party's Exp. Share, the mentor's advice in the game. Keep, and say where the switches are.
8. Not known: whether the look holds in any type colour but Water's; the start menu, dialogue box, PokéNav map and options were on no picture; Lv100 in the battle box.
9. For an inspector, after an emulator run: `uv run tests/play/screens.py OUT --run dark-average-0-r4s` and `--run electric-average-1-r4s`, the five sheets of hack-drawn screens each. Look for: parts that stay blue, chips or text that lose contrast, the tag-battle party, the box panel.
10. Needs the owner: the log's look (three pictures), the box away from a Center, how far the one look goes. Next: the three drawings of the log. Cost: one artist for the drawings, ten inspector passes for the sheets.

## What this owner team needs from another

- {"team": "ui", "from_team": "story", "what": "For the direction the owner picks: the list of chapters in order, the steps of each, which chapters can be open at the same time, and whether more fights beside a partner (tag battles) come. The quest log's grouping and the tag-battle screen rest on it."}
- {"team": "ui", "from_team": "text", "what": "A name for each chapter and two or three lines that retell it, each fitted to the quest page with the longest type and place names."}
- {"team": "ui", "from_team": "balance", "what": "Where a box opened away from a Center must stay shut (Gyms, the League, hideouts, trial sites), from which Badge it may be given, and whether a change of party between the fights of a row moves a win target."}
- {"team": "ui", "from_team": "tools", "what": "The screen sheets (tests/play/screens.py) extended to the start menu, a dialogue box, the PokéNav map, the Fly map and the options, with Lv100 in the battle box and a 7-digit experience value, and run on saves of other types than Water."}
- {"team": "sprites", "from_team": "story", "what": "Who recurs in each direction: the mentor's scenes, which admins get lines of their own, new named people; and whether the mentor or a new partner ever needs a battle picture or a back picture (the game holds ten back pictures of people)."}
- {"team": "sprites", "from_team": "bugs", "what": "Whether a palette of its own for each mentor (and, if wanted, the six FireRed map sprites) fits the palette slots for people on the busiest Hoenn maps, and what it costs in ROM space: a read and one trial build."}
- {"team": "sprites", "from_team": "maps", "what": "Where the fights with the type's legendary, the three guardians and the Totem stand in each direction (indoors or outdoors, which map), and which battle background each of those sites gives today."}
- {"team": "animation", "from_team": "bugs", "what": "The check of BATTLE SPEED FAST on the built game: are cries, the capture fanfare, the level-up fanfare and a Mega Evolution in step, at ten clips and one capture."}
- {"team": "animation", "from_team": "text", "what": "One sentence for the mentor's first meeting that names the options for text speed and battle speed, written once in the generator script for all 18 types."}
- {"team": "animation", "from_team": "tools", "what": "A way for tests/play/anim_sheet.py to film a critical hit, a miss and an immunity (a chosen seed), and sheets on a second, dark battlefield, so that a sign and the weight rule can be judged before and after."}
- {"team": "animation", "from_team": "balance", "what": "Whether a Pokémon at full friendship still lands a critical hit on about every other attack in the next version: the sign's strength depends on how often it shows."}

## Seen again (tickets that exist)

- {"ticket": "SPR-013", "evidence": "agents/work/ideas-1/checks.md, 'sprites-2-people-and-items.md': the land swimmer sits inside IS_FRLG and is not built into this game, so no change of one constant fixes it. The proposal on the mentors' faces would dress Water's mentor by the same rule as the other 17; decide the two together."}
- {"ticket": "ANI-034", "evidence": "agents/work/ideas-1/audit/animation-3-every-other-move.md, 'Met most among the weak ones': Hammer Arm, class redesign, 81 uses in 14 of 126 round-4 games, learned by 39 species."}
- {"ticket": "UI-014", "evidence": "Near it, not the same fault: agents/work/ideas-1/audit/ui-every-screen.md, finding 4. Three screens count catches against three wholes (Trainer Card 40/1025, Pokédex header 39/155 Water, quest log 21 of 42 kinds Hoenn has for you); only the 42 says what can be reached. Not proposed, because of the limit of eight; the orchestrator may file it as a label fault."}
- {"ticket": "ANI-012", "evidence": "agents/work/ideas-1/audit/animation-1-bug-to-ghost.md, 'What is there': Aerial Ace still judged weak by the auditor, 350 uses in round 4. Decided by the owner on Dec 26; not proposed, and left out of the weight rule."}
- {"ticket": "ANI-019", "evidence": "The same paper: Brick Break still judged weak, 328 uses in round 4. Decided on Dec 26; not proposed, and left out of the weight rule."}
- {"ticket": "ANI-027", "evidence": "The same paper: Knock Off still judged weak, 141 uses in round 4. Decided on Dec 26; not proposed, and left out of the weight rule."}
- {"ticket": "UI-021", "evidence": "agents/work/ideas-1/research/ui-quests-map-roster.md, part 2, and round 4: 13 entries in 13 of 126 games on a goal mark (keyword floor, AI players). The paper says nothing found shows that words alone fail. Decided; not proposed."}
- {"ticket": "UI-020", "evidence": "agents/work/ideas-1/audit/ui-every-screen.md, finding 3: 36 entries in 31 of 126 round-4 games wrote of effectiveness or type on the move menu (keyword floor). The research found no new reason to reopen it. Decided; not proposed."}

## For the owner

- Quest log: which of the three looks do you want drawn out and built: A chapters as rows that open, B today's page grouped by chapter with the story so far (my pick), or C only a new header?
- The mentor: should a mentor look like the known character, or is it enough that they are one person you can pick out in any room?
- The mentor's and the admins' faces: A ask the artists of an existing set (two types would still need a drawing), B make all 18 by script from art the game already holds, each with a mark in the type's colour (my pick), or C keep the sprites and show the speaker's name in a name box?
- Strong moves: A rework the ten most-met ones by hand, B one rule by power for every move (my pick), or C both? And may the animation artist make one trial build of six moves so that you can compare before and after (it costs tokens)?
- The box away from a Center: A open from the party screen anywhere, B a key item given at a Badge and shut in Gyms, the League, hideouts and trial sites (my pick), or C not at all, with only the TM screens counting the box?
- The critical hit: A a sharper sound and a three-frame hold, B the sound and a burst on the target, for your hits and the foe's (my pick), or C only the line of text moved earlier? Only you can judge the sound: will you listen to the clip?
- Battle speed: should the game A leave the FAST setting where it is, B have the mentor name it in the first meeting (my pick), or C start a new game on FAST? And do you yourself play with BATTLE SCENE on, and at which text speed?
- The type's legendary, the guardians and the Totem: A Emerald's own legendary backgrounds by place, B one background recoloured into each type's colour for all three kinds of fight (my pick), or C that only for the legendary?
- The screens still in Emerald's manner: A the tag-battle party screen only, after a look at the screens in two other type colours (my pick), B also the box's side panel, or C all four with the PokéNav sub-screens and the credits?
- May the orchestrator make the picture sheets these proposals need once the coders' emulator is free (screens in Dark and Electric, four mentor scenes, the check of FAST), with an inspector for about fourteen sheets? No player and no simulation is asked for.

## Not reached

- The maps team: it belongs to the owner's team art, but this task gave me sprites, animation and ui only; nothing here speaks for maps.
- No picture, sheet or GIF was opened and nothing was seen in the running game, by me or by any paper I read; every 'seen' is the auditors'.
- The seven tables under agents/work/ideas-1/audit/animation-3/: I read the summary page only.
- The owner's research paper beyond its summary, parts 1 (overall reading, 1.4 to 1.8 and the findings table), 2.3, 3.8 and 6; part 7 (what to measure beside the win rate) was not read.
- campaign-facts.md, the five papers under answers/, next-steps.md and ledger.md: not read; I worked from campaign-brief.md, checks.md and open.md.
- sources.csv and rights.csv: I checked only that each link my proposals cite has a row, not what the rows say.
- No code was read by me, so every cost and every path in the proposals rests on the audits and on checks.md.
- The log of older tickets beyond UI-014, ANI-030 and BUG-013; I searched titles and keywords of open and archived tickets and found no proposal of mine there, apart from what stands under 'seen again'.
- ui-2-look-and-comfort.md has no part in checks.md: what I took from it is marked as not yet checked by a second agent, with its voice counts.
- Whether any proposal's guess holds with people: round 4's players were AI agents; the three questions for players cover the log, the mentors and the bench only, and nothing can be asked about motion.

## Questions for the next play round

- {"proposal": "The quest log shows the campaign in chapters", "team": "ui", "topic": "looks", "question": "When you last wanted to know what to do next, where did you look first, and what did it tell you?"}
- {"proposal": "Each type's mentor is one person you can pick out, and so are the three admins", "team": "sprites", "topic": "looks", "question": "Think of the people you have met more than once. Which of them could you pick out by how they look, and which not?"}
- {"proposal": "The TM screens count the box, and the box can be opened away from a Center", "team": "ui", "topic": "looks", "question": "When you last decided which Pokémon should learn a move or join your party, which screens did you open, and what did each one tell you?"}
