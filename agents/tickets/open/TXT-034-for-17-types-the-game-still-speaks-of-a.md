---
id: TXT-034
team: text
owner_team: player-experience
title: For 17 types the game still speaks of a green Pokémon in the sky
status: testing
resume: -
priority: high
needs_owner: yes
owner_yes: 2026-12-31: Heavily recommended: yes [The option's text: "The next session corrects them with its first bug fix. The new story may replace those scenes later." Asked by question card on Dec 31, answered at 16:44 UTC.]
size: small
seen: 3
found_by: The orchestrator, Dec 31, after the audit's end: the trial, four documents, and the faults of the game that the idea round confirmed
evidence: agents/work/ideas-1/audit/story-1-plot.md, text-1-story-words.md and docs-for-the-design-phase.md; confirmed by two checkers: the type's own legendary takes Rayquaza's part for every type but Dragon (`gMonotypeLegendaries`, app/src/monotype/monotype.c), and a player of any type can reach the lines
depends_on: -
paths: app/data/maps/SootopolisCity/scripts.inc, app/data/text/match_call.inc, app/data/maps/MtPyre_Summit/scripts.inc, app/data/maps/FortreeCity/scripts.inc
assignee: coder-2
reviewer: code-reviewer
tests: make check -j4 TESTS=Monotype; python3 agents/tickets/ticket.py check
tokens: 0
---

## What
"What is that green POKéMON?!" (SootopolisCity/scripts.inc:1520), "it's the green one that settles things!" (line 1564), "I saw a giant green
POKéMON" and "I saw this huge green POKéMON" (match_call.inc:2315 and 2329), the legend on Mt. Pyre ("shining a vivid green", "the green
POKéMON flew off", MtPyre_Summit/scripts.inc:635 to 638) and, least of them, a man in Fortree who saw it "squirm" (FortreeCity/scripts.inc:97)
describe Rayquaza. In 17 of 18 types another Pokémon comes down from the sky. A second reading (agents/work/ideas-1/answers/doubtful-faults.md,
part 3) adds one line that is odd for a legendary of the ground: "That flying POKéMON came down from the sky" (SootopolisCity/scripts.inc:1535).

## Expected outcome
The lines fit whatever Pokémon the player's type brings.

## Proposed change
The colour and the squirming go: "What is that new POKéMON?!", "it's a third one that settles things!", "I saw a giant POKéMON flying high in
the sky.", "The POKéMON of the sky becalmed the two enraged POKéMON." Telling the legend with the type's own Pokémon would be a story change
and is not part of this.

## Accepted when
- No line of these four files calls the sky Pokémon green or describes its shape, and every changed line fits its box (the width tests).
- A picture of each changed box was looked at.

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-d.md.
- 2026-12-31, orchestrator: section 'What' written.
- 2026-12-31, orchestrator: needs_owner set to 'yes' (it was 'no').
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Heavily recommended: yes [The option's text: "The next session corrects them with its first bug fix. The new story may replace those scenes later." Asked by question card on Dec 31, answered at 16:44 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 16:44 UTC
- 2026-12-31, the orchestrator: assignee set to 'coder-2' (it was '-').
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, coder-2: 521d2bd2: the sky Pokémon's colour and squirm are out of 8 lines in 4 files; build, Monotype tests 157/157, game-tables, docs and evidence checks pass; boxes rendered from the ROM and looked at; smoke and story check not run. Line 1535 of Sootopolis: only the word flying taken out. Seen and not changed: line 1658, When that third POKéMON flew down.
- 2026-12-31, orchestrator: implementing to testing.
