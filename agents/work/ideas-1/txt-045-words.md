# TXT-045: words for the places that still fit only Rayquaza (draft, Jan 1, 2027)

For the owner's yes. Nothing is built. Ticket TXT-045, after TXT-034 and TXT-043. A is closest to the wording approved
in TXT-043 ("third", "very rare", "roaming", "came down"), B is the plainest, C is one other.

## The box rule used

- Message box: every line at most 208 pixels in the normal font, placeholders filled in (`TextFits` in
  `tests/unit/monotype/monotype_test.h`). No test covers these map lines.
- The rival's phone call uses another window: 28 tiles wide, text from pixel 32 (`app/src/match_call.c`), so 192
  pixels. No test measures it; the widest line now in `app/data/text/match_call.inc` is 184.
- Every draft below was measured with the glyph widths in `app/src/fonts.c`, `{STR_VAR_1}` as "Zamazenta". All fit.
  Each keeps the number of lines and the control codes of the line it replaces.

## 1. A man in Fortree

`app/data/maps/FortreeCity/scripts.inc`, lines 95 to 98. He can be heard at any time. The rest of his speech stays.
"gigantic" is also not true for every type: Diancie (Rock) is 0.7 m tall.

Now:

```
	.string "No one believes me, but I saw this\n"
	.string "gigantic POKéMON in the sky.\p"
	.string "It flew toward\n"
	.string "ROUTE 131.\p"
```

A:

```
	.string "No one believes me, but I saw this\n"
	.string "very rare POKéMON.\p"
	.string "It roamed off toward\n"
	.string "ROUTE 131.\p"
```

B:

```
	.string "No one believes me, but I saw this\n"
	.string "strange POKéMON.\p"
	.string "It went off toward\n"
	.string "ROUTE 131.\p"
```

C:

```
	.string "No one believes me, but I saw a\n"
	.string "POKéMON that took my breath away.\p"
	.string "It was headed for\n"
	.string "ROUTE 131.\p"
```

Pick: A, it uses words the owner has already approved.

## 2. The rival's call (May, or Brendan)

`app/data/text/match_call.inc`, lines 2315 and 2316 (May), 2329 and 2330 (Brendan). The game makes this call some steps
after Team Magma is beaten at the Space Center. The lines before and after stay ("I've never seen anything like it",
"that amazing before"), and each draft reads on into them. "giant" and "huge" go, for the reason under place 1.

Now, May:

```
	.string "I saw a giant POKéMON\n"
	.string "flying high in the sky.\p"
```

Now, Brendan:

```
	.string "I saw this huge POKéMON\n"
	.string "flying across the sky.\p"
```

A, May:

```
	.string "I saw a very rare POKéMON\n"
	.string "on my way there.\p"
```

A, Brendan:

```
	.string "I saw this very rare POKéMON\n"
	.string "on my way there.\p"
```

B, May:

```
	.string "I saw a strange POKéMON\n"
	.string "out there.\p"
```

B, Brendan:

```
	.string "I saw this incredible POKéMON\n"
	.string "out there.\p"
```

C, May:

```
	.string "Something went right past me, and\n"
	.string "it was no ordinary POKéMON.\p"
```

C, Brendan:

```
	.string "Something went right past me.\n"
	.string "A POKéMON, and what a POKéMON!\p"
```

Pick: A, close to the approved Lilycove line ("a very rare POKéMON on our way here").

## 3. The old man on Mt. Pyre, the new legend

`app/data/maps/MtPyre_Summit/scripts.inc`, lines 633 to 638 (the ticket names 635 to 638; the sentence starts at 633).
Told after the storm, in a legend-teller's voice.

Now:

```
	.string "It was then that the POKéMON of\n"
	.string "the sky descended from a storm.\p"
	.string "The POKéMON of the sky\n"
	.string "becalmed the two enraged POKéMON.\p"
	.string "Then, its duty done, the POKéMON\n"
	.string "flew off into the wild blue yonder…$"
```

A ("came down" is what the screen shows for every type: `SootopolisCity_Movement_LegendaryDescends`):

```
	.string "It was then that a third POKéMON\n"
	.string "came down out of the storm.\p"
	.string "That third POKéMON\n"
	.string "becalmed the two enraged POKéMON.\p"
	.string "Then, its duty done, the POKéMON\n"
	.string "went off into the wild yonder…$"
```

B:

```
	.string "It was then that a third POKéMON\n"
	.string "appeared in the storm.\p"
	.string "The third POKéMON\n"
	.string "calmed the two enraged POKéMON.\p"
	.string "Then, its duty done, the POKéMON\n"
	.string "went on its way…$"
```

C:

```
	.string "It was then that, from the heart of\n"
	.string "the storm, there came a third.\p"
	.string "It stood between the enraged two,\n"
	.string "and their rage was stilled.\p"
	.string "Then, its duty done, it was gone as\n"
	.string "suddenly as it had come…$"
```

Pick: A, it keeps the old man's "becalmed" and Emerald's cadence.

## 4. The old woman on Mt. Pyre

`app/data/maps/MtPyre_Summit/scripts.inc`, lines 545 and 546 (the ticket's log says 544, which is
the label). Said once the ORBS are back. The next line is "That is said to be the identities of / the super-ancient POKéMON", so A and C also
call the third one super-ancient; B does not.

Now:

```
	.string "The embodiments of the land, sea,\n"
	.string "and the sky…\p"
```

A:

```
	.string "The embodiments of land and sea,\n"
	.string "and a third that calms them…\p"
```

B:

```
	.string "The embodiments of the land\n"
	.string "and the sea…\p"
```

C:

```
	.string "The embodiments of the land, the sea,\n"
	.string "and the peace between them…\p"
```

Pick: B, the only one that claims nothing about the type's legendary.

## 5. The message when a legendary is gone

`app/data/event_scripts.s`, line 1117 (`gText_LegendaryFlewAway`), the game's own voice. It is shared: the Sky Pillar
(`app/data/maps/SkyPillar_Top/scripts.inc`, line 93) and, through `Common_EventScript_LegendaryFlewAway`, the other
standing legendaries (the Regis among them). So one change covers all of them, and the words must fit all of them.

Now:

```
	.string "The {STR_VAR_1} flew away!$"
```

A:

```
	.string "The {STR_VAR_1} roamed away!$"
```

B:

```
	.string "The {STR_VAR_1} is gone!$"
```

C:

```
	.string "The {STR_VAR_1} vanished!$"
```

Pick: B, true whether it left or the player ran.

## Not checked

No build and no emulator, so no picture of a box, which the ticket's "Accepted when" asks for once built. The phone
window's 192 pixels are read from the code, not seen.
