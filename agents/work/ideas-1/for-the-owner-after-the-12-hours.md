# For the owner: what the twelve hours brought

One paper, as asked on Jan 2, 2027 (the ledger holds the words). It grows while the work runs; the part about the
players is written when their games have ended. Nothing in "Suggestions" is built: each waits for the owner's pick.

## 1. What happened (newest last)

| When (UTC, Jan 2) | What | Result |
|---|---|---|
| 11:40 | The three player machines started | All three stopped before a game: a fresh machine had no emulator. The download link in the setup script was dead (the mGBA project moved its builds). |
| 11:55 | This machine's disk was full | Finished worktrees had filled it; a landing's build failed. Cleaned (37 GB free); nothing lost. TLS-337 (a tool that warns and removes landed worktrees) is being built. |
| 12:43 | The container restarted once | Checks that were running were started again; files intact. |
| 13:21 | The emulator fix (TLS-335) reached `dev` as landing 18 | The pinned release with a checksum. 12 checks here, the story check in five parts on check machines: all passed. |
| 13:22 | The player machines took the fix and started their games | About 1 h 40 min of the window was lost. The games still stop at 09:49 UTC on Jan 3. No replacement machine was started. |

## 2. Bugs and tool faults fixed (the blanket yes)

Each went through a builder, a reviewer and QA, three different agents.

| Ticket | What it was | State |
|---|---|---|
| TLS-335 | The emulator's download link was dead | On `dev` |
| TLS-337 | Nothing warns before the disk fills | Being built |
| TLS-336 | A half-unpacked or older emulator is taken for ready | Being built |

## 3. Story changes already decided, built

| Ticket | What | State |
|---|---|---|
| BUG-026 | What follows a Leader (rematch, advice, revenge) keeps following that Leader when Gyms are added | Reviewed; with QA |
| UI-034 | The Trainer Card for nine to fourteen Badges, as drawn (B3, with the seals' text) | Reviewed; with QA |
| TLS-313 | The tools read the Badges from the built game | Reviewed; with QA |
| BAL-052 | The mentor's Mega Stone after the eighth Badge (the approved table) | Built; with its reviewer |
| BAL-055 | Brandon and the nineteen new trainers (room for them; they stand nowhere yet) | Being built |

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

### From the players

(Written when the games have ended.)

## 6. Still open from before

- The showcase's wording is out of date in four places ("30–60 families", "47 Pokémon with new types", Aggron
  Steel/Rock, the rival's last fight "six" against "five"). Its data is current; the wording is yours.
- Older: the style reviewer's effort, TXT-045's words, TLS-318, TLS-264's questions.csv.
- Shown later, each with its ticket: MAP-002's maniac line, TXT-050's mentor lines, STY-001's two grunts' lines,
  BUG-029's corrected Match Call lines.
