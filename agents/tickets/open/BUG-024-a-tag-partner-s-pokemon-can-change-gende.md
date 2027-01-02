---
id: BUG-024
team: bugs
owner_team: engineering
title: A tag partner's Pokemon can change gender from one build to the next
status: implementing
resume: -
priority: normal
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: coder-8
evidence: -
depends_on: -
paths: app/src/trainer_util.c, tests/unit/monotype/bosses.c
assignee: coder-87
reviewer: -
tests: make check -j4, uv run tests/play/smoke.py, uv run tests/play/story_check.py -j 4
tokens: 0
---

## What
Steven's Skarmory and Aggron showed another gender mark in two builds' pictures, seen while building UI-033. From the code: MakePartnerGenerator (app/src/trainer_util.c) seeds from a CRC of a struct that holds a ROM address, so the seed moves when the ROM's layout does. Read from the code and two builds' pictures; no fight's result was compared.

## Expected outcome
Steven's Pokemon have the same genders in every build, whatever else moved in the ROM.

## Proposed change
Confirmed in the code. Partner teams are built by FillPresetPartnerParty (app/src/battle_partner.c, lines 55 to 63). MakePartnerGenerator (app/src/trainer_util.c, lines 117 to 129) takes Crc32B over the whole struct Trainer (line 126) and seeds the random state with it (line 128). That struct holds the pointer `party` (app/include/data.h, line 130): a ROM address, which moves when the ROM's layout does. Each Pokemon's gender is the low byte of the next random number (trainer_util.c, lines 135 to 137), so Skarmory and Aggron (50 percent female; Metang has no gender) can differ between builds. The STEVEN_OTID override (battle_partner.c, line 59) sets only the OT id, not the seed. Nature, IVs and ability do not move: nature and IVs are set in the party file, and with B_TRAINER_MON_RANDOM_ABILITY 0 a Pokemon takes its first ability.

Fix, as BUG-018 did in GeneratePartySeed (trainer_util.c, lines 14 to 24). In MakePartnerGenerator replace line 126 with:
    struct Trainer copy;
    memcpy(&copy, partner, sizeof(copy));
    copy.party = NULL; // Monotype (BUG-024): where the team lies in the ROM is no part of the seed
    otID = Crc32B((const u8 *)&copy, sizeof(copy));
Nothing else changes. Steven's team is rolled once more by this change and then stays.

## Accepted when
A new test in tests/unit/monotype/bosses.c, beside the BUG-018 one, fails without the fix and passes with it: "Monotype: a tag partner's team is rolled the same wherever the team lies in the ROM (BUG-024)". It copies GetTrainerStructFromId(TRAINER_PARTNER(PARTNER_STEVEN)) into two struct Trainer, points their `party` at two different static arrays, calls MakePartnerGenerator on each and expects the two localRngState to be equal (memcmp). make check -j4, the smoke test and the story check pass.

## Decided


## Log
- 2027-01-01, the orchestrator: section 'What' written.
- 2027-01-01, the orchestrator: section 'Proposed change' written.
- 2027-01-01, the orchestrator: section 'Expected outcome' written.
- 2027-01-01, the orchestrator: section 'Accepted when' written.
- 2027-01-01, the orchestrator: paths set to 'app/src/trainer_util.c, tests/unit/monotype/bosses.c' (it was '-').
- 2027-01-01, the orchestrator: tests set to 'make check -j4, uv run tests/play/smoke.py, uv run tests/play/story_check.py -j 4' (it was '-').
- 2027-01-01, the orchestrator: discovered to analyzed.
- 2027-01-01, the orchestrator: analyzed to proposed.
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-02, the orchestrator: assignee set to 'coder-87' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
