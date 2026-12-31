# Research, story: campaigns with more than eight Gyms

*Round `ideas-1`, research, seat `player-experience.research-analyst`, handed in on Dec 31, 2026; findings, not decisions.*

"Direct": page fetched. "Search": only what a search returned. Adds to `story-1-long-campaigns.md`, which had no source for Light Platinum, Prism or Reborn's end.

## In short

1. **Two shapes.** One long road climbs evenly to 100. A second set of Gyms after a League started below that League's Champion in all five cases I found.
2. **A Gym for every type: found in two games**, Reborn and Rejuvenation, both fan games, not GBA hacks.
3. **Villain fights can sit among the late Gyms** (Reborn, Light Platinum).
4. **Some games pay later Badges with field moves**, held back or newly made.
5. **Length is praised and blamed.** The complaints I found aim at a weak second half or long gaps.

## 1. How many, and the levels

Strongest Pokémon per Leader, in play order.

| Game | Gym aces | End |
|---|---|---|
| Reborn, 18 ([walkthrough](https://bigjra.github.io/reborn/), direct) | 15, 24, 35, 38, 45, 50, 55, 60, 65, 71, 72, 75, 78, 84, 90, 92, 97, 100 | League 100 |
| Rejuvenation, 18, unfinished ([walkthrough](https://bigjra.github.io/rejuvenation/), direct; one route) | 16, 25, 29, 35, 40, 45, 50, 55, 60, 68, 70, 77, 81, 83, 87, 92, 92, 100 | 100 so far |
| Light Platinum, 8+8 ([part 1](https://www.emulatorhacks.com/2021/04/pokemon-light-platinum-walkthrough.html), [part 2](https://www.emulatorhacks.com/2021/04/pokemon-light-platinum-walkthrough_16.html), direct) | 22, 27, 35, 40, 45, 48, 54, 64; League to 76; 64, 66, 68, 70, 72, 74, 76, 78 | 85 |
| Prism, 20 ([walkthrough](https://www.emulatorhacks.com/2026/02/pokemon-prism-detailed-walkthrough-by.html), direct) | 12, 21, 24, 30, 36, 41, 48, 55; League to 67; 63, 69, 68, 78, 83, 90, 84, 79, 82, 88, 76, 88 | 95 |
| Infinite Fusion, 8+8 ([fan page](https://pokemon-infinitefusions.com/pokemon-infinite-fusion-walkthrough-gyms-route/), direct, unofficial) | 12 to 54; League to 64; Johto 58 to 68 | not found |
| Gold/Silver yardstick ([Crystal table](https://pokemondb.net/crystal/gymleaders-elitefour), direct) | 9 to 40; League to 50; Kanto 39 to 58 | 58 (Blue) |
| Hyper Emerald ([Hoenn](https://nn-exe.github.io/Pokemon-Hyper-Emerald-5.7-QoL/guides/walkthrough-hoenn/), [after](https://nn-exe.github.io/Pokemon-Hyper-Emerald-5.7-QoL/guides/walkthrough-postgame/), direct) | Hoenn 18, 24, 28, 37, 45, 51, 57, 62; League 70; then eight Sinnoh Gyms, all at 50 | 100 (later bosses) |
| Crystal Clear, 16, any order ([guide](https://romhackguides.com/hacks/crystal-clear/), direct) | scale with Badges, about 7 to 75 | not found |

**Steps.** Reborn's run from 1 to 11 levels, about 5 on average. Light Platinum's second region opens 12 levels under its first Champion. Prism's open later order makes its levels jump about.

**Emerald hacks.** [Emerald EX](https://www.hackdex.app/hack/pokemon-emerld-ex) claims 16 Gyms; its changelog says Norman now asks for eight Badges instead of four (direct). I read no level table. Hyper Emerald, by [its Chinese authors](https://nn-exe.github.io/Pokemon-Hyper-Emerald-5.7-QoL/about/) (Destvol, Satochu, Popy, Potato, Hurricane, Feiyixiang and team), adds Sinnoh after the credits.

## 2. How the story explains them

- **Reborn:** eighteen comes from its maker's online league. Amethyst: the game "was based off of the league I was running" ([interview](https://novastreamnetwork.com/games/dev-interview-pokemon-reborn/), direct). The story frames it as restoring a ruined region. No in-story reason for the number found.
- **Rejuvenation:** a League founded to train people strong enough to stop Team Xen. Reserve Leaders step in when a Leader is missing or arrested ([wiki](https://rejuvenation.wiki.gg/wiki/Aevium_League), direct).
- **Light Platinum:** a boat to a second region after the first League. No reason is stated.
- **Hyper Emerald:** sail to Sinnoh as Hoenn Champion. Its Gyms are a new format: level 50, bring six, pick three.

**One type.** A Rejuvenation player calls Grass the hardest mono run because of the Ice and Flying Gyms ([forum](https://www.rebornevo.com/forums/topic/49495-gym-leader-list-and-mono-run/), search, one voice, old). The same search: Ice is poor in Reborn, partly as its first member comes after Gym 1 (one voice).

## 3. Badges on screen, and what the later ones give

Unnamed source: the table's walkthrough (direct).

- **Screen.** Reborn's final release reworked the Trainer Card for 18 ([release thread](https://www.pokecommunity.com/threads/pokemon-reborn-episode-19-final-release.289351/page-25), search, one extract). HeartGold/SoulSilver show 16 together ([Serebii](https://www.serebii.net/heartgoldsoulsilver/trainercard.shtml), direct). Hyper Emerald shows Sinnoh's on a "Badges card" in its quest log (direct).
- **Our code:** `NUM_BADGES` spans eight flags (`app/include/constants/flags.h`, line 1367); both card files loop over it.
- **Reborn:** most Badges lift the level cap, which governs obedience. Dive, Waterfall and Fly open only around Badges 11 to 13. The shop's stock grows in steps, up to Badge 18.
- **Light Platinum:** each Badge from 9 to 16 comes with a new obstacle move (Rock Climb, Glide, Ice Smash, Fire Blow, and so on).
- **Gold/Silver:** Kanto Badges add no obedience ([Bulbapedia](https://bulbapedia.bulbagarden.net/wiki/Badge), search).

## 4. Where the villains and the legendary fall

All from the walkthroughs above (direct).

- **Reborn:** Meteor's leader Solaris is beaten between Gyms 16 and 17. Meteor's Lin then waits as Champion, after all 18.
- **Light Platinum:** the first villain thread ends between Gyms 7 and 8, with Giratina catchable just before Gym 8. In the second region, villain leaders appear between Gyms 10 and 11, between 14 and 15, and after 16, before the League.
- **Prism:** the first League comes after Gym 8; twelve Gyms follow. Villain placement: not checked.
- **Rejuvenation:** unfinished, so no last battle yet.

## 5. What keeps Gym 9 and later fresh

- **A rule per arena.** Every Reborn Gym has a field that changes moves.
- **A twist.** Prism's eighth Gym takes your team. You win it back past four earlier Leaders, then face the Gym's own (direct).
- **New movement** per Badge (Light Platinum).
- **Another format** (Hyper Emerald's pick three; doubles in Rejuvenation).
- **Free order** (Crystal Clear; Prism's later Gyms; Hyper Emerald's Sinnoh).

## What players say

**Praise**

- Light Platinum: more than ten reviewers name the two regions or the length as a plus ([Vizzed](https://www.vizzed.com/play/pokemon-light-platinum-gba-game-boy-advance-37346-user-reviews), direct, old, counted through a reading tool).
- Prism: "a crazy long adventure", as praise ([Marooners' Rock](https://maroonersrock.com/pokemon-prism-rom-hack-review/), direct, one).
- Rejuvenation: 150 to 200 hours, but no filler ([Backloggd](https://backloggd.com/u/planetarial/review/5156273), search, one).

**Complaint**

- Reborn: far too long, could be half ([TV Tropes](https://tvtropes.org/pmwiki/reviews.php?target_group=VideoGame&target_title=PokemonReborn), search, one). Two posters fault 18 Gyms ([Something Awful](https://forums.somethingawful.com/showthread.php?threadid=3856521&userid=0&perpage=40&pagenumber=15), direct). Stretches between Gyms 2 to 4 feel "arduously long" ([Tumblr](https://derxwnakapsyla.tumblr.com/post/130276612590/so-how-reborn-ive-heard-mixed-feeling-about-it/amp), direct, one).
- Light Platinum: second region rushed, eight Gyms in about two hours ([Pojo](https://www.pojo.biz/board/showthread.php?t=1092604), search, one). Boring, much walking, or too many battles (Vizzed, three voices).
- Prism: quit at Badge 10 or 11 because the second region drops off ([thread](https://www.pokecommunity.com/threads/pok%C3%A9mon-prism.503778/), search, one). A spike after the champion with weak wild Pokémon to train on ([GBAtemp](https://gbatemp.net/review/pokemon-prism.547/), search, one).
- Infinite Fusion: Johto is repetitive and less inspired ([Retro Dodo](https://retrododo.com/pokemon-infinite-fusion-review), [Bound by Flame](https://boundbyflame.com/pokemon-infinite-fusion-review/), direct, two).
- Gold/Silver: Kanto's levels are too low ([TV Tropes](https://tvtropes.org/pmwiki/pmwiki.php/YMMV/PokemonGoldAndSilver) and others, search, about three).

Few voices, mostly old: they do not show how common a view is.

## What this could mean for a longer Hoenn with 18 playable types

1. My reading: Hoenn's Gyms use eight types. Ten more would give one of each.
2. My reading: by the type chart alone, each player type would then meet one to five Gyms that hit it super effectively (five for Grass and Rock). Coverage moves aside.
3. My reading: a second set that dips or goes flat makes a strong team coast. One rising road avoids that but needs every later Leader rebuilt per type.
4. My reading: Gyms before the villains' end have models (Reborn, Light Platinum). The count need not be all ten.
5. My reading: Badge 9 needs both a place on screen and something to give. Here that is code work, not only maps.
6. My reading: the complaints suggest each added Gym needs its own rule, place or story step.

## Not found, not checked

- Liquid Crystal: no levels, and its Badge count not confirmed. Shiny Gold Sigma and Ultra: guide pages refused, no levels.
- A finished GBA hack with one Gym per type: none found.
- Badge screens of Rejuvenation, Light Platinum, Prism, Infinite Fusion: not found. Emerald EX's new Leaders and story: not found.
- One-type play in 16-Badge games: not found. Prism asks for a Fire and an Electric type or move at one gate (direct).
- Fan wikis on Fandom answered 402; Backloggd, Pojo, GBAtemp, PokeCommunity and PDFCoffee 403. Nobody got round them. Reddit and TV Tropes were read by search only.
- Makers not confirmed for Light Platinum, Prism, Rejuvenation or Crystal Clear. Emerald EX is listed under @pokemonamethystteam; Infinite Fusion is credited to [Schrroms](https://bulbapedia.bulbagarden.net/wiki/Pokemon_Infinite_Fusion) (search).
