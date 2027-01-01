# The engineering lead, round ideas-1, for the tools team: the Art team's methods

## The style kit: a script measures the game's own people pictures, scores a new one against them and lays out its sheets
team: tools
owner_team: engineering
priority: high
size: hard
needs_owner: no
evidence: agents/work/ideas-1/ledger.md, "Jan 1, 2027, 18:30 UTC: the Art team's methods" (the owner's choice of options 1 and 2); agents/work/ideas-1/leaders/lumi-battle.png and mote-battle.png beside app/graphics/trainers/front_pics/leader_norman.png
paths: agents/orchestrator/style_kit.py, agents/orchestrator/sprite_parts.py, agents/orchestrator/tests/test_style_kit.py, agents/orchestrator/tests/test_sprite_parts.py, agents/orchestrator/README.md, agents/teams/art-measures.csv, agents/teams/art-parts.csv, docs/WORKFLOWS.md, docs/ops/reference/commands.md
tests: python3 -m unittest agents/orchestrator/tests/test_style_kit.py agents/orchestrator/tests/test_sprite_parts.py; python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/reference.py --check; python3 agents/orchestrator/check_config.py; python3 tests/tools_check.py; python3 tests/docs_check.py

### What
The Art team drew three new Gym Leaders (Sorrel, Lumi, Mote) in one round. The owner asked for better methods. The artists' working files show where the time went: 46 throwaway scripts, 3,378 lines. Each of the three artists wrote their own drawing kit, comparison sheet and format check, and typed the pictures as rows of letters. The style was looked at by eye only, and mostly after the owner had sent a picture back.

Yet the biggest fault can be counted. Measured on Jan 1, 2027 with a scratch script on 13 pictures of the game (the eight Gyms' Leaders, Tate and Liza on one picture; the Elite Four; the Champion, Wallace) and on the two pictures the owner picked. The kit has to measure again; these numbers only show that it can find something:

| Measure | The game's pictures (usual range) | Lumi, picked | Mote, picked |
|---|---|---|---|
| Edge pixels on top that are nearly black | 31 to 55 in 100 (never above 70) | 95 | 95 |
| Edge pixels at the left that are nearly black | 15 to 56 in 100 (never above 67) | 96 | 96 |
| Part of the 64x64 frame that is filled | 21 to 36 in 100 (Wallace 47) | 39 | 45 |

The game draws the lit side's outline in a dark shade of the material and keeps black for the shadow side; ours are ringed in black all round. The map figures have such a fault too: a standing figure of the game ends on row 30 of its 32 (only a step frame reaches row 31), and both picked figures end on row 31.

What the kit cannot judge: whether a pose has life, whether the person is the one the story describes, whether a prop reads at a glance. A picture can pass every measure and be dull. That is why the style reviewer exists (the ticket "A style reviewer on Opus sends a picture back before the owner sees it").

Where it goes: agents/orchestrator/, beside map_table.py, map_sketch.py and map_check.py, which are the maps team's tools of the same kind. That folder's tests are found by the push gate without a new row in its table, and its scripts are listed on the reference page by themselves. app/dev_scripts/ is for scripts that write the game's own files, which this never does. A new folder such as agents/art/ would be unknown to the gate and ask for every check until the owner allows a row.

Waits for: TLS-307 (in review; it holds agents/orchestrator/ as a whole, docs/WORKFLOWS.md and docs/ops/) must have landed. docs/WORKFLOWS.md is also held by TLS-238 and TLS-253 (in review) and by DOC-038, TLS-242, TLS-252 and TLS-314 (approved; TLS-314 also holds the README and the reference page here): not built while one of them is in a builder's hands. It touches neither tests/tools_check.py nor agents/config/test-routing.yaml.

### Expected outcome
An artist runs one command and reads in plain words what in a picture differs from the game's own, before anyone else looks at it. Nobody writes a comparison sheet, a format check or the layout of a walking sheet by hand again.

### Proposed change
Two scripts in plain Python without Pillow, as the map tools are (Pillow is not in the cloud environment's setup script). Both only read the game; they write where `--out` says and refuse a path under app/.

style_kit.py:
- `measure` reads the reference pictures, named in a list in the script: front_pics of the eight Leaders, the Elite Four and champion_wallace; and those people's map figures. It writes agents/teams/art-measures.csv: one row a picture and measure, then the usual range of each measure (second lowest to second highest, so one odd picture such as Wallace's cape does not stretch it). Each row names the picture's git blob. `measure --check` says whether the file still fits the pictures. New Leaders never join the list: the yardstick stays the game's own.
- Measures: number of colours; ramps (shades of one material) and steps in each; nearly black share of the edge on the top, left, right and bottom; brightness of the upper left half against the lower right; height, width and lowest row; share of the frame filled. Head height against body height and the eyes' size need a box drawn by hand: for the game's people from agents/teams/art-parts.csv, for a candidate from `--head X,Y,W,H` and `--eyes X,Y,W,H`. Without the boxes the line says "not measured", never that it fits. How each number is made stands in the script's first lines.
- `score FILE --kind battle|map` first checks the format: 64x64 for a battle picture, frames of 16x32 (1, 3 or 9) for a map figure; indexed, 4 bits; 16 colours at most, index 0 transparent and around the figure; no two palette entries that become one colour at the 5 bits the game keeps; a map figure's colours in the order of one shared palette (app/graphics/object_events/palettes/npc_1.pal to npc_4.pal), named. Then the measures. Each miss is one plain line: what, this picture's value, the game's range, the two nearest pictures of the game. Exit code 0 nothing missed, 1 only measures missed, 2 the format is wrong. A picture of the reference list is scored with itself left out of the range.
- `sheet OUT FILE... --beside NAME...` writes one picture on plain grey: each candidate at 1x and 4x with its map figure, beside the named pictures of the game at the same scales, all feet on one line, each with its name.

sprite_parts.py:
- agents/teams/art-parts.csv holds named boxes: name, picture, x, y, width, height, kind (head, eyes, hand, pose) and colours to leave out. First filling: head and eyes of each of the 13 pictures, ten hands, ten poses. `cut OUT [NAME...]` writes the parts as indexed pictures and one sheet with all of them and their names. The cut pictures are not kept in git: the table makes them again.
- `walk FIGURE --like PATTERN --out FILE` lays out the sheet the game walks with: 144x32, nine frames of 16x32 (0 down, 1 up, 2 left, 3 and 4 steps down, 5 and 6 steps up, 7 and 8 steps left; right is left mirrored by the game). Frame 0 is the artist's figure. Frames 3 and 4 are that figure moved as the pattern's body moves, with the pattern's legs. The rest are the pattern's frames in the figure's palette. It prints which frames are still the pattern's. `--frames 3` makes the short sheet that stands and turns only, which is what Roxanne, Brawly, Wattson, Flannery, Winona and Tate and Liza have; Norman, Juan, Wallace and Steven have nine.

### Accepted when
- Both test files draw their own small pictures and read none of app/graphics/ and none of agents/work/ (a changed picture of the game must not turn these tests red, and a round's papers move). They show: each format fault found and named; a black-ringed picture missed on the outline and the same one with a coloured lit edge not; a picture of the list left out of its own range; no box given prints "not measured"; a path under app/ refused; the sheet's size and the candidate's pixels at 1x; a cut box equal to the picture's pixels; the walking sheet's frame order, and a pattern without nine frames refused.
- `measure --check` ends with 0 on the commit, and with 1 on a copy with one pixel of leader_norman.png changed (shown in the builder's report).
- `score` on agents/work/ideas-1/leaders/lumi-battle.png and mote-battle.png names the outline of the lit side and the filled frame, and no format fault. On lumi-map.png and mote-map.png it names the lowest row.
- `score` on each of the 13 pictures of the game finds no format fault; the report lists which measures each misses with itself left out. None of them is above the range for black edges on the top and on the left both, which is what the black ring of our two is.
- `walk` with norman.png of the map's gym_leaders folder as figure and as pattern gives back his frames 0 to 2 and 5 to 8 colour for colour.
- The sheet of Lumi and Mote beside Norman and Winona, and the parts sheet, were looked at by someone other than the builder: every box holds the part its name says.
- The commands stand in docs/WORKFLOWS.md, "The look", in agents/orchestrator/README.md and on the page reference.py writes, with one sentence on what the measures cannot judge. No file under app/ changes.

## A style reviewer on Opus sends a picture back before the owner sees it
team: tools
owner_team: engineering
priority: high
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/ledger.md, "Jan 1, 2027, 18:30 UTC: the Art team's methods": "Art option 1 and 2 together", with the new seat on Opus; agents/config/models.yaml, seats of art
paths: agents/config/models.yaml, agents/teams/README.md, agents/teams/art-style.md, agents/teams/sprites.md, agents/teams/animation.md, agents/teams/maps.md, agents/teams/ui.md, agents/orchestrator/tests/test_seat_probe.py, agents/orchestrator/tests/test_check_config.py, docs/ops/reference/seats-and-models.md, docs/ops/reference/teams.md
tests: python3 agents/orchestrator/check_config.py; python3 -m unittest agents/orchestrator/tests/test_check_config.py agents/orchestrator/tests/test_seat_probe.py; python3 agents/orchestrator/reference.py --check; python3 tests/docs_check.py

### What
Today nobody but the artist judges a new picture before the owner sees it. The seat that looks at pictures, art.visual-qa, lists what is broken (clipped, wrong colour); it does not ask whether a picture belongs beside the game's own. Two of the three new Leaders went back to the artist because the owner saw it ("improve it so the art style fits the rest of the characters").

The owner's yes to the seat and its model was given on Jan 1, 2027. The effort was not named to the owner: medium is proposed, and it is the owner's to change.

Waits for: the ticket "The style kit: a script measures the game's own people pictures..." of this same file, which must have landed (the brief names its commands and its file of measures, and the documents check fails on a path that is not there). Also for TLS-181, being built (it holds agents/teams/README.md and test_check_config.py and gives the inspector's role file a list of tools), and for TLS-307, in review (agents/teams/README.md, docs/ops/). TLS-207 and TLS-255 (approved) hold test_check_config.py and agents/teams/README.md: not in a builder's hands at the same time.

### Expected outcome
A picture reaches the owner only after a second pair of eyes has accepted it against written rules, or, after the third round, with its open faults listed beside it.

### Proposed change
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

### Accepted when
- `python3 agents/orchestrator/check_config.py` prints 0 faults on each of its lines, and `reference.py --check` ends with 0. The page docs/ops/reference/seats-and-models.md was written by the script, and the art group of docs/ops/reference/teams.md counts seven seats.
- test_seat_probe.py counts 26 seats, nine of them given a model and an effort at the start, with art.style-reviewer among the nine. It fails with the old numbers. The tests of test_check_config.py that change the words `seats: [art.visual-qa]` find the new line and still show what they showed.
- A tried fault: art.style-reviewer written as Sonnet in the guide's table alone makes check_config.py fail and name it (shown in the builder's report, undone).
- agents/teams/art-style.md holds the brief, the ten rules, the limit of three rounds, the sentence that the artist never reviews their own picture, and what is not covered; every picture it names as an example is a path that exists.
- .claude/agents/ is unchanged by this ticket.

## The Art briefs name the order of sources: a person's piece with verified rights, then an edit of the game's own, then a drawing from nothing
team: docs
owner_team: documentation
priority: normal
size: small
needs_owner: yes
evidence: agents/work/ideas-1/ledger.md, "Jan 1, 2027, 18:30 UTC: the Art team's methods"; agents/work/ideas-1/rights.csv (63 rows, none with yes to all three of `checked`, `may_change`, `may_pass_on`); agents/teams/sprites.md, "Places to look for Pokémon and character sprites"
paths: agents/teams/art-style.md, agents/teams/sprites.md, agents/teams/animation.md, agents/teams/maps.md, agents/teams/ui.md, .claude/agents/artist.md
tests: python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py

### What
No Art brief says where a picture should come from first. Of the 19 battle pictures drawn for the three Leaders, nine were drawn from nothing, and the edits kept little of their base (one about 3 in 100 of its pixels). The owner decided on Jan 1, 2027: pieces made by people with verified rights, which our artists adapt, and the rule "edit the game's own pictures first" before drawing.

Two things to know before the yes is used:
- The first source is empty today. Of the 63 rows in the round's rights table, 35 were read at the source, 13 may be changed and none says that a piece may be passed on, which a public repository and a patch do. So every artist goes to the second source until a maker says yes in words. Asking a maker is a public act and the owner's: a proposal may name whom to ask.
- agents/teams/sprites.md still says that none of the owner's three places has been read. They were, on Jan 1, 2027 (agents/work/ideas-1/leaders/README.md): one shows Pokémon only, two refused an automated reader and were left alone.

The owner's yes to the order is the choice of Jan 1. Waits for: the ticket "A style reviewer on Opus sends a picture back before the owner sees it" of this same file, which makes the page art-style.md and edits the same four briefs; TLS-181 (being built) and DOC-038 (approved), which hold .claude/agents/ and artist.md.

### Expected outcome
An artist who starts work knows which source to try first, what must be on paper before a file of someone else's is touched, and that drawing from nothing is the last choice.

### Proposed change
One section in agents/teams/art-style.md, "Where a picture comes from", and one line in each of the four briefs and in artist.md that points to it:
1. A piece made by a person, with verified rights. Before any file of it enters the repository, its row in the round's rights.csv says yes to `checked` (read at the source), `may_change` and `may_pass_on`, its credit and limits can be kept to, and a ticket for it has the owner's yes. The maker is credited by the name they publish under, with the link. A page that refuses a reader is left alone. A piece without such a row is a reference to look at, not to trace. The rules themselves stay in agents/teams/research.md, "Art from outside", and are linked, not written again.
2. An edit of the game's own pictures: a body, a pose, a hand from the parts table of the style kit, recoloured and redrawn. The proposal names the picture it started from and what was changed. The reviewer's rule 10 applies: the other class must not show through.
3. A drawing from nothing, with one sentence on why the first two did not serve.

artist.md also gets: run the kit's `score` before handing a picture in, hand in its text with the picture, and never review a picture of your own. Its sentence that no file of a piece from outside is downloaded as a team's researcher stays as it is. In sprites.md the sentence on the three places is put right.

### Accepted when
- The order stands once, in art-style.md; the four briefs and artist.md point to it, and research.md is unchanged.
- No sentence allows more than research.md does: the reviewer compares the section with "Art from outside" line by line and says so in the verdict.
- sprites.md says when the three places were read and what came of it.
- artist.md gives the artist no new right: nothing of theirs goes into the game without the owner's yes. Its head is unchanged, and check_config.py prints 0 faults.

## A trial of drawing programs that run without a window, with a paper that recommends or rejects each
team: tools
owner_team: engineering
priority: low
size: small
needs_owner: no
evidence: the owner's question of Jan 1, 2027, in agents/work/ideas-1/ledger.md, "the Art team's methods": "Is there tool skills or software we can have them use to make the sprites, animations, and maps?"; agents/work/ideas-1/research/tools-places-and-scenes.md, line 81 (Porytiles, read about and not tried)
paths: agents/work/ideas-1/art-software-trial.md
tests: python3 tests/docs_check.py

### What
The owner asked whether software would help the artists. An artist here is an agent without a screen: a program helps only if a command or a script drives it. What is known on Jan 1, 2027, read at the source or seen in this container (Ubuntu 24.04):

| Program | Known | To find out |
|---|---|---|
| LibreSprite | licence GPL version 2; no package in Ubuntu's registry | whether its command line and scripts work without a window, and how it installs |
| Aseprite | its licence (EULA, 2(b) and 2(g)) forbids handing out copies and allows compiling the source only "for your own personal purpose" or to contribute; no package in the registry | whether a bought copy may be used by agents on a cloud machine: not assumed. Until that is clear it is not compiled and not installed, and only its documents are read |
| Porytiles (maps: a drawn picture into tiles) | MIT licence; works from the command line; its release page on GitHub answered this container with a refusal (403) | whether it can be built or fetched here, and whether it takes in one tileset of this game |
| ImageMagick | version 6.9.12 is there, but the environment's setup script does not install it | which of its steps keep an indexed picture's order of colours |

Porymap, the map editor, needs a person at a window and is left out. The same goes for any program that only runs with a screen and a mouse.

Nothing is added to the environment, the repository's tools or the game by this ticket. Waits for: the ticket "The style kit: a script measures the game's own people pictures..." of this same file, because each program is compared with the kit.

### Expected outcome
The owner can read on one page which program is worth having, for which work, and what it would cost to keep.

### Proposed change
For each program, in a scratch folder of its own on the cloud machine: read its terms at the source and quote the sentences that matter; try to install it from the package registries or its maker's own page, for 30 minutes at most; a page that refuses is left alone. Then one real task, done with it and with the kit's own Python:
- LibreSprite and ImageMagick: a coloured outline pass on lumi-battle.png; a reduction of a picture to the 16 colours of one given palette with their order kept; nine frames exported as one sheet of 144x32.
- Porytiles: take in app/data/tilesets/primary/general, write it out again and compare; then one small drawn picture of four tiles.

### Accepted when
- The paper has for each of the four: installs here yes or no with the command tried and its answer; the terms in their own words with the link and the day; the task's result against the kit's (time, lines of script, pixels that differ, whether the colours' order was kept); the lines the setup would need and their size on disk.
- A program that could not be run is written as not tried with the reason, never as good or bad.
- It ends with one recommendation: a program, several, or none. None is a full answer. Anything to be added would be a new ticket with the owner's yes.
- `git status` shows the paper and nothing else; agents/mcp/cloud_setup.sh is unchanged.

## With the kit and the reviewer: the three new Leaders are proposed again, and small adjustments to the old Leaders
team: sprites
owner_team: art
priority: normal
size: normal
needs_owner: yes
evidence: agents/work/ideas-1/ledger.md, "Jan 1, 2027, 18:30 UTC: the Art team's methods": "Shelf Sorrel until better methods are obtained then resuggest fixes for all the new gym leader sprites and small adjustments to any old gym leader sprites."; agents/work/ideas-1/leaders/README.md
paths: agents/work/ideas-1/leaders/
tests: python3 agents/orchestrator/style_kit.py score on each proposed picture; python3 tests/docs_check.py

### What
Sorrel (Grass) is shelved. Lumi (Fairy) and Mote (Bug) are picked, each as one battle picture and one map figure that stands and looks down. The owner wants all three proposed again once the methods exist, and small adjustments to the old Leaders' pictures. This ticket proposes; nothing under app/ changes. What the owner picks for a new Leader goes in with the ticket that builds the Gym; an adjusted old Leader gets a ticket of its own.

What to expect of the old Leaders: their eight are the yardstick itself, so the kit will find little in them, and a picture that differs from the others is not wrong for it. The reviewer has to name a fault a player can see. For some of the eight, perhaps most, the honest answer is "leave it".

Sorrel's earlier pictures (rounds 1 to 3, with the rope splicer, option F, as the direction) lie only in a session's scratch folder, which can go at any time. The orchestrator stores the sheets and option F in agents/work/ideas-1/leaders/ before that; otherwise the artist starts from the words in the README.

Waits for: three tickets of this same file, which must have landed: "The style kit...", "A style reviewer on Opus..." and "The Art briefs name the order of sources...". It does not wait for the trial of programs. The round starts on the owner's word and costs tokens: four artists' runs (one for each new Leader, one for the old eight) and up to three short reviewer's runs a picture. If the papers of round ideas-1 have moved to agents/results/ by then, a new round's folder takes the place of the path here, because stored results may not change.

### Expected outcome
The owner sees, on sheets beside the game's own people, one improved proposal or more for each new Leader, and for each old Leader either a small adjustment beside today's picture or the word that it stays. Every one has passed the reviewer or carries its open faults.

### Proposed change
- First, the reviewer's first task: two sheets, one with Mote's picked picture and one with a less known picture of the game (expert_f.png) shown as a candidate. If it accepts both or sends both back, its brief is put right before any new picture goes to it.
- Lumi and Mote: start from the picked pictures, and keep what the owner picked (Lumi the silent lamp keeper with option B's map figure, Mote the gruff lamp bearer). First the two faults the measures already show: the black ring and the crowded frame. The picked picture stands beside the new one.
- Sorrel: the rope splicer's direction, two different takes, from an edit of the game's own pictures.
- Each of the three: the whole map sheet, nine frames, laid out by the kit's `walk` and redrawn.
- The old eight: one sheet, today's and the adjusted picture side by side at 1x and 4x, at most a few dozen pixels changed in each, colours kept.
- The order of sources and the rights rows as the Art page says; the picks of Jan 1 stand until the owner picks anew.

### Accepted when
- For Sorrel, Lumi and Mote there is a battle picture (64x64) and a map sheet (144x32) on which the kit finds no format fault; each measure still missed is listed with the reviewer's reason.
- No frame of a map sheet is still the pattern's, by the list `walk` prints and by a pixel comparison with the pattern.
- For every proposed picture the README names: its source, what was changed, the reviewer's rounds and last word, and the open faults if the third round did not accept it.
- Each of the eight old Leaders has a line: adjusted (with the fault a player can see) or left as it is.
- The sheets lie in agents/work/ideas-1/leaders/, and git shows no change under app/.
- The owner has picked, or said none, for each picture; the picks and their day stand in the README. Only then may a ticket put a picture into the game.
