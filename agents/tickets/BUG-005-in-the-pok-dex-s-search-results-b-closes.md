---
id: BUG-005
team: bugs
title: In the Pokédex's search results, B closes the whole Pokédex
status: building
needs_owner: no
size: small
seen: 1
found_by: the coder of BUG-004
evidence: app/src/pokedex_plus_hgss.c: the search results run the main list's input handler
tokens: 0
---

## What
After a search, pressing B in the list of results leaves the Pokédex altogether instead of going back to the full list (or to the search page).

## Proposed change
B in the results returns to the full list at the entry it was on. Check first what the base's HGSS Pokédex does on purpose here; a step in tests/play/smoke.py or a unit test for the rule.

## Log
