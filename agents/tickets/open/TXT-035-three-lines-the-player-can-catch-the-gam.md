---
id: TXT-035
team: text
owner_team: player-experience
title: Three lines the player can catch the game out on
status: testing
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-31: Heavily recommended: yes [The option's text: "The next session corrects them with its first bug fix. The new story may replace those scenes later." Asked by question card on Dec 31, answered at 16:44 UTC.]
size: small
seen: 2
found_by: The orchestrator, Dec 31, after the audit's end: the trial, four documents, and the faults of the game that the idea round confirmed
evidence: agents/work/ideas-1/audit/text-1-story-words.md, confirmed by the round's first checker (agents/work/ideas-1/checks.md)
depends_on: -
paths: app/dev_scripts/monotype_boss_text.py, app/src/monotype/data/story_lines.h, app/data/maps/CaveOfOrigin_1F/scripts.inc
assignee: coder-3
reviewer: code-reviewer
tests: python3 app/dev_scripts/monotype_boss_text.py; make check -j4 TESTS=Monotype
tokens: 0
---

## What
1. The mentor in the Totem Den says "Once you're CHAMPION, the GYM LEADERS give them [Bottle Caps] for rematches": rematches and their caps
   begin at the 8th Badge (RustboroCity_Gym/scripts.inc:6, monotype_trials.inc:431).
2. "A ICE-type TRAINER, are you?" and "Now a ELECTRIC type has to think twice": the article is wrong for Ice and Electric in Fallarbor and in
   the quest of the off-type move (six cases of type and foe).
3. A grunt in the Cave of Origin says "This cave woke the big ones once": in this story they woke in the Magma Hideout and the Seafloor Cavern.

## Expected outcome
The three lines are true and correct for every type.

## Proposed change
"With all eight BADGES, the GYM LEADERS give them for rematches…"; "Only {T} types, is it?"; "Now {W} types have to think twice."; "This cave is
where the big ones belong. One will wake here, and this time we'll be ready!" Which file each generated line lands in is looked up first; the
path of the generated file above is a guess of the orchestrator and is put right by whoever approves this.

## Accepted when
- The generated files are written by their script, and the width tests pass.
- Both lines with an article read right for ICE and ELECTRIC (a test or a picture of each).

## Decided


## Log
- 2026-12-31, the orchestrator: filed as proposed from dec31-after-the-audit-d.md.
- 2026-12-31, orchestrator: needs_owner set to 'yes' (it was 'no').
- 2026-12-31, orchestrator: the owner's yes of 2026-12-31 recorded: "Heavily recommended: yes [The option's text: "The next session corrects them with its first bug fix. The new story may replace those scenes later." Asked by question card on Dec 31, answered at 16:44 UTC.]"
- 2026-12-31, orchestrator: proposed to approved. the owner's yes of Dec 31, 16:44 UTC
- 2026-12-31, orchestrator: The generated file in paths (app/src/monotype/data/story_lines.h) does not exist; the script writes these lines to app/src/monotype/data/boss_text.h, as the ticket's own text expected might be. The owner's yes is to the three lines, so nothing is asked again: the merge takes that file in with --also and says so here.
- 2026-12-31, the orchestrator: assignee set to 'coder-3' (it was '-').
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, coder-3: Changed the Den mentor's, Fallarbor's, the off-type quest's and the Cave of Origin grunt's lines in monotype_boss_text.py and regenerated; build and Monotype tests (157/157) pass; lines not seen on screen; boss_text.h taken with --also. Commit d3dc2636 on t/TXT-035.
- 2026-12-31, orchestrator: implementing to testing.
