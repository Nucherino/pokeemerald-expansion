---
id: TXT-034
team: text
owner_team: player-experience
title: For 17 types the game still speaks of a green Pokémon in the sky
status: complete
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
2026-12-31: complete. QA's ready recorded for commit 36be59df9f.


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
- 2026-12-31, code-reviewer: verdict accept for commit 36be59df9f88aaabc8ad121182e9366ae447a54b: accept (commit 521d2bd2). No must-fix or should-fix finding inside the ticket. Notes: (1) app/data/maps/SootopolisCity/scripts.inc:1681 still says "It was you who brought that flying POKéMON here?" (Woman2Rayquaza, line 869): the same oddity the ticket named at line 1535, neither colour nor shape and not named by the ticket, so a follow-up. (2) "giant", "huge" and "gigantic" remain (app/data/text/match_call.inc:2315 and 2329, app/data/maps/FortreeCity/scripts.inc:96); the ticket's own wording keeps "giant". (3) SootopolisCity/scripts.inc:1592 "A pretty POKéMON came down from the sky" is a child's opinion; leave it. (4) The labels WhatIsThatGreenPokemon and GreenOneSettlesThings still say Green; no player sees them. (5) MtPyre_Summit/scripts.inc:633-636 says "the POKéMON of the sky" in two sentences running: the ticket's own wording. Held: the diff is 8 string lines in the ticket's 4 files and nothing else, every \n, \l, \p and $ as before; each changed sentence is good English with its neighbours; the builder's three choices are removals, not a retelling; no other line of the four files or of the Sootopolis, Sky Pillar and Pacifidlog scenes calls that Pokémon green or serpent-like; widths by my own script: the longest changed lines are 190, 169 and 149 px, the limit of 208 itself not verified. Not checked: make check and ticket.py check not rerun; the builder's pictures not seen; no emulator or story check; the match call window not measured.
- 2026-12-31, orchestrator: merged as one commit, 36be59df9f (4 files); checks passed before it: python3 tests/docs_check.py.
- 2026-12-31, the orchestrator: testing to review.
- 2026-12-31, qa-release: verdict ready for commit 36be59df9f88aaabc8ad121182e9366ae447a54b: Verdict: `ready` for the batch and for TXT-035, TXT-034, BUG-020, BUG-021. No must-fix. No change outside the tickets and records. Checks, against the claims: - Fresh build: 92c70bdd..., same. - Monotype tests: 157/157. `smoke.py`: 55/55. `tools_check.py`: 252 OK, 3 skipped. - Story `--scenes sl BUG ELECTRIC`: 2/2 clean. With the new compares disabled in a ROM copy: both fail at all 7 spots. - BUG-020: a rebuild with the old comments gives the same sha1. - LANDING-9: 13/13 records passed. Should-fix (evidence, not code): - TXT-035: no stored test or picture of the two article lines. For ICE and ELECTRIC the generated strings read right. - TXT-034: the box pictures are the builder's word; no unit test covers these map lines. Changed lines measure 190 px at most (limit 208). Outside the tickets: `SootopolisCity/scripts.inc:1681` still says "that flying POKéMON". The reviewer noted the Cave of Origin grunt's "One will wake here" can follow the catch (not verified). Not checked: full `make check`, full story check, harness, double-ko, caught/ran/lost in play, `MON_FLED`.
- 2026-12-31, orchestrator: QA's ready recorded for commit 36be59df9f.
- 2026-12-31, the orchestrator: review to complete. QA's ready recorded for commit 36be59df9f.
