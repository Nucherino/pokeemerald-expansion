---
id: BAL-050
team: balance
owner_team: balance
title: A retyped Pokemon learns the TMs and HMs of its new type, and items that go by the holder's type work for it
status: approved
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: Also make sure any changed pokemon types also changes the TM/HMs they can learn and how type specific held items work. [the owner's own words, Jan 1, 2027, about 18:00 UTC]
size: small
seen: 1
found_by: orchestrator
evidence: -
depends_on: -
paths: app/src/data/pokemon/all_learnables.json, app/src/data/pokemon/special_movesets.json, app/src/monotype/, tests/unit/monotype/, docs/DESIGN.md
assignee: -
reviewer: -
tests: make check -j4 TESTS="Monotype"
tokens: 0
---

## What
The owner, Jan 1, 2027: 'Also make sure any changed pokemon types also changes the TM/HMs they can learn and how type specific held items work.' The variety tickets (BAL-038 to BAL-046) give second types to catchable species, retype nine and add four; each got two attacks of its new type by level. Whether its list of teachable moves (app/src/data/pokemon/all_learnables.json, from which teachable_learnsets.h is made at build) follows the new type, and whether every item or rule that looks at the holder's type (for example Black Sludge, the type's seal or plate if the hack has one, the Gym TM and exchange rules, the monotype rule itself) treats the new type rightly, has not been looked at.

## Expected outcome


## Proposed change
Step 1, an analyst's list (no game change): every species the variety tickets retyped, with the TMs, HMs and tutor moves of its new type it cannot learn today, and every place in the game's code and the hack's that reads a holder's or a Pokemon's type for an item or a rule, with whether the retyped species is handled. Step 2, built from that list: the teachable moves of the new type are added in all_learnables.json by one stated rule (the list names it and the exceptions), any type-keyed item or rule that misses a retyped species is put right, and a test in tests/unit/monotype/ holds both.

## Accepted when
For every retyped species a test shows it can be taught the TMs and HMs of its new type that the rule names; for each item or rule that goes by type a test shows a retyped holder gets its effect. The list of what was added is in the ticket's Log for the owner to read.

## Decided


## Log
- 2027-01-01, the orchestrator: section 'What' written.
- 2027-01-01, the orchestrator: section 'Proposed change' written.
- 2027-01-01, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: paths set to 'app/src/data/pokemon/all_learnables.json, app/src/data/pokemon/special_movesets.json, app/src/monotype/, tests/unit/monotype/, docs/DESIGN.md' (it was '-').
- 2027-01-01, the orchestrator: tests set to 'make check -j4 TESTS="Monotype"' (it was '-').
- 2027-01-01, the orchestrator: needs_owner set to 'yes' (it was 'no').
- 2027-01-01, the orchestrator: discovered to analyzed.
- 2027-01-01, the orchestrator: analyzed to proposed.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "Also make sure any changed pokemon types also changes the TM/HMs they can learn and how type specific held items work. [the owner's own words, Jan 1, 2027, about 18:00 UTC]"
- 2027-01-01, the orchestrator: proposed to approved.
