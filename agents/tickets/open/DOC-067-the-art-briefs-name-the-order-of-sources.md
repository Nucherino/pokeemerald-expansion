---
id: DOC-067
team: docs
owner_team: documentation
title: The Art briefs name the order of sources: a person's piece with verified rights, then an edit of the game's own, then a drawing from nothing
status: approved
resume: -
priority: normal
needs_owner: yes
owner_yes: 2027-01-01: Art option 1 and 2 together. Shelf Sorrel until better methods are obtained then resuggest fixes for all the new gym leader sprites and small adjustments to any old gym leader sprites. [the owner's own words, Jan 1, 2027, about 18:30 UTC; option 1 was pieces made by people with verified rights and credit, option 2 a style kit, a style reviewer seat on Opus and the rule to edit the game's own pictures first; choosing 2 was said to include the yes to the new seat]
size: small
seen: 1
found_by: The engineering lead, round ideas-1, for the tools team: the Art team's methods
evidence: agents/work/ideas-1/ledger.md, "Jan 1, 2027, 18:30 UTC: the Art team's methods"; agents/work/ideas-1/rights.csv (63 rows, none with yes to all three of `checked`, `may_change`, `may_pass_on`); agents/teams/sprites.md, "Places to look for Pokémon and character sprites"
depends_on: TLS-316
paths: agents/teams/art-style.md, agents/teams/sprites.md, agents/teams/animation.md, agents/teams/maps.md, agents/teams/ui.md, .claude/agents/artist.md
assignee: -
reviewer: -
tests: python3 agents/orchestrator/check_config.py; python3 tests/docs_check.py
tokens: 0
---

## What
No Art brief says where a picture should come from first. Of the 19 battle pictures drawn for the three Leaders, nine were drawn from nothing, and the edits kept little of their base (one about 3 in 100 of its pixels). The owner decided on Jan 1, 2027: pieces made by people with verified rights, which our artists adapt, and the rule "edit the game's own pictures first" before drawing.

Two things to know before the yes is used:
- The first source is empty today. Of the 63 rows in the round's rights table, 35 were read at the source, 13 may be changed and none says that a piece may be passed on, which a public repository and a patch do. So every artist goes to the second source until a maker says yes in words. Asking a maker is a public act and the owner's: a proposal may name whom to ask.
- agents/teams/sprites.md still says that none of the owner's three places has been read. They were, on Jan 1, 2027 (agents/work/ideas-1/leaders/README.md): one shows Pokémon only, two refused an automated reader and were left alone.

The owner's yes to the order is the choice of Jan 1. Waits for: the ticket "A style reviewer on Opus sends a picture back before the owner sees it" of this same file, which makes the page art-style.md and edits the same four briefs; TLS-181 (being built) and DOC-038 (approved), which hold .claude/agents/ and artist.md.

## Expected outcome
An artist who starts work knows which source to try first, what must be on paper before a file of someone else's is touched, and that drawing from nothing is the last choice.

## Proposed change
One section in agents/teams/art-style.md, "Where a picture comes from", and one line in each of the four briefs and in artist.md that points to it:
1. A piece made by a person, with verified rights. Before any file of it enters the repository, its row in the round's rights.csv says yes to `checked` (read at the source), `may_change` and `may_pass_on`, its credit and limits can be kept to, and a ticket for it has the owner's yes. The maker is credited by the name they publish under, with the link. A page that refuses a reader is left alone. A piece without such a row is a reference to look at, not to trace. The rules themselves stay in agents/teams/research.md, "Art from outside", and are linked, not written again.
2. An edit of the game's own pictures: a body, a pose, a hand from the parts table of the style kit, recoloured and redrawn. The proposal names the picture it started from and what was changed. The reviewer's rule 10 applies: the other class must not show through.
3. A drawing from nothing, with one sentence on why the first two did not serve.

artist.md also gets: run the kit's `score` before handing a picture in, hand in its text with the picture, and never review a picture of your own. Its sentence that no file of a piece from outside is downloaded as a team's researcher stays as it is. In sprites.md the sentence on the three places is put right.

## Accepted when
- The order stands once, in art-style.md; the four briefs and artist.md point to it, and research.md is unchanged.
- No sentence allows more than research.md does: the reviewer compares the section with "Art from outside" line by line and says so in the verdict.
- sprites.md says when the three places were read and what came of it.
- artist.md gives the artist no new right: nothing of theirs goes into the game without the owner's yes. Its head is unchanged, and check_config.py prints 0 faults.

## Decided


## Log
- 2027-01-01, the orchestrator: filed as proposed from art-methods.md.
- 2027-01-01, the orchestrator: the owner's yes of 2027-01-01 recorded: "Art option 1 and 2 together. Shelf Sorrel until better methods are obtained then resuggest fixes for all the new gym leader sprites and small adjustments to any old gym leader sprites. [the owner's own words, Jan 1, 2027, about 18:30 UTC; option 1 was pieces made by people with verified rights and credit, option 2 a style kit, a style reviewer seat on Opus and the rule to edit the game's own pictures first; choosing 2 was said to include the yes to the new seat]"
- 2027-01-01, the orchestrator: proposed to approved.
- 2027-01-01, the orchestrator: depends_on set to 'TLS-316' (it was '-').
