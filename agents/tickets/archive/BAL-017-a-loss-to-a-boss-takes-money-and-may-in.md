---
id: BAL-017
team: balance
owner_team: balance
title: A loss to a boss takes money, and May in Rustboro cannot be fought again
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 6
found_by: the ideas pass after round 3
evidence: the three-round report, Ideas
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 39767
---

## What
The player who most needs potions can buy fewer after each loss. The rival fight in Rustboro is lost by almost half the players and has no second try.

## Proposed change
Idea I6: losing to a Leader, the rival, a villains' boss or the League costs no money. May in Rustboro can be fought again after a loss.

## Log
- Dec 26, the owner's picks from the three-round report: yes to I6.
- Dec 26, built on branch t/TXT-012 (I6). No money lost to a boss, by trainer class (Leader, rival and Wally, villains'
  leaders and admins, Elite Four, Champion), and the battle prints no money line. The Rustboro rival was not removed by
  the loss itself but on passing Mr. Briney's house or sailing: both now leave a rival who was met and not beaten.
  Beaten after the player has reached Dewford, the rival leaves. A declined fight waits the same way. "Changed your
  mind?" is now "Back for more?". The Route 104 meeting (for who never met the rival in Rustboro) is unchanged.
- Dec 26: merged into dev with TXT-012 (same branch, same checks).
