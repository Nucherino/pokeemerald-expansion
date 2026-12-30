# The two lines of round 4's players compared (the owner's question of Dec 30, O53)

The owner asked on Dec 30: "You say the same number of reports but is the quality of the reports/recommendations
higher for one models?" and chose to measure first: compare the two models' reports from round 4's stored
evidence, bring the point back with the numbers, run no player and build nothing before. This page is that
measure. The numbers behind it are in `player-models.json` beside this file.

## The answer first

- A single report is about as good from either line. Two raters who did not know the writer found no clear
  difference in how often a report can be acted on, how detailed it is or how much insight it has. One
  difference is clear: the right label (bug, screen, review) in 100% against 91%. [VERIFIED]
- A report from line H costs about a sixth of one from line S: 4.5 cents against 26 cents for a report that
  can be acted on. [VERIFIED from the stored cost figures; no bill was checked]
- A game of line S found more: 12 of the round's 24 tickets have a report from its 18 games, against 13 from
  the 108 games of line H. Each line alone found things the other did not: 6 and 7 tickets. [VERIFIED]
- The comparison cannot say that the model made the difference. The two lines also differ in effort (low
  against high), in games a type (one against six) and in how the games went. [VERIFIED limit]

## What was compared

| | Line S | Line H |
|---|---|---|
| Games of round 4 | 18 (tag `r4s`), one a type | 108 (tags `r4e`, `r4f`), six a type |
| Model and effort | Sonnet, low | Haiku, high |
| Cost of the players | $61.11 | $56.14 |
| Thousand weighted tokens | 42,329 | 562,266 |
| Reports | 318 | 1,868 |
| Lost trainer fights a game | 3.3 | 10.3 |

All 126 games reached 8 Badges. The stored files of a game do not record its model: which line is which rests
on the round's row in `agents/results/rounds.md`, on `docs/HANDOFF.md` and on ticket TLS-080. The cost is the
client's own figure for sessions that ended by themselves, without interviewers and caretakers.

## How it was measured

Stored files only: no player, no emulator, no session. A script counted every report of the 126 games (its
counts equal the round's table) and drew a sample of 161 reports (81 of S, 80 of H) with the writer hidden.
Five agents then worked, 1,048,129 tokens in all:

1. Two raters read the 161 hidden reports and rated each one: about the game or not, detailed, something to
   act on, how serious, insight, label right.
2. A reader took the 24 tickets that came from the round and searched all 2,186 reports for each ticket's
   subject, by line.
3. A matcher was to match all 103 reports labelled "bug" against the tickets, blind. **It ended without a
   result.**
4. A QA agent, which held the key, counted everything again with its own script, joined the ratings to the
   lines and checked the others' work. It also matched the 103 reports itself, because the matcher had not.

## The numbers

Shares are of the sample; the brackets are 95% intervals. "Not separated" means the two intervals overlap so
far that the difference can be chance.

| Measure | Line S | Line H | |
|---|---|---|---|
| Reports a game | 17.7 | 17.3 | the players are told to report after each Badge: this says little |
| Something to act on | 74% [64, 82] | 66% [55, 76] | not separated |
| About the game (not the tools, not an opinion) | 81% [72, 88] | 72% [61, 81] | not separated |
| Detail, 0 to 2 | 1.51 | 1.46 | not separated |
| Real insight (the top mark) | 25% [17, 36] | 27% [18, 38] | not separated |
| Label right | 100% [96, 100] | 91% [83, 96] | separated, for both raters |
| Cost of a report to act on | $0.26 | $0.045 | |
| Cost of a report with real insight | $0.76 | $0.11 | |
| Reports to act on, a game | 13.1 | 11.5 | |
| Reports to act on, a dollar | 3.9 | 22.0 | |
| Tickets of the round (24) with a report | 12 | 13 | both 6, only S 6, only H 7, neither 5 |
| The same, a game | 0.67 | 0.12 | 18 games of H would reach about 8 of the 24 |
| The same, a dollar | 0.20 | 0.23 | |
| Reports labelled "bug" with a ticket behind them | 14 of 32 | 6 of 71 | one checker only: see below |

The two raters agree well (on "something to act on": 92.5%), and both point the same way on every difference.
Two agents of one kind agreeing shows that the rating is steady, not that it is true.

What each line alone gave. Line S: exact things seen on one screen or in one reply (the level's digit on the
party screen, the credits' form, the totem in a cave's mouth, two faults of the tools), four of its six on a
single game. Line H: things that need many games or one type (three text tickets, the heal before the rival on
Route 119, two faults of the tools that showed in 9 and 26 games).

## What the numbers cannot say

- That the model alone made any difference: effort, games a type, starters and the play itself differ too.
- Whether a claim in a report is true: the raters read text, not the game.
- A difference smaller than about 15 points: the sample is too small for it.
- Anything about the 959 interview answers, which nobody rated.
- The raters are agents of this project; a liking for one model's style cannot be ruled out.
- A ticket exists because a lead read these same reports: "has a ticket" also measures what the leads noticed.

## Not done, and one figure with one checker

The blind matcher of the 103 "bug" reports returned nothing. The row "reports labelled bug with a ticket
behind them" is the QA agent's own match, made by one agent and checked by nobody. [UNVERIFIED by a second
party] The QA agent's verdict on the whole measure is therefore "not ready as planned; the rest holds if this
row is labelled as one checker's", and it is labelled so here. The matcher was not run again: the QA agent
itself shows that the label alone misleads (line H filed real faults under other labels), and the row decides
nothing below.

## Found on the way

Seven of line H's reports say that right after a lost fight the tools showed no Badges and money in the
hundreds of millions; in four it read right again a moment later. No ticket named it. It is ticket TLS-232
now.

## The decision that comes back to the owner

Which players does the next round use? No player runs in this audit, and nothing is built for this before
the owner answers. The costs are round 4's stored figures for the players alone. [ESTIMATED — NOT EXECUTED
for a new round]

1. **Best practice: a small controlled comparison inside the next round.** Six games of each model on the same
   three types, starters, effort and way of play, so that the model is the only difference; then decide the
   rest of the round from it. About $20 for the S games and $3 for the H games at round 4's cost a game.
2. **Best for us: both lines, as in round 4.** Six H games a type for breadth and for the balance tables, and
   one S game a type for the exact reports. Each line found six or seven tickets the other did not. About $56
   and $61.
3. **Extra: line H alone.** The cheapest report to act on. The round then loses what only S found: about six
   tickets in round 4, most of them exact faults of one screen. About $56.
