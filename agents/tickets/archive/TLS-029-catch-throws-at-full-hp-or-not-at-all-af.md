---
id: TLS-029
team: tools
owner_team: engineering
title: `catch` throws at full HP, or not at all after a knock-out, without saying why it did not weaken
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 8
found_by: players, round all54 (first pass)
evidence: agents/mcp/play/wild.py catch (the `safe` and `me['level'] < foe['level'] + 12` conditions); ground-average-2, grass-average-1, water-average-1, ghost-average-2, fairy-average-2, psychic-average-1, electric-average-1, dark-average-2
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 179484
---

## What
Players say the tool 'never weakens' and uses up their Balls on a full-HP Pokemon, or that the next attack knocks it out. `catch` only weakens when the lead has a move that cannot knock out, the lead is less than 12 levels over the wild one and at least half HP; otherwise it goes straight to Balls and the reply does not say so.

## Proposed change
Say in the reply why it did not weaken ('your lead is too strong: `lead` a weaker one', 'no move is safe'). Consider stopping before the first Ball in that case. Check: check_play.py step with a lead 20 levels up.

## Log
- Filed from reports and the code; not run.
- Cause, in `play/wild.py`: (1) `catch` skips weakening when the lead is 12+ levels over the wild one or under half
  HP, or has no attack between a tenth of its max HP and half of what it has left, and said nothing. (2) When a Ball
  came back (Dig, Fly), it passed the turn with its weakest attack even if that could knock the wild one out: the
  likely story of the Diglett in ground-average-2 (read from the code and the report; their save was not replayed).
  (3) A weakening hit that did more than worked out knocked it out without a word.
- Done: the reply has a "Not weakened: why, and what to do" line when Balls went at over half HP and it was not caught;
  a turn is passed only with an attack that leaves it standing, else `catch` stops and says so; a knock-out by
  `catch`'s own attack is named. Step `check_weaken` in `tests/play/check_play.py`: fails on the old `wild.py`.
- Open: it still throws up to `balls` Balls without weakening (not stopping before the first one, which the
  proposal only asked to consider). The damage estimate ignores Abilities, items, stat stages and weather, and works
  Foul Play and Body Press from the wrong stat, so a "safe" hit can still knock out; now said, not prevented.
- Checks: `check_play.py` passed whole (exit 0); the run before it stopped when mGBA itself crashed ("pure virtual
  method called") during a `train` step, unrelated. `check_server.py` passed. No `make`: nothing under `app/`.
