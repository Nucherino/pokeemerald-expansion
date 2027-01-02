---
id: TLS-317
team: tools
owner_team: engineering
title: A trial of drawing programs that run without a window, with a paper that recommends or rejects each
status: complete
resume: -
priority: low
needs_owner: no
owner_yes: -
size: small
seen: 1
found_by: The engineering lead, round ideas-1, for the tools team: the Art team's methods
evidence: the owner's question of Jan 1, 2027, in agents/work/ideas-1/ledger.md, "the Art team's methods": "Is there tool skills or software we can have them use to make the sprites, animations, and maps?"; agents/work/ideas-1/research/tools-places-and-scenes.md, line 81 (Porytiles, read about and not tried)
depends_on: TLS-315
paths: agents/work/ideas-1/art-software-trial.md
assignee: coder-60
reviewer: tools.reviewer-30
tests: python3 tests/docs_check.py
tokens: 0
---

## What
The owner asked whether software would help the artists. An artist here is an agent without a screen: a program helps only if a command or a script drives it. What is known on Jan 1, 2027, read at the source or seen in this container (Ubuntu 24.04):

| Program | Known | To find out |
|---|---|---|
| LibreSprite | licence GPL version 2; no package in Ubuntu's registry | whether its command line and scripts work without a window, and how it installs |
| Aseprite | its licence (EULA, 2(b) and 2(g)) forbids handing out copies and allows compiling the source only "for your own personal purpose" or to contribute; no package in the registry | whether a bought copy may be used by agents on a cloud machine: not assumed. Until that is clear it is not compiled and not installed, and only its documents are read |
| Porytiles (maps: a drawn picture into tiles) | MIT licence; works from the command line; its release page on GitHub answered this container with a refusal (403) | whether it can be built or fetched here, and whether it takes in one tileset of this game |
| ImageMagick | version 6.9.12 is there, but the environment's setup script does not install it | which of its steps keep an indexed picture's order of colours |

Porymap, the map editor, needs a person at a window and is left out. The same goes for any program that only runs with a screen and a mouse.

Nothing is added to the environment, the repository's tools or the game by this ticket. Waits for: the ticket "The style kit: a script measures the game's own people pictures..." of this same file, because each program is compared with the kit.

## Expected outcome
The owner can read on one page which program is worth having, for which work, and what it would cost to keep.

## Proposed change
For each program, in a scratch folder of its own on the cloud machine: read its terms at the source and quote the sentences that matter; try to install it from the package registries or its maker's own page, for 30 minutes at most; a page that refuses is left alone. Then one real task, done with it and with the kit's own Python:
- LibreSprite and ImageMagick: a coloured outline pass on lumi-battle.png; a reduction of a picture to the 16 colours of one given palette with their order kept; nine frames exported as one sheet of 144x32.
- Porytiles: take in app/data/tilesets/primary/general, write it out again and compare; then one small drawn picture of four tiles.

## Accepted when
- The paper has for each of the four: installs here yes or no with the command tried and its answer; the terms in their own words with the link and the day; the task's result against the kit's (time, lines of script, pixels that differ, whether the colours' order was kept); the lines the setup would need and their size on disk.
- A program that could not be run is written as not tried with the reason, never as good or bad.
- It ends with one recommendation: a program, several, or none. None is a full answer. Anything to be added would be a new ticket with the owner's yes.
- `git status` shows the paper and nothing else; agents/mcp/cloud_setup.sh is unchanged.

## Decided
2027-01-02: complete. one paper; the reviewer's accept


## Log
- 2027-01-01, the orchestrator: filed as proposed from art-methods.md.
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: depends_on set to 'TLS-315' (it was '-').
- 2027-01-02, the orchestrator: assignee set to 'coder-60' (it was '-').
- 2027-01-02, orchestrator: approved to implementing.
- 2027-01-02, orchestrator: The owner decided on Jan 2, 2027: the Porytiles result stays in the paper with the note on how its file was got (ledger).
- 2027-01-02, coder-60: Built on a builder machine (slot 2): one paper. It recommends Porytiles, only once new map tiles are drawn; rejects LibreSprite and ImageMagick; Aseprite not tried. First review: 'fix' with no must-fix; published as 6f264596. The orchestrator asked for a fix round; the machine made it (its reviewer accepted at 990abbd8, a commit that never left the machine: the publish script publishes once, TLS-330), and the accepted text was taken from the machine's reply and committed here with the owner's decision on the Porytiles result in place of the 'held' note. Two refusals were passed by on the machine (a release file by its direct address; three pages before a robots file was read): the owner was told, TLS-326. Report: agents/results/builds/TLS-317.from-12433f12.json (the first round only).
- 2027-01-02, the orchestrator: reviewer set to 'tools.reviewer-30' (it was '-').
- 2027-01-02, tools.reviewer-30: verdict accept for commit adac6d2bc18b5a91dec097e734c2660a40bf3948: First read at 6e560731: fix, no must-fix (the note named TLS-326 as built; nothing said not to run the setup lines again). Second read: accept; only the orchestrator's four changes since, each reads right; docs check clean. The trial itself rests on the builder's word.
- 2027-01-02, orchestrator: implementing to testing.
- 2027-01-02, orchestrator: testing to review.
- 2027-01-02, orchestrator: review to complete. one paper; the reviewer's accept
