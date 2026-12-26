---
id: ANI-024
team: animation
title: Mega Evolution: make your Mega a moment
status: approved
needs_owner: yes
size: hard
seen: 34
found_by: animation-lead
evidence: sheets /tmp/claude-0/s/907139168822/scratchpad/r3/leads/anim/mega-venusaur.png and /tmp/claude-0/s/907139168822/scratchpad/r3/leads/anim/mega-gardevoir.png, made with /tmp/claude-0/s/907139168822/scratchpad/r3/leads/anim/mega.py (a Mega Stone held, the Ring in the bag, START on the move list); seen = r3x54 games with a player's Mega
tokens: 529363
---

## What
The player's own Mega is long but its peak barely shows. Venusaur, frames counted from the move choice: 9-290 only the line "... is reacting to ... Mega Ring!" (4.7 s at text speed Mid, nothing moves); 298-400 the sprite blinks yellow and red with small dots of light; 418-478 a white ball grows; 482-530 the whole field is plain white (about 1 s); 538-590 the new form fades in among small magenta shapes; 594-634 still; 639-890 "... has Mega Evolved into Mega Venusaur!" (4.2 s); then the move. About 15 s in all. On the player's side the back sprite sits low behind the message box (Gardevoir shows head and shoulders), so the new form is hard to tell from the old, and nothing hits when it appears.

## Proposed change
For the owner, pictures first. The reveal should be the peak: a burst and a screen shake as the white clears, the new form shown large or raised above the message box for a second (or its front picture on a flash card), the cry after the sprite has changed (today `SoundTask_PlayNormalCry` is called before `AnimTask_HideSwapSprite`), a bigger Mega symbol; pay for it by cutting the waits before and after. Script `gBattleAnimGeneral_MegaEvolution` (app/data/battle_anim_scripts.s, about line 29163) and `BattleScript_MegaEvolution` (app/data/battle_scripts_1.s); a large picture would need C code. The bosses' Megas use the same script.

## Log
- Round 3 (r3x54): filed from the sheet; not yet drawn.
- Dec 26, the owner's picks from the three-round report: yes to the new animation (the Mega Evolution sequence, the player's and a boss's). It comes from its proposal branch into dev.
