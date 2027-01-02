---
id: TLS-305
team: tools
owner_team: engineering
title: The reach test counts a sold held item on a trade evolution as a way
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: balance.reviewer
evidence: -
depends_on: -
paths: tests/unit/monotype/shops.c
assignee: coder-91
reviewer: -
tests: make check -j4 TESTS="test/monotype/shops.c", make check -j4
tokens: 0
---

## What
tests/unit/monotype.c, CountStuckEvolutions: an EVO_TRADE way with a held item counts as met when the item is sold, although no trade is possible in this game. A pick whose only way is to trade holding an item would pass wrongly. The reviewer of BAL-037 saw no such pick and did not scan for one.

## Expected outcome
A trade never counts as a way: a pick whose only way is a trade, with or without a held item, fails the test.

## Proposed change
Confirmed in the test; no pick passes wrongly today. The test is in tests/unit/monotype/shops.c (not tests/unit/monotype.c), CountStuckEvolutions, lines 111 to 165. An EVO_TRADE way with IF_HOLD_ITEM takes the item at line 140, and line 155 counts it as met when the item is sold. A plain EVO_TRADE with no item is skipped at line 147 and never counted. All 16 EVO_TRADE entries with a held item in app/src/data/pokemon/species_info/ also have an EVO_ITEM way with the same item to the same target, so the count stays 0.

1. After the check at lines 134 to 135 add:
    if (way->method == EVO_TRADE) // no trade can be made: never a way
    {
        needs = TRUE;
        continue;
    }
2. Lines 147 to 148 become, so that a way that needs nothing counts beside a trade way:
    if (item == ITEM_NONE && partner == SPECIES_NONE && !otherType)
    {
        met = TRUE;
        continue;
    }
3. So that a made-up list can be tried, move the body into CountStuckWays(const struct Evolution *evolutions, enum Species species, enum Type type, u32 depth); CountStuckEvolutions calls it with GetSpeciesEvolutions(species), and the recursion (line 162) still calls CountStuckEvolutions (declare it first).

## Accepted when
A new test in tests/unit/monotype/shops.c, "Monotype: a trade is never a way to evolve", calls CountStuckWays(list, SPECIES_ONIX, TYPE_STEEL, 0) on three made-up lists, each ending {EVOLUTIONS_END}, with static const struct EvolutionParam sCoat[] = {{IF_HOLD_ITEM, ITEM_METAL_COAT}, {CONDITIONS_END}}:
{EVO_TRADE, 0, SPECIES_STEELIX, sCoat} expects 1;
{EVO_TRADE, 0, SPECIES_STEELIX} expects 1;
{EVO_TRADE, 0, SPECIES_STEELIX, sCoat} and {EVO_ITEM, ITEM_METAL_COAT, SPECIES_STEELIX} expects 0.
The first two give 0 with the old rule. The test "every evolution of a pick that needs an item or a partner can be had" still passes.

## Decided


## Log
- 2027-01-01, the orchestrator: section 'What' written.
- 2027-01-01, the orchestrator: section 'Proposed change' written.
- 2027-01-01, the orchestrator: section 'Expected outcome' written.
- 2027-01-01, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: paths set to 'tests/unit/monotype/shops.c' (it was '-').
- 2027-01-01, the orchestrator: tests set to 'make check -j4 TESTS="test/monotype/shops.c", make check -j4' (it was '-').
- 2027-01-01, the orchestrator: discovered to analyzed.
- 2027-01-01, the orchestrator: analyzed to proposed.
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-02, the orchestrator: assignee set to 'coder-91' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
