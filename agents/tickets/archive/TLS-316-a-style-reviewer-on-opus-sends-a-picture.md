---
id: TLS-316
team: tools
owner_team: engineering
title: A style reviewer on Opus sends a picture back before the owner sees it
status: complete
resume: -
priority: high
needs_owner: yes
owner_yes: 2027-01-01: Art option 1 and 2 together. Shelf Sorrel until better methods are obtained then resuggest fixes for all the new gym leader sprites and small adjustments to any old gym leader sprites. [the owner's own words, Jan 1, 2027, about 18:30 UTC; option 1 was pieces made by people with verified rights and credit, option 2 a style kit, a style reviewer seat on Opus and the rule to edit the game's own pictures first; choosing 2 was said to include the yes to the new seat]
size: normal
seen: 1
found_by: The engineering lead, round ideas-1, for the tools team: the Art team's methods
evidence: agents/work/ideas-1/ledger.md, "Jan 1, 2027, 18:30 UTC: the Art team's methods": "Art option 1 and 2 together", with the new seat on Opus; agents/config/models.yaml, seats of art
depends_on: TLS-315
paths: agents/config/models.yaml, agents/teams/README.md, agents/teams/art-style.md, agents/teams/sprites.md, agents/teams/animation.md, agents/teams/maps.md, agents/teams/ui.md, agents/orchestrator/tests/test_seat_probe.py, agents/orchestrator/tests/test_check_config.py, docs/ops/reference/seats-and-models.md, docs/ops/reference/teams.md
assignee: coder-59
reviewer: merge.reviewer-4
tests: python3 agents/orchestrator/check_config.py; python3 -m unittest agents/orchestrator/tests/test_check_config.py agents/orchestrator/tests/test_seat_probe.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py
tokens: 0
---

## What
Today nobody but the artist judges a new picture before the owner sees it. The seat that looks at pictures, art.visual-qa, lists what is broken (clipped, wrong colour); it does not ask whether a picture belongs beside the game's own. Two of the three new Leaders went back to the artist because the owner saw it ("improve it so the art style fits the rest of the characters").

The owner's yes to the seat and its model was given on Jan 1, 2027. The effort was not named to the owner: medium is proposed, and it is the owner's to change.

Waits for: the ticket "The style kit: a script measures the game's own people pictures..." of this same file, which must have landed (the brief names its commands and its file of measures, and the documents check fails on a path that is not there). Also for TLS-181, being built (it holds agents/teams/README.md and test_check_config.py and gives the inspector's role file a list of tools), and for TLS-307, in review (agents/teams/README.md, docs/ops/). TLS-207 and TLS-255 (approved) hold test_check_config.py and agents/teams/README.md: not in a builder's hands at the same time.

## Expected outcome
A picture reaches the owner only after a second pair of eyes has accepted it against written rules, or, after the third round, with its open faults listed beside it.

## Proposed change
- The seat `art.style-reviewer: [opus, medium]` in models.yaml, served by .claude/agents/inspector.md and listed after art.visual-qa there. The role file keeps its own Sonnet, low effort (the setting of the first in a tie), and is not changed; the orchestrator gives Opus and medium at each start, as it does for the art director. In agents/teams/README.md: its row under "The seats", the inspector's row under "Who does what", and one step in "A round" and one in "A proposal round": kit, reviewer, owner.
- A new page agents/teams/art-style.md holds the brief and the rules. Each of the four Art briefs gets one line that points to it.

The brief:
- It is given one sheet of the kit (the candidate at 1x and 4x beside three pictures of the game), the text the kit printed, the description of the person in two sentences, and, from the second round on, its own earlier list of faults. It is not given the artist's reasons. It has no need of a shell: the orchestrator runs the kit.
- First line: ACCEPT or SEND BACK. Then one line a fault: the rule's number, where on the picture (head, near hand, hem), what is wrong, what would put it right, and which picture of the game shows it done. At most ten lines, the worst first. A miss of the kit that it overrules is named with the reason.
- Each round starts a new agent. Three rounds at most; after the third the picture goes to the owner with the open faults listed. Only the owner can take a picture into the game.
- The artist never reviews a picture of their own, and the reviewer never draws.

The rules, first set, for people (battle pictures and map figures). Each can be seen in the game's pictures of the eight Leaders, the Elite Four and Wallace:
1. Outline in two kinds: a dark shade of the material on the lit side (top and left), black on the shadow side, underneath and where two parts overlap. Never a black ring all round.
2. Light comes from the upper left. Two to four steps of one colour in clear blocks that follow the form, not a soft fade from the edge inwards. Checked dots only as a cloth's pattern (Juan's coat).
3. The figure stands free: arms and legs leave gaps of background, and about a quarter to a third of the frame is filled. A wide cape or hair is the exception and then the gesture's own line (Wallace, Winona).
4. The person is the picture. None of the 13 pictures has ground, furniture or scenery, and the only thing any of them holds is a Ball. A prop the story needs is smaller than the upper body and does not cover the face or both hands.
5. The pose says one thing about the person at 1x: a fist, a pointing arm, a step, a planted belly. Weight is on a leg, and a hand does something. An even silhouette is no fault in itself (Brawly and Wattson have one).
6. The face is small and plain: eyes, a brow, a mouth of a few pixels, turned a little or tilted. Closed eyes are allowed where they are the character (Winona, Wattson).
7. Few materials: two or three main colours that belong to the person, each with its own steps; no speckles or one-pixel details that vanish at 1x.
8. The proportions are those of the game's people: head and body within the kit's range, a child's as Tate and Liza's. Feet on row 62 or 63.
9. On the map: a big head, two eyes, a body of two or three colours on one shared palette; the one thing that tells who it is can be seen at 1x. The standing frame ends on row 30.
10. Nothing looks traced: a player must not recognise another class's picture under it.

Not covered yet: tiles and maps, a move's animation and screens. The page says so. Their rules are written from the game's own the first time such work goes to the owner, and until then the reviewer judges those only on "does it look like the game beside it" and says that it had no rules.

## Accepted when
- `python3 agents/orchestrator/check_config.py` prints 0 faults on each of its lines, and `reference.py --check` ends with 0. The page docs/ops/reference/seats-and-models.md was written by the script, and the art group of docs/ops/reference/teams.md counts seven seats.
- test_seat_probe.py counts 26 seats, nine of them given a model and an effort at the start, with art.style-reviewer among the nine. It fails with the old numbers. The tests of test_check_config.py that change the words `seats: [art.visual-qa]` find the new line and still show what they showed.
- A tried fault: art.style-reviewer written as Sonnet in the guide's table alone makes check_config.py fail and name it (shown in the builder's report, undone).
- agents/teams/art-style.md holds the brief, the ten rules, the limit of three rounds, the sentence that the artist never reviews their own picture, and what is not covered; every picture it names as an example is a path that exists.
- .claude/agents/ is unchanged by this ticket.

## Decided
2027-01-02: complete. On dev with the sixteenth landing (baabfe6f); QA's ready and the merge reviewer's accept at the landed commit.


## Log
- 2027-01-01, the orchestrator: filed as proposed from art-methods.md.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "Art option 1 and 2 together. Shelf Sorrel until better methods are obtained then resuggest fixes for all the new gym leader sprites and small adjustments to any old gym leader sprites. [the owner's own words, Jan 1, 2027, about 18:30 UTC; option 1 was pieces made by people with verified rights and credit, option 2 a style kit, a style reviewer seat on Opus and the rule to edit the game's own pictures first; choosing 2 was said to include the yes to the new seat]"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: depends_on set to 'TLS-315' (it was '-').
- 2027-01-01, orchestrator: The effort of the new seat was not named to the owner: medium is proposed, and the owner was asked on Jan 1, 2027 whether it should be high. Build with medium unless the owner answers otherwise before the build.
- 2027-01-01, the orchestrator: assignee set to 'coder-43' (it was '-').
- 2027-01-02, the orchestrator: assignee set to 'coder-59' (it was 'coder-43').
- 2027-01-02, orchestrator: approved to implementing.
- 2027-01-02, the orchestrator: reviewer set to 'tools.reviewer-28' (it was '-').
- 2027-01-02, coder-59: Built on a builder machine (slot 1) in 10 minutes: the seat art.style-reviewer (Opus, medium) in models.yaml, served by the inspector's role file, which is unchanged; the page agents/teams/art-style.md with the brief, the ten rules, three rounds and what is not covered; one step in 'A round' and in 'A proposal round' with no step number moved; one line in each Art brief; the generated seats page. check_config.py 0 faults on each line, 170 tests pass, reference.py 0 differ, docs check clean; a tried fault (another model in the guide's table) is named. No style reviewer was started: the brief is untried. Note: rule 3's 'a quarter to a third of the frame' against the measured 20 to 36 in 100. Report: agents/results/builds/TLS-316.from-12433f12.json.
- 2027-01-02, tools.reviewer-28: verdict accept for commit 41c58529b5c60650012a29485c179500ba218637: Accept after one fix round (the briefs had ordered the style kit for tiles, maps, screens and animations, which it cannot take). Open: the rules are for people and 'Not covered yet' does not name Pokémon pictures; the brief does not say whether the reviewer may open the pictures the rules name; a fault line asks for a rule's number that maps and screens do not have; docs/NEXT_SESSION.md does not name the new seat.
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, qa-release: verdict ready for commit ad7706f0e1ac990b9b16635c45fca11559f4b43b: QA: accepted-when lines hold; 170 tests OK; tried fault named
- 2027-01-02, the orchestrator: reviewer set to 'merge.reviewer-4' (it was 'tools.reviewer-28').
- 2027-01-02, merge.reviewer-4: verdict accept for commit baabfe6f92100f15f69e4e77338a47c2fbd97d4d: Merge review at the landed commit: accept. The seat, README, tests and reference pages are unchanged; the brief, the ten rules for people, the limit of three rounds and the sentence that an artist never reviews remain; TLS-324 replaced the 'Not covered yet' part and rule 3's share.
- 2027-01-02, qa-release: verdict ready for commit baabfe6f92100f15f69e4e77338a47c2fbd97d4d: QA at landed commit: holds
- 2027-01-02, orchestrator: review to complete. On dev with the sixteenth landing (baabfe6f); QA's ready and the merge reviewer's accept at the landed commit.
