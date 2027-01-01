---
id: UI-033
team: ui
owner_team: art
title: The tag-battle party screen gets the hack's cards
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2026-12-31: The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'
size: normal
seen: 1
found_by: The art lead (ui, sprites, animation), round ideas-1
evidence: agents/results/ideas-1/audit/ui-every-screen.md, finding 6 and "Does the look hold?"; agents/results/ideas-1/research/ui-2-look-and-comfort.md, part 1 and part 6, point 2; docs/DESIGN.md, "Look", "Still in Emerald's style"; app/src/monotype/party_grid.c, lines 18 to 22; tests/play/screens.py, its head; agents/results/ideas-1/review-art.md; agents/results/ideas-1/qa-art-and-player-experience.md
depends_on: -
paths: app/src/monotype/party_grid.c, app/src/party_menu.c, app/src/data/party_menu.h, app/dev_scripts/monotype_party_gfx.py, tests/unit/monotype.c, tests/play/screens.py, docs/DESIGN.md
assignee: coder-8
reviewer: merge.reviewer
tests: make -j4; make check -j4; uv run tests/play/smoke.py; sheets of tests/play/screens.py looked at
tokens: 0
---

## What
The hack's look, flat cards in the type's colour, holds on the party cards, the shop, the quest log, the Pokédex header, move learning and the battle boxes. It does not hold on the tag-battle party screen (no type chips; ball and icon drawn over the cards' edges and close against the names; 4 pictures), the PC box (2 pictures), the PokéNav's sub-screens and the credits. docs/DESIGN.md records as still in Emerald's style, among others: the PC's box wallpapers and data panel, the naming screen, the PokéNav's sub-screens, the link and multi-battle party layouts and the Safari health box. The code says the same of the tag battle: the card layout is switched off for the two multi layouts (party_grid.c). The tag battle at the Space Center is on the story path of every run.
Not known: whether the look holds in any type's colour but Water's. All 96 pictures are one Water save, and Water's colour is near the base's blue.
It holds under A, B and C: the tag battle is on the path in each; B and C may add fights beside a partner.
What others do: Emerald Seaglass (Nemo622) redraws everything toward one manner <https://www.pokeharbor.com/2024/08/pokemon-emerald-seaglass/>. By the evening's paper, not yet checked by a second agent, about 12 voices praise it, and the complaints found mark where its one look slips: backgrounds that do not fit the rest (1 voice), grunts and admins that look alike (1), tiles changed unevenly (1).

## Expected outcome
The party screen of a tag battle looks like the six-card party screen, with type chips, in any of the 18 type colours. That is all option A promises: the box, the PokéNav's sub-screens, the naming screen, the Safari health box and the credits stay in Emerald's style, and docs/DESIGN.md goes on saying so for them.

## Proposed change
Three extents.
A, my pick: first, sheets of the screens in two more type colours (Dark and Electric) to see whether the look holds at all. Then the tag-battle party screen redrawn in the six-card look by the script that draws the party screen, with type chips. It changes a recorded state: the tag battle's party layout leaves the list "Still in Emerald's style".
B: A, and the box's side panel in the card look with level, item and moves (also app/src/pokemon_storage_system.c). Not types: UI-004 stays as decided.
C: all four (tag battle, box, PokéNav sub-screens, credits).
Why A: it is the one on the required path, its layout exists already, and the sheets in other colours may show nearer faults that should come first. B is worth it if the proposal on the box is taken. C is the most work for the screens seen least.
Cost: A normal; B hard; C more than twice B.
Risks: the tag layout holds two parties of three, and the partner's cards need a mark of their own; the redrawn art comes from the scripts and is never changed by hand; the layout's positions are in the base's party_menu.c and its data, so the change there stays small and says why.
First: the sheets (an emulator run by the orchestrator, then an inspector); from the story team, whether more fights beside a partner come.

**QA's word on filing (seat qa-release, Dec 31, 2026): ready to be decided on.** The review must-fix is put right and party_grid.c does exclude multi battles. Tell the owner that changing the MULTI layout also changes link and Battle Tower multi battles, which DESIGN lists.

## Accepted when
The tests that fail without the change: in tests/unit/monotype.c the card layout is on for the tag-battle party layouts (today the function that decides it says no for both); and the `choose` sheet of tests/play/screens.py, which already opens the party screen of the tag battle, checks that the cards' tiles stand in all six places and reports a problem on the base's layout. The smoke test never reaches a tag battle and is not this change's test.
Pictures of the tag-battle party screen with the longest names, one fainted Pokémon and one with a status, in four type colours, have been looked at.

## Decided
2027-01-01: complete. On dev with the tenth landing (Jan 1, 2027, merge commit 07fefe21): accepted by its reviewer on its own branch, confirmed whole in the merged state by a second reviewer, found ready by QA at the batch's tip, every check of the push gate passed.


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-art.md.
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2026-12-31, orchestrator: the owner's yes taken back, approved to proposed: "2026-12-31: The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064". Reason: the orchestrator's fault of order: the yes was recorded while the field tests was empty, and the tool holds that field still under a yes. Taken back on the owner's Yes of Dec 31, 2026, only to name the tests; Title, What and Accepted when are as the owner saw them.
- 2026-12-31, the orchestrator: tests set to 'make -j4; make check -j4; uv run tests/play/smoke.py; sheets of tests/play/screens.py looked at' (it was '-').
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2027-01-01, the orchestrator: assignee set to 'coder-8' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, coder-8: built as extent A, commits e04f8afa and f92a2f4d on t/UI-033: the tag battle's two party screens have the six cards; the place mapping, cursor and slide-in moved from party_menu.c to src/monotype/party_grid.c, with its header app/include/monotype_party_grid.h (three declarations; the file is not in the ticket's paths and the moved functions need it). make ok; make check 5838 of 6276 passed, 0 failed; the 5 Party grid tests pass; smoke 55/55; screens.py choose in four types with no problem line. No link battle was run. Seen, not changed: the partner's Pokemon can change gender from one build to the next (the seed holds a ROM address).
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'ui.reviewer' (it was '-').
- 2027-01-01, ui.reviewer: verdict accept for commit f92a2f4d1f9b3ec2d179cdb6489c7c323be03dde: accept, for e04f8afa and f92a2f4d. Monotype 156 of 156; three mutations each fail their test; screens.py choose reports a problem on the old layout. Every Accepted-when line is met; the type colour is written at run time for all 18 types (four looked at). For the orchestrator: the header outside the paths needs its line in the Log; agents/mcp/play/menus.py and agents/mcp/README.md still describe the old one-line screen and the cursor walk must press LEFT on a partner card; link and Battle Tower half-team multi battles change too, as DESIGN.md says.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, orchestrator: the header app/include/monotype_party_grid.h is outside the ticket's paths. It holds only the declarations of the three functions the ticket moves into party_grid.c, which is in the paths; the owner is told of it with the landing.
- 2027-01-01, qa-release: verdict ready for commit 753649e29b53f0bd7a0a42ad12de308edf67011d: QA of the batch at its tip: both tag screens have the six cards; the layout test and screens.py choose fail without the change; pictures in two types look right. Link and Battle Tower multi battles were not run. Report: agents/work/ideas-1/reviews/qa-batch11.md
- 2027-01-01, the orchestrator: reviewer set to 'merge.reviewer' (it was 'ui.reviewer').
- 2027-01-01, merge.reviewer: verdict accept for commit 753649e29b53f0bd7a0a42ad12de308edf67011d: Review of the merged state QA checked (753649e29b): the change its first reviewer accepted is there whole and unaltered; every other hunk on the ticket's paths is another ticket's: unit tests of BAL-037, ANI-037 and ANI-036; in docs/DESIGN.md the merge's line on new Gyms and ANI-036's bullet. No merge between the accepted commit and this one has a combined hunk. Read only; no test was run for this word.
- 2027-01-01, the orchestrator: review to complete. On dev with the tenth landing (Jan 1, 2027, merge commit 07fefe21): accepted by its reviewer on its own branch, confirmed whole in the merged state by a second reviewer, found ready by QA at the batch's tip, every check of the push gate passed.
