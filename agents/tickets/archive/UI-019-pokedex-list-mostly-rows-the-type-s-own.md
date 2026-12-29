---
id: UI-019
team: ui
owner_team: art
title: Pokedex list: mostly '----------' rows, the type's own kinds are hard to find
status: complete
resume: -
priority: unknown
needs_owner: yes
owner_yes: unknown
size: normal
seen: 20
found_by: ui lead
evidence: agents/results/agent_reports.md 'Screens and menus' (fairy-0, fairy-1, fighting-2, flying-0, steel-1); screens.py dex-list-1.png
depends_on: unknown
paths: unknown
assignee: unknown
reviewer: unknown
tests: unknown
tokens: 362662
---

## What
5 games asked. The list runs through every number, so in a one-type game most rows are dashes or other types, and the rows carry no type mark. The header already says '<type> caught N/M' (UI-014).

## Proposed change
Three options to draw: (A) a small dot or chip in the type's colour on the rows of your type, the list otherwise as it is; (B) the list opens showing only your type's kinds (unseen ones as number and '???'), another key shows all; (C) as now, plus a progress bar for your type's kinds under the header.

## Log
- Dec 26: correction: rows of your type already differ, their numbers are printed in the type's colour
  (IsMonotypeSpecies, CreateMonDexNum in app/src/pokedex.c), unseen ones too. Players did not report noticing it.
  Options drawn (sheet UI-019.png). A: those numbers on a filled chip. B: only your type listed, unseen as '???', L
  shows all; the footer has to be closed up to fit 'L ALL' beside R DEXNAV, and L pages the list when the button mode
  is LR, so the key needs a choice. C: the header's lower edge becomes a 42/155 bar. Suggested: A, cheap and visible;
  B answers more but is a much bigger change. Guess: A small, B hard, C small.
- Dec 26, round 2 (48 games): 7 games more. "in a monotype run it takes a lot of scrolling to find the Fairy species you
  need" (fairy-2). Nobody named the type-coloured numbers.
- Dec 26, round 3 (tag r3x54, 51 games, 49 finished): 8 games more. "the list shows every species ... so a Water-type run has to scroll past many Pokemon it can never use" (water-2). Again nobody named the type-coloured numbers.
- Dec 26, the owner's picks from the three-round report: U3 option A: your type's numbers on a filled chip.
- Dec 26: built, option A (branch t/UI-019). In the list a number of the player's type now stands on a chip in the type's
  colour, white with a darker shadow, seen or not (app/src/monotype/dex_chip.c, called from CreateMonDexNum in
  app/src/pokedex.c). One more line there: the empty caught-ball cell was 8 dots wide on the 6-dot grid and cut the
  chip's left edge off on rows not caught, so it is now 6. No unit test (a look only); pictures taken from the built ROM
  with the WATER save and looked at: #79 (as on the sheet), seen and unseen rows, after scrolling both ways.
  Search results use the same rows and were not pictured.
  Checks on the branch with all three: make -j4 ok; make check 5753 passed of 6191, 0 failed (18 known failing, 18 assumptions failed, 393 to do, 9 expected failing); smoke.py 55/55; check_play.py passed; docs_check.py 0 missing.
