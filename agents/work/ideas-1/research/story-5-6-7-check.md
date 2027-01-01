# Second reading: story-5, story-6 and story-7

*Round ideas-1, seat player-experience.research-analyst as second reader, Jan 1, 2027. A check of findings, not a decision.*

"Page": the page was fetched and its text searched or read. "Search": only what a web search returned. A refused page was read by search or not at all. No game file was downloaded or opened. I did not add rows to `agents/work/ideas-1/sources.csv`; the links are here.

## In short

| Paper | Verdict | Wrong claims |
|---|---|---|
| [story-5](story-5-more-than-eight-gyms.md), more than eight Gyms | holds with corrections | 3 |
| [story-6](story-6-villains-and-legendaries-through-the-game.md), villains and legendaries | holds with corrections | 2 |
| [story-7](story-7-an-old-region-with-new-places.md), an old region with new places | holds with corrections | 0, but one conclusion is weakly carried |

No correction changes a line of [the campaign plan](../story-1-campaign-v3.md).

## story-5, more than eight Gyms

### Wrong

1. **Rejuvenation's levels.** The 7th ace is 52, not 50. The 13th to 15th read 83, 87, 87, not 81, 83, 87. Source: the paper's own [walkthrough](https://bigjra.github.io/rejuvenation/) (page). The 14th Badge follows a chain of fights; its highest is 87. The climb still holds.
2. **Gold/Silver "End: 58 (Blue)".** 58 is the last Kanto Gym. The game's last fight is Red, whose Pikachu is level 81 ([Bulbapedia's walkthrough](https://bulbapedia.bulbagarden.net/wiki/Appendix:Crystal_walkthrough/Section_28), search).
3. **"The complaints I found aim at a weak second half or long gaps."** The paper's own list also holds complaints about the whole length and the count: Reborn "far too long", and two posters against 18 Gyms. I found both posters on the [page](https://forums.somethingawful.com/showthread.php?threadid=3856521&userid=0&perpage=40&pagenumber=15). The summary should say that total length is faulted too.

### Add or soften

- **Light Platinum is close to one Gym per type.** Its 16 Gyms use 16 different types, by the teams and town notes in the two walkthroughs ([part 1](https://www.emulatorhacks.com/2021/04/pokemon-light-platinum-walkthrough.html), [part 2](https://www.emulatorhacks.com/2021/04/pokemon-light-platinum-walkthrough_16.html), page). Only Dark is missing, and it sits in the second League. The paper's "none found" for a GBA hack stays true, narrowly.
- "Eighteen comes from its maker's online league" is the paper's reading. The [interview](https://novastreamnetwork.com/games/dev-interview-pokemon-reborn/) says the game grew from that league. It does not say why there are 18.

### Confirmed

| Claim | How |
|---|---|
| Reborn's 18 aces, League at 100, steps of 1 to 11 | page |
| Rejuvenation's other aces; unfinished | page |
| Light Platinum's 16 aces, League to 76, Champion 85; second region opens 12 under | page |
| Light Platinum gives a field move with each of Badges 9 to 16; where its villain fights fall | page |
| Prism's 20 aces, League to 67, end 95; Gym 8 takes the team | page |
| Infinite Fusion 12 to 54, League to 64, Johto 58 to 68 | page |
| Gold/Silver Johto, League and Kanto levels (Crystal) | page |
| Hyper Emerald's levels, the Sinnoh format, the Badges card, the authors | page |
| Crystal Clear: 16, any order, about 7 to 75 | page |
| Emerald EX: 16 Gyms, Norman asks for eight | page |
| Reborn: Solaris between Gyms 16 and 17, Lin as Champion; Dive, Waterfall, Fly at 11 to 13; shop to Badge 18 | page |
| Rejuvenation's League reason and reserve Leaders | page |
| HeartGold/SoulSilver show 16 Badges together | page |
| Type chart: one to five Gyms against a type, five for Grass and Rock | my count |
| `app/include/constants/flags.h` line 1367; both card files loop over it | repository |
| Praise: Light Platinum's length, Prism "a crazy long adventure"; the Tumblr line on Reborn's gaps | page |
| Infinite Fusion's Johto is tedious (Retro Dodo); Grass is hard in a Rejuvenation mono run (one 2019 post) | page, search |

### Could not check

Reborn's redrawn card; Kanto Badges and obedience; "could be half" (a search shows "far too bloated"); the Pojo, PokéCommunity (Prism), GBAtemp and Backloggd lines; "Ice is poor in Reborn"; Bound by Flame (the page refused; a search agrees).

### Makers

Named well: Infinite Fusion, Emerald EX, Hyper Emerald. Missing or called "not confirmed": Light Platinum is by [WesleyFG](https://gamebrew.org/wiki/Pokemon_Light_Platinum_GBA); Prism by [Koolboyman and RainbowDevs](https://en.wikipedia.org/wiki/Pok%C3%A9mon_Prism); Crystal Clear by ShockSlayer, as the paper's own cited [page](https://romhackguides.com/hacks/crystal-clear/) says. Reborn's Amethyst is quoted but not linked as maker. Rejuvenation has no maker.

## story-6, villains and legendaries

### Wrong

1. **Reborn's "last big villain fight: near Badge 17 of 18".** The last one is Meteor's Lin as Champion, after all 18 Gyms. Story-5 says so, and the [walkthrough](https://bigjra.github.io/reborn/) shows it (page). Solaris falls between 16 and 17.
2. **"Two Nintendo World Report pieces say it makes the game too easy".** They are one writer. The [editorial](https://nintendoworldreport.com/editorial/39139/six-things-missing-from-pokemon-omega-ruby-and-alpha-sapphire) calls the [feature](https://nintendoworldreport.com/feature/39132) "my other article" (page). The words "without earning it" stand in the feature, not in the linked editorial. A second person agrees in the feature's comments.

So conclusion 4 rests on one article writer and one commenter, about a gift legendary. Scarlet/Violet holding its legendary back is a design, not a complaint.

Conclusion 5, on a second threat, stands on very few voices. Say so next to it.

### Confirmed

| Claim | How |
|---|---|
| Unbound: climax between Gyms 7 and 8, again after the League; what is harmed | page |
| Unbound: 12 legendaries fought between Gyms 4 and 8; Cosmog before Gym 5 | page, counted again |
| Unbound: Aklove after Gym 4; Zeph rewires the weapon; the rockfall | page |
| Vega: fight after Gym 8; Nemea's mind control; the hostage; Dialga and Palkia 47 by a 52 Gym; Mewtwo eighth Leader; makers | page |
| Black 2/White 2: climax after Gym 8; Purrloin; villains at Gym 7 | page |
| Gold/Silver: Rocket wants Giovanni, disbands; Slowpoke, Gyarados; the three writers' words | page |
| Black 2/White 2 complaints (Weeb Revues, themattress) | page |
| Snakewood: a faction rules, Ho-Oh in a Gym | page |
| Rocket Edition: boss quits and hands over; end at the Champion's arena | page |
| Platinum: Giratina at 47 | page |
| Latios or Latias after Gym 5 | page |
| Scarlet/Violet: five Titans give five riding powers; no battles until the end | page, search |
| Volo; Scarlet/Violet's stories meet; Ultra Sun/Moon quote; the 2012 thread | page |
| Sun/Moon's Cosmog; Insurgence's sixth Gym; Sword/Shield headline; the Rejuvenation post | search |

### Could not check

RPGFan's score of 60; the Bulbagarden poster; the Backloggd line on Nobles; that Gold/Silver's last Gym stays shut and Platinum's lake timing (the cited pages refuse a reader); Reborn's Hardy page beyond "17th Badge".

### Makers

Named: Skeli (no link of his own), Vega's team and Dr. Akimbo, Cutlerine. Missing: Rocket Edition is by [colonelsalt](https://gamebrew.org/wiki/Pokemon_FireRed_-_Rocket_Edition_GBA). Reborn, Rejuvenation, Insurgence and Gaia have no maker here.

## story-7, an old region with new places

### Soften

- **Conclusion 5 ("new places on the required road come with new Gyms").** It rests on Emerald EX. Its [HackDex page](https://www.hackdex.app/hack/pokemon-emerld-ex) names new towns and eight new Gyms, not where the Gyms stand. The [review](https://www.generationamiga.com/2026/08/02/pokemon-emerald-ex-review-everything-added-to-the-classic-gba-adventure/) says on the same page that the site's articles may be written with AI. The paper should say both.
- **Sevii, "pages differ".** The first three islands open after Blaine, before the League. [Inverse](https://www.inverse.com/gaming/pokemon-firered-greenleaf-anniversary-retrospective) and two posters in the paper's own [thread](https://forums.serebii.net/threads/what-do-you-think-of-the-sevii-islands-quests.681257/latest) say so (page). Wikipedia's "after the Champion" is the short form.
- **R.O.W.E.** "A Gym" leads there in an open order. Search results disagree on whether its Sevii Gyms come before the League.

### Confirmed

| Claim | How |
|---|---|
| Blazing: Rock Smash grove, Surf ruins, Dive on Route 129, ferry to Crescent Isle | page |
| Blazing: Southern Island after the Battle Cave; Briny Trench to Shaymin, Deoxys and Lugia | page |
| Blazing adds at least 12 places and the Moon (its guide also names a cellar and a dugout) | page |
| Modern Emerald: tickets at the Frontier, Navel Rock a dungeon, a few new maps | page |
| Exalted Emerald's mirage places and joined Sootopolis | page |
| Seaglass: diving game, Mossdeep sailor; the Fallarbor opinion | page |
| Region Starter: four islands, Altering Cave | page |
| ORAS: 8 Mirage Spots after the Primal crisis; HGSS Route 47 after Chuck, the Rock Climb tower | page |
| Poll: 19, 8 and 6 of 33; Mauville split (first page of two) | page |
| Sevii thread: 8 posters, about 5 warm | page |
| The two mapmakers' quotes | page |
| ResetEra, Nintendojo, Route 129, Route 47 and 48, Sea Mauville, Distortion World | page |
| LinkAndZelda's Orange Islands; Snakewood's length | search |
| No hack puts the four event islands on the required road | searched once more; none found |

### Could not check

When Liquid Crystal's islands open and that they drag; Crystal Clear's quoted words (a search confirms the restored places); Mirage Spots complaint; the R.O.W.E. reviewer; Tourmaline's mazes; Snakewood's caves.

### Makers

Named for most. Missing: Emerald EX (@pokemonamethystteam) and Tourmaline.

## What touches the campaign plan

Nothing has to change. Three things lean on these papers.

- **Length.** Line 104 adds 107 fights and about 4.5 hours. The evidence does faults total length, not only a weak second half.
- **The finale after Badge 14** (line 34, "14 Maxie 95 and Archie 96"). The Reborn correction supports it.
- **Legendaries from Badge 5** (line 32, "A legendary now stands at Gyms 5, 7, 9, 10, 11, 12 and 13"). The warning against an early strong legendary is thinner than story-6 says, and it was about a gift.
