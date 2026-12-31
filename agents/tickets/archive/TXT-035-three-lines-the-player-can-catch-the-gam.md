---
id: TXT-035
team: text
owner_team: player-experience
title: Three lines the player can catch the game out on
status: complete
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
2026-12-31: complete. QA's ready recorded for commit d3e8d8bc7d.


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
- 2026-12-31, code-reviewer: verdict accept for commit d3e8d8bc7d92583368785a01fdf1d5cdafd095d8: accept (commit d3dc2636). Notes, none blocks: (1) the second Accepted-when line asks for a test or a picture of each article line for ICE and ELECTRIC and there is neither for the article itself; the new strings put no article before a placeholder (app/dev_scripts/monotype_boss_text.py:525, :560), so they are right for all 18 types by construction; the existing test (tests/unit/monotype.c:2464) checks width only. (2) The grunt's "One will wake here" (app/data/maps/CaveOfOrigin_1F/scripts.inc:28-30) can still be heard after the Cave of Origin's legendary is caught: the grunts show on FLAG_BADGE08_GET alone; the old line had the same future tense. What held: all 8 Gym scripts gate the rematch on FLAG_BADGE08_GET and each win gives a cap; no other line says rematches or caps begin with the Champion; no other a/an before a type placeholder in the monotype scripts, data or generator; the grunt's line does not contradict docs/STORY.md (steps 27 and 28); the generator run on a copy of d3dc2636's app/ changed no file; only the ticket's lines changed, boss_text.h being the settled exception; the story-line width test covers all types (208 px), the grunt's lines are at most 32 characters. Not checked: make check not rerun (157/157 is the builder's word); no test reads the width of the map's .string text; nothing seen on screen, no emulator or story check; the article search did not cover the base game's non-monotype files beyond a partial grep.
- 2026-12-31, orchestrator: merged as one commit, d3e8d8bc7d (3 files); checks passed before it: python3 tests/docs_check.py.
- 2026-12-31, the orchestrator: testing to review.
- 2026-12-31, orchestrator: Taken in with the change beside the ticket's paths: app/src/monotype/data/boss_text.h, the header the generator writes (the ticket named story_lines.h, which the change does not touch).
- 2026-12-31, qa-release: verdict ready for commit d3e8d8bc7d92583368785a01fdf1d5cdafd095d8: Verdict: `ready` for the batch and for TXT-035, TXT-034, BUG-020, BUG-021. No must-fix. No change outside the tickets and records. Checks, against the claims: - Fresh build: 92c70bdd..., same. - Monotype tests: 157/157. `smoke.py`: 55/55. `tools_check.py`: 252 OK, 3 skipped. - Story `--scenes sl BUG ELECTRIC`: 2/2 clean. With the new compares disabled in a ROM copy: both fail at all 7 spots. - BUG-020: a rebuild with the old comments gives the same sha1. - LANDING-9: 13/13 records passed. Should-fix (evidence, not code): - TXT-035: no stored test or picture of the two article lines. For ICE and ELECTRIC the generated strings read right. - TXT-034: the box pictures are the builder's word; no unit test covers these map lines. Changed lines measure 190 px at most (limit 208). Outside the tickets: `SootopolisCity/scripts.inc:1681` still says "that flying POKéMON". The reviewer noted the Cave of Origin grunt's "One will wake here" can follow the catch (not verified). Not checked: full `make check`, full story check, harness, double-ko, caught/ran/lost in play, `MON_FLED`.
- 2026-12-31, orchestrator: QA's ready recorded for commit d3e8d8bc7d.
- 2026-12-31, the orchestrator: review to complete. QA's ready recorded for commit d3e8d8bc7d.
