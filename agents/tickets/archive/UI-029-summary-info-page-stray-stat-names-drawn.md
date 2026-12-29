---
id: UI-029
team: ui
owner_team: art
title: Summary INFO page: stray stat names drawn across the page header (seen once)
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: ui lead
evidence: agents/runs/ghost-average-1-r4f/shots/bug-12.png
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 226675
---

## What
One picture of the summary INFO page has pale words (ATTACK, DEFENSE, HP and others, cut in half) drawn over the header bar, above "POKéMON INFO"; the A button there is also cut. Mimikyu, 8 Badges, Sootopolis Center. The other INFO pictures of the round and a fresh run of screens.py on the same save are clean, so it is not reproduced. It may be a frame taken while the page was still loading.

## Proposed change
Try on that save: open the summary from the party menu after visiting the SKILLS page (and its IVs/EVs view) and after a mentor or level-up stat window, taking a picture after 60 frames or more. Fix only if it stays on screen.

## Log
- Round 4 (Dec 27): filed, not reproduced. 1 game.
- Dec 27: a real fault, fixed. The summary put its unused window places on screen as window 255, which is read past `gWindows` from the battle aura's canvas; after a fight those pixels can draw stray words over the header. Reproduced after wild battles; with the window set to BG0, 56x1, palette 0, tile 192 the top 8 rows match bug-12.png in every pixel. `PutPageWindowTilemaps` skips them; `smoke.py` has a step that fails without it (30 stray tiles). After the fix: 12 wild battles with clean headers, `smoke.py` 55/55, `make check TESTS=Monotype` 118/118, `screens.py` summary pages clean, docs check ok. Also seen, not changed: the players' `keys` can return while the summary is still fading in, so the next press is lost (the tester's RIGHT, why the picture shows INFO).
