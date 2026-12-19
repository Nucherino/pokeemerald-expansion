# Findings

Emptied on Dec 18 2026 (history: `git show f386a0277b:playtest/FINDINGS.md`). Only what a new test run, sim or
agent playthrough found goes below: measured numbers and checked claims, each with its date and where it came from.

## Dec 18, evening: 18 Haiku runs on the final build (one per type, "average" player, starters 0/1/2 by type)

Started 18:27 (13 runs), all 18 from 19:26, 15 at once. Reports: `playtest/results/agent_reports.md`.

- **Load, measured:** 6 runs 39% CPU, 13 runs 65 to 78%, 18 runs 89 to 93% (over the limit), 15 runs about 72%.
- **Usage, measured:** the 5-hour window read 4% at 18:30 and 8% at 19:25 with 13 runs (from the sessions' own
  rate-limit events; this session's use is in it). The week read 40% at 18:30.
- **After 55 minutes:** 13 runs at 4 to 6 Badges, 6.3 to 9.7 hours of play, 1.0M to 2.1M weighted tokens each.
- **Tools, fixed: a TM just received was used as another TM or an HM.** The bag sorts the TM pocket when it is
  shown; the tools read the row before that. Agents filed it as "the mentor said Rock Slide, TM037 taught
  Strength" (Electric, Fire, Fighting, Flying and others). Checked on a copy of the Steel run with TM92 last in
  memory: it now teaches TM92's move, and a cursor on another item is refused. Not a game bug.
- **Tools, fixed: three runs ended as "stuck" on Route 119** (Electric, Fighting, Normal, at 5 Badges) while
  still beating trainers: the launcher's limit was 45 minutes of play without a new trainer, level or place,
  and one long `go` call can pass that. Now two hours; the three were put back in play.
- **Game, open: the mentor's Gym TM is often one the player's team can't learn.** Filed by Normal and Fairy
  (Water Pulse before Roxanne), Fire (Rock Tomb), Flying (U-turn before Wattson, Brick Break before Norman).
  The rule picks the best TM any Pokémon of the type learns; it should ask that the starters and early
  catches learn it. Not changed while the runs play.
