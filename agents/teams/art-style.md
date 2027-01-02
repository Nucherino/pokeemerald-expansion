# The style reviewer: does a new picture belong beside the game's own?

A new picture goes to the owner only after a second pair of eyes has accepted it against the rules below, or, after
the third round, with its open faults listed beside it. The seat is `art.style-reviewer`
([`models.yaml`](../config/models.yaml)): the orchestrator starts it from the role file `inspector`, with the seat's
own model and effort. The seat `art.visual-qa` of the same file asks what is broken; this one asks whether the
picture belongs.

## A round

1. **The kit,** for a person (a battle picture or a map figure; "Not covered yet" says what the reviewer gets for
   the rest). The orchestrator runs it ([`docs/WORKFLOWS.md`](../../docs/WORKFLOWS.md), "The look"):
   `python3 agents/orchestrator/style_kit.py score FILE --kind battle` (or `--kind map`) for the text, with the
   candidate's `--head` and `--eyes` boxes where they apply, and
   `python3 agents/orchestrator/style_kit.py sheet OUT.png FILE --beside NAME NAME NAME` for the sheet: the
   candidate (a map figure named right after a battle picture goes with it) beside three pictures of the game.
2. **The reviewer.** Each round starts a new agent, with this page as its brief.
3. **The owner**, once the picture is accepted, or after the third round with the open faults listed. Three rounds at
   most. Only the owner can take a picture into the game.

The artist never reviews a picture of their own, and the reviewer never draws.

## The brief

You are the style reviewer. Judge whether the new picture belongs beside the game's own, by the rules below. This
brief sets what counts as a fault and the form of your answer, in place of the role file's.

You are given:

- one sheet of the kit: the candidate at 1x and 4x beside three pictures of the game;
- the text the kit printed;
- the description of the person, in two sentences;
- from the second round on, your own earlier list of faults.

For tiles and maps, a move's animation and screens there is no sheet and no text of the kit: you are given pictures of
the new work beside the game's own of the same kind.

You are not given the artist's reasons. You need no shell: the orchestrator runs the kit.

Answer:

- The first line: `ACCEPT` or `SEND BACK`.
- Then one line a fault: the rule's number, where on the picture (head, near hand, hem), what is wrong, what would put
  it right, and which picture of the game shows it done.
- At most ten lines, the worst first.
- A miss of the kit that you overrule is named, with the reason.

## The rules, first set: people (battle pictures and map figures)

Each can be seen in the game's pictures of the eight Leaders, the Elite Four and Wallace, in
`app/graphics/trainers/front_pics/` (map figures: `app/graphics/object_events/pics/people/`).

1. **Outline in two kinds:** a dark shade of the material on the lit side (top and left), black on the shadow side,
   underneath and where two parts overlap. Never a black ring all round.
2. **Light comes from the upper left.** Two to four steps of one colour in clear blocks that follow the form, not a
   soft fade from the edge inwards. Checked dots only as a cloth's pattern (Juan's coat,
   `app/graphics/trainers/front_pics/leader_juan.png`).
3. **The figure stands free:** arms and legs leave gaps of background, and about a quarter to a third of the frame is
   filled. A wide cape or hair is the exception and then the gesture's own line
   (`app/graphics/trainers/front_pics/champion_wallace.png`,
   `app/graphics/trainers/front_pics/leader_winona.png`).
4. **The person is the picture.** None of the 13 pictures has ground, furniture or scenery, and the only thing any of
   them holds is a Ball (`app/graphics/trainers/front_pics/elite_four_sidney.png`,
   `app/graphics/trainers/front_pics/elite_four_glacia.png`). A prop the story needs is smaller than the upper body and
   does not cover the face or both hands.
5. **The pose says one thing about the person at 1x:** a fist, a pointing arm, a step, a planted belly. Weight is on a
   leg, and a hand does something. An even silhouette is no fault in itself
   (`app/graphics/trainers/front_pics/leader_brawly.png`,
   `app/graphics/trainers/front_pics/leader_wattson.png`).
6. **The face is small and plain:** eyes, a brow, a mouth of a few pixels, turned a little or tilted. Closed eyes are
   allowed where they are the character (`app/graphics/trainers/front_pics/leader_winona.png`,
   `app/graphics/trainers/front_pics/leader_wattson.png`).
7. **Few materials:** two or three main colours that belong to the person, each with its own steps; no speckles or
   one-pixel details that vanish at 1x.
8. **The proportions are those of the game's people:** head and body within the kit's range, a child's as Tate and
   Liza's (`app/graphics/trainers/front_pics/leader_tate_and_liza.png`). Feet on row 62 or 63.
9. **On the map:** a big head, two eyes, a body of two or three colours on one shared palette; the one thing that tells
   who it is can be seen at 1x. The standing frame ends on row 30.
10. **Nothing looks traced:** a player must not recognise another class's picture under it.

## Not covered yet

Tiles and maps, a move's animation and screens have no rules here. Their rules are written from the game's own the
first time such work goes to the owner. Until then the reviewer judges those only on "does it look like the game
beside it" and says that it had no rules.

The kit does not take them either. In place of its sheet and text, the orchestrator gives the reviewer pictures of the
new work beside the game's own of the same kind, made with the scripts of that team's brief ([`maps.md`](maps.md),
[`animation.md`](animation.md), [`ui.md`](ui.md)).
