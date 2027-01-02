# The MIRAGE BADGE: three pictures to pick from

*For the owner. Brandon's Badge, the fifth Gym. Pictures only: nothing in the game has changed. `needs_owner: yes`.*

![sheet](sheet.png)

![on the card](in-card.png)

All three are silver, as Hoenn's eight are. Each is one emblem from the tower. None tries to draw a mirage: that
does not come across in 16x16 pixels, so the name "MIRAGE BADGE" carries it.

## A. Stepped pyramid (the usual practice)

A pyramid in steps with a dark doorway, lit from the left. It says "Pyramid King" at once.

## B. The fossil claw (from the tower's own things)

The curved claw of the Claw Fossil, which lies at the top of the tower beside the Root Fossil. Rounded like Hoenn's
own, and it is what stays with you after the tower has fallen.

I tried three ideas for B. The claw read best at real size. A narrow Mirage Tower with a door read well too, but it
looked like a castle piece and made a second "building with a door" beside A. A sun behind a dune looked like a loaf
or a helmet. The earlier B (a round medal with a pyramid over heat lines) read as a coin or an eject button.

## C. The sand has run (one other, my pick)

An hourglass with its sand at the bottom: the tower is sand and it runs out. The clearest of the three at real size.
I kept its dark sand: one step lighter, you no longer see at once that the sand has run.

## The palette facts

- A Badge is 16x16 pixels. The eight share one palette of 16 colours (`app/graphics/trainer_card/badges.png`).
- The eight use only six of its entries: see-through, black, and four greys (248, 208, 176, 120).
- The three new ones use only those six. **No new colour.**

## What looks rough

- A: at real size it can still read as a tent or a hill with a cave; the steps are small.
- B: it can read as a horn or a banana, not a claw. It is curved like the Feather Badge (the sixth), turned the other
  way. And a player who takes the Root Fossil wears the other fossil's claw.
- C: an hourglass says "time" more than "desert"; its flat top and bottom look more built than the eight do, and its
  lower half is a shade darker than its neighbours.

## What the pictures do not show

- **Today's card has no ninth place.** In `in-card.png` the eight stand 8 pixels further left so the ninth fits. That
  is a stand-in only. Where the Badge really goes is your other pick (`../trainer-card/`, ticket UI-034). The count's
  figure 9 is a stand-in too.
- For Engineering: the game reads the Badges as a picture 128 pixels wide. A ninth needs a code change, not only art.
- Not checked: the real screen (no emulator, a QA run had the machine) and other type colours than Fire. The
  inspector has not seen the new A and B.

## The files

- `badge-a.png`, `badge-b.png`, `badge-c.png`: real size.
- `sheet.png`: at 8x beside Hoenn's eight. `in-card.png`: each on the card at 3x, then all three at real size.
- `make_mirage_badge.py` draws and checks them (16x16; only the entries the eight use; every coloured pixel closed in
  by black outline, as in the eight). It is a proposal's script, so it is here and not in `app/dev_scripts/`:

      python3 -B agents/work/ideas-1/mirage-badge/make_mirage_badge.py
