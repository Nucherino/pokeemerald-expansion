# Animation research, ideas-1: weight, pace, signals, staging, comfort

*Paper of the round `ideas-1`, research, seat `art.animation-artist`. Handed in on Dec 31, 2026, 13:25 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

*Researcher of the team "animation", seat `art.animation-artist`, 2026-12-31. Findings, no proposals. Outside evidence is thin in most places; each part says how thin.*

## Read this first: a fast setting already exists

The options menu has **BATTLE SPEED: NORMAL / FAST** (`app/src/option_menu.c`; `docs/DESIGN.md` says "Options: battle speed"; the showcase names it). FAST runs a battle's frame twice (`app/src/main.c`, `CallCallbacks`), with new presses cleared on the second run and link battles excluded. The default is NORMAL.

Neither audit part mentions it. Their clip lengths are NORMAL lengths. FAST should about halve them; I did not run it.

What this changes: "drag" is less a question of removing seconds from scripts and more of (a) whether FAST is sound, (b) whether players know of it, (c) which clips are still too long at FAST (Eruption 8.0 s would be about 4).

## Pace

| Project | What it offers | Terms |
|---|---|---|
| [Modern Emerald](https://github.com/resetes12/pokeemerald) (resetes12; option by aloven, merged 2026-07) | 2x "ANIM SPEED" in options, default 1x | none stated |
| [Emerald Rush](https://github.com/ScoopDunk/Emerald-Rush) (ScoopDunk) | 2x for everything in battle, move animations a further 2x; typical turn about 270 to 94 frames (maker's count) | none stated |
| [Unbound](https://unboundwiki.com/game-mechanics/game-settings/) (Skeli) | animations off, fast messages; shorter gimmick activations with animations off (search only) | not checked |
| [Emerald Legacy Enhanced](https://github.com/Exclsior/Pokemon_Emerald_Legacy_Enhanced) | reduce or drop item animation; bar speeds | asks credit |

[Modern Emerald's change](https://github.com/resetes12/pokeemerald/pull/142) had to guard three things: cries skipped because of mixer latency (and cry waits capped at 30 frames), capture fanfare going out of step (capture success runs at 1x), and doubled input in menus. This game's version guards input. In the lines I read it has no cry or capture guard. **That is a check for QA, not a known fault.**

A search of The Pit's thread shows a developer saying a few move animations glitch with speed-up at 4x.

What players say: little. A [2011 Serebii poll](https://forums.serebii.net/threads/do-you-disable-battle-animations.501742/) (58 voters, official games): 46 keep animations on, 9 switch them off only to train, 3 always. It does not speak for challenge players of today. I found no challenge-run thread on drag that I could open.

## Weight of a strong move

No hack with a published rule "stronger move, heavier effect" turned up.

- [Game*Spark on Champions](https://www.gamespark.jp/article/2026/04/09/164965.html) (2026-04): players praise Hyper Beam for its menace, the settling dust and the old sound. One move, posts picked by the article. Nothing on shake or length.
- A [2018 Serebii post](https://forums.serebii.net/threads/pokemon-battle-animations-thread.662862/): weight is the target's reaction (flinch, slide), which newer games make the same for all.
- A [developer note on hit-stop](https://note.com/itchie_tatsumi/n/ne288942a96bc?hl=en) (not Pokémon): example stops of 1, 2, 3 frames for weak, normal, strong; shake must start with the impact; strong shake can lose the target.

For this engine that points to one small rule by power band (a few frames of hold, a target reaction, shake only at the top), which the engine's own commands can do. That reading is mine, not a source's.

The base already took [new and polished animations from upstream](https://github.com/rh-hideout/pokeemerald-expansion/pull/7074) (LinathanZel). Dark Pulse was on that list and the audit still finds it weak.

## Critical, miss, immunity, foe's super effective

Nothing solid. No hack with a critical sound or flash turned up in two searches. By a search summary, [Legends: Arceus](https://daily.pokecommunity.com/2022/07/10/battle-visuals-analysis-in-pokemon-legends-arceus) adds a hop on a critical, which the author calls lazy. For misses, immunities and the foe's super effective hit I found nothing. Absence in a search is not absence in hacks.

## Boss staging

- **Last Pokémon:** Black and White's [music change](https://forums.serebii.net/threads/best-gym-leader-battle-theme.666362/) is praised as the climax; the complaint is that the low-HP theme cuts it off. This game already changes music and speaks a line.
- **Mega:** X and Y show the full sequence only sometimes (search only); players have wanted a setting. Here Mega is about 3.3 s plus cry.
- **Legendaries and guardians:** one [review of Unbound](https://retrododo.com/pokemon-unbound-review/) calls Mega a beautiful sequence and a Dynamaxed legendary terrifying. No staging detail.
- **The ace falling:** nothing.

## Type colour and the pink field

Nothing found for Dragon, Fighting, Steel or Ice.

Pink field: [pret's original script](https://raw.githubusercontent.com/pret/pokeemerald/master/data/battle_anim_scripts.s) loads `BG_DARK` for Crunch, Pursuit, Thief and Faint Attack. So using that field is original. Whether its colours are the original ones I did not compare. Recolouring it would reach every move that loads it.

## Comfort

- [PureRGB](https://github.com/Vortyne/pureRGB): an option for less flashing in battles.
- [Crystal Maeson](https://www.pokeporto.com/pokemon-crystal-maeson-readme-txt/): optional patches remove battle flashes and keep the animations, added after epilepsy concerns (2022).
- [Xbox guideline 118](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118): failing is about more than three flashes a second over about 20% of the screen; saturated red is worse. [117](https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117): avoid camera shake or let it be switched off.

Today the only switch here is BATTLE SCENE off, which also removes the hack's jolt, music change and thud. Any new flash or shake should be judged against the three-a-second line. No Gen 3 hack with a shake switch was found.

## Art from outside

No new source read allows both changing and passing on in words. Team Aqua's repository says assets are "free to use and edit by default" and says nothing clear on passing on; its Battle effects folder shows a duck and a small ember, neither of use for the weak moves. CFRU forbids earning money and says nothing on reuse. RHH asks for credit and states no licence. **All are references only.** The stronger path is the pieces the hack already has.

## Open for the lead

1. Is FAST sound (cries, capture, fanfares), and do players know of it?
2. Which clips are still long at FAST?
3. One weight rule by power, or move by move?
4. Does the owner want a switch for flash and shake, if more are added?
5. A look by the owner at the sources under "could not read", first the Modern Emerald thread and Bulbapedia's critical hit page.

## The findings in one table

| # | feature | hack | how_it_works | problem_it_solves | praise | complaints | fit | sources |
|---|---|---|---|---|---|---|---|---|
| 1 | Double battle speed that runs the battle's whole frame twice (animations kept on) | Modern Emerald by resetes12, option by aloven (still worked on; merged 2026-07-12). Emerald Rush by ScoopDunk (small project, 2 commits, date not shown). This game already has the same idea: BATTLE SPEED FAST. | Modern Emerald double-ticks sprites, tasks and battler controllers in BattleMainCB2, holds input during menu choices, caps cry waits at 30 frames, returns to 1x for a capture's fanfare and excludes link battles. Emerald Rush says a typical turn goes from about 270 to about 94 frames, with move animations a further 2x faster. Here app/src/main.c runs callback1 and callback2 a second time with new presses cleared; the option's default is NORMAL. | Long battles without switching animations off, which here also removes the hack's jolt, last-stand music and thud (audit). | No player praise read. A player's request for fewer delays in Modern Emerald (issue #57, 2025-09-13) was closed when the 2x option was merged. | Modern Emerald's author had to guard against cries being skipped, fanfare and picture going out of step at capture, and inputs doubling. A search of The Pit's thread shows a developer saying a few move animations glitch with 4x speed (search only). | Already in the game, for all 18 types. Better here than there would mean: check cries and the capture fanfare at FAST against the faults Modern Emerald names (not tested; this game's code has no cry or capture guard in the lines I read), and decide whether players find the row. The audit's clip lengths are at NORMAL; FAST should about halve them (by construction, not measured). | ['https://github.com/resetes12/pokeemerald/pull/142', 'https://github.com/resetes12/pokeemerald/releases', 'https://github.com/resetes12/pokeemerald/issues/57', 'https://github.com/ScoopDunk/Emerald-Rush', 'https://www.pokecommunity.com/threads/the-pit-v2-roguelite-style-hack.528423/post-10950893'] |
| 2 | Shorter versions of fixed moments for players who want pace (messages, bars, item use, gimmick transformations) | Pokémon Unbound by Skeli (released as completed, updated to 2.1.x). Emerald Legacy Enhanced by Exclsior (activity not checked). | Unbound: Battle Effects turns off most animations, Fast Messages removes the pause after a message; by a search summary of its wiki, 2.1.0 shortens Mega, Primal and Z-Move activations when animations are off. Legacy Enhanced: item-use animation can be reduced or turned off, HP and EXP bar speed can be set. | Repeated dead time, without one all-or-nothing switch. | None read for these settings. | None read. | The base already has fast HP and EXP bars, no intro slide, and a message pause multiplier (vanilla value). A short Mega on repeat use would be the nearest addition; type-independent. | ['https://unboundwiki.com/game-mechanics/game-settings/', 'https://pokemonunbound.miraheze.org/wiki/Version_2.1.0', 'https://github.com/Exclsior/Pokemon_Emerald_Legacy_Enhanced'] |
| 3 | A strong move feels strong through wind-up, sound and an after-effect | Official: Pokémon Champions (released April 2026), Hyper Beam | The article describes energy gathering in front of the user, a shot that swallows the target, a large explosion, camera work, the classic sound, and dust settling afterwards. It says nothing on shake, pause or length. | A top-power move that looks like any other. | Posts quoted by Game*Spark (Japanese): menacing when it comes, the best-looking Hyper Beam of the series, the dust at the end, keeping the old sound. | None in the article. | No camera on the GBA. Sound and a short settling effect carry over to any of the 18 types; a longer charge would add drag. One move, one article: weak evidence. | ['https://www.gamespark.jp/article/2026/04/09/164965.html'] |
| 4 | Weight comes from the target's reaction, and from shake and hit-stop scaled to strength, timed on the impact | Not a Pokémon hack: a general developer note on hit-stop, and a players' thread on official 3D games | The note gives example stops of 1, 2 and 3 frames at 60 fps for weak, normal and strong hits, says shake must start with the impact and must not be so strong that positions are lost. The thread's opening post (2018) wants targets that flinch and slide, as in Colosseum and Battle Revolution. | Weight does not follow power (audit: shake in 13 of 90 moves). | The thread's author praises the older 3D games' force and reactions. | The same post: Gen 6 and 7 targets all react alike. The note: too long stops on fast weak hits feel sluggish. | The engine has delay, shake and squash commands, and the hack's own redraws already squash the target. One rule by power band would serve all types and costs a few frames, not seconds. No Pokémon hack with a published rule of this kind was found. | ['https://note.com/itchie_tatsumi/n/ne288942a96bc?hl=en', 'https://forums.serebii.net/threads/pokemon-battle-animations-thread.662862/'] |
| 5 | Ready-made new and polished move animations in the public base | pokeemerald-expansion by RHH (actively developed); animations by LinathanZel (PRs 6886 and 7074, merged May and July 2025) | 6886 added 18 moves; 7074 added three and adjusted Close Combat, Dark Pulse, Dazzling Gleam, Earth Power, Hammer Arm, Power Whip and others. This repository already holds the added moves' scripts. | Missing or rough animations. | None from players read. | One reviewer said a volcano background spoils the Fire Tera Blast. In the first 100,000 characters of each PR I saw no review comment on length or shake. | Already in the base, so no gain to import. Of the audit's ten weakest, only Dark Pulse's neighbours (Close Combat, Dazzling Gleam) appear in these lists besides Dark Pulse itself: it was polished upstream and still judged weak here. | ['https://github.com/rh-hideout/pokeemerald-expansion/pull/6886', 'https://github.com/rh-hideout/pokeemerald-expansion/pull/7074', 'https://github.com/rh-hideout/pokeemerald-expansion/releases'] |
| 6 | The boss's last Pokémon changes the music | Official: Pokémon Black and White | A Gym Leader's last Pokémon switches the battle to a new track. | The end of a boss fight feels like any other turn. | Two players in a Serebii thread: it feels like the climax and a sign of victory near; one asks why later games dropped it. Other search results say the same. | The low-HP theme replaces it just when the player is scrambling. | This game already plays new music and a line for a boss's last Pokémon, for all types. What is left is the fall of the ace, for which nothing was found. | ['https://forums.serebii.net/threads/best-gym-leader-battle-theme.666362/'] |
| 7 | Full Mega animation only sometimes, a short one after | Official: Pokémon X and Y. CFRU-era simplification patch listed in PokeCommunity's Simple Modifications Directory (author not read). | By search summaries only: X and Y show the full Mega sequence only under some conditions (such as the first after loading); the patch shortens it when animations are off. | A long sequence seen in every boss fight. | One player calls the vanilla animation very pretty. | It takes long; in the other direction, players wanted a way to force the full one. | Mega is the only gimmick here and already takes about 3.3 s plus cry, so the gain is small. Both pages refused a direct read. | ['https://gamefaqs.gamespot.com/boards/696959-pokemon-x/67753782', 'https://pokecommunity.com/showpost.php?p=10266925'] |
| 8 | Entrance of a legendary or a gimmick as a remembered moment | Pokémon Unbound by Skeli (completed) | A review says Mega Evolution happens in a sequence with good sprite work and that legendaries are often Dynamaxed by opponents. | A guardian or legendary that arrives like a wild Pidgey. | The reviewer calls a Dynamaxed legendary terrifying. | None read on entrances. | One reviewer's words, no staging detail. It does not tell the team what to build. Trial guardians, totems and legendaries here have no VS screen (audit). | ['https://retrododo.com/pokemon-unbound-review/'] |
| 9 | Settings and patches for less flashing and shaking | PureRGB by Vortyne (Game Boy, activity not checked); Crystal Maeson by Maeson (flash patches dated 21/08/22) | PureRGB: an option for less flashing in battles. Maeson: optional patches that remove flashes from battles, shiny entry and the poison step, keeping the animations. Microsoft's guideline 118 counts as failing about three or more flashes a second over about 20 percent of the screen, strongest concern for saturated red; 117 asks to avoid camera shake or give a switch. | Discomfort, migraine and seizure risk without switching all animations off. | Maeson added them after people raised concerns. | Flashing: Maeson argues white and black alternation hurts on backlit screens; a 2011 Serebii poster tells of a friend reacting to Charge and Spark. A 2022 fan-game thread (Reborn) says its option kept the ball flash (search only). | If weight is added by flash or shake, keep flashes under three a second or small, and decide whether a switch is wanted; today the only one is BATTLE SCENE off. No Gen 3 hack with a shake switch was found. | ['https://github.com/Vortyne/pureRGB', 'https://www.pokeporto.com/pokemon-crystal-maeson-readme-txt/', 'https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/118', 'https://learn.microsoft.com/en-us/gaming/accessibility/xbox-accessibility-guidelines/117', 'https://forums.serebii.net/threads/do-you-disable-battle-animations.501742/', 'https://www.rebornevo.com/forums/topic/62885-what-files-are-responsible-for-flashing/'] |
| 10 | Marking a critical hit | Official: Pokémon Legends: Arceus. No hack found. | By a search summary of PokéCommunity Daily, Legends: Arceus adds a hopping animation on a critical; the main series otherwise prints the line. No hack with a critical sound or flash turned up. | A frequent event here (friendship) with no sign but text (audit). | None found. | The same article calls the hop lazy and the extra text boxes pointless. | Open field; any sign should come with the damage, add no text box and last a few frames. Nothing outside supports one form over another. | ['https://daily.pokecommunity.com/2022/07/10/battle-visuals-analysis-in-pokemon-legends-arceus'] |
| 11 | The dark field behind Dark moves | Original Emerald (pret/pokeemerald) | pret's script loads BG_DARK for Crunch, Pursuit, Thief and Faint Attack, the same command this game uses. | Whether the pink field is the hack's fault or inherited. | None found. | None found. | The use of the field is original. Its colours were not compared with pret's file (no art downloaded), so whether the pink itself is the original palette stays unverified. Changing it would change every move that loads BG_DARK (25 loads in this repository's script). | ['https://raw.githubusercontent.com/pret/pokeemerald/master/data/battle_anim_scripts.s'] |

## Could not be read (as handed in)

- {"url": "https://www.pokecommunity.com/threads/pok%C3%A9mon-modern-emerald-3-6-open-source-double-speed-battles-following-pok%C3%A9mon-better-battle-frontier-and-more.494005/page-54", "why": "403. Matters: what players of a 2x battle speed actually say, faults included."}
- {"url": "https://bulbapedia.bulbagarden.net/wiki/Critical_hit", "why": "403. Matters: how each official generation shows a critical hit."}
- {"url": "https://daily.pokecommunity.com/2020/01/17/battles-visually-left-behind-in-pokemon-switch-titles/", "why": "403. Matters: a players' account of weak hit reactions and faints."}
- {"url": "https://pokemonunbound.miraheze.org/wiki/Version_2.1.0", "why": "403. Matters: what a well-liked hack shortens when animations are off."}
- {"url": "https://www.tvtropes.org/pmwiki/pmwiki.php/YMMV/PokemonBlackAndWhite", "why": "403. Matters: remembered boss moments."}
- {"url": "https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/PokemonUnbound", "why": "403. Matters: what players remember of Unbound's staging."}
- {"url": "https://www.romhacking.net/hacks/4847/", "why": "403. Matters: a reduced-flashing hack, which flashes it removes."}
- {"url": "https://www.rebornevo.com/forums/topic/62885-what-files-are-responsible-for-flashing/", "why": "403. Matters: a sensitive player's own words on a flash setting."}
- {"url": "https://gamefaqs.gamespot.com/boards/696959-pokemon-x/67753782", "why": "403. Matters: players on a shortened Mega animation."}
- {"url": "https://pokecommunity.com/showpost.php?p=10266925", "why": "403. Matters: a Gen 3 engine's shorter Mega animation."}

## Not reached (as handed in)

- Animation lengths in seconds in hacks known for good battles: no page read gives any.
- Whether Radical Red, Run and Bun, Emerald Imperium, Elite Redux, Lazarus or Seaglass offer battle speed: searches gave nothing I could confirm. reddit.com is refused by the search tool.
- How hacks or newer official games mark a miss, an immunity or the foe's super effective hit, and where the text stands: nothing found.
- Colour and shape for Dragon, Fighting, Steel and Ice, and hack redraws of the audit's ten weakest moves: nothing found beyond the upstream polish list.
- Staging of a boss's ace falling, and of guardian or totem entrances: nothing found.
- Whether the pink of BG_DARK is the original palette: the GitHub API for pret was refused for this session and no art was downloaded.
- This game's FAST speed was not run: cries, capture fanfare and clip times at 2x are unverified.
