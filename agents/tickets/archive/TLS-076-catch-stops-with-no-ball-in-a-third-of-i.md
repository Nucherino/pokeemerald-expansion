---
id: TLS-076
team: tools
owner_team: engineering
title: catch stops with no Ball in a third of its calls, and the player must switch or override by hand
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: normal
seen: 126
found_by: tools-lead
evidence: r4 (126 games), see What and below
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 131649
---

## What
Since TLS-057 and TLS-069, `catch` throws no Ball while the wild Pokemon is over half HP and cannot be weakened safely. In round 4 this was the answer to 2,035 of 5,936 `catch` calls (34%), in all 126 games. Most often the lead is 12 or more levels over the wild one, under half HP, or every attack might knock it out. The player then switches by hand and calls `catch` again, or (685 times, the most common next step) calls `catch(weaken=false)`. A wild battle with such a refusal took 4.0 `catch`/`battle` calls on average against 1.8 without: about 4,000 extra calls in the round, 2.5% of all 160,000. It ended in a catch no more often (53% against 61%).

## Proposed change
`catch` sends in a fit Pokemon of its own to weaken (healthy, not far over the wild one), as the reply already advises the player to. Where none fits and the wild one is far below the lead, throw at full HP and say why. Keep the Ball limit. Check: check_weaken.

## Log

- tools lead, round 4: filed. Evidence: Counted over the session replies of the 126 games. Code: `agents/mcp/play/wild.py`, `catch`, the branch that sets `it can't be weakened` and `it is still over half HP` (`unweakened`). Example: bug-average-0-r4e, `catch(BUTTERFREE)`: 'VENIPEDE was under half HP: send in a healthier one'.
- coder, Dec 27: branch t/TLS-076. `catch` sends in one of yours to weaken where the one out can't (`wild.weakener`,
  once a call); where none fits it stops as before, but throws at full HP, saying so, when the wild one is 12 or more
  levels under yours. Added beyond the ticket: the one sent in is never weak to the wild one's types (in a lab copy of
  bug-average-0-r4e a Pinsir 10 levels over a Volcarona fainted), nor more than 5 levels under it. `Game.damage` takes
  one that is not out (its numbers matched the in-battle ones for five party members). Checks: check_weaken (the
  full-HP throw and the send-in parts fail on the old code), and tried in the same lab copy (Magby, Marill thrown at;
  Charjabug weakened by the Pinsir and caught).
