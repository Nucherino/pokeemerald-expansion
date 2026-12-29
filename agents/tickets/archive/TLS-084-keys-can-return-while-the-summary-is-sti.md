---
id: TLS-084
team: tools
owner_team: engineering
title: keys can return while the summary is still fading in, so the next press is lost
status: complete
resume: -
priority: unknown
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: coder, Dec 28 (UI-029)
evidence: ghost-average-1-r4f: the tester's RIGHT after opening the summary was lost, which is why its picture shows the INFO page
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 158949
---

## What
A button pressed while a screen fades is not read. `keys` came back with the summary still fading in (its input task is
there before the fade begins), so the RIGHT sent next did nothing. The same on the party screen: an A just after it
opened was lost. Cause: the tools' fade check read byte 7 of `gPaletteFade`, which is inside one of its two pointers;
the `active` bit is in byte 15. It was never true, in `wait_for` and in the album's pictures either.

## Proposed change
Read the right byte (`Game.fading`). `advance` reports no menu or screen while it fades. `keys` waits before each press
while the screen fades, is being set up (`CB2_Init...`) or the summary changes Pokemon or page.

## Log

- coder, Dec 28: done as above (play/screen.py, game.py, books.py, talking.py). A settled screen costs about 0.3 ms a
  press and no frame; a fading one runs its fade out (opening the summary: 66 frames instead of 42). `press`, hidden
  from the players, keeps the frames it is given. Check: check_settled in check_play.py (without the fix it fails at
  the party screen, the same lost press).
  Checks: check_play (whole, 30 ok), check_server, check_harness, smoke 55/55, docs_check pass.
