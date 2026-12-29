---
id: TXT-031
team: text
owner_team: player-experience
title: The mentor's first visit comes from nowhere, and the quest log lists the mentor and the Three Trials before anyone has spoken of them
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 1
found_by: the owner, playing 1.0, Dec 28
evidence: Owner: 'When the mentor shows up doesn't make sense, and doesn't actually reflect well in the quest log.' Right after the lab the log shows 'Mentor BLAINE: BLAINE is waiting for you. POKeMON CENTER, OLDALE TOWN.' and 'Three Trials: Your next trial opens after BADGE number 3.'; nobody has named a mentor or a trial yet. Birch says nothing of the mentor in the lab; the mentor stands in Oldale's Center and opens with 'PROF. BIRCH wrote to me about you.' The Next Step entry does carry the Route 103 line then (pictured Dec 28).
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 150969
---

## What


## Proposed change


## Log
- Dec 28, the owner: A. Birch introduces the mentor in the lab; the Mentor entry says who they are; the Three Trials entry stays hidden until the mentor first speaks of the trials. The owner also finds the mentor involved too often: a table of every meeting was sent, cuts are theirs to pick (not part of this ticket).
- Dec 28, coder: Birch names the mentor in the LAB after the Route 103 line (STORY "BIRCH_MENTOR", `typeline` in the lab script). The Mentor entry says who they are until the first meeting. Three Trials is hidden until the first trial opens, which is when the mentor phones (Badge 3, the first words about trials); with WATTSON beaten before BRAWLY no call comes at BRAWLY's Badge, and the entry still appears then. Tests: the unit test and the story check's [m] step. make check TESTS=Monotype -j2: 123 of 125; the two that fail are the mentor tests, because "the rival, Maxie, Archie and the League are remembered" leaves a lost-fight talk waiting on the same runner (125 of 125 with ClearMonotypeLossTalk() at its end; not committed). Story check FIRE FLYING FAIRY 3/3, smoke 55/55, docs check clean.
