---
id: TLS-315
team: tools
owner_team: engineering
title: The style kit: a script measures the game's own people pictures, scores a new one against them and lays out its sheets
status: complete
resume: -
priority: high
needs_owner: no
owner_yes: 2027-01-01: Art option 1 and 2 together. Shelf Sorrel until better methods are obtained then resuggest fixes for all the new gym leader sprites and small adjustments to any old gym leader sprites. [the owner's own words, Jan 1, 2027, about 18:30 UTC; option 1 was pieces made by people with verified rights and credit, option 2 a style kit, a style reviewer seat on Opus and the rule to edit the game's own pictures first; choosing 2 was said to include the yes to the new seat]
size: hard
seen: 1
found_by: The engineering lead, round ideas-1, for the tools team: the Art team's methods
evidence: agents/work/ideas-1/ledger.md, "Jan 1, 2027, 18:30 UTC: the Art team's methods" (the owner's choice of options 1 and 2); agents/work/ideas-1/leaders/lumi-battle.png and mote-battle.png beside app/graphics/trainers/front_pics/leader_norman.png
depends_on: -
paths: agents/orchestrator/style_kit.py, agents/orchestrator/sprite_parts.py, agents/orchestrator/tests/test_style_kit.py, agents/orchestrator/tests/test_sprite_parts.py, agents/orchestrator/README.md, agents/teams/art-measures.csv, agents/teams/art-parts.csv, docs/WORKFLOWS.md, docs/ops/reference/commands.md
assignee: senior-coder-6
reviewer: merge.reviewer-3
tests: python3 -m unittest agents/orchestrator/tests/test_style_kit.py agents/orchestrator/tests/test_sprite_parts.py; python3 -m unittest discover -s agents/orchestrator/tests; python3 agents/orchestrator/reference.py --check; python3 agents/orchestrator/check_config.py; python3 tests/tools_check.py; python3 tests/docs_check.py
tokens: 0
---

## What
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

## Expected outcome
An artist runs one command and reads in plain words what in a picture differs from the game's own, before anyone else looks at it. Nobody writes a comparison sheet, a format check or the layout of a walking sheet by hand again.

## Proposed change
Two scripts in plain Python without Pillow, as the map tools are (Pillow is not in the cloud environment's setup script). Both only read the game; they write where `--out` says and refuse a path under app/.

style_kit.py:
- `measure` reads the reference pictures, named in a list in the script: front_pics of the eight Leaders, the Elite Four and champion_wallace; and those people's map figures. It writes agents/teams/art-measures.csv: one row a picture and measure, then the usual range of each measure (second lowest to second highest, so one odd picture such as Wallace's cape does not stretch it). Each row names the picture's git blob. `measure --check` says whether the file still fits the pictures. New Leaders never join the list: the yardstick stays the game's own.
- Measures: number of colours; ramps (shades of one material) and steps in each; nearly black share of the edge on the top, left, right and bottom; brightness of the upper left half against the lower right; height, width and lowest row; share of the frame filled. Head height against body height and the eyes' size need a box drawn by hand: for the game's people from agents/teams/art-parts.csv, for a candidate from `--head X,Y,W,H` and `--eyes X,Y,W,H`. Without the boxes the line says "not measured", never that it fits. How each number is made stands in the script's first lines.
- `score FILE --kind battle|map` first checks the format: 64x64 for a battle picture, frames of 16x32 (1, 3 or 9) for a map figure; indexed, 4 bits; 16 colours at most, index 0 transparent and around the figure; no two palette entries that become one colour at the 5 bits the game keeps; a map figure's colours in the order of one shared palette (app/graphics/object_events/palettes/npc_1.pal to npc_4.pal), named. Then the measures. Each miss is one plain line: what, this picture's value, the game's range, the two nearest pictures of the game. Exit code 0 nothing missed, 1 only measures missed, 2 the format is wrong. A picture of the reference list is scored with itself left out of the range.
- `sheet OUT FILE... --beside NAME...` writes one picture on plain grey: each candidate at 1x and 4x with its map figure, beside the named pictures of the game at the same scales, all feet on one line, each with its name.

sprite_parts.py:
- agents/teams/art-parts.csv holds named boxes: name, picture, x, y, width, height, kind (head, eyes, hand, pose) and colours to leave out. First filling: head and eyes of each of the 13 pictures, ten hands, ten poses. `cut OUT [NAME...]` writes the parts as indexed pictures and one sheet with all of them and their names. The cut pictures are not kept in git: the table makes them again.
- `walk FIGURE --like PATTERN --out FILE` lays out the sheet the game walks with: 144x32, nine frames of 16x32 (0 down, 1 up, 2 left, 3 and 4 steps down, 5 and 6 steps up, 7 and 8 steps left; right is left mirrored by the game). Frame 0 is the artist's figure. Frames 3 and 4 are that figure moved as the pattern's body moves, with the pattern's legs. The rest are the pattern's frames in the figure's palette. It prints which frames are still the pattern's. `--frames 3` makes the short sheet that stands and turns only, which is what Roxanne, Brawly, Wattson, Flannery, Winona and Tate and Liza have; Norman, Juan, Wallace and Steven have nine.

## Accepted when
- Both test files draw their own small pictures and read none of app/graphics/ and none of agents/work/ (a changed picture of the game must not turn these tests red, and a round's papers move). They show: each format fault found and named; a black-ringed picture missed on the outline and the same one with a coloured lit edge not; a picture of the list left out of its own range; no box given prints "not measured"; a path under app/ refused; the sheet's size and the candidate's pixels at 1x; a cut box equal to the picture's pixels; the walking sheet's frame order, and a pattern without nine frames refused.
- `measure --check` ends with 0 on the commit, and with 1 on a copy with one pixel of leader_norman.png changed (shown in the builder's report).
- `score` on agents/work/ideas-1/leaders/lumi-battle.png and mote-battle.png names the outline of the lit side and the filled frame, and no format fault. On lumi-map.png and mote-map.png it names the lowest row.
- `score` on each of the 13 pictures of the game finds no format fault; the report lists which measures each misses with itself left out. None of them is above the range for black edges on the top and on the left both, which is what the black ring of our two is.
- `walk` with norman.png of the map's gym_leaders folder as figure and as pattern gives back his frames 0 to 2 and 5 to 8 colour for colour.
- The sheet of Lumi and Mote beside Norman and Winona, and the parts sheet, were looked at by someone other than the builder: every box holds the part its name says.
- The commands stand in docs/WORKFLOWS.md, "The look", in agents/orchestrator/README.md and on the page reference.py writes, with one sentence on what the measures cannot judge. No file under app/ changes.

## Decided
2027-01-02: complete. QA's word ready at f8ba2de1 and a merge reviewer's accept at the same commit; on dev with the fifteenth landing (374c69dc)


## Log
- 2027-01-01, the orchestrator: filed as proposed from art-methods.md.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "Art option 1 and 2 together. Shelf Sorrel until better methods are obtained then resuggest fixes for all the new gym leader sprites and small adjustments to any old gym leader sprites. [the owner's own words, Jan 1, 2027, about 18:30 UTC; option 1 was pieces made by people with verified rights and credit, option 2 a style kit, a style reviewer seat on Opus and the rule to edit the game's own pictures first; choosing 2 was said to include the yes to the new seat]"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: assignee set to 'senior-coder-6' (it was '-').
- 2027-01-01, the orchestrator: approved to implementing.
- 2027-01-01, senior-coder-6: Built on a machine (slot 1, from a4a3c8ad, 23 minutes) and merged into the session branch. Two scripts in plain Python without Pillow. style_kit.py: measure (writes agents/teams/art-measures.csv from the 13 battle pictures and 14 map figures; --check), score (format, then measures) and sheet. sprite_parts.py: cut (46 parts: 13 heads, 13 eyes, 10 hands, 10 poses) and walk. The measures give the ticket's own numbers again (black on the top edge 31 to 55 in the game; Lumi 95, Mote 95). The builder looked at the sheet of Lumi and Mote beside Norman and Winona, the parts sheet and three walking sheets (Lumi's steps lose her gown below row 28 and show Norman's legs, as the script's first lines say). 34 tests; reference pages, check_config, tools_check, docs_check clean. Not run: the whole folder of the orchestrator's tests.
- 2027-01-01, the orchestrator: implementing to testing.
- 2027-01-01, the orchestrator: reviewer set to 'tools.reviewer-25' (it was '-').
- 2027-01-01, tools.reviewer-25: verdict accept for commit c511eeeb1bbcb6050259dcf38e10750c108688b8: Review on the machine at 8677b2db: accept after one fix round (must-fix, fixed: an empty or cut measures table let score pass any picture). Open, none must-fix: a hard link to a game picture gets past the refusal to write under app/; docs/WORKFLOWS.md says a change to the boxes makes measure --check fail, true only for head and eyes boxes; walk prints its success lines before it refuses; three edge cases of reading the table.
- 2027-01-01, the orchestrator: testing to review.
- 2027-01-01, qa-release: verdict ready for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: QA at f8ba2de1 (agents/work/ideas-1/reviews/qa-tools15.md): ready. The batch's checks there: the orchestrator's tests 1100 OK, tools_check 275 OK, docs_check, reference pages, check_config and the ticket check clean.
- 2027-01-02, merge.reviewer-3: verdict accept for commit f8ba2de1f191edd228b3cf1cba8f9a123e5a66c1: Merge review at f8ba2de1: whole; differences are TLS-314, DOC-068 and documents.
- 2027-01-02, the orchestrator: reviewer set to 'merge.reviewer-3' (it was 'tools.reviewer-25').
- 2027-01-02, orchestrator: review to complete. QA's word ready at f8ba2de1 and a merge reviewer's accept at the same commit; on dev with the fifteenth landing (374c69dc)
