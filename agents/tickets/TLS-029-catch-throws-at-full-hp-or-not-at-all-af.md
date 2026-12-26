---
id: TLS-029
team: tools
title: `catch` throws at full HP, or not at all after a knock-out, without saying why it did not weaken
status: building
needs_owner: no
size: normal
seen: 8
found_by: players, round all54 (first pass)
evidence: agents/mcp/play/wild.py catch (the `safe` and `me['level'] < foe['level'] + 12` conditions); ground-average-2, grass-average-1, water-average-1, ghost-average-2, fairy-average-2, psychic-average-1, electric-average-1, dark-average-2
tokens: 0
---

## What
Players say the tool 'never weakens' and uses up their Balls on a full-HP Pokemon, or that the next attack knocks it out. `catch` only weakens when the lead has a move that cannot knock out, the lead is less than 12 levels over the wild one and at least half HP; otherwise it goes straight to Balls and the reply does not say so.

## Proposed change
Say in the reply why it did not weaken ('your lead is too strong: `lead` a weaker one', 'no move is safe'). Consider stopping before the first Ball in that case. Check: check_play.py step with a lead 20 levels up.

## Log
- Filed from reports and the code; not run.
