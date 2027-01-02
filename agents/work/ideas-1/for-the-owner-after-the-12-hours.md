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

(Written when the games have ended.)

## 6. Still open from before

- The showcase's wording is out of date in four places ("30–60 families", "47 Pokémon with new types", Aggron
  Steel/Rock, the rival's last fight "six" against "five"). Its data is current; the wording is yours.
- Older: the style reviewer's effort, TXT-045's words, TLS-318, TLS-264's questions.csv.
- Shown later, each with its ticket: MAP-002's maniac line, TXT-050's mentor lines, STY-001's two grunts' lines,
  BUG-029's corrected Match Call lines.
