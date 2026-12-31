---
id: UI-033
team: ui
owner_team: art
title: The tag-battle party screen gets the hack's cards
status: approved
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
assignee: -
reviewer: -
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


## Log
- 2026-12-31, the orchestrator: filed as proposed from ideas-1-art.md.
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
- 2026-12-31, orchestrator: the owner's yes taken back, approved to proposed: "2026-12-31: The owner's reply of Dec 31, 2026 to the question 'How much of the improvements may I build?' was the list: ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064". Reason: the orchestrator's fault of order: the yes was recorded while the field tests was empty, and the tool holds that field still under a yes. Taken back on the owner's Yes of Dec 31, 2026, only to name the tests; Title, What and Accepted when are as the owner saw them.
- 2026-12-31, the orchestrator: tests set to 'make -j4; make check -j4; uv run tests/play/smoke.py; sheets of tests/play/screens.py looked at' (it was '-').
- 2026-12-31, the orchestrator: the owner's yes of 2026-12-31 recorded: "The owner's list of Dec 31, 2026 in reply to 'How much of the improvements may I build?': ANI-036 ANI-037 UI-033 TXT-038 BAL-037 BAL-035 BAL-036 TXT-039 DOC-062 TXT-042 TXT-043 DOC-064. And the owner's 'Yes' of the same evening to: 'May I take your yes back on those eleven tickets, name their tests, and record your yes again with today's date?'"
- 2026-12-31, orchestrator: proposed to approved. the owner's list of Dec 31, 2026
