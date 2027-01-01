---
id: TXT-039
team: text
owner_team: player-experience
title: Before a chapter is written: a writer's page of the voices as they are, and a script that lists Emerald's lines left around a rewritten scene
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-31: The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064
size: normal
seen: 1
found_by: The player-experience lead (text), round ideas-1
evidence: agents/results/ideas-1/audit/text-1-story-words.md, the table of voices, findings 7 to 10 and the ten points a writer must know first, read with its part of agents/results/ideas-1/checks.md; the review, agents/results/ideas-1/review-player-experience.md (until the round ends agents/results/ideas-1/review-player-experience.md); looked up for this correction: app/data/text/match_call.inc lines 2315 and 2330, the paths of TXT-034; agents/results/ideas-1/research/text-writing.md, findings 1, 4 and 6; agents/results/ideas-1/research/owner-retention-and-two-hoenn-hacks.md, parts 1.3 and 6 (P1.4); agents/results/ideas-1/qa-art-and-player-experience.md
depends_on: -
paths: agents/teams/text-voices.md, agents/teams/text.md, agents/teams/base_lines.py, tests/tools_check.py, docs/WORKFLOWS.md
assignee: coder-2
reviewer: code-reviewer-3
tests: python3 tests/tools_check.py; python3 tests/docs_check.py
tokens: 0
---

## What
What is missing. The hack's new scenes carry the story and were quoted with praise by a few of round 4's AI players (Maxie's speech in 4 games, Archie's in 2, by narrow word match). Beside them stand Emerald's own lines in another register, and lines that the new story made untrue: the lines about a green Pokémon that TXT-034 corrects were all of this kind. The audit found by search, not by a full reading, Emerald lines that cackle beside a rewritten sober speech at three villain call sites (the checker corrects one attribution: Fufufu is Archie's at Mt. Pyre, It will be savage is Maxie's), Archie, Wallace and Birch each in two registers, Steven with one new line, and all nine hack-written opening lines of the three admins beginning with a laugh and naming no motive. What a writer must know about the box (two lines of about 34 characters, a press for each line past the second, one box in a fight, a 1,000-byte buffer, which mentor boxes must stand alone) exists only in that audit paper.

Why it matters now. The three directions rewrite at the least 13, 19 or 72 scenes, and the owner is shown a few lines of sample dialogue for each before choosing. Without one page each writer learns the box and the voices anew, and every rewritten scene can leave lines of the old story around it.

What other hacks do, and what players say. The owner's paper asks for voice sheets, notes on continuity and a proofreading pass, and reports two single players who stopped: one over a familiar Pokémon replaced without a reason, one over Hoenn's people written out of character. Gaia's second half was found weaker in its small lines and its developer said they had tired of writing so many (seen through search, a few voices). A darker tone told by people in their own words is advised by one maker's post and a few reviews; the checker calls that base thin.

Monotype and the 18 types. The page says for each kind of line whether it is written once, three times (ahead, even, behind) or 18 times, so a writer sees what a new line costs before writing it. It also holds the audit's count that 58 of 60 boss lines before a fight and 100 of 122 lines during one say the type in the same shape (the reviewer did not count these again), with the rule that follows for new bosses: the type is named once a boss, where it matters. It changes no line of today's game, and it serves A, B and C alike.

Related and not the same: DOC-052 asks for a brief of the player-experience team's seats after a play test; this is a page for whoever writes lines.

## Expected outcome
Whoever writes for the next version starts from one page and one list: how each person speaks today with two lines as proof, what is open about them and waits for the owner's direction, what a box holds, what a line costs in versions, and for each scene to be rewritten the Emerald lines that stand in the same map and in the calls and shared scripts that speak of the same thing. No second batch of green lines.

## Proposed change
Two pieces, neither of which changes the game; both now stand in the paths, which the first version left out.

First, the page agents/teams/text-voices.md, linked from the text team's brief: the voices as the audit recorded them, with the checker's corrections; the ten points on the box; the cost of a line in versions; the count of boxes of today's longest scenes as a measure, not a limit (the two speeches players praised are also the two longest, 12 boxes each, so the evidence speaks for no hard limit); and a short list headed open, for the owner: what the admins want, which Archie stays, whether the mentors' comedy sits beside a darker last act. The brief gets the rule that the page changes in the same commit as a change to a voice.

Second, the script agents/teams/base_lines.py, which only reads. It answers the review's two questions this way. Which lines the hack did not write: this checkout has no history of the base project and no tag for it, so the script is given a folder with the base project at the version the hack is frozen on (the orchestrator fetches it once; app/README.md names the project); a text whose label and words are the same there is Emerald's, every other is the hack's. Without that folder it prints every text of the map and says that it could not tell them apart. Which phone calls belong to a scene: nothing ties a call to a map, so the script has a second mode that takes words (green, a name, a place) and prints every text of the match calls and the shared scripts that holds one of them.

Not part of this ticket: the full reading of Emerald's people, signs and trainers on the story's way, which neither audit reached. It needs one reading agent with that list and so the owner's yes for its cost; it is asked in my report.

Other ways: leave it to each ticket's reviewer (that is how the green lines stayed), or rewrite every Emerald line on the story's way (that is direction C's size, whatever direction is chosen). Cost: one writer of documents and one small tool ticket. Risk: a page nobody keeps current. First: nothing; TXT-034 need not land first, since the script is tried on the state before it.

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** Review must-fixes are put right and the voice figures hold. Condition: file it with needs_owner: yes, not no. It adds a step to tests/tools_check.py and a rule to the text brief, and CLAUDE.md makes rule and check changes wait for the owner.

## Accepted when
- The page exists, each voice has two lines quoted with their file, and a reviewer who did not write it finds every statement in the audit or the files.
- tests/tools_check.py fails when the script, run on a made-up map folder beside a made-up base folder, does not mark the changed text as the hack's and the unchanged one as Emerald's. It fails today: there is no script.
- Run on the three map folders of TXT-034 (Sootopolis City, Mt. Pyre's summit, Fortree City) as they stood before that ticket, it prints each line the ticket had to change there as Emerald's; run with the word green it prints the rival's two calls in app/data/text/match_call.inc.
- Its command stands in docs/WORKFLOWS.md, and the documents check passes.

## Decided
2027-01-01: complete. On dev with the tenth landing (Jan 1, 2027, merge commit 07fefe21): accepted by its reviewer, found ready by QA at the batch's tip, every check of the push gate passed.


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-player-experience.md.
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2026-12-31, the orchestrator: assignee set to 'coder-2' (it was '-').
- 2026-12-31, orchestrator: approved to implementing.
- 2026-12-31, coder-2: built on t/TXT-039 as 41dde966: agents/teams/text-voices.md (rival, family, Birch, villains, grunts, Wallace, Steven, 8 Leaders, the League's four, 18 mentors, six other rows; 100 quoted lines found by script; the audit's praise counts left off because not counted again), linked from text.md; agents/teams/base_lines.py with a case in tools_check and its command in WORKFLOWS. The script on three maps with --base: SootopolisCity 43 of Emerald's and 7 of the hack's, MtPyre_Summit 22 and 3, LilycoveCity 36 and 18. tools_check 255 tests (4 skipped), docs_check 0 missing, check_config 0 faults, the orchestrator's tests 984. No build.
- 2026-12-31, orchestrator: implementing to testing.
- 2026-12-31, the orchestrator: reviewer set to 'code-reviewer-3' (it was '-').
- 2026-12-31, code-reviewer-3: verdict fix for commit 41dde966db819a10222443537b3a4cc7eab6cd6c: fix. Must-fix: text-voices.md line 184 states 'a second arc after Juan, with the dismissed admins as villains' as settled; the owner set that arc aside the same evening, so only 'direction B' stays. Should-fix: lines 44 to 48, the cackle list reads as complete though Emerald's Fufufu also stands around Archie's rewritten speech in SeafloorCavern_Room9; line 55 cuts a quote in mid-sentence; base_lines.py line 87 calls every text the hack's when the base lacks the map, without a word; the tools_check case near line 2570 would pass if the 'named elsewhere' part were lost. Held: all quotes found, attributions and both corrections (Maxie's Fufufu at Mt. Chimney and the Space Center), the box and cost claims, the script's marks on 87 texts, no writes, standard library only; tools_check and docs_check clean.
- 2026-12-31, orchestrator: testing to implementing. the reviewer's must-fix point
- 2026-12-31, coder-2: second commit 018c032e on t/TXT-039: the page says only that direction B was chosen and that its story is open, the questions stay questions; the cackle list says 'for example' and names the Seafloor Cavern; the cut quote is marked; base_lines.py says when the base has no such map, with a case for it; the tools_check case fails when the named-elsewhere part is taken out (tried). tools_check 256 tests, 4 skipped; docs_check clean; check_config 0 faults.
- 2026-12-31, orchestrator: implementing to testing.
- 2026-12-31, code-reviewer-3: verdict accept for commit 018c032e6e689e89705684b67368c0f32975db81: accept for 018c032e, nothing left to fix. The page no longer states the set-aside arc and decides nothing that is the owner's; the cackle list, the cut quote and the tools_check case are put right; the Totem Den is named as missing from the base; tools_check 256 tests (4 skipped), docs_check clean. Note only: with an incomplete base folder the script also calls one of Emerald's maps new.
- 2026-12-31, orchestrator: testing to review. the reviewer accepted 018c032e; it waits for QA with its batch
- 2027-01-01, qa-release: verdict ready for commit 5d3430c91a0303080e16f25e7802a43552a73856: ready, in a checkout of its own at the batch's commit 5d3430c9 (on dev d09b3cd7): build ok; make check 5835 passed, 0 failed, 18 known failing, 18 assumptions failed, 393 to do; docs_check and tools_check clean; smoke 55 of 55; the lab's scene of the story check for Fire and Water 2 of 2. Not run: the whole story check, which is the landing's. The report of the batch's QA holds each ticket's own points.
- 2027-01-01, the orchestrator: review to complete. On dev with the tenth landing (Jan 1, 2027, merge commit 07fefe21): accepted by its reviewer, found ready by QA at the batch's tip, every check of the push gate passed.
