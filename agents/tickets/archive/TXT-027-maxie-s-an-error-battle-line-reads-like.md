---
id: TXT-027
team: text
owner_team: player-experience
title: Maxie's 'An error.' battle line reads like an error message
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 3
found_by: the orchestrator
evidence: none
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 20000
---

## What
In the Space Center fight against Maxie (Steven as partner), a player whose type is weak to Ground (FIRE, ELECTRIC,
STEEL and the like) lands a super effective hit and Maxie says: "An error. ELECTRIC types should break against the
land." Three players of round 4 filed it as a debug or garbled error string (electric-average-0-r4f,
fire-average-0-r4f, steel-average-1-r4e). Two of them also filed his last-Pokemon line, "One remains? FIRE types were
never part of the equation!", as the same kind of text. They read the lines as text, not watching Maxie slide in, so a
person at the screen may be less puzzled.

Lines: `app/dev_scripts/monotype_boss_text.py`, lines 232 and 235 (generated: `app/src/monotype/data/boss_text.h`
lines 270 and 275).

## Proposed change
Owner's wording. Suggested for line 232: "A miscalculation. {T} types should break against the land." Leave line 235 as
it is. Then run the script.

## Log
- Dec 27, text lead, round 4: filed.
- Dec 27, coder: line 232 is now "A miscalculation. {T} types should break against the land." (owner's yes).
- Script run, header regenerated; the fit test "a boss's lines during the fight" passed for every type (Monotype tests 120/120).
