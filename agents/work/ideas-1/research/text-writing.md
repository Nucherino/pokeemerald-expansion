# Research, text: how hacks write, teach and point the way

*Paper of the round `ideas-1`, research, seat `player-experience.research-analyst`. Handed in on Dec 31, 2026, 13:23 UTC. The papers hold the reader's findings, not decisions; what the round's checkers said of them stands in [`checks.md`](../checks.md).*

*Round ideas-1, the text team's researcher. Research only: no proposal. No game, ROM or patch was opened. Read on 2026-12-31.*

**How far to trust it.** Most points rest on one to six voices, many from fan-game forums that are not GBA hacks. PokeCommunity and its daily blog refused direct reads, so their content is search excerpts. Direct reads went through a summarising tool: check quotes before printing them.

## In short

1. Errors are the complaint that recurs most in what I read.
2. A darker tone is accepted when it comes from the world and the person speaking.
3. Rules should be said where needed, repeatable on request, never forced twice.
4. One current goal plus a short record helps; spelling out every step is disputed.
5. For 18 types, saying the type less often is cheaper than writing more variants.
6. The engine already has a speaker name box; the hack's scripts do not use it.

## 1. Writing people

**Length.** A line holds about 34 characters, which matches the audit's 208 pixels. Guide advice: a new box for a new thought, little line-by-line scrolling, cut rather than re-wrap. Gaia (FireRed, finished version; activity not checked) is praised for its dialogue by some posters; another reports iffy grammar. Its second half's NPC lines were found weaker, and the developer said they had tired of writing so many. That is a warning for any plan that multiplies lines by 18.

**Voice.** I found no hack evidence on keeping a rival or companion in voice over 40 hours, and no quoted-and-loved lines from Unbound, Odyssey, Gaia, Lazarus or Rogue. Rocket Edition's writing is praised in general (one site, one Backloggd review), with no detail.

**Presence.** The nearest case is official: Hop in Sword and Shield. Named critics say he shows up too often and grates, partly because he also carries tutorials; others praise his arc. The mentor here carries tips, loss talk, calls and scenes, so the same risk applies as chapters are added.

## 2. What players say against hack writing

One Eevee Expo thread (page 1, 2017): 6 posters name typos or grammar, 4 memes or stock exclamations, 2 swearing, 1 he/him dialogue in a game with a gender choice. Page 2 adds 2 on typos, 1 on bold and capital effects, 1 on memes. These are makers and players mixed, years ago.

- **Jokes that age:** Clover (one 2025 review, 2 of 5, for vulgar dialogue) and Snakewood (fourth-wall jokes make the plot hard to take seriously).
- **Fan-fiction tone:** some Unbound reviewers use exactly that word, or "edgy"; others praise its humour and say it does not read like a teenager texting. Version 2.0 is reported to have toned the writing down.
- **Darkness:** a 2025 makers' thread says it is the telling, not the theme; subtext is how Pokemon does it. I found no source on "few words" as such.

**Not shown:** how many players care, or whether written laughs bother anyone.

## 3. Teaching the rules

What is complained of: each instruction said once with no way to see it again (Pivot, 1 player); tutorials that cannot be skipped (Twisted Fate, 1); a forced Mega Evolution explanation (1, about an unnamed fan game).

What works: a Gym guide's hint added after release and hints on demand (Solar Eclipse); a puzzle skip after several tries, praised.

Changes that live only in outside documents cause trouble: type changes that surprised two reviewers, a wrong outside guide reported once. Emerald Seaglass puts level caps in an in-game notebook, mentioned as a plus by one blogger. I found no hack that is praised for teaching changed types inside the game.

**For this game.** The audit's untold rules (scaled experience, wild levels, the exchange, what the League asks) suit an existing person who is asked, with one pointing line at first need. "Asked, not forced" matters because a second run is normal here.

## 4. Quest log, next step, hints

- Syvin (small finished fan game, no quest system): 4 players asked where to go within about a week; one asked for a quest system.
- Solar Eclipse: phone the rival for the next step.
- Outside Pokemon: players miss a journal when returning; some dislike exact markers; one designer refuses quest logs because they turn a story into a checklist and make people click through dialogue.

**Where the voices agree:** a record of what happened helps. **Where they differ:** how much the next step should give away. A middle way: the place in one line, more only on asking.

**For this game.** Next Step exists and nothing introduces it. A new non-Badge chapter needs its own rows, and a mentor hint should read the same table so the two cannot disagree.

## 5. Text for many variants

- **Whole sentences.** Never build one from pieces. Where the article or gender depends on the word, write separate strings or recast (Microsoft). "A {T}-type" breaks this.
- **Two protagonists.** Avoid pronouns or write both. Insurgence has a bug report of a girl called "he"; Crystal's translators used neutral wording.
- **Repetition.** A craft guide (not player evidence): keep the distinctive line for first contact, then plainer ones; four or more variants for the most-heard; vary length.

**Applied here.** 58 of 60 pre-fight and 122 of 122 in-battle strings name the type. The cheapest answer is to name it once per boss, where it matters, and let other lines talk about the fight. That removes text. Per-type lines belong where the player returns.

**Test idea for whoever plans the work:** build every string for all 18 types and check articles, not only width.

## 6. The speaker name box

The engine has `setspeaker` and a name box sized to the name (`app/include/config/name_box.h`). My search of the hack's `data`, `src/monotype` and `dev_scripts` found no use. It would answer the audit's two games that took the mentor's loss talk for a wrong name, and free the "NAME:" prefix from the line. No player opinion on it was found. It changes how a screen looks, so a picture and the owner's choice come first. Behaviour in battle was not checked.

## The audit's questions

| Question | Answer |
|---|---|
| Bosses without one formula | Craft advice only (section 5) |
| Scene length, skip | See story-2; nothing new beyond box advice |
| Many voices at low cost | Not found |
| Admins in darker retellings | Story-2; not searched again |
| Leftover original lines | Not searched |
| Shorter dialogue on replays | One more remark that forced cutscenes hurt replays |
| Rules at the start, learned too late | Section 3; no monotype case new to story-3 |
| Target level after Badge 8 | Only Seaglass's notebook |
| Scaling explained | Not found |
| When a log is introduced | Not found |
| Changes disclosed | Mostly outside documents |
| Optional legendaries' places | Not found |
| Route NPC rewrites | Not searched |
| Who is speaking | Name box (section 6) |

## What the evidence does not show

How common any opinion is; how people read this game's lines; anything about monotype players and text; whether a GBA player uses a quest log.

## Pages worth opening yourself

1. The Gen 3 dialogue article on PokéCommunity Daily.
2. The Gaia thread, for what players liked about short writing.
3. The Radical Red thread, for how its rules are told in the game.

## The findings in one table

| # | feature | hack | how_it_works | problem_it_solves | praise | complaints | fit | sources |
|---|---|---|---|---|---|---|---|---|
| 1 | Short lines: one thought per two-line box, a new box per idea, little scrolling | Pokemon Gaia (FireRed hack by MrDollSteak/Spherical Ice; finished version listed; present activity not checked); general Gen 3 advice from PokeCommunity | A line holds about 34 characters. Guides advise measuring with the longest names, starting a new box for a new idea instead of scrolling line by line, and cutting text rather than only re-wrapping it. Gaia's developer said one NPC would be rewritten as too verbose for a minor character. | Long scrolling speeches that cost a button press per line and are skipped. | Gaia: one poster calls its dialogue better than any other hack's; another praises it as natural. An Eevee Expo post (2019): players pay better attention to fewer words. | Gaia: one player struggled with iffy grammar or pulpy writing; reviewers found the second half's NPC lines weaker and the developer said they had tired of writing so many NPCs. All seen through search only. | Fits fully: same Gen 3 box. The audit counts 266 of 486 mentor boxes over two lines and 18 over four. Better here: a budget per scene and per box, checked by a script, applied to 18 mentor texts at once. The second-half complaint warns against adding NPC variants nobody can keep good. | ['https://daily.pokecommunity.com/2016/09/27/rom-hacking-newbie-mistakes-dialogue/', 'https://www.pokecommunity.com/threads/pok%C3%A9mon-gaia-version.326118/page-168', 'https://pokecommunity.com/showthread.php?p=9580028'] |
| 2 | Clean spelling, grammar and consistent form | Pokemon Gaia, Pokemon Glazed, Flora Sky (GBA hacks; status not checked); fan games in general | Proofreading, one way of writing names and terms, few bold or all-capital effects. | Errors break the sense that the game is finished. | Glazed: one reviewer says it is polished enough that small typos do not matter. | Eevee Expo pet-peeve thread: 6 posters on page 1 (2017) name typos or bad grammar, 2 more on page 2; 1 dislikes bold, italic and capitals effects. Flora Sky: one user review calls dialogue errors a main reason the game is terrible. Glazed: missing apostrophes, random grammar errors. | Fits and is cheap. This game's own risk is grammar made by variables ('a ICE-type', audit text-1 finding 5), which a width test does not catch. Better here: a unit test or script that builds every text for all 18 types and fails on 'a' before a vowel sound. | ['https://eeveeexpo.com/threads/214/', 'https://eeveeexpo.com/threads/214/page-2', 'http://www.vizzed.com/play/pokemon-flora-sky-gba-online-game-boy-advance-36188-user-reviews', 'https://www.pokecommunity.com/threads/judging-round-2014.341617/'] |
| 3 | Restraint with memes, stock exclamations and swearing | Pokemon Clover (FireRed hack by the /vp/ board; status not checked), Pokemon Snakewood (Ruby hack; old); fan games in general | Humour comes from the character and the situation, not from internet references or repeated curses. | Jokes that date the game or pull the player out of the story. | Snakewood's villains are called somewhat iconic by people who played it then (TV Tropes, search). One Eevee Expo poster accepts references in small doses and an occasional mild curse. | Thread 214: 4 posters on memes or 'Oh my Arceus', 2 on swearing. Clover: one 2025 review rates it 2 of 5 for vulgar dialogue; a comment speaks of awfully aged lines. Snakewood: fourth-wall jokes make the plot hard to take seriously. Mature-thread (2025): 1 poster against cursing every other word. | This game already avoids swearing. The audit's concern is its 50 laughs in hack lines and all admin openers starting with one; no source speaks about written laughs as such, so that stays a judgement. Better here: keep comedy in the mentors it belongs to and drop the laugh from admins in the darker chapters. | ['https://eeveeexpo.com/threads/214/', 'https://eeveeexpo.com/threads/214/page-2', 'https://eeveeexpo.com/threads/8837/', 'https://tvtropes.org/pmwiki/pmwiki.php/YMMV/PokemonSnakewood', 'https://reddit.birdcat.cafe/r/PokemonROMhacks/comments/1ky8utd/pokemon_clover_review_too_edgy_for_its_own_good'] |
| 4 | A darker tone told inside the world, by subtext and in character | Pokemon Unbound (FireRed hack by Skeli; complete); advice thread of fan-game makers | Dark matters are framed in the world's own terms and shown through what people say in passing, not announced for their own sake. Unbound's 2.0 toned its writing down to be less edgy (TV Tropes, search). | Meaningful stakes without the game reading as fan fiction. | A maker (2025): quality depends on how the story is told, not on how dark it is. A TV Tropes commenter: Unbound's dialogue does not read like a teenager texting. One reviewer: its humour is refreshing. | Unbound: one Backloggd reviewer calls the dialogue needlessly edgy, another amateur fan fiction. Smogon posters (old) name edgy stories and over-complicated plots as hack problems. No source found that speaks about 'few words' carrying darkness in particular. | Fits the owner's 'slightly darker'. In one box of 34 characters a line, subtext is the only affordable form. Better here: rewrite the Emerald lines beside each new scene too (audit finding 7), so one register holds. Story-2 covers devices; this is only the wording. | ['https://eeveeexpo.com/threads/8837/', 'https://tvtropes.org/pmwiki/review_comments.php?id=20965', 'https://www.smogon.com/forums/threads/unpopular-opinions.3530232/page-389'] |
| 5 | A companion who is present, but not at every step | Pokemon Sword and Shield (official, not a hack), Hop | A cheerful friend appears in cutscenes, tutorials and many battles, and praises the player. | Gives a long game a steady voice; shows the risk when it also carries the tutorials. | His arc about insecurity is praised by several writers; one says he praises you even when losing. | Two named writers: he shows up too often, his guidance disrupts play, his cheer grates, more so because he also delivers tutorials. | Warning for the mentor, who already carries tips before Gyms 2 to 8, loss talk and six scenes, and would carry more in a longer campaign. Better here: the mentor offers, the player asks; loss talk short on a second loss. No GBA hack evidence on a companion's voice over 40 hours was found. | ['https://en.wikipedia.org/wiki/Hop_(Pok%C3%A9mon)'] |
| 6 | Many variants without one formula: a distinctive first line, then a plainer pool; the most specific line wins | No hack found that documents this; game-writing craft guide for reactive lines | Keep the special line for first contact and use plainer ones afterwards; give the most-heard lines at least four variants; vary their length; never repeat the last one. Priority goes to the more specific condition. | The audit's finding that 58 of 60 pre-fight and 122 of 122 in-battle strings say '{T} types'. | None from players: a craft guide, not reception. | None from players. One maker-forum poster (2023) complains about a phrase repeated over and over in one short game. | For one type a run, the cheap form is not 18 x variants but fewer mentions: name the type once per boss, in the line where it matters, and let the other lines speak of the fight. That removes text instead of adding it. Per-type special lines only where a player returns to them. | ['https://gamedesignerx.com/blog/barks-that-don-t-wear-out-budgets-cooldowns-and-priority-for-reactive-dialogue', 'https://eeveeexpo.com/threads/6181/'] |
| 7 | Whole sentences around variables; no article or pronoun that depends on the filled word | Pokemon Insurgence (fan game) for the failure; Microsoft's localisation guide for the rule; official Pokemon Crystal translation for neutral wording | Write each sentence complete; where a variable changes the article or gender, write separate strings or recast so no article is needed. Gendered words are avoided or written twice. | 'A ICE-type', wrong pronouns for one of two protagonists. | Crystal's translators used neutral phrasing to cover both players (former translator, via news). | Insurgence bug report: a female player character is called 'he' through a conversation. Eevee Expo: 1 poster against he/him dialogue in games with a gender choice. | Fits exactly: 18 type names and two protagonists. The hack's scripts say 'never write a {T}' already as a writer's rule; a test would enforce it. Emerald already stores separate May and Brendan strings. | ['https://learn.microsoft.com/en-us/globalization/internationalization/concatenation', 'https://bitbucket.org/PInsurgence/insurgence/issues/2021/wrong-gender-pronoun', 'https://eeveeexpo.com/threads/214/', 'https://gamesradar.com/games/pokemon/veteran-pokemon-developer-explains-how-a-single-question-in-pokemon-crystal-led-to-a-major-gen-2-challenge'] |
| 8 | Speaker name box above the message | pokeemerald-expansion (RHH), the engine this game is built on; maintained | `setspeaker` before a message, or a control code in the text, draws the speaker's name in its own small box, sized to the name. It disappears when the message closes. | Two of 126 games took the mentor's loss talk for a wrong name; five reported the prefix (audit). | No player opinion found about this box. | None found. The docs do not describe it in battle; a name longer than the width setting is limited. | Already in this tree (include/config/name_box.h); a search of the hack's data, src/monotype and dev_scripts found no `setspeaker`. It frees the 'NAME:' prefix from the line. It is a screen change: needs a picture looked at, and a decision whether all speakers or only the mentor and calls get it. | ['https://expansion-docsite-kildemal.pages.dev/tutorials/how_to_namebox'] |
| 9 | Teach a rule where it is needed, make it repeatable and skippable | Pivot (fan game jam title, released 1.0.2, full version in progress); Pokemon Twisted Fate (finished, 1 to 2 hours); Pokemon Solar Eclipse (fan game, listed Completed, patched April 2026); Radical Red (FireRed hack) | A guide character or Gym guide gives the rule at the spot; a reminder can be asked for again. Solar Eclipse's maker added one more Gym-guide hint and an FAQ after release. Radical Red's Gym guides state rules in the easier modes (search summary, unconfirmed). | Rules read once and forgotten, or a lecture at the start. | Solar Eclipse: one player praises the option to skip the worst Gym puzzles after some tries. | Pivot: 1 player, each instruction said once, no way to replay it. Twisted Fate: 1 player, tutorials cannot be skipped. Older thread: 1 complaint about a forced Mega Evolution explanation. | Fits. The audit's untold rules (scaled experience, wild levels, exchange, League gate) could sit with an existing person in each Pokemon Center, asked, not forced, with a one-line pointer at first need. 18 replays make 'asked, not forced' the key. No hack found that teaches changed types this way. | ['https://eeveeexpo.com/pivot/', 'https://eeveeexpo.com/threads/6181/', 'https://eeveeexpo.com/threads/9048/page-2', 'https://eeveeexpo.com/threads/194/', 'https://www.pokecommunity.com/showthread.php?t=437688'] |
| 10 | Next step on request from a person or a log | Pokemon Solar Eclipse (phone the rival for a hint); Pokemon Syvin (finished jam-born fan game without a quest system); Pokemon Hydro Bliss (quest log says where to go) | The game holds one current goal. The player asks: by calling a character, or opening a log. Nearby people also hint. | Being lost after a break or after a plot turn. | Hydro Bliss page: the log says where to go (search). Syvin: a player asked for a quest system because it is easy to get confused. | Syvin: 4 players over 8 days asked where to go or could not progress. A quest log that completes the wrong quest is reported as a bug in Solar Eclipse. | Fits: Next Step and the mentor exist; the audit says nothing introduces them. Better here: one early box naming QUESTS, and the mentor's phone entry answering 'what now' from the same table, so the two never disagree. New non-Badge chapters need their own rows. | ['https://eeveeexpo.com/threads/9048/page-2', 'https://eeveeexpo.com/syvin/', 'https://eeveeexpo.com/threads/9100/page-16'] |
| 11 | Quest log as a recap of what happened, separate from the next step | General game players and one designer; no Pokemon hack | A log records past events and the current goal. Some players want the next step spelled out, others only a clue; optional hints are a proposed middle way. | Returning after days; remembering what a person said 20 hours ago. | Posters on Elden Ring and Divinity: a journal is what they miss. One Divinity poster prefers hints that still ask the player to solve over markers. | Designer Greg Lobanov: a log turns a story into a checklist and players click through dialogue to reach the entry. Others: exact markers feel like hand-holding; a thin log does not help after two weeks away. | A longer campaign raises the need. For an 18-type game the recap is one text with few type slots. Better here: Next Step stays one short line naming the place; a second page holds 'what happened' in two boxes a chapter. | ['https://greglobanov.substack.com/p/game-musings-quest-logs', 'https://steamcommunity.com/app/1245620/discussions/0/3821910251191214151', 'https://forums.larian.com/ubbthreads.php?ubb=showflat&Number=585056', 'https://steamcommunity.com/app/435150/discussions/0/2248929785821491210'] |
| 12 | Rules, levels and changes readable inside the game | Pokemon Emerald Seaglass (Emerald hack by Nemo622, released 2024); Radical Red; Renegade Platinum (DS) and others for the failure | Seaglass's in-game notebook lists level caps for those who want the challenge. Many hacks instead ship changes as documents outside the game. | Players cannot plan what they cannot see. | One blogger mentions the notebook's level caps as a plus, and the hack's large documentation. | Changed types that do not match expectations disrupt play (one reviewer each of two hacks); a wrong outside guide is reported on a type-swap hack. Seen through search; 3 voices. | Fits well. This game has no level cap, so the word to use is the boss's highest level, shown for the next boss and for the League in one page of QUESTS or by the hall's attendant. One text for all 18 types, numbers read from the trainer data. A short list of changed species for the player's type could stand there too. | ['https://bioactivesolstice.blogspot.com/2024/11/a-look-back-at-pokemon-emerald-seaglass.html', 'https://projectpokemon.org/home/files/file/4623-pokemon-grand-colosseum/', 'https://www.pokecommunity.com/threads/weird-type-fun-v2-0-complete-type-swap-hack-2026-update.529212/page-8'] |

## Could not be read (as handed in)

- {"url": "https://daily.pokecommunity.com/2016/09/27/rom-hacking-newbie-mistakes-dialogue/", "why": "Refused (403). The one article found on writing dialogue for a Gen 3 hack's box."}
- {"url": "https://www.pokecommunity.com/threads/pok%C3%A9mon-gaia-version.326118/page-168", "why": "PokéCommunity refuses automated readers. Players of a hack praised for short writing, with their grammar reports and the developer's cuts."}
- {"url": "https://gardinerbryant.com/pokemon-lazarus-when-a-fan-game-becomes-a-conversation.md", "why": "Refused (403). The only long article found on Lazarus; its view of the writing is unknown."}
- {"url": "https://www.pokecommunity.com/showthread.php?t=437688", "why": "PokéCommunity refuses automated readers. It would show how Radical Red states its rules in the game."}
- {"url": "https://backloggd.com/u/L3stuardo/review/509797", "why": "Backloggd refused the earlier researcher's reads, so seen by search only. A player's word on Rocket Edition's writing."}

## Not reached (as handed in)

- Player evidence on the line writing of Emerald Rogue, Odyssey and Lazarus: searched, nothing usable found
- Short lines players quote from the named hacks: none found
- A rival's or companion's voice over 40 hours in a hack: nothing found; only the official-game case of Hop
- How Emerald Rogue teaches its rules in the first hour (quest book, hub people): searched once, nothing found
- How GBA hacks disclose changed types, stats and moves inside the game: only Seaglass's notebook (level caps) found
- How hacks tell the target level after the eighth Badge, and whether players call it a cap: not found beyond Seaglass and Radical Red
- Route and NPC text rewritten for a chosen identity (text-2 question 7): not searched
- A published checklist or tool for leftover original lines (text-1 question 5): not searched
- Darker Hoenn retellings' admin writing (text-1 question 4): left to story-2, not searched again
- Scene length and skip options beyond story-2: not searched again
