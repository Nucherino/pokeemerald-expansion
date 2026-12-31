# Improvements that fit any campaign: the owner's list

*Round `ideas-1`, Dec 31, 2026. Four leads proposed 29, a reviewer read each file, the leads corrected once, QA read
the result. 19 are filed as proposed tickets; nothing is approved and nothing is built. Ten got no ticket and stand in
the short list at the end with the reason. Three follow-ups the reviewers of this evening's bug fixes found are
filed too. Size: small is about half a million weighted tokens to build, review and check, normal about one and a
half (this evening's four bug fixes cost 0.3 to 1.5 million each).*

## What a player would notice most

| Ticket | What a player notices | Size | Your part |
|---|---|---|---|
| UI-032 | The quest log's first row says which chapter you are in, how far it has come and the next step | normal | pick one of three looks, shown as pictures first |
| ANI-035 | A 120-power move of yours visibly lands harder than a 60-power one, by one rule for every type | normal | pick one of three, shown on six moves first |
| TXT-037 | The rules you plan by (wild levels, the cap, experience) can be read inside the game, in QUESTS | normal | pick one of three places |
| BUG-022 | An old save of version 1.0 is told that the next version starts anew, instead of being loaded wrongly | normal | pick one of four; the wording |
| TXT-036 | No line reads wrong for one type or runs out of its box (a check, so a writer hears it in seconds) | normal | yes or no; it adds a check |

## Smaller, and still seen or heard

| Ticket | What a player notices | Size | Your part |
|---|---|---|---|
| ANI-036 | A critical hit is seen and heard the moment it lands, not one text line later | small | pick one of three; your ear for the sound |
| ANI-037 | The FAST battle setting is named in the first minutes, and five long move clips are shorter | normal | ten minutes of listening at FAST |
| SPR-014 | Your type's legendary and the guardians fight on a ground in your type's colour | normal | pick one of three, shown in four types |
| UI-033 | The tag-battle party screen looks like the six-card party screen | normal | how far the card look goes |
| TXT-038 | Professor Birch names QUESTS and its Next Step in the first hour | small | pick one of three; the line |
| TXT-040 | The first trial's call says there are three trials and what waits on them | small | pick one of three; the line |
| TXT-041 | The mentor's first line before a Gym, after a loss and on the phone is in their own voice (54 short lines) | normal | pick one of three; the lines |
| BAL-037 | Galarian Slowpoke and Poltchageist can reach their last forms (three types gain one). It also changes Wally's and the rival's teams that hold them | small | yes or no; it is balance |
| BUG-023 | The inner rooms of Terra Cave and Marine Cave: one picture beside plain Emerald, then leave or fix | small | only if it is Emerald's own look |

## For the makers, so the next version is cheaper and safer

| Ticket | What it gives | Size | Your part |
|---|---|---|---|
| BAL-035 | One number before you pick a League: what weak and strong play are worth four levels above the aces (720 simulated fights, about a quarter of an hour, no tokens) | small | a dated yes for the job |
| BAL-036 | The mentor's advice stays as strong as it is; nothing is built unless you want a weaker form measured | small | keep, or ask for a measurement |
| TXT-039 | Before a chapter is written: one page of how each person speaks today, and a script that lists Emerald's lines left around a rewritten scene | normal | yes or no |
| DOC-062 | Each rule and number has one home (the design page or the story page), the other links to it | normal | none: documents |
| DOC-063 | What a player finds beside the download: a word on saves, what is new, three pictures | normal | pick one of three; the wording is public |

## Follow-ups from this evening's bug fixes

| Ticket | What | Size | Your part |
|---|---|---|---|
| TXT-042 | In-game trades say "a ODDISH", "a ELECTRIKE", "a EKANS" | small | none: a text fault |
| TXT-043 | Three more lines call your type's legendary a flying or Dragon-type Pokémon | small | the new words |
| DOC-064 | Three sentences in a document and two comments are out of date | small | none: documents |

## No ticket: rejected or not ready, with the reason

By your rule of Dec 31 these get no second try. Say the word and any of them is taken up again.

| Idea | Why it has no ticket |
|---|---|
| Gyms 1 to 3 punish a team that is behind more than the bands ask | rejected by its review: its one lever also eases teams at level by up to 26 points |
| Each type's mentor is one person you can pick out, and so are the three admins | not ready: the mentor also stands in Gym-town Centers, so more types are affected than it lists; map files missing from its paths |
| The TM screens count the box, and the box opens away from a Center | not ready: the trial sites differ by type (about 25 maps, not three); its rule would also shut sea routes without saying so; one count has no source |
| Before the League and each villain boss, the game tells the highest level you will meet | not ready: one option edits a generated file by hand; small to put right |
| The League a team at level 100 meets, three options | not ready as a ticket (test and guard files missing from its paths). The League is decided with the campaign direction anyway |
| Strong, neutral and weak read again from the game as it is | not ready: it would write into stored result files; and it goes stale once a new League is built |
| How many bosses one type may be the weak side at | not ready: its paths carry none of its three choices |
| The story check walks through each gate after opening it as a player does | not ready: one outside claim its sources do not carry; otherwise sound, and TLS-299 already asks for the walk |
| A check refuses a change that moves a number a saved game holds | not ready: one generated page missing from its paths; small to put right |
| Move our copy of the base to its release 1.18.1 | not ready: the files to join are 151, not 61 as it says, so its cost is understated. **Worth your attention all the same:** our copy is a state shortly before that release, and one known fix is missing (Palafin does not change form after a switch by hand; Water runs) |

## Seen again

- The fixes of two closed balance tickets no longer hold since the bosses were rebuilt on Dec 29: Grass at Winona
  wins 10 of 60 first tries at her level (BAL-014), and Psychic against Wally in Mauville 13% (BAL-013). Simulated,
  not played. Both are balance and wait for your word.
- Raised once more: SPR-013 (Water's mentor), ANI-034 (three moves strike with a fist that does not fit), TLS-299
  (the walk through the whole campaign).

## Where proposals meet

No two exclude each other. Some share files and are built one after the other: UI-032 with TXT-037, TXT-038 and
TXT-040 (the quest list); ANI-035, ANI-036 and ANI-037 (the battle's feel); TXT-041 with ANI-037 (mentor text);
BUG-022 with DOC-063 (the word on saves). TXT-036 waits for TXT-035, which lands this evening.

## The question

How much of the week may building take? All 22 tickets come to about 25 to 35 million weighted tokens by this
evening's prices, which is about 2.5 to 3.5 percent of a week. Three ways:

1. **The usual practice: the faults and the top five first** (TXT-042, DOC-064, then UI-032, ANI-035, TXT-037,
   BUG-022, TXT-036): about 9 million, under 1 percent. The rest waits for the campaign direction.
2. **Best fit for this project: everything that does not depend on the direction**, in the order of the tables,
   with your picks asked as each comes up: up to 3.5 percent.
3. **Only the faults now** (TXT-042, DOC-064): under 1 million. Everything else after you have chosen a direction.

The players' questions these proposals left open are in `agents/players/questions.csv` (11 questions) for the next
play round you approve.
