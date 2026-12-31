# The direction of the round `ideas-1`

Every agent of this round reads this page first. It holds the owner's direction for the game (the owner's own draft of Dec 31, 2026, as
[`docs/NEXT_SESSION.md`](../../../docs/NEXT_SESSION.md) had it on the day the round began), the owner's answers for this round, and what the
design has dropped before. The facts about the game as it is are in [`docs/DESIGN.md`](../../../docs/DESIGN.md) and
[`docs/STORY.md`](../../../docs/STORY.md).

## What this round does, and what it does not

On Dec 31, 2026 the owner chose: "Every team's study of the game and its research, checked and stored. … The next session starts with the
proposals and your picks." So this part of the round holds the **audits** and the **research**. No proposal is written yet, no ticket is
filed, and nothing of the game changes. The leads write the proposals in the next session.

The owner's answers for the round (Dec 31, 12:16 to 12:43 UTC, each in the words of the option chosen):

- **What to look at most closely:** "Story, maps and the way to level 100, because everything else hangs on it."
- **Which other hacks:** "The hacks named in your own prompt, plus the monotype and challenge hacks the researchers find: the nearest
  relatives of this one."
- **Pages that turn an automated reader away (Reddit, PokeCommunity):** "The teams use what a web search shows of them, and you get a short
  list of pages worth opening yourself."
- **Art found online:** "Each piece gets a row: maker, source, licence, and whether we may change it and pass it on."
- **Ideas a reviewer turns down** (next session): "You see it in a short list with the reasons, and you may ask for it. It gets no ticket."
- **The three campaign directions** (next session) are shown as "One table that compares them, and for each a map sketch and a few lines of
  sample dialogue."
- **Numbers from the simulator:** "Only where an idea needs a number nobody has yet, such as a League at level 90 or 95." No agent starts one:
  name the number that is missing.
- **Players:** "Only when an idea can't be judged without one. Each test still starts only on your own yes."

The seats of the fable family have no allowance left today: the research of story, ui, balance and bugs is done by a stand-in on the opus
family, and each paper says so.

## Game design direction

**Core identity.** This remains a Pokémon Emerald monotype ROM hack. The player chooses one of 18 types and
experiences Hoenn through that type. Preserve the repository's design pillars: all 18 types viable, monotype
central, meaningful type identity, no excessive grinding, no required HM slaves, coherent progression and
replayability. Read `docs/DESIGN.md`; do not substitute generic assumptions.

**Longer main campaign.** The owner wants a substantially longer and richer main story. The current League is
around level 70 by the owner's assessment; the desired final Elite Four/Champion range is closer to 90. Do not
solve this by accelerating experience gain. Investigate meaningful story chapters, routes, maps, dungeons, bosses,
gyms where justified, non-Badge boss encounters, guardian trials, Totem, legendary progression, villain arcs,
exploration and optional pre-League content.

The Elite Four and Champion must remain the final required story content. There is **no new postgame campaign**.
No required story, legendary quest, boss, gym or villain arc may follow the Champion. Preserve existing replay/New
Game+ systems unless a proposal explicitly and separately addresses them.

**Level 100 goal.** Explore how players could reach level 100 before the League through meaningful content rather
than repetitive grinding or boosted experience. Evaluate separately:

- A. A full six-Pokémon team can reach level 100 before the League.
- B. Essentially the entire obtainable same-type roster can reach level 100 before the League.

(The owner chose A on Dec 31, 2026, after these words were written: the audit's ledger, row O133. So estimate A; B needs one line, not a plan.)

Estimate content length, experience needs and player experience for both. Do not assume they are equivalent. A
level-100 team must still need good decisions to beat the League. Do not introduce level caps without approval.

Evaluate League ace levels around 90, 95 and higher. Explain tradeoffs, rather than assuming the highest is best.

**Tone and existing plot.** The owner wants a slightly darker, more mature tone while retaining the feel of a
Pokémon adventure: meaningful stakes, character motivations, consequences, mystery, conflict and stronger villain
motivations, not gratuitous gore or a genre change.

Inspect the actual story and event implementation for Professor Birch, rival, Wally, type mentor, Magma/Aqua,
type-associated legendary, three guardian trials, Totem Den, other legendaries, Elite Four and Wallace. Existing
elements may be expanded or repositioned, but every addition needs a narrative and gameplay purpose.

Every level named above is the owner's assessment or wish. Verify the game's real levels from its files
(`app/src/data/trainers.party`) before a table states them. The teams the game really builds against a type are
printed by `uv run agents/sim/boss_teams.py FIRE` (`agents/sim/README.md`): it plays the built game in an
emulator and prints the eight Gyms unless another boss is named with the Badges the player holds (the head of the
script says how). Only the orchestrator runs it, after a build and while no other emulator runs, and hands its
print to the agents: an agent of a proposal round starts no emulator.

## Monotype and balance invariants

All proposals affecting bosses, rewards, encounters, maps, legendaries, mentors or progression must be evaluated
across all 18 types.

Preserve the existing 27-cell difficulty matrix. Its labels and targets are in
`agents/sim/calibration/targets.json` (the owner's, Dec 28; read on Dec 31, 2026). Its dimensions are:

1. Matchup: strong / neutral / weak (a type's rate against that boss's rate for all types, 10 points apart).
2. Mentor advice: full / partial / none.
3. The median level of the player's party against the boss's highest level: at ace level / 1-2 below / 3-4 below.

The measure is the first-try win rate. The file also names two level categories outside the 27 cells, for
exploring only: above the ace, and 5 or more below. Its `one_band` rule (the owner, Dec 29) comes on top: the
bosses it lists, the rival and Wally fights among them, are judged by the partial-advice band whatever the team's
advice. Do not silently redefine bands.

Investigate whether advice should become less impactful around Gym 4 as the player's same-type roster expands.
Measure available Pokémon, useful team compositions, TM access and advice effectiveness. Do not make advice
irrelevant or ticket work that already exists.

The existing matrix does not cover a party far above the boss. Create a separate League level-100 stress analysis
across types and strong/neutral/weak matchups, considering coverage, AI, items, synergy, battle length and
first-try win rates. Do not use hidden difficulty manipulation.

## Ideas the design has dropped before

`docs/DESIGN.md`, "Dropped": Act 2 with extra Gyms, raids, mentors as optional Leaders, past champions, dual-type and random-type modes, a
Nuzlocke mode, Exp. Candy rewards. A finding that speaks for bringing one of them back says so and says what is different now; the owner decides.

## Proposal quality standard

Every meaningful proposal must answer:

1. What is wrong or missing?
2. What repository evidence proves it?
3. What do successful hacks do differently?
4. What do players value or criticize?
5. What did independent reviewers find?
6. What exactly should change?
7. Why is it better than alternatives?
8. How does it fit monotype?
9. How does it affect all 18 types?
10. How does it fit other teams' proposals?
11. What is implementation cost?
12. What are the risks?
13. What must happen first?
14. How will it be tested?
15. What must the owner decide?

The answers stand in the proposal itself, in the sections its form has (`agents/tickets/README.md`, "A proposals
file"): 1 to 4 and 8 to 10 under What and Expected outcome, 6, 7 and 11 to 13 under Proposed change, 14 under
Accepted when, 15 as a plain question that the lead's report brings to the owner. The fifth does not exist while
the lead writes: before you file a proposal, add the file of its reviews to its `evidence` line, under the path
it will have in `agents/results/ROUND/`.

Reject or revise unsupported, duplicate, conflicting, non-monotype, needlessly complex, unlicensed, unapproved or
untestable proposals.
