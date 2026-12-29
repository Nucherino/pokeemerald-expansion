---
id: ANI-027
team: animation
owner_team: art
title: Knock Off: a small yellow scratch above the target's head
status: rejected
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: small
seen: 29
found_by: animation-lead
evidence: uv run tests/play/anim_sheet.py "Knock Off" (pictures kept outside the repository)
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 0
---

## What
186 uses in three rounds. A small yellow mark flickers at the top of the screen, partly cut off (frames 116-122), then one white flash with a small star and a nudge (126-138). Nothing reads as Dark and nothing is knocked off.

## Proposed change
A large dark swipe across the middle of the target, a darkened field, the target pushed hard, something flying off it.

## Log
- Round 3 (r3x54): filed from the sheet; not yet drawn.
- Proposal on branch `t/ANI-025`, **not to be merged without the owner's yes**. The user darts in, one thick black
  stroke with a violet edge cuts the foe, the field goes black for an instant, the foe is swept aside, and a pouch
  tumbles away, only if the foe holds an item it can lose (not behind a Substitute, not with Sticky Hold).
  Otherwise there is the stroke and the dark sparks alone.
- Frames, announcement to the end of the HP bar: 199 before, 193 now without an item and 197 with one; foe side 235
  before, 229 and 233. The clip shows the foe holding an item.
- For the owner: the pouch tells the player that the foe holds something a second before the message does.
- Weak: the stroke is a stiff straight bar; the splats are plain violet stars.
- Tasks and sprites are in `app/src/monotype/battle_anim.c` (block "Fairy, Dark, Bug and Electric moves"), the
  game's own pictures, recoloured and scaled in code; no new art or sounds. Looked at: frame sheets, both sides,
  Dragonite and Ampharos only. Sprite cycles per line counted from OAM each frame, both sides: none over the GBA's
  1210. Not looked at: doubles by eye (only the leak tests), contests, other backgrounds, other back sprites, the
  GIFs in motion, real hardware. Not heard. Side by side (player's side): the session's `r2/report/site/img/`.
- Checks for the batch of five: "Move Animations" tests narrowed to the five moves and switched on, 11/11 (narrowing
  reverted); full `make check -j4` exit 0, 5749 passed of 6187, none failed; smoke 55/55; docs check 0 missing paths.
- Dec 26, the owner's picks from the three-round report: Knock Off keeps its current animation. Dropped; the proposal is not taken from its branch.
