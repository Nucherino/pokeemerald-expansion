# Variant B1, one scene: the third door

*Round `ideas-1`, seat player-experience.lead, Dec 31, 2026. Belongs to `variant-b1.md`. A draft to show the threat; nothing of it is in the game.*

**Chapter.** Arc 2, chapter S3, when it is the third of the three seals in the player's order (here: Desert Ruins first, Island Cave second). `Route120`, at the door of `AncientTomb`. The player has come through the Safari's east, found its four frames already gone, and brings the third guardian to open the tomb. In the scene: the Holdouts' captain (the grunt Lavaridge was kind to, as in B), the type's mentor, the guardian.

**Why this scene.** It is the one loss that stays, and it answers the owner's question in play: the player may hold the legendary and has just won twice, and the third door is torn open all the same, because one Pokémon stands at one door.

Lines hold at most 34 characters; `{PLAYER}` counts 7. F is the box a FIRE player reads, I the box an ICE player reads; a box without a letter is the same for all 18 types.

<pre>
 1   The door of the tomb stands open.
     Nothing opened it. It is torn.
 2F  SALAZZLE stops at the step.
     It hisses. It will not go in.
 2I  AURORUS stops at the step.
     It lows. It will not go in.
 3   HOLDOUT: Three doors. One hour.
     You went to the other two.
 4F  Bring HO-OH in. Go on. It can
     stand at one door. Not at ours.
 4I  Bring KYUREM in. Go on. It can
     stand at one door. Not at ours.
 5F  FIRE types ended the storm. Not
     MAXIE. So we make FIRE types.
 5I  ICE types ended the storm. Not
     MAXIE. So we make ICE types.
 6F  Hear that? GOUGING FIRE. It
     slept here longer than HOENN.
 6I  Hear that? BAXCALIBUR. It
     slept here longer than HOENN.
 7   It woke inside the frame. It
     cannot go back to sleep now.
 8F  BLAINE: Quiz! What can't one
     fire do? …Burn in two places.
 8I  PRYCE: Hm. One winter does not
     cover three valleys.
 9F  No trick this time, {PLAYER}.
     You chose. So would I. Hah…
 9I  You chose, {PLAYER}. So would
     I have. It mends nothing.
 10  ROUTE 120 is empty. Its people
     sleep in FORTREE's CENTER.
 11  HOLDOUT: LAVARIDGE was kind to
     me once. Nobody is kind twice.
 12F Four frames went out by sea an
     hour ago. FIRE types. Gone.
 12I Four frames went out by sea an
     hour ago. ICE types. Gone.
 13  Two doors are left after this.
     And you are still only one.
</pre>

- **What it shows.** Three crews worked in one hour (box 3); the legendary is no answer to that (box 4); why it is the player's own type they take (box 5); what a broken seal costs: its old Pokémon cannot be caught (boxes 6 and 7), its route's people are gone (box 10), its camp's frames are shipped (box 12); and that chapter 5 asks the same of the player again with two doors (box 13), which is where Maxie and Archie come in.
- **Box 4 has a second form.** The legendary waits on the Sky Pillar after the storm and a player may leave it there (`docs/STORY.md`, step 25). Such a player reads "Go and fetch HO-OH. It can" (or KYUREM) with the same second line.
- **Then:** the captain fights (level 73), and after him the tomb's Pokémon in Totem state (73), which leaves when it is beaten and cannot be caught.
- **Written 18 times:** boxes 2, 4, 5, 6, 8, 9 and 12 (the guardian, the type's legendary, the type's name, the tomb's Pokémon, the mentor's own two boxes). **Written once:** the other six. Each is written out for its type and not built from one string with the type's name.
- **Three places, one scene each:** the same scene stands at the Desert Ruins and the Island Cave for players who leave those for last; boxes 6 and 10 name that place's Pokémon and route, and at the Island Cave, where the crew is Aqua's, box 5 says ARCHIE.
- **The names are the game's own:** HO-OH and KYUREM (`app/src/monotype/data/starters.h`), SALAZZLE and AURORUS, the third guardians (`app/src/monotype/trials.c`, lines 52 and 57), GOUGING FIRE and BAXCALIBUR at the Ancient Tomb (`app/src/monotype/data/legendary_spots.h`, lines 21 and 26), BLAINE and PRYCE.
- **Not checked:** the line lengths were counted by a script on this file, not in the game's text box; the mentors' voices follow their lines in `app/src/monotype/data/mentor_text.h` by ear only.
