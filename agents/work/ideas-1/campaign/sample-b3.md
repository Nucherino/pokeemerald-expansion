# Variant B3, one scene: chapter 5, the bottom of Navel Rock

*Round `ideas-1`, seat player-experience.lead, Dec 31, 2026. Belongs to `variant-b3.md`. A draft to show the threat; nothing of it is in the game.*

**Where and when.** Arc 2, chapter 5 of 6, `NavelRock_Bottom`: the foot of the eleven rooms down. SHELLY has just lost (level 82). The frame's root stands here; the legendary itself is on the peak with TABITHA. In the room: SHELLY, then the type's mentor, who came down behind the player. Above, the weather turns.

**Why this scene.** It is the arc's low point: the Holdouts got there first. In thirteen boxes it says what they want (the cry the two obey), what is lost if the frame holds (nothing can part the two again), and why the legendary could not end it (it was hurt, and it was never the player's). SHELLY stops here, as in B.

Lines hold at most 34 characters; `{PLAYER}` counts 7. F is the box a FIRE player reads, I the box an ICE player reads; a box without a letter is the same for all 18 types.

<pre>
 1   SHELLY: Ahahahaha… Enough. You win
     down here. It is not down here.
 2F  TABITHA has HO-OH on the peak.
     In the frame. It was too hurt.
 2I  TABITHA has KYUREM on the peak.
     In the frame. It was too hurt.
 3   It drove off GROUDON and KYOGRE
     with one cry. You saw the price.
 4   Three times it fell out of the
     sky on the way here. We counted.
 5   The two still listen for it.
     Now it cries when TABITHA says.
 6   Rain beats on the rock. Then
     hard sun. Then rain again.
 7   SHELLY: That is both of them
     waking. He was to call one.
 8   Mine. The sea. So it would not
     all have been a mistake.
 9F  BLAINE: Quiz! What burns when
     you cage a fire? Everything!
 9I  PRYCE: Hm. Ice held too tight
     does not hold. It breaks.
 10F HO-OH came when {PLAYER}
     called. That man only took it.
 10I KYUREM came when {PLAYER}
     called. That man only took it.
 11  SHELLY: Then go up. The stair
     is behind the frame. I'm done.
 12  Once the frame has all of it,
     nothing parts those two again.
 13  Not it. Not you. Go, child.
</pre>

- **What it shows of the threat:** boxes 2 to 5 say what the Holdouts hold and why it could be taken; box 6 shows it (the storm's own weather, which the game has); boxes 7 and 8 give SHELLY's reason and her doubt; box 12 names the loss.
- **By type:** boxes 2, 9 and 10. Boxes 9 and 10 are the mentor's; 2 and 10 differ only by the legendary's name, which the game can fill in itself (`BufferMonotypeLegendary`), so only box 9 is written 18 times. **Written once:** the other ten.
- **If it must be shorter:** box 4 goes first, then box 8.
- **Checked:** SHELLY's laugh is hers (`Route119_WeatherInstitute_2F/scripts.inc`); BLAINE's "Quiz!" and PRYCE's "Hm." are in `app/dev_scripts/monotype_mentor_text.py`.
- **Not checked:** the line lengths were counted by a script on this file (longest 34), not in the game's text box. A name longer than KYUREM (ETERNATUS, ZAMAZENTA) still fits box 2 (34) and box 10.
