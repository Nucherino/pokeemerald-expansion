---
id: BUG-005
team: bugs
owner_team: engineering
title: In the Pokédex's search results, B closes the whole Pokédex
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: the coder of BUG-004
evidence: app/src/pokedex_plus_hgss.c: the search results run the main list's input handler
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 146974
---

## What
After a search, pressing B in the list of results leaves the Pokédex altogether instead of going back to the full list (or to the search page).

## Proposed change
B in the results returns to the full list at the entry it was on. Check first what the base's HGSS Pokédex does on purpose here; a step in tests/play/smoke.py or a unit test for the rule.

## Log

- Cause: the base's, not on purpose. Its HGSS Pokédex file had its own handler for the search results; when the
  expansion merged the Pokédex files (#9518) `TryOpenPokedexPage_HGSS` gave both pages the full list's. So in the
  results B closed the Pokédex, A led back from a result's page to the full list, and START opened a menu cut off at
  the bottom with no cursor.
- Fix: the results get `Task_HandleSearchResultsInput` again. B goes to the full list at the entry it was on (what
  that handler does), and R still buzzes there.
- Checks: a new game in `tests/play/smoke.py` (fails without the fix), smoke 55/55, `test/monotype.c` 66/66,
  `docs_check.py` 0 missing, build without warnings. Before and after pictures of B and A looked at; the five rows
  of the results' START menu, R and SELECT checked by which screen task runs after them.
- Not run: the full `make check`, the story check; the search results with the other Pokédex style (HGSS is the one
  built).
