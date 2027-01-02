---
id: TXT-055
team: text
owner_team: player-experience
title: Nothing in the game says how Milcery evolves: the Sweet held and a spin in place, and not in the morning
status: complete
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-02: Keep the spin and say how (the usual practice: the base mechanic with a hint)
size: small
seen: 1
found_by: balance.reviewer-41
evidence: the review of BAL-047 at 3daee4b1: EVO_SPIN with the Sweet held; no Strawberry form has a morning condition; the item's text is 'When held by Milcery, it's happy'
depends_on: -
paths: app/src/data/items.h, tests/unit/monotype/shops.c
assignee: coder-70
reviewer: text.reviewer-17
tests: make -j4; make check -j4 TESTS="Monotype"; the base test of item descriptions; python3 tests/evidence_check.py
tokens: 0
---

## What
BAL-047 put the Strawberry Sweet into the shop. Milcery evolves only while it holds the Sweet and the player spins in place, and no Strawberry form has a condition for the morning. Nothing in the game says so: the item's text is 'Strawberry-shaped sweet. When held by Milcery, it's happy.' A player who does not know the trick buys the Sweet and is stuck.

## Expected outcome
A player who reads the Sweet's text in the shop or the Bag knows what to do: let Milcery hold it, spin around, and not in the morning.

## Proposed change
The Strawberry Sweet's description in app/src/data/items.h says how, in the three lines the box has, for example 'Let Milcery hold it / and spin around, but / not in the morning.' The builder checks the evolution's conditions in the species' data first and words the line so that it is true (which times of day work; whether a short spin is enough at each). The evolution itself is not changed. A comment says why the base's text was changed. The other six Sweets are not sold and keep their text.

## Accepted when
The text fits the description box of the Bag and of the shop (the base's test of item descriptions passes, and a picture of each box was looked at by an inspector); what it says is true of the evolution's conditions as the species' data has them; Monotype tests pass; the evidence check ends with '0 changed or missing'.

## Decided
2027-01-02: complete. Landed on dev with the seventeenth landing (19 checks here and five story parts on check machines, five guards' words from a second party); QA's ready and the reviewer's accept are on the ticket.


## Log
- 2027-01-02, the orchestrator: section 'What' written.
- 2027-01-02, the orchestrator: section 'Expected outcome' written.
- 2027-01-02, the orchestrator: section 'Proposed change' written.
- 2027-01-02, the orchestrator: section 'Accepted when' written.
- 2027-01-02, the orchestrator: paths set to 'app/src/data/items.h, tests/unit/monotype/shops.c' (it was '-').
- 2027-01-02, the orchestrator: tests set to 'make -j4; make check -j4 TESTS="Monotype"; the base test of item descriptions; python3 tests/evidence_check.py' (it was '-').
- 2027-01-02, orchestrator: discovered to analyzed.
- 2027-01-02, orchestrator: analyzed to proposed.
- 2027-01-02, the orchestrator: the owner's yes of 2027-01-02 recorded: "Keep the spin and say how (the usual practice: the base mechanic with a hint)"
- 2027-01-02, orchestrator: proposed to approved. The owner's answer of Jan 2, 2027, about 08:00 UTC (ledger).
- 2027-01-02, the orchestrator: assignee set to 'coder-70' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
- 2027-01-02, coder-70: Built in a worktree of its own (37b3eab2, cherry-picked). The text: 'Let Milcery hold / it and spin around, / not in the morning.' (83, 97 and 97 px of 102; the draft's second line was 105). The conditions as the data has them, Sweet held: by day (10 to 19) and by night (20 to 6) a spin under 10 seconds evolves it (the form depends on direction and length), and one of 10 seconds or more does nothing; in the evening hour (19 to 20) only a spin of 10 seconds or more does; in the morning (6 to 10) nothing does. make ok; Monotype tests 192 of 192; the base's test that item descriptions fit passes; evidence check 0 changed; docs check clean. Pictures of the shop's and the Bag's box taken. Not done: no new test in shops.c; no spin played in the game.
- 2027-01-02, art.visual-qa: Pictures of the Bag's and the shop's box at the builder's commit: no fault. Bag: 'Let Milcery hold / it and spin around, / not in the morning.'; shop: 'Let Milcery hold it and / spin around, not in the / morning.'; every word whole and clear of the frame; name and price whole. Sure.
- 2027-01-02, the orchestrator: reviewer set to 'text.reviewer-17' (it was '-').
- 2027-01-02, text.reviewer-17: verdict fix for commit fb4fda21deeb8173b2cbf2e8c5df3aea4bbde998: First read at fb4fda21: the text can stay; fix the comment (not must-fix): it said nothing else in the game says how Milcery evolves, but the Pokédex's evolution page prints the spin, the held Sweet and the time of day. The builder's table of conditions is right; the clock is the real one, so every time of day occurs; following the text gets nothing from 19:00 to 19:59 with a short spin, or with about 9 seconds or more by day or night; 'spin around' is adequate (turn in place; walking resets it). The base's test checks each line's width against 102 px, not the number of lines (three, by reading). The orchestrator changed the comment to the reviewer's words at d895d7cbf2df9f5afa3f7cac3553dfee8fa657bd; nothing else.
- 2027-01-02, text.reviewer-17: verdict accept for commit d895d7cbf2df9f5afa3f7cac3553dfee8fa657bd: Second read at d895d7cb: accept. items.h differs from fb4fda21 by the one comment line, now accurate.
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, qa-release: verdict ready for commit df8628db233ee151e486784d74ff1dea2384edbe: Ready. The text is true to the species' data; the base's test that item descriptions fit passes (1 of 1). It is silent on 19:00 to 20:00, when only a spin of 10 seconds or more evolves. In a checkout of its own at df8628db: make ok (ROM sha1 db867522, equal to the main checkout's); Monotype tests 192 of 192; smoke 55 of 55 four times, 0 of 54 fled; check_server, check_play, check_harness, double-KO check pass; docs, evidence, config, reference and ticket checks clean; tools_check 275 with only the expected failure (the six play jobs).
- 2027-01-02, orchestrator: review to complete. Landed on dev with the seventeenth landing (19 checks here and five story parts on check machines, five guards' words from a second party); QA's ready and the reviewer's accept are on the ticket.
