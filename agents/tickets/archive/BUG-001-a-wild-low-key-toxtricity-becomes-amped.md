---
id: BUG-001
team: bugs
owner_team: engineering
title: A wild Low Key Toxtricity becomes Amped once caught
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: players, third fleet
evidence: the players' reports of Dec 24 (agents/results/agent_reports.md)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 116088
---

## What
The form changes on catching.

## Proposed change
Keep the wild form's nature rule when the Pokémon is made.

## Log
- Cause: not the wild lists and not the nature. The Toxtricity was made Low Key correctly; the base's species data gave
  Low Key (and its Gigantamax) the Amped form change table, whose end-of-battle and fainting rows turn it into Amped.
  It happened to any Low Key Toxtricity in the party after any battle, not only on catching. The proposed change was
  therefore not needed.
- Change: the two entries in `gen_8_families.h` use `sToxtricityLowKeyFormChangeTable`; a test in
  `tests/unit/monotype.c` that failed before the fix (849 = Amped, expected 1213 = Low Key).
- Checks: `make -j4` ok; `make check -j4 TESTS="test/monotype.c"` 58/58; `tests/play/smoke.py` 54/54. Full
  `make check` and the story check not run (left to the batch).
- Other species: a sweep of every form's end-of-battle and fainting rows found the same shape only in Alcremie (every
  other Sweet and cream reverts to Strawberry Vanilla). Not changed: the game gives no Sweets. The rest revert
  battle-only forms, as they should.
- Not done: a Low Key already turned Amped in a save stays Amped.
