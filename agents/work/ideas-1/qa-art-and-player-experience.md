# QA of the art lead's and the player-experience lead's corrected proposals

*Round `ideas-1`, seat qa-release, Dec 31, 2026, about 20:25 to 20:40 UTC, one agent in the script's step `qa`. It read the files corrected once after their review. Its word says a proposal is fit to be decided on; it is not the owner's yes. A proposal it found not ready gets no second try and no ticket: the owner sees it in the short list with the reason and may ask for it.*

## Summary

Of 15 proposals, 12 are ready and 3 are not: A2 (mentors and admins), A4 (TM box) and P2 (levels). As far as I checked, every review must-fix is put right in the corrected files. The three faults below are others.

A2: the list of affected mentor types leaves out at least Flying and Dragon, because the mentor also stands in Gym-town Centers. Map files that options B and C need are missing from the paths. The LT. SURGE count says one game; three reported it.

A4: the trial sites are not three. They differ by type (about 25 maps, already named in trials.c). The map-type rule also shuts sea routes without saying so. One players' count has no source that I could find.

P2: option 2 edits a generated dialogue file. Its generator, app/dev_scripts/monotype_boss_text.py, is not in the paths.

Ready, with corrections when filing: A3 (a false power-1 count), A6 (missing tool path), A8 (also changes link and Tower multi battles), P1 (rewording promised outside its paths) and P5 (set needs_owner: yes, since it adds a check).

I found no pair that excludes each other. Several share files and need an order.

research_check.py passes: 660 source rows, 62 rights rows, nothing missing. My own research for the seven major proposals is partly search only (several sites refused), and weakest for A2.

I changed nothing in the repository and started no build, emulator, player or simulation.

A = art file, P = player-experience file, in file order.

## Each proposal

| Proposal | QA's word | Why |
|---|---|---|
| The quest log names the chapter of the campaign | ready | Review must-fixes are put right. The 23 entries, 5 rows, 4 panel lines, Badges n/8 header, seen marks and the owner's U7 B pick match the code and UI-023. Tests are named. Note: P3 would add a 24th entry that neither layout places, so decide the order. The Unbound 'thoughtful touch' quote is on the page (I fetched it), but its sources row describes other content. Own research: FireRed/LeafGreen's recap on continue is another answer to 'where was I'. It does not speak against naming the chapter. |
| Each type's mentor is one person you can pick out, and so are the three admins | not-ready | Must fix. (1) 'It fails today for Fire, Ground, Fairy, Electric and Steel' is incomplete: the mentor object also stands in Gym-town Centers. Look-alikes share its room for Flying (MAN_3, Dewford and Fortree Centers) and Dragon (WOMAN_2, Mossdeep Center), so the test as worded fails for more types; check Fighting and Poison on the Sootopolis map too. The mentor is also spawned at run time, which a test reading map.json would miss. (2) paths lack the Center and city map files that option B's fallback and option C need. (3) 'One of this game's 126 round-4 games took the name LT. SURGE' is false: three did (electric-average-0-r4f, -1-r4e, -2-r4f). Sprite counts (9 to 53) and the admins' grunt graphics are right. Own research is weak: nothing found speaks for or against it. |
| A strong move looks stronger than a weak one, by one rule | ready | Review must-fixes are put right (rule changes named, one order of precedence, 24 redrawn moves, the power rule). Move use counts, shake scripts and code references hold. Correct before filing: 'Six moves stand in the table with power 1' is false (moves_info.h has many more, Counter, Night Shade, Flail, Reversal and Return among them), though the stated rule still covers them. Crabhammer also tints the screen briefly. Partly against: my search shows screen shake is a motion-sickness concern outside Pokemon, and some games offer a setting; here only BATTLE SCENE off removes it. Option C and DESIGN's 'nothing waits for it' must change together. |
| The TM screens count the box, and the box can be opened away from a Center | not-ready | Must fix. (1) The shut list speaks of 'the three trial sites, whose names the maps team gives'. Trial sites differ by type (sTrials in app/src/monotype/trials.c, 18 by 3, about 25 distinct maps), and the names are already there. (2) Deciding by map type also shuts sea routes (MAP_TYPE_OCEAN_ROUTE), which the owner is not told. (3) '24 entries in 23 of 126 games wrote of the box or the aide' has no source I found; it equals the quest-list figure and my recounts gave other numbers. The Super Emerald box claim is not carried by its sources rows. Also against: in my research, players in a 2019 Serebii thread said a box anywhere breaks strategy, one of them suggesting it only after the Elite Four. |
| A critical hit can be seen and heard when it lands | ready | Review must-fixes are put right. The friendship 'about every other attack' line, BUG-013's figures and the lack of a common hit mark hold. Changes DESIGN's 'nothing waits for it' if option A is chosen. |
| Battles keep their pace in a longer game: the fast setting is checked and shown early, and five long clips are cut | ready | Review must-fixes are put right. Clip times, delays, the shared Shock Wave strike and the Icy Wind TM count match. Add on filing: tests/play/anim_sheet.py films normal speed only and step 1 needs a FAST switch there, but it is not in paths. A new mentor sentence must respect ShortenMentorScene, which drops a fourth box in Oldale. |
| The type's legendary and the guardians fight on a ground in the type's colour | ready | Review must-fixes are put right. The environment override, legendary table and trial spots match the code. 'Accepted when' is written for option B only; rewrite it if the owner picks another. |
| The tag-battle party screen gets the hack's cards | ready | The review must-fix is put right and party_grid.c does exclude multi battles. Tell the owner that changing the MULTI layout also changes link and Battle Tower multi battles, which DESIGN lists. |
| A check finds a wrong article or a line too wide in every text the game fills with a type, a species or a name | ready | Review must-fixes are put right. 45 a/an-before-slot lines in 18 files and the 208 px limit hold. Depends on TXT-035, still in testing. Should fix: 'Each is reworded, or listed' conflicts with 'Stays as it is: every word a player reads', and paths cover rewording only for the trade houses; narrow one. The trade ticket it mentions is not filed. Own research: Inform 7 has an author-settable article per noun, another way to do this. |
| Before the League and before each villain boss, the game tells the highest level the player will meet | not-ready | Must fix: option 2 changes EverGrandeCity_Text_OfficialGoAhead, which app/dev_scripts/monotype_boss_text.py generates into scripts.inc. The generator is not in paths, and a hand edit would break CLAUDE.md rule 3 and be overwritten on the next run. The other level and script claims hold; the Aqua hideout row leads to admin Matt, which the uncounted row list should settle. Research: one player in a 2026 forum treats a shown recommended level as a target to keep, one case only, a hint that a shown level may invite grinding. |
| The rules a player plans by are told inside the game, in one place that can be read again | ready | Review must-fixes are put right. Quest ids, the 32 seen bits and DESIGN's shiny and level-cap lines hold. If the pointing line shows only once, include/constants/flags.h must join paths. Order it with A1, which lays out 23 entries. Research: FireRed's L/R Help System is another approach, and some players called it an annoying screen; a quest-log entry avoids that. |
| QUESTS and its Next Step are named in the first hour | ready | The review accepted it. The three places that say QUESTS, the Birch lab line and the generator paths hold. The Unbound Mission Log claim is true on the page I fetched, though its sources row records something else. |
| Before a chapter is written: a writer's page of the voices as they are, and a script that lists Emerald's lines left around a rewritten scene | ready | Review must-fixes are put right and the voice figures hold. Condition: file it with needs_owner: yes, not no. It adds a step to tests/tools_check.py and a rule to the text brief, and CLAUDE.md makes rule and check changes wait for the owner. |
| The three trials' call says what they are for, and a later demand before a door is told when its first piece opens | ready | Review must-fixes are put right (League half dropped, paths). The calls in monotype_trials.inc and TXT-031's owner decision hold. It shares mentor.c with P2 and P3. This is the sixth proposal of the player-experience file. |
| Outside the written scenes each mentor opens in their own voice: one own first line for the Gym advice, the talk after a loss and the trial call | ready | Review must-fixes are put right. The quoted openings in mentor.c and '5 of 126' hold. Decide after or with A2, which may change who the mentors are. |

## What QA checked

- research_check.py agents/work/ideas-1 (read only): OK, exit 0: 660 source rows, 62 rights rows, 45 addresses cited, 0 pieces for use, nothing missing.
- Cited URLs and listed paths: Every cited URL has a sources row. All listed paths exist except the three files to be created (tests/text_check.py, agents/teams/base_lines.py, agents/teams/text-voices.md).
- Claims against code and stored files at fa6a4a14: Read in the main checkout, not a separate worktree. Faults are under A2, A3, A4 and P2; the rest checked as stated in each why. Not every sentence was checked.
- Weakly carried claims: Unbound Mission Log and 'thoughtful touch' are true on the pages but their sources rows describe other things. Super Emerald's box is in the research paper but not in its sources rows.
- Repository state: I changed nothing; three throwaway scripts went to my scratch folder. The main checkout shows uncommitted agents/tickets/BOARD.md and the BUG-021 ticket, not mine. No build, emulator, player, simulation or ticket.py.
- A1 quest log: other approach and other view: Other approach: FireRed/LeafGreen replay a recap of the last session on continue (RPGFan review, read direct). Other view: players quoted by GamingBible find it useful after a break. No complaint found. It complements a chapter name rather than arguing against it.
- A2 mentors and admins: other approach and other view: Other approach: Sword and Shield's League Cards give each character a collectable card (search only). Other view: a forum thread notes the remakes redrew the leaders and admins (search only). No player statement on telling mentors apart was found.
- A3 strong moves: other approach and other view: Other approach: a setting that lowers effect intensity or switches shake off (RPG Maker devlog, search only, motion sickness given as the reason). Other view: a Reborn forum thread asks to turn off flashing and names screen shake (search only). Both speak for keeping shake short or optional.
- A4 TM box: other approach and other view: Other approach: unlock the box anywhere only after the Elite Four, or make it optional. Other view (Serebii thread, 2019, read direct): some say it makes the game too easy and breaks strategy, others that nobody has to use it and it is convenient. Partly against the open box.
- P1 text check: other approach and other view: Other approach: an article stored per noun and overridable (Inform 7 manual, read direct). Other view: interactive-fiction authors pick a/an by first letter and warn that a first-character test misses cases (search only). For this game it favours a per-species or per-type table over a letter rule.
- P2 levels: other approach and other view: Other approach: fixed levels that the game does not show, left to guides, as in Scarlet and Violet (search only). Other view: a Nintendo Life poster treats the shown recommended level as the number to keep the team at (direct, one post).
- P3 rules in one place: other approach and other view: Other approach: a context help menu on a button, FireRed's Help System (search only). Other view: PokeCommunity posters call it an annoying screen and share how to remove it (search only). Speaks for a place the player opens on purpose, as proposed.

## Where proposals meet

- **Any two of the 15 proposals**: I found no pair that excludes each other, and none that brings back a dropped DESIGN idea or contradicts STORY.
- **A2 and P7 (and SPR-013)**: They give different LT. SURGE and mentor-name counts (A2 says one game, three reported it). P7's lines depend on who the mentors are after A2; SPR-013 (Water mentor) is decided with A2.
- **A1 and P3**: Both change the quest list, quest ids and the 32 seen bits. A1's layouts place 23 entries and P3 adds one. Decide the order; the second rebases its layout.
- **A1 and P2**: Both change the story-step table, the Next Step row and agents/mcp/play/story.py. Build one after the other.
- **A1 and P4**: P4 names QUESTS early; best built first or with A1.
- **P2, P3, P6, P7, A1**: All touch app/src/monotype/mentor.c or its data, so no two can be built side by side.
- **A3, A5 and A6**: A3 and A5 share one order of precedence in feel.c. A3 and A6 both edit battle_anim_scripts.s, as does ticket ANI-034.
- **A6 and P7**: Both add mentor text through the same generator.
- **P1 and TXT-035**: P1 depends on TXT-035 closing.
- **A3 option C, A5 option A and DESIGN**: DESIGN says nothing waits for the hit effect; it has to be reworded if either is chosen.

## QA's own research

Its rows are in `sources.csv`.

- Pokémon FireRed & LeafGreen review, <https://www.rpgfan.com/review/pokemon-firered-leafgreen/> (direct): A1, other approach: a recap on continue Players say: one reviewer counts the recap among the conveniences Limits: one review, vanilla game
- Pokémon FireRed and LeafGreen recap feature, <https://www.gamingbible.com/news/platform/nintendo/pokemon-firered-leafgreen-recap-feature-722307-20260302> (direct): A1, other view on a recap Players say: quoted players find it helps after a break Limits: a few quoted posts, no complaints sought by the article
- League Card, <https://bulbapedia.bulbagarden.net/wiki/League%20Card> (search): A2, other approach: a card per character Players say: nothing Limits: search summary only, no player view
- The Evolution of Pokémon Villains, <https://canalavelibrary.boards.net/thread/157/evolution-pok-mon-villains> (search): A2, other view on villain ranks Players say: the remakes redrew the leaders and admins; grunts and admins read as one kind Limits: search summary only; not about telling sprites apart
- Adding a Reduced Effect Intensity option to an existing RPG Maker MV game, <https://tanuki-sama-studios.itch.io/nale/devlog/205264/how-to-adding-a-reduced-effect-intensity-option-to-an-existing-rpg-maker-mv-game> (search): A3, other approach: a setting for shake Players say: nothing from players; the maker names motion sickness Limits: page refused a fetch; not a Pokemon game
- Mod request: turn off the flashing, <https://www.rebornevo.com/forums/topic/47156-mod-requestsearch-turn-off-the-flashing/> (search): A3, other view on effects Players say: a request to turn off flashing; screen shake mentioned Limits: page refused a fetch; one request, mostly field effects
- Features from Let's Go you'd like to see return in Gen 8, page 2, <https://forums.serebii.net/threads/features-from-lets-go-youd-like-to-see-return-in-gen-8.666565/page-2> (direct): A4, other approach and other view on a box anywhere Players say: split: too easy and breaks strategy, against convenient and optional Limits: a handful of posters, before Gen 8 shipped, official games
- Writing with Inform 3.18, Articles and proper names, <https://ganelson.github.io/inform-website/book/WI_3_18.html> (direct): P1, other approach: article kept per noun Players say: nothing Limits: another engine; does not describe spelling-based choice
- Adding an article to string?, <https://archive.textadventures.co.uk/forum/quest/topic/rl4iam-66e_s0pxpa9yhoa> (search): P1, other view from another game-writing community Players say: choose by first letter, mind odd first characters Limits: page refused a fetch; few posters
- Pokemon Scarlet and Violet gym order guide, <https://www.nme.com/guides/pokemon-scarlet-violet-gym-order-badges-3355268> (search): P2, other approach: levels left to guides Players say: nothing Limits: search summary only
- Pokemon Legends Z-A forum thread, <https://www.nintendolife.com/forums/nintendo-switch/pokemon_legends_z-a?start=380> (direct): P2, other view on a shown level Players say: one poster keeps the team at the recommended level Limits: one passing post
- Help System, <https://bulbapedia.bulbagarden.net/wiki/Help_System> (search): P3, other approach: context help on a button Players say: nothing Limits: page refused a fetch
- Removing the help system in Fire Red, <https://www.pokecommunity.com/threads/removing-the-help-system-in-fire-red.364909/> (search): P3, other view on built-in help Players say: annoying when opened by accident Limits: page refused a fetch; very small sample

## Not checked

Nothing was run in the game: no build, unit test, emulator, screen picture or simulation, so runtime claims (clip feel, layouts, text on screen, fast setting) are unverified. BUG-021 and its worktree were not part of this task. I did not check every sentence: line references, use counts and player counts were sampled, and the P5 and P7 writing claims only in part. Sources rows were matched to claims but most cited pages were not reopened. Option pictures and pieces in rights.csv were not looked at. The A2 sweep for look-alikes relied on map object data; the Fighting and Poison cases on the Sootopolis map need a look in the game. My research is search only where a site refused the fetch (PokeCommunity, Bulbapedia, Reborn Evolved, textadventures, itch.io), and found little on A2.
