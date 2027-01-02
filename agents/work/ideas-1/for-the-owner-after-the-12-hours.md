# For the owner: what the twelve hours brought

One paper, as asked on Jan 2, 2027 (the ledger holds the words). It grows while the work runs; the part about the
players is written when their games have ended. Nothing in "Suggestions" is built: each waits for the owner's pick.

## 0. The one decision that waited for you: answered

**Answered, Jan 2, about 15:14 UTC:** "I already said all needed tools are auto approved for your autonomy with in
the next 12 hours". Read as yes to the first option below: the five converted saved games go in place once the
converter's proof has passed review and QA (TLS-341). What follows is kept as the record of what was asked.

**The tools' five saved games after the trainer limit is raised.** BAL-055 (Brandon and the nineteen trainers) raises
the trainer limit from 864 to 1000, as you approved ("a save from before does not load rightly after it"). The play
tools' checks and the simulator start from five stored saved games (`agents/mcp/saves`), which the new game then
misreads. The evidence check guards those five files byte for byte, and each exception in its table so far carries
your yes. So: the converter was built and proved without touching them (TLS-340, a tool repair); putting the
five converted files in place, each with a dated line in the evidence check's table, is TLS-341 and waits for you.
Until then BAL-055 and what builds on it (the Underpass, the tower, the Gym, the Dig) stay on the session's branch
and do not reach `dev`; everything else lands as usual.

- **Yes, replace the five with the converter's output, each with its dated line and its new id** (heavily
  recommended: the usual practice and the best fit; the check goes on watching the new files, and the converter
  proves value by value that they are the same games).
- Play the five saved games again by hand on the new game instead of converting: the cleanest evidence, and hours of
  emulator work for the same result.
- Keep the limit at 864 for now: BAL-055 cannot land, and part 1's trainers wait with it.

**The proof, as it stands (15:10 UTC).** The builder converted the five and showed on both games that Badges,
variables, Bag, money and PC are equal after CONTINUE, and that the play tools' checks pass on the converted files
(on the old files they fail: the cable car check reads "Repel's effect wore off!"). A reviewer who did not build it
then wrote a byte-by-byte comparison of his own, with the places read from the two games' code and not from the
converter: in both save slots of all five files everything is the same as the originals, except that the flags
after the trainers' moved up 136 places (the new places empty), what follows moved 18 or 20 bytes (3 zero filler
bytes), and the checksums were written again. QA's run is still to come.

One thing that follows either way: `route101-bag.sav` is part of the simulator's hash, so simulator results from
before and after the change are marked as coming from different saved games.

## 1. What happened (newest last)

| When (UTC, Jan 2) | What | Result |
|---|---|---|
| 11:40 | The three player machines started | All three stopped before a game: a fresh machine had no emulator. The download link in the setup script was dead (the mGBA project moved its builds). |
| 11:55 | This machine's disk was full | Finished worktrees had filled it; a landing's build failed. Cleaned (37 GB free); nothing lost. TLS-337 (a tool that warns and removes landed worktrees) is being built. |
| 12:43 | The container restarted once | Checks that were running were started again; files intact. |
| 13:21 | The emulator fix (TLS-335) reached `dev` as landing 18 | The pinned release with a checksum. 12 checks here, the story check in five parts on check machines: all passed. |
| 13:22 | The player machines took the fix and started their games | About 1 h 40 min of the window was lost. No replacement machine was started. |
| 15:04 | The last of the twenty games ended | All twenty reached the fifth Badge, 3.75 to 6.4 play hours each, 1.3M to 3.4M tokens a game (limit 3.5M); about $3.60 for the players and $0.86 for the three machines' own sessions, as they count themselves. The machines are archived. |
| 15:10 | The games' evidence was collected | Tables, the levels file and the bosses' table (both named `p20` in the results folder) and the round's record, on their way to `dev` through the push gate. Three analysts are reading the players' reports for the part "From the players" below. |

## 2. Bugs and tool faults fixed (the blanket yes)

Each went through a builder, a reviewer and QA, three different agents.

| Ticket | What it was | State |
|---|---|---|
| TLS-335 | The emulator's download link was dead | On `dev` |
| TLS-337 | Nothing warns before the disk fills | Reviewed twice (the first build would have removed too much; fixed before it was ever run here); waits for QA |
| TLS-336 | A half-unpacked or older emulator is taken for ready | Reviewed; waits for QA |
| BUG-033 | Before a ninth Gym: three places read a Leader's number as a Badge count | Approved; waits for free files |
| BUG-034 | Before a ninth Gym: the level caps list eight Badge flags | Reviewed; with QA |
| BUG-031 | Before a ninth Gym: the bosses' table and the simulator's Badges are read by position | Being built |
| TLS-340 | A converter for the tools' saved games after the trainer limit is raised | Reviewed (see section 0); waits for QA |

## 3. Story changes already decided, built

| Ticket | What | State |
|---|---|---|
| BUG-026 | What follows a Leader (rematch, advice, revenge) keeps following that Leader when Gyms are added | Reviewed; with QA |
| UI-034 | The Trainer Card for nine to fourteen Badges, as drawn (B3, with the seals' text) | Reviewed; with QA |
| TLS-313 | The tools read the Badges from the built game | Reviewed; with QA |
| BAL-052 | The mentor's Mega Stone after the eighth Badge (the approved table) | Reviewed (54 of 54 cells as the table); waits for QA |
| BAL-053 | The Mart's battle items from the seventh Badge on, one of each | Built; with its reviewer |
| BAL-055 | Brandon and the nineteen new trainers (room for them; they stand nowhere yet) | Reviewed (20 of 20 trainers as the table); waits for section 0 |

With today's eight Gyms a player sees only BAL-052's gift; the rest prepares the ninth Gym.

## 4. Things to look at (no decision needed unless you disagree)

- **Trainer Card from nine Badges:** the approved drawing left the ID number off the front; the drawings' guide says
  it moves to the back, so it stands at the left of the back's header. A friend's card (link play) shows no Badges,
  seals or title. Pictures: in the session's scratch folder, shown on request.
- **The players' profile:** the twenty games run with LEVELS=average and TRAVEL=explorer (the fleet's defaults); your
  words fixed the model, the effort, the types, the starter and the budget.

## 5. Suggestions (each waits for your pick)

### From building (before the players)

1. **The Mega Stone talk (BAL-052).** As built: "Take this MEGA STONE. It is for CAMERUPT." / "But remember: one
   MEGA EVOLUTION a battle." An inspector who did not know the rules found the second line terse and the stone's use
   unsaid.
   - Usual practice: leave it short, as the base game's gift lines are.
   - Best fit: say what to do, for example "Let CAMERUPT hold it to MEGA EVOLVE, once a battle."
   - Other: keep the two boxes and add the line only to the quest log.
2. **The quest log while the gift is owed.** It reads "A gift waits: see BLAINE in the TOTEM DEN, on ROUTE 118." and
   then the older text "BLAINE comes to you right after your second trial, for a practice fight with MEGA
   EVOLUTION.", which reads as two different places to go.
   - Usual practice: show only the newest line while something is owed.
   - Best fit: the same (heavily recommended), with the older text back once the gift is taken.
   - Other: join them in one sentence.

3. **Amara's Nidoqueen (one of the Gym's four trainers, level 39).** The table gives species and levels and says
   moves come "by level"; for Nidoqueen that is Growl, Poison Sting, Scratch, Tail Whip, which is a silly fight at
   39. The reviewer suggests written moves.
   - Usual practice: leave it as the level gives (the base game has such trainers too).
   - Best fit: write four moves it can have at 39 in this game (for example Earth Power, Sludge Bomb, Crunch,
     Toxic Spikes; the balance team proposes the exact four).
   - Other: swap the species for one whose level moves are sound.
4. **Five of the thirteen invented trainer names are taken elsewhere.** ROWAN (Sinnoh's professor), PIERS (a Galar
   Leader); AMARA, THEO and GIDEON are Battle Frontier names in this game already. The others: Idris, Tansy,
   Nadir, Pelham, Holt, Emil, Sable, Lazar.
   - Usual practice: avoid names of known characters; a repeat of a Frontier name is harmless.
   - Best fit: replace ROWAN and PIERS only (two new names of the same length).
   - Other: replace all five.

5. **The full-Bag moment of the Mega Stone gift.** As built it says the game's own "Too bad! The BAG is full..." and
   the mentor goes on with his usual line; the quest log then says a gift waits. The moment itself does not say what
   was being given or that it still waits.
   - Usual practice: the game's own line, as built.
   - Best fit: one more box from the mentor, for example "Make room in your BAG, then come and see me."
   - Other: leave the talk and say it only in the quest log (as today).

### From the players

Twenty games to the fifth Badge (two of each of Fighting, Poison, Bug, Steel, Fire, Electric, Ice, Dragon, Dark,
Fairy), all finished. Three analysts read all 208 reports, the 17 hints asked, the 123 places a walk stopped, and
the fights. The players are a small model: they fight bosses on "auto" (no items, few switches), so their losses
overstate how hard a fight is for a person; what they could not find is the more reliable signal.

**In one look**

- No real bug of the game in twenty games: no crash, freeze, stuck story or lost save. Every report filed as a bug
  was the base game's own behaviour, the hack's design, or the players' tools.
- The tools' own faults are being fixed (TLS-345: walks that loop at story-shut roads, the wrong Wally, no way to
  Norman; TLS-346: moves learned over old ones unasked in auto battles, four small list faults).
- Scores: 97 reviews, mean 7.26 of 10 (nearly all 6 or 8). Praised most: the one-type identity (20 games), Gym
  fights (19), story scenes (19). Blamed most: no answer to a bad match-up (20), grinding (18), a thin early team
  (17). The mentor's advice and guardian quests were liked; nobody mentioned the exchange (three had nothing to
  trade yet).
- First tries won: Route 103 rival 18 of 20, Roxanne 16, Rustboro rival 13 of 19, Brawly 17, Route 110 rival 17,
  **Wally in Mauville 7**, Wattson 14, Tabitha 19, Maxie 18, **Flannery 6**, Norman 17.
- Play time 3.75 to 6.4 hours to five Badges (median 4.6). Slowest: Electric and Dark.

The balance points (6 to 9) are better decided after the simulations at the players' levels, which is the order you
chose; the numbers will be added here. The guidance points (10 to 14) need only your pick.

6. **Wally at Mauville's Gym door: 7 of 20 won the first try** (18 wins in 49 tries; the most-lost fight).
   Players arrive about 3 levels under his ace. For seven of the ten types the table of his levels raises him 1 to 3
   more (Fighting, Poison, Bug, Fire, Ice, Dark, Fairy: 3 of 14 won; the others 4 of 6). He mirrors the player's
   type, teams were short (Poison and Fighting had 3 or 4 Pokémon), and the mentor says nothing after a loss to
   him (your choice of Dec 27). One player lost three times on auto and won by hand with Super Potions.
   - Usual practice: take away his extra levels for those types (his ace 21 instead of 22 to 24). One table, a
     test, a simulation first. The balance analyst's pick.
   - Best fit: keep the fight, and let the mentor speak after a loss to Wally as after a loss to the rival (his
     strongest, what felled you, one answer). The experience analyst's pick; it reverses the Dec 27 choice.
   - Other: Wally names his types before "will you battle me?", or leave it as it is (an AI on auto loses more
     than a person would).

7. **Flannery: 6 of 20 won the first try** (none needed the five-loss help; median 33 minutes from first loss to
   the win, against the design's "about 20"). Players arrive about 4 levels under her ace, and her four other
   Pokémon were raised 2 levels since the last round (then 14 of 30 for the same ten types, at the same player
   levels). By gap: 1 to 2 levels under, 3 of 4 won; 3 to 4 under, 3 of 12; 5 or more under, 0 of 4. Camerupt's
   Magnitude and Torkoal's sun did the damage; Bug, Electric, Ice, Dragon and Dark lost both first tries.
   - Usual practice and best fit (heavily recommended, after simulating it): take back the 2 levels on her four
     other Pokémon. The risk: the simulator already has her at 89% for players at her level, above your band.
   - Other: keep her, and make the answer visible before the door (see point 11).
   - Other: leave it: a wall on the first try, never for good.

8. **Steel against the rival in Rustboro: lost both first tries** (Cubone, Charmeleon), as all three Steel games
   did in the last round. The rematch is optional.
   - Usual practice: lower him a level or two against Steel.
   - Best fit: first check that Steel can catch an answer by then, and add one to the wild lists if not.
   - Other: leave it.

9. **Fairy's very first fight: lost in both games** (Togepi against Bulbasaur), as in the last round; the win came
   7 to 9 minutes later. It is the first impression of a Fairy run.
   - Usual practice: give the starter a move that works in that fight.
   - Best fit: change what the rival brings against Fairy.
   - Other: leave it.

10. **The step from Rustboro to Dewford: 8 of the 17 hints asked.** The quest log says "walk by ROXANNE's GYM",
    but the scene starts only on a short strip of street west of the door; four more asked where Mr. Briney is.
    - Usual practice and best fit (heavily recommended): the scene starts as you leave the Gym (a small map
      change).
    - Other: the Next Step names the spot ("the street just west of the GYM").
    - Other: leave it (a person may cross that strip by chance; the AI's paths avoided it).

11. **The mentor's advice goes unfound: 9 games asked for a hint before a boss.** The Next Step never mentions
    the mentor; Lavaridge's Gym guide still gives Emerald's line ("Hose her down with water").
    - Usual practice: the Gym guide names a counter for your type.
    - Best fit: until the advice is heard, the Next Step and the guide send you to the mentor in the Center.
    - Other: the mentor waits at the Gym's door.

12. **Blocked roads and the LETTER are not explained where the player stands** (Route 110's grunts say only "We
    can't talk about them yet."; the Next Step names STEVEN one chapter after the letter is given).
    - Usual practice and best fit (heavily recommended): the grunt hints at CAPT. STERN, and the step after the
      second Badge adds "your LETTER: STEVEN, GRANITE CAVE". Two lines.
    - Other: change the quest log only.
    - Other: leave it.

13. **The DexNav is not found: 3 games.** It opens with R inside the Pokédex; the line that hands it over does not
    say so.
    - Usual practice and best fit (heavily recommended): one sentence when it is given ("Press R in the POKéDEX").
    - Other: a quest log entry.
    - Other: put it back into the Start menu (against its eight-line limit).

14. **Wally's catching lesson reads as a stolen catch: 3 games** ("the one Fighting-type Makuhita I met there was
    lost to me"). It is intended: he catches your type.
    - Usual practice: leave it.
    - Best fit: one line from him or the mentor saying where more of them live.
    - Other: he catches a kind outside your type (his team loses its link to yours).

**Asked again, already decided by you** (no action unless you changed your mind): the Bag's pocket names (UI-018),
move type and effect in battle (UI-020), the next goal on the map (UI-021, UI-024), the "Weak to" line (UI-026),
the NEW tags (UI-012).

**Looked at and found in order:** five pictures the players flagged (the TM pocket, the Pokédex page of a species
seen and not caught, the region map, the Trainer Card); one showed nothing of its report.

## 6. Still open from before

- New: when the Mart's battle items land (BAL-053), the showcase's data will hold them, but the page shows them
  only with new words, which are yours. The smallest: a heading "Battle items", rows like the evolution items',
  and "One of each." (With eight Badges only the Focus Sash can be bought today.)

- The showcase's wording is out of date in four places ("30–60 families", "47 Pokémon with new types", Aggron
  Steel/Rock, the rival's last fight "six" against "five"). Its data is current; the wording is yours.
- Older: the style reviewer's effort, TXT-045's words, TLS-318, TLS-264's questions.csv.
- Shown later, each with its ticket: MAP-002's maniac line, TXT-050's mentor lines, STY-001's two grunts' lines,
  BUG-029's corrected Match Call lines.
