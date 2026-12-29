---
id: ANI-024
team: animation
owner_team: art
title: Mega Evolution: make your Mega a moment
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: hard
seen: 34
found_by: animation-lead
evidence: sheets of Mega Venusaur and Mega Gardevoir, made with a scratch script, pictures kept outside the repository (a Mega Stone held, the Ring in the bag, START on the move list); seen = r3x54 games with a player's Mega
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 778782
---

## What
The player's own Mega is long but its peak barely shows. Venusaur, frames counted from the move choice: 9-290 only the line "... is reacting to ... Mega Ring!" (4.7 s at text speed Mid, nothing moves); 298-400 the sprite blinks yellow and red with small dots of light; 418-478 a white ball grows; 482-530 the whole field is plain white (about 1 s); 538-590 the new form fades in among small magenta shapes; 594-634 still; 639-890 "... has Mega Evolved into Mega Venusaur!" (4.2 s); then the move. About 15 s in all. On the player's side the back sprite sits low behind the message box (Gardevoir shows head and shoulders), so the new form is hard to tell from the old, and nothing hits when it appears.

## Proposed change
For the owner, pictures first. The reveal should be the peak: a burst and a screen shake as the white clears, the new form shown large or raised above the message box for a second (or its front picture on a flash card), the cry after the sprite has changed (today `SoundTask_PlayNormalCry` is called before `AnimTask_HideSwapSprite`), a bigger Mega symbol; pay for it by cutting the waits before and after. Script `gBattleAnimGeneral_MegaEvolution` (app/data/battle_anim_scripts.s, about line 29163) and `BattleScript_MegaEvolution` (app/data/battle_scripts_1.s); a large picture would need C code. The bosses' Megas use the same script.

## Log
- Round 3 (r3x54): filed from the sheet; not yet drawn.
- Proposal on branch `t/ANI-024`, **not to be merged without the owner's yes**. Three acts (`app/src/monotype/mega_anim.c`,
  the game's own pictures recoloured, no new art). Charge, 1.2 s: the field goes dark, rings and balls of light close in,
  the Pokémon shakes, swells and turns white. Reveal, 1.5 s: a hard white cut, then the new form alone at 1.7 times its
  size before a burst in the team's colour (a foe: its first type's), shake, rings, sparks, the cry after the change, the
  Mega symbol at twice its size on a pale stone. Landing, 0.4 s: it drops back to its place and the ground shakes.
- Both lines stand there at once and are read while the animation plays; the second comes with the new form. A boss's first
  line that ran to three lines stopped the game until A was pressed: it is now written in the narrow letters, in two.
- Frames from the first line to the move's line, text speed Mid: player's side 882 before, 240 now (14.8 s, 4.0 s); foe's
  side 984 before, 238 now (16.5 s, 4.0 s).
- Primal Reversion with an orb and Ultra Burst: scripts untouched. (Primal without an orb, which cannot happen in the
  game, still falls back on this animation.) Behind a substitute nothing plays, as before, and the lines are waited for.
- Weak: the large picture is the small one enlarged, so its pixels show; the symbol's own picture is a scribble when
  large; your Pokémon is still seen from the back; the landing is modest; the sequence cannot be skipped.
- Looked at frame by frame: Venusaur (player; also double), Sableye (both sides), Metagross and Aggron (foe; Aggron also
  double). The foe's battle was a wild one told to be Steven's, not a real boss fight. Not heard. Not looked at: other
  battlefields, weather or terrain, a Pokémon behind a substitute, Rayquaza's line, partner battles.
- Checks: `make -j4` builds; new test `tests/unit/battle/form_change/monotype_mega_anim.c` (both sides Mega Evolve in a
  double battle with animations on; everything is back in its place), seen to fail when the field's place is not put back;
  tests narrowed: "Mega" 20/20, "Primal" 15/15, "Ultra Burst" 5/5; full `make check -j4` exit 0, 5750 passed of 6188,
  none failed; smoke 55/55; docs check 0 missing.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (the Mega Evolution sequence, the player's and a boss's). It comes from its proposal branch into dev.
- Dec 26, the batch cut to what the owner approved (branch `t/ANI-yes`): Brick Break, Aerial Ace, Mud Shot and Knock
  Off are back to dev's scripts, byte for byte, and the code only they used is gone (their tasks, sprites, palettes,
  paths and constants; no art or tests of their own). The other 17 moves and the Mega sequence are as proposed.
  Checks: `make -j4` builds; full `make check -j4` exit 0, 5752 passed of 6190, none failed; smoke 55/55; "Move
  Animations" tests narrowed to Brick Break, Aerial Ace, Mud Shot, Knock Off, Rock Slide, Acrobatics and Foul Play,
  11/11 (narrowing reverted); docs check 0 missing. Sheets, player's side: the four restored moves 303, 205, 293 and
  199 frames as before; 16 approved moves as long as their proposals recorded, Zen Headbutt (none recorded) 241;
  Venusaur's Mega 240 frames, looked at. Not looked at: the foe's side, the foe's Mega, doubles by eye. Pictures kept
  outside the repository.
- Dec 26, after the merge into dev: the new sequence puts the line "X has Mega Evolved into Mega X!" up twice, and the players' tools kept it twice ("Steelix Mega Evolved in 2 of these fights" after one fight; `check_play.py` failed in check_mega). The tools now keep a news line once a fight (`agents/mcp/play/screen.py`, `fight_news`).
